"""Painterly toolkit for the krz pilot: noise, organic masks, watercolour washes, brush strokes,
lettering, ribbons and a 2.5D layer compositor. All images are float32 RGB(A) in 0..1."""
import numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 24
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.environ.get("KRZ_FONTS", os.path.join(HERE, "fonts"))
F_MARKER = os.path.join(FONT_DIR, "permanent-marker-latin-400-normal.woff")
F_KALAM = os.path.join(FONT_DIR, "kalam-latin-400-normal.woff")


def hexc(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def smooth(x, a=0.0, b=1.0):
    t = np.clip((np.asarray(x, np.float32) - a) / (b - a + 1e-9), 0, 1); return t * t * (3 - 2 * t)


def ease_io(t, pin=0.5, pout=0.5):
    """Accelerate over pin, cruise, decelerate over pout (trapezoid velocity), normalised 0..1."""
    t = float(np.clip(t, 0, 1)); v = 2.0 / (2.0 - pin - pout)
    if t < pin: return v * t * t / (2 * pin)
    if t <= 1 - pout: return v * (pin / 2 + (t - pin))
    return 1 - v * (1 - t) ** 2 / (2 * pout)


def ease(t):
    t = float(np.clip(t, 0, 1)); return t * t * (3 - 2 * t)


def noise(h, w, scale, seed, octaves=4, persist=0.5):
    rng = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); amp = 1.0; tot = 0.0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        g = rng.random((h // s + 3, w // s + 3)).astype(np.float32)
        up = cv2.resize(g, (g.shape[1] * s, g.shape[0] * s), interpolation=cv2.INTER_CUBIC)
        ox, oy = rng.integers(0, s), rng.integers(0, s)
        acc += amp * up[oy:oy + h, ox:ox + w]; tot += amp; amp *= persist
    acc /= tot; lo, hi = np.percentile(acc, 0.5), np.percentile(acc, 99.5)
    return np.clip((acc - lo) / (hi - lo + 1e-6), 0, 1)


def blur(a, k):
    k = max(1, int(k)) | 1; return cv2.GaussianBlur(a, (k, k), 0)


def gradient_v(h, w, stops):
    ys = np.linspace(0, 1, h, dtype=np.float32); out = np.zeros((h, 3), np.float32)
    ps = [p for p, _ in stops]; cs = np.array([hexc(c) if isinstance(c, str) else c for _, c in stops])
    for ch in range(3): out[:, ch] = np.interp(ys, ps, cs[:, ch])
    return np.repeat(out[:, None, :], w, 1)


def poly_mask(h, w, pts, ss=2):
    m = np.zeros((h * ss, w * ss), np.uint8)
    cv2.fillPoly(m, [np.round(np.asarray(pts) * ss).astype(np.int32)], 255, lineType=cv2.LINE_AA)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


def ellipse_mask(h, w, cx, cy, rx, ry, ang=0, ss=2):
    m = np.zeros((h * ss, w * ss), np.uint8)
    cv2.ellipse(m, (int(cx * ss), int(cy * ss)), (int(rx * ss), int(ry * ss)), ang, 0, 360, 255, -1, cv2.LINE_AA)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


def warp(a, amp, scale, seed):
    """Displace an image/mask by smooth noise -> organic, hand-cut edges."""
    h, w = a.shape[:2]
    dx = (noise(h, w, scale, seed, 3) - 0.5) * 2 * amp; dy = (noise(h, w, scale, seed + 1, 3) - 0.5) * 2 * amp
    xs, ys = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(a, xs + dx, ys + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def wash(mask, color, seed, var=0.12, edge=0.45, gran=0.06, alpha=1.0, color2=None, grad_dir=None):
    """Watercolour wash: pigment variation, granulation, darkened drying edge. Returns RGBA."""
    h, w = mask.shape; col = np.ones((h, w, 3), np.float32) * (hexc(color) if isinstance(color, str) else color)
    if color2 is not None:
        t = noise(h, w, max(h, w) / 2.5, seed + 7, 2)[..., None]
        col = col * (1 - t) + (hexc(color2) if isinstance(color2, str) else color2) * t
    n1 = noise(h, w, max(30, min(h, w) / 4), seed, 4)[..., None]
    n2 = noise(h, w, 6, seed + 3, 2)[..., None]
    col = col * (1 + var * (n1 - 0.5) * 2) * (1 - gran * n2)
    k = max(5, int(min(h, w) * 0.02))
    e = np.clip(mask - blur(mask, k), 0, 1)[..., None] * 3.0
    col = col * (1 - edge * np.clip(e, 0, 1))
    a = mask * (0.88 + 0.12 * noise(h, w, 40, seed + 9, 3)) * alpha
    return np.dstack([np.clip(col, 0, 1), np.clip(a, 0, 1)]).astype(np.float32)


def strokes(img, region, colors, n, length, width, angle, jitter, alpha, seed, batches=6, taper=True):
    """Paint n semi-transparent brush strokes inside region (mask) onto img (RGB or RGBA, in place)."""
    h, w = region.shape; rng = np.random.default_rng(seed)
    ys, xs = np.nonzero(region > 0.5)
    if len(xs) == 0: return img
    cols = [hexc(c) if isinstance(c, str) else np.asarray(c, np.float32) for c in colors]
    per = max(1, n // batches)
    for b in range(batches):
        cimg = np.zeros((h, w, 3), np.float32); m = np.zeros((h, w), np.float32)
        idx = rng.integers(0, len(xs), per)
        for i in idx:
            L = rng.uniform(*length); a = np.deg2rad(angle + rng.normal(0, jitter)); t = rng.uniform(*width)
            x0, y0 = xs[i], ys[i]; dx, dy = np.cos(a) * L / 2, np.sin(a) * L / 2
            c = cols[rng.integers(len(cols))] * rng.uniform(0.92, 1.08)
            p0 = (int(x0 - dx), int(y0 - dy)); p1 = (int(x0 + dx), int(y0 + dy))
            if taper:
                pm = (int(x0 - dx * 0.4), int(y0 - dy * 0.4)); pn = (int(x0 + dx * 0.4), int(y0 + dy * 0.4))
                cv2.line(cimg, p0, p1, c.tolist(), max(1, int(t * 0.55)), cv2.LINE_AA)
                cv2.line(m, p0, p1, 1.0, max(1, int(t * 0.55)), cv2.LINE_AA)
                cv2.line(cimg, pm, pn, c.tolist(), max(1, int(t)), cv2.LINE_AA)
                cv2.line(m, pm, pn, 1.0, max(1, int(t)), cv2.LINE_AA)
            else:
                cv2.line(cimg, p0, p1, c.tolist(), max(1, int(t)), cv2.LINE_AA); cv2.line(m, p0, p1, 1.0, max(1, int(t)), cv2.LINE_AA)
        m = np.clip(m, 0, 1) * alpha * region
        img[..., :3] = img[..., :3] * (1 - m[..., None]) + cimg * m[..., None]
    return img


def rgba(rgb, a):
    return np.dstack([rgb, a]).astype(np.float32)


def over(dst, src, x=0, y=0, opacity=1.0):
    """Composite RGBA src over RGB/RGBA dst at integer offset (clipped)."""
    H_, W_ = dst.shape[:2]; h, w = src.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W_, x + w), min(H_, y + h)
    if x1 <= x0 or y1 <= y0: return dst
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[..., 3:4] * opacity
    d = dst[y0:y1, x0:x1]
    d[..., :3] = d[..., :3] * (1 - a) + s[..., :3] * a
    if dst.shape[2] == 4: d[..., 3:4] = d[..., 3:4] * (1 - a) + a
    return dst


def view(layer, cx, cy, scale=1.0, out=(W, H)):
    """Sample an out-size window from a big RGBA layer. (cx,cy)=window top-left in layer px; zoom about window centre."""
    ow, oh = out
    M = np.array([[1 / scale, 0, cx + ow / 2 - ow / (2 * scale)], [0, 1 / scale, cy + oh / 2 - oh / (2 * scale)]], np.float32)
    return cv2.warpAffine(layer, M, (ow, oh), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                          borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def comp(dst, layer_view):
    a = layer_view[..., 3:4]; dst[..., :3] = dst[..., :3] * (1 - a) + layer_view[..., :3] * a; return dst


def paper(h, w, seed, base="#F6EEDB"):
    c = np.ones((h, w, 3), np.float32) * hexc(base)
    c *= (1 + 0.035 * (noise(h, w, 300, seed, 3)[..., None] - 0.5) * 2)
    c *= (1 - 0.05 * noise(h, w, 3, seed + 1, 2)[..., None])
    fib = noise(h, w, 25, seed + 2, 2); fib = cv2.resize(cv2.resize(fib, (w // 8, h)), (w, h))
    c *= (1 - 0.025 * fib[..., None])
    return np.clip(c, 0, 1)


def grain(img, seed, amt=0.025):
    h, w = img.shape[:2]; g = np.random.default_rng(seed).normal(0, 1, (h // 2, w // 2)).astype(np.float32)
    g = cv2.resize(g, (w, h), interpolation=cv2.INTER_LINEAR)
    img[..., :3] = np.clip(img[..., :3] * (1 + amt * g[..., None]), 0, 1); return img


# ---------- lettering ----------
MACRON = {"Ā": "A", "Ē": "E", "Ī": "I", "Ō": "O", "Ū": "U", "ā": "a", "ē": "e", "ī": "i", "ō": "o", "ū": "u"}


def text_mask(text, font, size, pad=40, tracking=0, lines=None, line_scales=None, align="center", leading=1.0):
    """Render text (optionally multi-line, stacked hierarchy) to a mask with per-letter boxes for write-on."""
    lines = lines or [text]; line_scales = line_scales or [1.0] * len(lines)
    fonts = [ImageFont.truetype(font, int(size * s)) for s in line_scales]
    widths = []; boxes = []
    for ln, f in zip(lines, fonts):
        x = 0; bb = []
        for ch in ln:
            c0 = MACRON.get(ch, ch); l, t, r, b = f.getbbox(c0); adv = f.getlength(c0) + tracking; bb.append((x, adv)); x += adv
        widths.append(x); boxes.append(bb)
    heights = [int(size * s * leading) for s in line_scales]
    Wt = int(max(widths) + 2 * pad); Ht = int(sum(heights) + 2 * pad + size * 0.3)
    img = Image.new("L", (Wt, Ht), 0); d = ImageDraw.Draw(img); letters = []
    y = pad
    for ln, f, bb, wd, hh in zip(lines, fonts, boxes, widths, heights):
        x0 = pad + (Wt - 2 * pad - wd) / 2 if align == "center" else pad
        for ch, (x, adv) in zip(ln, bb):
            base = MACRON.get(ch)
            d.text((x0 + x, y), base or ch, font=f, fill=255)
            if base:   # brush macron bar above the letter (font has no precomposed glyph)
                l_, t_, r_, b_ = f.getbbox(base); bh = max(3, int(f.size * 0.09))
                d.rounded_rectangle((x0 + x + l_ + adv * 0.08, y + t_ - bh * 2.6, x0 + x + r_ - adv * 0.08, y + t_ - bh * 1.4), radius=bh // 2, fill=255)
            if ch.strip(): letters.append((int(x0 + x - 4), int(y - 6), int(x0 + x + adv + 6), int(y + hh * 1.15)))
        y += hh
    return np.asarray(img, np.float32) / 255, letters


def paint_text(mask, color, seed, drips=0, drip_len=60):
    """Turn a text mask into brush paint: rough edge, pigment variation, optional drips. Returns RGBA."""
    h, w = mask.shape
    m = warp(mask, 1.6, 6, seed)
    rough = noise(h, w, 4, seed + 1, 2)
    m = np.clip(m * 1.15 - 0.25 * (rough - 0.5) * (m < 0.98), 0, 1)
    if drips:
        rng = np.random.default_rng(seed + 5); ys, xs = np.nonzero(m > 0.6); dm = np.zeros_like(m)
        if len(xs):
            cols = {}
            for x, y in zip(xs, ys): cols[x] = max(cols.get(x, 0), y)
            keys = list(cols.keys())
            for _ in range(drips):
                x = keys[rng.integers(len(keys))]; y = cols[x]; L = rng.uniform(0.3, 1) * drip_len; t = rng.uniform(2.5, 5)
                cv2.line(dm, (int(x), int(y - 2)), (int(x), int(y + L)), 1.0, int(t), cv2.LINE_AA)
                cv2.circle(dm, (int(x), int(y + L)), int(t * 0.9), 1.0, -1, cv2.LINE_AA)
        m = np.maximum(m, dm)
    return wash(m, color, seed + 2, var=0.18, edge=0.35, gran=0.08)


def reveal_letters(paint, letters, t_frames, f_per_letter=1.7, overlap=3, wipe_dir=1):
    """Write-on: each letter wipes in left->right over (f_per_letter+overlap) frames in sequence."""
    out = paint.copy(); h, w = paint.shape[:2]; vis = np.zeros((h, w), np.float32)
    for i, (x0, y0, x1, y1) in enumerate(letters):
        start = i * f_per_letter; dur = f_per_letter + overlap; p = np.clip((t_frames - start) / dur, 0, 1)
        if p <= 0: continue
        x0c, x1c = max(0, x0), min(w, x1); y0c, y1c = max(0, y0), min(h, y1)
        xs = np.linspace(0, 1, x1c - x0c, dtype=np.float32)
        ramp = np.clip((p * 1.25 - xs) / 0.25, 0, 1)
        vis[y0c:y1c, x0c:x1c] = np.maximum(vis[y0c:y1c, x0c:x1c], ramp[None, :])
    # drips (below letter boxes) grow after their letter completes: approximate by vertical reveal of rest
    done = np.clip((t_frames - len(letters) * f_per_letter) / 14, 0, 1)
    below = np.zeros((h, w), np.float32)
    if letters:
        ymax = max(b[3] for b in letters)
        rows = np.clip((np.arange(h) - ymax + 40) / 60.0, 0, 1)
        below = (rows[:, None] <= done).astype(np.float32) * (np.arange(h)[:, None] > ymax - 40)
    out[..., 3] *= np.maximum(vis, below * (vis.sum() > 0))
    return out


def ribbon(text, fill, tail, ink="#1E1A18", size=64, seed=1, font=F_MARKER, sub=None, sub_size=30, sub_color=None):
    """Hand-lettered flag ribbon with folded, notched tails. Returns RGBA + centre x."""
    f = ImageFont.truetype(font, size); tw = int(f.getlength("".join(MACRON.get(c, c) for c in text))); th = int(size * 1.25)
    padx = int(size * 0.55); bw, bh = tw + 2 * padx, th + int(size * 0.25); tl = int(size * 0.9)
    if sub:                                   # the ribbon is at least as wide as its sub-line (long subs were clipped)
        sw_ = int(ImageFont.truetype(F_MARKER, sub_size).getlength(sub)) + int(sub_size * 1.2)
        bw = max(bw, sw_)
    Wr = bw + 2 * tl + 20; Hr = bh + int(size * 0.5) + (int(sub_size * 1.95) if sub else 0)
    canvas = np.zeros((Hr, Wr, 4), np.float32); x0 = tl + 10; y0 = 10
    # tails (behind, darker, offset down)
    for side in (-1, 1):
        if side < 0:
            pts = [(x0 + 14, y0 + 18), (x0 - tl, y0 + 18), (x0 - tl * 0.62, y0 + 18 + bh * 0.5), (x0 - tl, y0 + 18 + bh), (x0 + 14, y0 + 18 + bh)]
        else:
            xr = x0 + bw
            pts = [(xr - 14, y0 + 18), (xr + tl, y0 + 18), (xr + tl * 0.62, y0 + 18 + bh * 0.5), (xr + tl, y0 + 18 + bh), (xr - 14, y0 + 18 + bh)]
        m = warp(poly_mask(Hr, Wr, pts), 1.2, 12, seed + side)
        canvas = over(canvas, wash(m, tail, seed + 3 + side, var=0.1, edge=0.3))
    body = [(x0, y0 + 3), (x0 + bw * 0.5, y0 - 2), (x0 + bw, y0 + 4), (x0 + bw, y0 + bh), (x0 + bw * 0.5, y0 + bh + 4), (x0, y0 + bh - 1)]
    bm = warp(poly_mask(Hr, Wr, body), 1.5, 14, seed + 5)
    canvas = over(canvas, wash(bm, fill, seed + 6, var=0.1, edge=0.25))
    tm, _ = text_mask(text, font, size, pad=0)
    ty = y0 + (bh - tm.shape[0]) // 2 + int(size * 0.08); tx = x0 + (bw - tm.shape[1]) // 2
    tp = paint_text(tm, ink, seed + 7); canvas = over(canvas, tp, tx, ty)
    if sub:
        sm, _ = text_mask(sub, F_MARKER, sub_size, pad=0); sp = paint_text(sm, sub_color or fill, seed + 8)
        sx, sy = x0 + (bw - sm.shape[1]) // 2, y0 + bh + int(size * 0.3)
        px_, py0 = int(sub_size * 0.45), max(0, sy - int(sub_size * 0.22))   # cream paper strip: the sub-line reads on night skies and dark walls
        py1 = min(Hr - 2, sy + sm.shape[0] + int(sub_size * 0.25))
        strip = [(sx - px_, py0 + 2), (sx + sm.shape[1] + px_, py0), (sx + sm.shape[1] + px_ - 3, py1), (sx - px_ + 2, py1 - 1)]
        pm = warp(poly_mask(Hr, Wr, strip), 1.0, 10, seed + 9)
        pl = wash(pm, "#F1E6CF", seed + 10, var=0.06, edge=0.15); pl[..., 3] *= 0.92
        canvas = over(canvas, pl); canvas = over(canvas, sp, sx, sy)
    return canvas


def unfold(rib, p):
    """Centre-out unfold (p 0..1 over ~6 frames): horizontal mask grows from the centre with a slight scale-in."""
    h, w = rib.shape[:2]; out = rib.copy()
    half = (w / 2) * ease(p); xs = np.abs(np.arange(w) - w / 2)
    out[..., 3] *= np.clip((half - xs) / 6.0, 0, 1)[None, :]
    if p < 1:
        s = 0.86 + 0.14 * ease(p); M = np.array([[s, 0, w / 2 * (1 - s)], [0, s, h / 2 * (1 - s)]], np.float32)
        out = cv2.warpAffine(out, M, (w, h))
    return out


def bloom_mask(base_mask, p, seed, rough=40):
    """Watercolour bloom: threshold a noisy distance field so the wash grows outward with ragged edges."""
    h, w = base_mask.shape
    if p <= 0: return np.zeros_like(base_mask)
    if p >= 1: return base_mask
    d = cv2.distanceTransform((base_mask > 0.5).astype(np.uint8), cv2.DIST_L2, 5)
    d = d / (d.max() + 1e-6)
    n = noise(h, w, rough, seed, 3)
    field = d * 0.75 + n * 0.25 + 0.0
    thr = 1 - p
    m = np.clip((field - thr) / 0.06, 0, 1) * base_mask
    return m
