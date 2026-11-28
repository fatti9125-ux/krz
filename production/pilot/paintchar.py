"""Clip-style characters: the SDF figure (bodies.figure) is only a POSE GUIDE; SDXL-Turbo img2img repaints it in the reference
character style (muscular, bare-chested, flax kilt, straw shoulder cape, warm brown skin, thin brown line, gouache shading),
then it is cut out with the guide's silhouette (dilated) + background colour keying. Cached on disk.
paint(height, **figure_kw) -> RGBA (feet/seat at the bottom)."""
import os, hashlib
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import numpy as np, cv2
import bodies

CACHE = os.environ.get("KRZ_PAINT_CACHE", os.path.expanduser("~/.cache/krz_paint"))
BG = np.array([0.80, 0.84, 0.80], np.float32)
STYLE = "2D animated film character, gouache painting, dark brown outlines, vivid warm colors, muscular body"
NEG = "photo, 3d render, realistic, deformed, extra limbs, extra fingers, two heads, text, blurry, shirt, t-shirt, robe, belt buckle, strap, flowers"
_P = None


def pipe():
    global _P
    if _P is None:
        import torch
        from diffusers import AutoPipelineForImage2Image
        torch.set_num_threads(int(os.environ.get("KRZ_THREADS", "4")))
        _P = AutoPipelineForImage2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.bfloat16, variant="fp16")
    return _P


def describe(pose, view, arms, white, beard, cape, fill):
    who = "old Polynesian elder man with long white hair and white beard" if white else "Polynesian man with long black hair tied in a topknot"
    if beard and not white: who += " and short black beard"
    dress = ["dark sealskin fur cape", "straw fringe cape", "brown fur cape", "straw fringe cape"][cape % 4]
    v = {"back": "seen from behind", "front": "front view", "3q": "three-quarter view", "3qr": "three-quarter view", "side": "side view"}[view]
    p = {"seat": "sitting cross-legged on the ground", "stand": "standing"}[pose]
    a = {"raise": ", raising one fist", "offer": ", holding out a basket of fish", "knees": ", hands on knees"}.get(arms if isinstance(arms, str) else arms[1], "")
    return f"full body {who}, bare-chested, {dress}, green flax kilt, {p}{a}, {v}, brown skin, plain pale background"


