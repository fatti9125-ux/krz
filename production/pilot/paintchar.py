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
    os.makedirs(CACHE, exist_ok=True); fn = os.path.join(CACHE, "rp_" + hashlib.md5(repr((key, seed, strength, prompt, 2)).encode()).hexdigest()[:16] + ".png")
    h, w = rgba.shape[:2]
    if not os.path.exists(fn) and os.environ.get("KRZ_STUB"): return rgba
    if not os.path.exists(fn):
        import torch
        from PIL import Image
        Wc, Hc = int(np.ceil(w / 64) * 64), int(np.ceil(h / 64) * 64); sc = min(1.0, 1024 / max(Wc, Hc))
        Wc, Hc = int(np.ceil(Wc * sc / 64) * 64), int(np.ceil(Hc * sc / 64) * 64)
        g = cv2.resize(rgba, (Wc, Hc), interpolation=cv2.INTER_AREA); can = np.ones((Hc, Wc, 3), np.float32) * BG
        can = can * (1 - g[..., 3:4]) + g[..., :3] * g[..., 3:4]
        out = pipe()(prompt + ", " + STYLE_HQ, image=Image.fromarray((np.clip(can, 0, 1) * 255).astype(np.uint8)), negative_prompt=NEG_HQ,
                     strength=strength, num_inference_steps=8, guidance_scale=1.5,
                     generator=torch.manual_seed(2000 + seed)).images[0]
        im = cv2.resize(np.asarray(out, np.float32) / 255, (w, h), interpolation=cv2.INTER_LANCZOS4)
        hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.22 + 6, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
        cv2.imwrite(fn, cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    im = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    a = cv2.erode((rgba[..., 3] > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8))
    leak = ((np.linalg.norm(im - BG, axis=2) < 0.16) | ((im[..., 1] > im[..., 0] + 0.06) & (im[..., 1] > im[..., 2] + 0.06))).astype(np.uint8)
    near = cv2.dilate((1 - a), np.ones((25, 25), np.uint8))           # only background-coloured pixels touching the edge
    greenish = (im[..., 1] > im[..., 0] + 0.04) & (im[..., 1] > im[..., 2] + 0.04) & (im.mean(2) > 0.45)   # close-ups have no green
    a = (a & ~(leak & near).astype(bool) & ~greenish).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n_, lab_, st_, _ = cv2.connectedComponentsWithStats(a)
    if n_ > 1: a = (lab_ == 1 + np.argmax(st_[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.2)
    return np.dstack([im, a]).astype(np.float32)


def state_variant(painted, guide_base, guide_state, thr=0.06, grow=7):
    """Animate a painted close-up: only where the guide changes between base and state (eyes, mouth) do we swap in the guide's
    state pixels, colour-matched to the painted face around that region. Face identity stays fixed."""
    diff = np.abs(guide_state[..., :3] - guide_base[..., :3]).max(2) > thr
    if not diff.any(): return painted
    m = cv2.dilate(diff.astype(np.uint8), np.ones((grow, grow), np.uint8))
    ring = cv2.dilate(m, np.ones((grow * 3, grow * 3), np.uint8)) & (1 - m)
    out = painted.copy(); src = guide_state[..., :3].copy()
    for c in range(3):                     # match guide colours to the painted palette in the surrounding ring
        gm, gs = src[..., c][ring > 0].mean(), src[..., c][ring > 0].std() + 1e-3
        pm, ps = painted[..., c][ring > 0].mean(), painted[..., c][ring > 0].std() + 1e-3
        src[..., c] = (src[..., c] - gm) / gs * ps + pm
    a = cv2.GaussianBlur(m.astype(np.float32), (0, 0), grow / 3)[..., None]
    out[..., :3] = painted[..., :3] * (1 - a) + np.clip(src, 0, 1) * a
    return out


# ------------------------------------------------------------------ high-quality pass (option 2)
STYLE_HQ = "storybook 2D animation, hand-painted illustration, thin brown outlines, cel shading, rim light"
NEG_HQ = ("photo, 3d render, realistic, anime, chibi, deformed, bad anatomy, extra limbs, extra fingers, two heads, text, "
          "shirt, robe, belt, buckle, gold, metal, jewelry, strap, flowers, ground, scenery, glow, aura")
BG_HQ = np.array([0.86, 0.88, 0.86], np.float32)


def _cutout(im, sil, Wc):
    """Character mask: flood the real background (and its pale glow) in from the image border, then keep the largest blob
    inside a generous zone around the pose guide."""
    h, w = im.shape[:2]
    border = np.concatenate([im[:8].reshape(-1, 3), im[-8:].reshape(-1, 3), im[:, :8].reshape(-1, 3), im[:, -8:].reshape(-1, 3)])
    bg = np.median(border, 0)
    d = np.linalg.norm(im - bg, axis=2)
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32) / 255
    bgish = ((d < 0.16) | ((hsv[..., 2] > 0.74) & (hsv[..., 1] < 0.30) & (d < 0.32))).astype(np.uint8)
    n, lab = cv2.connectedComponents(bgish)
    edge_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bgmask = np.isin(lab, list(edge_labels))
    kp = max(5, int(Wc * 0.035)) | 1; protect = cv2.dilate((sil > 0.3).astype(np.uint8), np.ones((kp, kp), np.uint8)) > 0
    bgmask = bgmask & ~(protect & (d > 0.12))             # pale hair/beard/cape inside the figure is never background
    k = max(5, int(Wc * 0.07)) | 1; zone = cv2.dilate((sil > 0.3).astype(np.uint8), np.ones((k, k), np.uint8))
    fg = ((~bgmask) & (zone > 0)).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1: fg = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
    filled = fg.copy(); cnts, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(filled, cnts, -1, 1, -1)
    er = max(2, int(Wc / 260)); filled = cv2.erode(filled, np.ones((2 * er + 1, 2 * er + 1), np.uint8))
    return cv2.GaussianBlur(filled.astype(np.float32), (0, 0), 0.9)


ARM_WORDS = {"raise": ", fist raised", "offer": ", holding out a basket", "knees": "", "point": ", pointing with arm outstretched",
             "up": ", both arms raised", "carry": ", carrying a bundle in both arms", "face": ", hands covering face in grief",
             "reach": ", reaching out a hand", "hip": ", hands on hips", "staff": ", holding a tall wooden staff", "chest": ", hand on heart"}


def describe_hq(pose, view, arms, white, beard, cape):
    who = "old Polynesian man, white hair and beard" if white else ("Polynesian man, black topknot, short beard" if beard else "muscular Polynesian man, black topknot")
    dress = ["dark fur cape", "straw cape", "brown fur cape", "straw cape"][cape % 4]
    v = {"back": "from behind", "front": "front view", "3q": "three-quarter view", "3qr": "three-quarter view", "side": "side view"}[view]
    p = {"seat": "sitting cross-legged", "stand": "standing", "kneel": "kneeling"}[pose]
    a = ARM_WORDS.get(arms if isinstance(arms, str) else (arms[1] if arms[1] != "down" else arms[0]), "")
    return f"full body {who}, bare chest, {dress}, green flax kilt tied with woven cord, {p}{a}, {v}, copper skin"


def paint_hq(height, pose="stand", view="front", arms="down", cape=0, white=False, beard=None, seed=0, light=(-0.6, -0.5),
             rim_col="#FFE0B0", bow=0.0, stride=0.0, expr="neutral", fill=None, strength=0.74, steps=8, who=None, **_):
    if fill is not None:
        return paint(height, pose=pose, view=view, arms=arms, cape=cape, white=white, beard=beard, seed=seed, light=light, bow=bow, stride=stride, fill=fill)
    os.makedirs(CACHE, exist_ok=True)
    lo = height < 700 and os.environ.get("KRZ_HQ_LO", "1") == "1"          # not a close figure: 768 canvas (about 2x faster)
    key = hashlib.md5(repr(("hq", pose, view, arms, cape, white, beard, seed, bow, stride, strength, steps, 4) + ((who,) if who else ()) + (("lo",) if lo else ())).encode()).hexdigest()[:16]
    if not lo:      # reuse a full-size painting if one exists
        pass
    else:
        fk = hashlib.md5(repr(("hq", pose, view, arms, cape, white, beard, seed, bow, stride, strength, steps, 4) + ((who,) if who else ())).encode()).hexdigest()[:16]
        if os.path.exists(os.path.join(CACHE, "hq_" + fk + ".png")): key = fk
    fn = os.path.join(CACHE, "hq_" + key + ".png")
    if not os.path.exists(fn) and os.environ.get("KRZ_STUB"):          # layout preview: pose guide stands in for the painting
        g = bodies.figure(int(height), pose=pose, view=view, arms=arms, cape=cape, white=white, beard=beard, seed=seed, light=light, bow=bow, stride=stride)
        return g
    if not os.path.exists(fn):
        import torch
        from PIL import Image
        k_ = 0.75 if lo else 1.0
        g = bodies.figure(int((940 if pose == "stand" else 640) * k_), pose=pose, view=view, arms=arms, cape=cape, white=white, beard=beard, seed=seed,
                          light=light, rim_col=rim_col, bow=bow, stride=stride, expr=expr)
        hh, ww = g.shape[:2]; Hc = int(1024 * k_); Wc = int(np.ceil(max(ww * 1.5, 640 * k_) / 64) * 64) if pose == "stand" else int(896 * k_)
        can = np.ones((Hc, Wc, 3), np.float32) * BG_HQ; x0 = (Wc - ww) // 2; y0 = Hc - hh - int(24 * k_)
        a = g[..., 3:4]; can[y0:y0 + hh, x0:x0 + ww] = can[y0:y0 + hh, x0:x0 + ww] * (1 - a) + g[..., :3] * a
        sil = np.zeros((Hc, Wc), np.float32); sil[y0:y0 + hh, x0:x0 + ww] = g[..., 3]
        if who:   # custom cast member, e.g. "British sailor 1791, blue jacket, white trousers, round hat"
            v = {"back": "from behind", "front": "front view", "3q": "three-quarter view", "3qr": "three-quarter view", "side": "side view"}[view]
            p = {"seat": "sitting", "stand": "standing", "kneel": "kneeling"}[pose] + (", walking" if stride else "")
            a_ = ARM_WORDS.get(arms if isinstance(arms, str) else (arms[1] if arms[1] != "down" else arms[0]), "")
            prompt = f"full body {who}, {p}{a_}, {v}, plain grey background, " + STYLE_HQ
        else:
            prompt = describe_hq(pose, view, arms, white, beard, cape) + ", plain grey background, " + STYLE_HQ
        out = pipe()(prompt, image=Image.fromarray((can * 255).astype(np.uint8)), negative_prompt=NEG_HQ, strength=strength,
                     num_inference_steps=steps, guidance_scale=2.0, generator=torch.manual_seed(3000 + seed)).images[0]
        im = np.asarray(out, np.float32) / 255
        alpha = _cutout(im, sil, Wc)
        hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.18 + 6, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
        im = np.clip(im * np.array([1.03, 1.0, 0.95], np.float32), 0, 1)
        ow = max(2, int(Wc / 220)); ring = np.clip(alpha - cv2.erode(alpha, np.ones((2 * ow + 1, 2 * ow + 1), np.uint8)), 0, 1)
        im = im * (1 - ring[..., None] * 0.85) + np.array([0.23, 0.12, 0.07], np.float32) * ring[..., None] * 0.85
        ys, xs = np.nonzero(alpha > 0.05)
        if len(xs) == 0: raise RuntimeError("empty cutout")
        rgba = np.dstack([im, alpha])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        cv2.imwrite(fn, cv2.cvtColor((np.clip(rgba, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    rgba = cv2.cvtColor(cv2.imread(fn, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    s = height / rgba.shape[0]
    return cv2.resize(rgba, (max(1, int(rgba.shape[1] * s)), int(height)), interpolation=cv2.INTER_AREA)


def painted_lids(painted, guide_open, guide_closed, lid, thr=0.06):
    """Blink on a PAINTED face without changing its eyes: locate each eye from where the guide's open/closed states differ,
    then cover the top `lid` fraction of that eye with skin sampled from the painted image just above it, plus a lash line."""
    if lid <= 0.02: return painted
    diff = (np.abs(guide_closed[..., :3] - guide_open[..., :3]).max(2) > thr).astype(np.uint8)
    diff = cv2.morphologyEx(diff, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    out = painted.copy(); n, lab, st, _ = cv2.connectedComponentsWithStats(diff)
    for k in range(1, n):
        x, y, w, h, area = st[k]
        if area < 30: continue
        pad = max(3, int(h * 0.35)); x0, x1 = max(0, x - pad), min(out.shape[1], x + w + pad); y0, y1 = max(0, y - pad), min(out.shape[0], y + h + pad)
        R = max(6, h); ya, yb, xa, xb = max(0, y0 - R), min(out.shape[0], y1 + R), max(0, x0 - R), min(out.shape[1], x1 + R)
        ring = painted[ya:yb, xa:xb, :3].reshape(-1, 3)
        mx, mn = ring.max(1), ring.min(1); sat = (mx - mn) / (mx + 1e-6)
        ok = (sat > 0.35) & (mx < 0.92) & (mx > 0.35) & (ring[:, 0] > ring[:, 2])       # warm skin only (not white brows/hair, not dark lash)
        skin = (np.median(ring[ok], 0) if ok.sum() > 20 else np.median(ring, 0)) * 0.93
        eye = cv2.dilate((lab[y0:y1, x0:x1] == k).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
        rows = np.arange(y1 - y0, dtype=np.float32)[:, None]; cut = (pad + h * min(1.0, lid)) + (pad if lid >= 0.98 else 0)
        cover = eye * (rows <= cut)
        cover = cv2.GaussianBlur(cover, (0, 0), 0.8)[..., None]
        reg = out[y0:y1, x0:x1, :3]; out[y0:y1, x0:x1, :3] = reg * (1 - cover) + skin * cover
        # lash line along the lid edge (dark brown), slightly curved
        cols = np.where(eye.any(0))[0]
        if len(cols) > 1:
            cx = (cols[0] + cols[-1]) / 2; hw = (cols[-1] - cols[0]) / 2 + 1e-3
            ln = np.zeros_like(eye)
            for c in cols:
                yy = int(min(cut, y1 - y0 - 1) - (0 if lid >= 0.98 else 2) + 2 * (1 - ((c - cx) / hw) ** 2) * (1 if lid >= 0.98 else -1))
                ln[max(0, yy - 1):yy + 2, c] = 1
            ln = cv2.GaussianBlur(ln, (0, 0), 0.7)[..., None] * 0.9
            out[y0:y1, x0:x1, :3] = out[y0:y1, x0:x1, :3] * (1 - ln) + np.array([0.20, 0.10, 0.06], np.float32) * ln
    return out
