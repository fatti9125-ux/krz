"""v2 animation engine: painted plates -> depth layers -> forward-moving camera with parallax; each scene FORMS in (far -> near
watercolour bloom) over the previous one while that one keeps moving. No paper backgrounds."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "moriori")); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import pt, kit
from pt import W, H, hexc, noise, blur, ease, ease_io

_DEPTH = None


def depth_of(img_rgb_u8):
    global _DEPTH
    if _DEPTH is None:
        os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
        from transformers import pipeline
        _DEPTH = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device="cpu")
    from PIL import Image
    d = np.asarray(_DEPTH(Image.fromarray(img_rgb_u8))["depth"], np.float32)
    d = cv2.resize(d, (img_rgb_u8.shape[1], img_rgb_u8.shape[0]), interpolation=cv2.INTER_CUBIC)
    lo, hi = np.percentile(d, 2), np.percentile(d, 98)
    return np.clip((d - lo) / (hi - lo + 1e-6), 0, 1)          # 0 = far, 1 = near


class Plate:
    """A painted plate scaled to cover the frame with margin, plus a smooth depth map."""
    def __init__(self, path, cache_dir, margin=1.14, seed=0):
        im = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
        key = os.path.join(cache_dir, os.path.basename(path).replace(".png", "_depth.npy"))
        if os.path.exists(key): d = np.load(key)
        else: d = depth_of(im); np.save(key, d)
        s = max(H * margin / im.shape[0], W * 1.06 / im.shape[1]); w, h = int(im.shape[1] * s), int(im.shape[0] * s)
        img = cv2.resize(im, (w, h), interpolation=cv2.INTER_LANCZOS4).astype(np.float32) / 255
        g = cv2.GaussianBlur(img, (0, 0), 1.2); img = np.clip(img + 0.35 * (img - g), 0, 1)        # crisp the upscale
        tex = noise(h, w, 4, seed, 2)[..., None] - 0.5; img = np.clip(img * (1 + 0.05 * tex), 0, 1)  # brush tooth
        self.img = img; self.w, self.h = w, h
        self.depth = cv2.GaussianBlur(cv2.resize(d, (w, h)), (0, 0), 9)
        self.order = np.clip(self.depth * 0.75 + noise(h, w, 90, seed + 1, 3) * 0.25, 0, 1)        # forming order (far first)
        ys, xs = np.mgrid[0:h, 0:w].astype(np.float32); self.xs, self.ys = xs, ys

    def frame(self, u, cam):
        """cam(u) -> (cx, cy, zoom, par): window centre in plate px (normalised 0..1), zoom >= 1, parallax px."""
        cx, cy, z, par = cam(u)
        d = self.depth - 0.5
        mx = self.xs + par[0] * d; my = self.ys + par[1] * d
        warped = cv2.remap(self.img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        ordw = cv2.remap(self.order, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        win_w, win_h = W / z, H / z                      # plate is scaled so 1 plate px = 1 output px at zoom 1
        x0 = np.clip(cx * self.w - win_w / 2, 0, self.w - win_w); y0 = np.clip(cy * self.h - win_h / 2, 0, self.h - win_h)
        M = np.float32([[win_w / W, 0, x0], [0, win_h / H, y0]])
        f = cv2.warpAffine(warped, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        o = cv2.warpAffine(ordw, M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT)
        return f, o


def cam_lin(x0, x1, y0=0.5, y1=0.5, z0=1.0, z1=1.08, dur=5.0, par=(14, 4), ease_in=0.35, ease_out=0.0):
    """Forward-moving camera: eased start, then keeps drifting at the same speed (never stops). Normalised plate coords."""
    def c(u):
        q = u / dur
        p = ease_io(min(q, 1.0), ease_in, max(ease_out, 1e-3)) if ease_out else (q * q / (2 * ease_in) if q < ease_in else q - ease_in / 2) / (1 - ease_in / 2)
        return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p, z0 + (z1 - z0) * p, (par[0] * (2 * p - 1), par[1] * (2 * p - 1))
    return c


def form(prev, new, order, p, seed_field):
    """Scene forms in: far (order low) first, near last, with a wet watercolour edge."""
    if p >= 1: return new
    if p <= 0: return prev
    thr = p * 1.35 - 0.12
    m = np.clip((thr - (order * 0.8 + seed_field * 0.2)) / 0.07, 0, 1)[..., None]
    edge = np.clip(1 - np.abs(thr - (order * 0.8 + seed_field * 0.2) - 0.035) / 0.035, 0, 1)[..., None]
    out = prev * (1 - m) + new * m
    return out * (1 - 0.22 * edge) + hexc("#3A2A20") * 0.0 * edge


def grade(f, warmth=0.0):
    if warmth: f = f * (1 - abs(warmth) * 0.15) + (hexc("#FFB060") if warmth > 0 else hexc("#3A5A9A")) * abs(warmth) * 0.15
    return f