def paint(height, pose="stand", view="front", arms="down", cape=0, white=False, beard=None, seed=0, light=(-0.6, -0.5),
          rim_col="#FFE0B0", bow=0.0, stride=0.0, expr="neutral", fill=None, strength=0.62, **_):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.md5(repr((pose, view, arms, cape, white, beard, seed, bow, stride, fill, strength, 4)).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, key + ".png")
    if not os.path.exists(fn):
        g = bodies.figure(720, pose=pose, view=view, arms=arms, cape=cape, white=white, beard=beard, seed=seed, light=light,
                          rim_col=rim_col, bow=bow, stride=stride, expr=expr, fill=fill)
        hh, ww = g.shape[:2]; Wc = int(np.ceil(max(ww * 1.25, hh * 0.62) / 64) * 64); Hc = int(np.ceil(hh * 1.08 / 64) * 64)
        can = np.ones((Hc, Wc, 3), np.float32) * BG; x0 = (Wc - ww) // 2; y0 = Hc - hh - int(hh * 0.03)
        a = g[..., 3:4]; can[y0:y0 + hh, x0:x0 + ww] = can[y0:y0 + hh, x0:x0 + ww] * (1 - a) + g[..., :3] * a
        sil = np.zeros((Hc, Wc), np.float32); sil[y0:y0 + hh, x0:x0 + ww] = g[..., 3]
        import torch
        from PIL import Image
        prompt = describe(pose, view, arms, white, beard, cape, fill) + ", " + STYLE
        if fill is not None: prompt = f"black silhouette of a warrior holding a weapon, {['side view', 'walking'][int(stride > 0)]}, plain pale background"
        out = pipe()(prompt, image=Image.fromarray((can * 255).astype(np.uint8)), negative_prompt=NEG, strength=strength,
                     num_inference_steps=4, guidance_scale=1.2, generator=torch.manual_seed(1000 + seed)).images[0]
        im = np.asarray(out, np.float32) / 255
        # cut-out: guide silhouette (dilated) AND differs from the background colour; keep the largest blob
        d = np.linalg.norm(im - BG, axis=2); fg = (d > 0.10).astype(np.uint8)
        k = max(3, int(Wc * 0.03)) | 1; zone = cv2.dilate((sil > 0.3).astype(np.uint8), np.ones((k, k), np.uint8))
        m = cv2.morphologyEx(fg & zone, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        if n > 1: m = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        filled = m.copy(); cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(filled, cnts, -1, 1, -1)
        # drop the painted glow: pixels near the edge that are lighter/greener than the figure belong to the background
        lum = im.mean(2); edge_zone = filled & (cv2.erode(filled, np.ones((15, 15), np.uint8)) == 0)
        glow = edge_zone & ((np.linalg.norm(im - BG, axis=2) < 0.22) | (lum > 0.72)); filled = (filled & ~glow).astype(np.uint8)
        filled = cv2.morphologyEx(filled, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        er = max(3, int(Wc / 140)); filled = cv2.erode(filled, np.ones((2 * er + 1, 2 * er + 1), np.uint8))
        alpha = cv2.GaussianBlur(filled.astype(np.float32), (0, 0), 1.0)
        hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)     # clip palette: warmer, more saturated
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.28 + 8, 0, 255); hsv[..., 2] = np.clip((hsv[..., 2] - 128) * 1.08 + 128, 0, 255)
        im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
        im = np.clip(im * np.array([1.04, 1.0, 0.94], np.float32), 0, 1)
        ow = max(2, int(Wc / 160)); ring = np.clip(alpha - cv2.erode(alpha, np.ones((2 * ow + 1, 2 * ow + 1), np.uint8)), 0, 1)
        im = im * (1 - ring[..., None]) + np.array([0.23, 0.12, 0.07], np.float32) * ring[..., None]       # dark brown outline
        ys, xs = np.nonzero(alpha > 0.05); im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; alpha = alpha[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        rgba = np.dstack([im, alpha]); cv2.imwrite(fn, cv2.cvtColor((np.clip(rgba, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    rgba = cv2.cvtColor(cv2.imread(fn, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    s = height / rgba.shape[0]
    return cv2.resize(rgba, (max(1, int(rgba.shape[1] * s)), int(height)), interpolation=cv2.INTER_AREA)


def repaint(rgba, prompt, key, seed=0, strength=0.45, pad=0.06):
    """Repaint any RGBA guide (e.g. a faces.render_face close-up) in the clip style; returns RGBA same size as the guide.
    Uses the guide's own alpha (no keying) so animated states stay registered."""
    os.makedirs(CACHE, exist_ok=True); fn = os.path.join(CACHE, "rp_" + hashlib.md5(repr((key, seed, strength, prompt, 1)).encode()).hexdigest()[:16] + ".png")
    h, w = rgba.shape[:2]
    if not os.path.exists(fn):
        import torch
        from PIL import Image
        Wc, Hc = int(np.ceil(w / 64) * 64), int(np.ceil(h / 64) * 64); sc = min(1.0, 1024 / max(Wc, Hc))
        Wc, Hc = int(np.ceil(Wc * sc / 64) * 64), int(np.ceil(Hc * sc / 64) * 64)
        g = cv2.resize(rgba, (Wc, Hc), interpolation=cv2.INTER_AREA); can = np.ones((Hc, Wc, 3), np.float32) * BG
        can = can * (1 - g[..., 3:4]) + g[..., :3] * g[..., 3:4]
        out = pipe()(prompt + ", " + STYLE, image=Image.fromarray((np.clip(can, 0, 1) * 255).astype(np.uint8)), negative_prompt=NEG,
                     strength=strength, num_inference_steps=max(3, int(np.ceil(1 / strength)) + 1), guidance_scale=1.2,
                     generator=torch.manual_seed(2000 + seed)).images[0]
        im = cv2.resize(np.asarray(out, np.float32) / 255, (w, h), interpolation=cv2.INTER_LANCZOS4)
        hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.22 + 6, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
        cv2.imwrite(fn, cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    im = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    a = cv2.erode((rgba[..., 3] > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    a = cv2.GaussianBlur(a, (0, 0), 1.2)
    return np.dstack([im, a]).astype(np.float32)
