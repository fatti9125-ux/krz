"""Painted props in the character style (same STYLE_HQ as paintchar): SDXL-Turbo text2img on a plain grey ground, then
border-flood cut-out + thin brown outline. Cached on disk by (prompt, seed, size).
prop(prompt, height, seed=0, aspect=1.0) -> RGBA scaled to `height` px."""
import os, hashlib
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import numpy as np, cv2
import paintchar

CACHE = os.environ.get("KRZ_PAINT_CACHE", os.path.expanduser("~/.cache/krz_paint"))
STYLE = "storybook 2D animation prop, hand-painted illustration, thin brown outlines, cel shading, isolated object, plain light grey background"
NEG = "photo, 3d render, realistic, text, letters, watermark, frame, border, people, person, scenery, landscape, shadow on ground"
_T2I = None


def t2i():
    global _T2I
    if _T2I is None:
        from diffusers import AutoPipelineForText2Image
        _T2I = AutoPipelineForText2Image.from_pipe(paintchar.pipe())
    return _T2I


def cut(im, keep_largest=True):
    h, w = im.shape[:2]
    border = np.concatenate([im[:6].reshape(-1, 3), im[-6:].reshape(-1, 3), im[:, :6].reshape(-1, 3), im[:, -6:].reshape(-1, 3)])
    bg = np.median(border, 0); d = np.linalg.norm(im - bg, axis=2)
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32) / 255
    bgish = ((d < 0.13) | ((hsv[..., 1] < 0.12) & (d < 0.22))).astype(np.uint8)
    n, lab = cv2.connectedComponents(bgish)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = (~np.isin(lab, list(edge))).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    if keep_largest:
        n, lab, st, _ = cv2.connectedComponentsWithStats(fg)
        if n > 1:
            big = st[1:, cv2.CC_STAT_AREA]; keep = 1 + np.where(big > big.max() * 0.08)[0]
            fg = np.isin(lab, keep).astype(np.uint8)
    filled = fg.copy(); cnts, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(filled, cnts, -1, 1, -1)
    filled = cv2.erode(filled, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(filled.astype(np.float32), (0, 0), 0.9)


def prop(prompt, height, seed=0, aspect=1.0, steps=4, cutout=True, style=STYLE):
    os.makedirs(CACHE, exist_ok=True)
    base = 768 if height >= 360 else 640
    Wc = int(round(base * min(1.6, max(0.6, aspect)) / 64) * 64); Hc = base
    if aspect < 1: Wc, Hc = int(round(base * max(0.6, aspect) / 64) * 64), base
    key = hashlib.md5(repr(("prop", prompt, seed, Wc, Hc, steps, cutout, style, 2)).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, "pr_" + key + ".png")
    if not os.path.exists(fn) and os.environ.get("KRZ_STUB"):
        hh = int(height); ww = max(8, int(height * aspect)); im = np.zeros((hh, ww, 4), np.float32)
        cv2.ellipse(im, (ww // 2, hh // 2), (ww // 2 - 3, hh // 2 - 3), 0, 0, 360, (0.75, 0.6, 0.45, 1), -1, cv2.LINE_AA)
        cv2.ellipse(im, (ww // 2, hh // 2), (ww // 2 - 3, hh // 2 - 3), 0, 0, 360, (0.25, 0.12, 0.07, 1), 3, cv2.LINE_AA)
        return im
    if not os.path.exists(fn):
        import torch
        out = t2i()(prompt + ", " + style, negative_prompt=NEG, width=Wc, height=Hc, num_inference_steps=steps, guidance_scale=0.0 if steps <= 2 else 1.5,
                    generator=torch.manual_seed(5000 + seed)).images[0]
        im = np.asarray(out, np.float32) / 255
        hsv = cv2.cvtColor((im * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.15 + 5, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
        if cutout:
            a = cut(im); ow = 2
            ring = np.clip(a - cv2.erode(a, np.ones((2 * ow + 1, 2 * ow + 1), np.uint8)), 0, 1)
            im = im * (1 - ring[..., None] * 0.8) + np.array([0.23, 0.12, 0.07], np.float32) * ring[..., None] * 0.8
            ys, xs = np.nonzero(a > 0.05)
            rgba = np.dstack([im, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if len(xs) else np.dstack([im, a])
        else:
            rgba = np.dstack([im, np.ones(im.shape[:2], np.float32)])
        cv2.imwrite(fn, cv2.cvtColor((np.clip(rgba, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    rgba = cv2.cvtColor(cv2.imread(fn, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    s = height / rgba.shape[0]
    return cv2.resize(rgba, (max(1, int(rgba.shape[1] * s)), int(height)), interpolation=cv2.INTER_AREA)
