"""Shared building blocks for the Moriori video (krz style): painterly plates, cel figures, crowd, vignettes, eyes, transitions."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pilot"))
import numpy as np, cv2
import pt, toon
from pt import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over, view, comp, ease, ease_io
from toon import Layer, shape, ell, stroke, spline

SKIN = ("#A8693F", "#6E3A22", "#D08E5E", "#3E1A0C")         # Moriori skin (base, cel shadow, highlight, line)
FLAX = ("#B89A5A", "#7A6232", "#DCC386", "#3A2A10")         # flax cloak
SEAL = ("#5A4636", "#33261C", "#7E6650", "#140C06")         # sealskin cloak
HAIR = ("#241812", "#0E0806", "#4A3428", "#060302")


# ------------------------------------------------------------------ painterly plates
def sky(h, w, stops, seed, clouds=10, cloud_col="#E8E2DC", under="#8C8AA6", band=(0.08, 0.6), alpha=0.85, var=0.05):
    img = np.dstack([pt.gradient_v(h, w, stops), np.ones((h, w), np.float32)])
    img[..., :3] *= (1 + var * (noise(h, w, 260, seed, 3)[..., None] - 0.5))
    rng = np.random.default_rng(seed)
    for i in range(clouds):
        cx, cy = rng.uniform(-100, w + 100), rng.uniform(band[0] * h, band[1] * h)
        rx, ry = rng.uniform(160, 420), rng.uniform(36, 90); m = np.zeros((h, w), np.float32)
        for k in range(6):
            m = np.maximum(m, ellipse_mask(h, w, cx + rng.uniform(-rx, rx) * 0.8, cy + rng.uniform(-ry, ry) * 0.4, rx * rng.uniform(0.3, 0.6), ry * rng.uniform(0.6, 1.1)))
        m = warp(blur(m, 9), 14, 50, seed + 30 + i)
        cl = wash(m, cloud_col, seed + 40 + i, var=0.05, edge=0.1, gran=0.0, alpha=alpha)
        strokes(cl, np.clip(m * 1.3, 0, 1), [cloud_col, under], 120, (30, 90), (6, 14), -8, 10, 0.3, seed + 80 + i, batches=3)
        img = over(img, cl)
        img = over(img, wash(blur(np.clip(m - np.roll(m, -24, 0), 0, 1), 21), under, seed + 60 + i, var=0.1, edge=0.0, alpha=0.5))
    return np.clip(img, 0, 1)


def sea(img, top, cols, seed, n=3000, foam=True):
    h, w = img.shape[:2]; m = np.zeros((h, w), np.float32); m[int(top):] = 1
    g = pt.gradient_v(h, w, [(0, cols[0]), (top / h, cols[0]), (min(1, top / h + 0.12), cols[1]), (1, cols[2])])
    img[..., :3] = img[..., :3] * (1 - m[..., None]) + g * m[..., None]
    strokes(img, m, list(cols) + ["#FFFFFF"] * 0, n, (40, 160), (2, 6), 0, 3, 0.3, seed, batches=8)
    if foam: strokes(img, m, ["#EAF4F2", "#C9E2E0"], n // 6, (16, 60), (2, 4), 0, 3, 0.35, seed + 1)
    return img


def land(img, pts, base, shade, hi, seed, light=(-0.6, -0.5), depth=40, grass=None, ang=-60, n=1500, wob=6):
    h, w = img.shape[:2]; m = warp(poly_mask(h, w, spline(pts, 10)), wob, 50, seed)
    lay = Layer(h, w); lay.fill(m, base); lay.fill(toon.cel_shadow(m, light, depth, seed, 4), shade); lay.fill(toon.cel_shadow(m, (-light[0], -light[1]), depth * 0.4, seed + 1, 3), hi, 0.6)
    strokes(lay.img, m, [base, shade, hi], n, (12, 46), (3, 7), ang, 30, 0.35, seed + 2)
    if grass:
        ys = np.arange(h)[:, None]; top = np.argmax(m > 0.5, axis=0)[None, :]
        band = m * np.clip(1 - (ys - top - 10) / 60, 0, 1); band = warp(band, 6, 30, seed + 3)
        lay.fill(band, grass[0]); strokes(lay.img, np.clip(band * 1.5, 0, 1), list(grass), 2000, (10, 34), (2, 4), -90, 18, 0.6, seed + 4)
    return over(img, lay.img), m


def grass_fg(h, w, lean, seed, cols=("#4F6A2E", "#6E8A3C", "#8FA850", "#334A22", "#A8B866"), n=2200, height=(60, 200), base_y=None):
    img = np.zeros((h, w, 4), np.float32); rng = np.random.default_rng(seed); tmp = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    cs = [hexc(c) for c in cols]; by = h if base_y is None else base_y
    for _ in range(n):
        x = rng.uniform(-20, w + 20); y0 = by - rng.uniform(0, 120); L = rng.uniform(*height); bend = (lean * 0.35 + rng.normal(0, 0.18)) * L
        P = np.array([[(1 - t) ** 2 * x + 2 * (1 - t) * t * (x + bend * 0.4) + t * t * (x + bend), (1 - t) ** 2 * y0 + 2 * (1 - t) * t * (y0 - L * 0.55) + t * t * (y0 - L)] for t in np.linspace(0, 1, 6)], np.int32)
        c = cs[rng.integers(len(cs))]; th = int(rng.uniform(2, 5))
        cv2.polylines(tmp, [P], False, c.tolist(), th, cv2.LINE_AA); cv2.polylines(a, [P], False, 1.0, th, cv2.LINE_AA)
    return over(img, np.dstack([tmp, np.clip(a, 0, 1)]))


def mist(h, w, seed, col="#DCE2E6", amount=0.7):
    m = noise(h, w, 220, seed, 4); m = np.clip((m - 0.35) / 0.5, 0, 1) * amount
    return np.dstack([np.ones((h, w, 3), np.float32) * hexc(col), m.astype(np.float32)])


# ------------------------------------------------------------------ cel figures (simple, reference-style)
def person(kind="stand_back", s=1.0, cloak=FLAX, skin=SKIN, hair=HAIR, light=(1.0, -0.3), rim="#FFE0B0", seed=0, bowed=0.0, beard=False, white=False, arm=None):
    """Small/medium cel figure. kind: stand_back | stand_front | seat_back. Feet/seat at bottom-centre."""
    if white: hair = ("#D8D2CC", "#9A928C", "#F2EEEA", "#4A4440")
    H_, W_ = int(260 * s), int(150 * s); L = Layer(H_, W_); ox = W_ / 2; k = s
    P = lambda pts: [(ox + x * k, y * k) for x, y in pts]
    if kind == "seat_back":
        body = shape(H_, W_, P([(-52, 258), (-58, 200), (-46, 120), (-24, 96), (24, 96), (46, 120), (58, 200), (52, 258)]))
        hy = 70 + 18 * bowed
        L.part(body, cloak[0], cloak[1], light, 18 * k, seed, line=cloak[3], lw=max(1.2, 2 * k), hi=cloak[2], hi_depth=6 * k)
        L.part(ell(H_, W_, ox, hy * k, 22 * k, 26 * k), hair[0], hair[1], light, 8 * k, seed + 1, line=hair[3], lw=max(1, 1.8 * k), hi=hair[2], hi_depth=4 * k)
        L.part(ell(H_, W_, ox + 2 * k, (hy - 26) * k, 12 * k, 10 * k), hair[0], hair[1], light, 5 * k, seed + 2, line=hair[3], lw=max(1, 1.6 * k))   # topknot
    else:
        front = kind == "stand_front"
        legs = shape(H_, W_, P([(-18, 200), (18, 200), (16, 258), (4, 258), (0, 222), (-4, 258), (-16, 258)]))
        L.part(legs, skin[0], skin[1], light, 6 * k, seed, line=skin[3], lw=max(1, 1.6 * k))
        cl = shape(H_, W_, P([(-30, 66), (30, 66), (44, 140), (40, 214), (-40, 214), (-44, 140)]))
        L.part(cl, cloak[0], cloak[1], light, 16 * k, seed + 1, line=cloak[3], lw=max(1.2, 2 * k), hi=cloak[2], hi_depth=6 * k)
        for x in (-26, -10, 8, 24): L.line(P([(x, 120), (x * 1.15, 212)]), max(1, 1.6 * k), cloak[1], taper=(0.1, 1, 0.6), clip=cl)
        if arm == "raise":
            a = shape(H_, W_, P([(26, 76), (40, 70), (62, 10), (52, 4)])); L.part(a, skin[0], skin[1], light, 5 * k, seed + 5, line=skin[3], lw=max(1, 1.6 * k))
        if arm == "offer":
            a = shape(H_, W_, P([(-28, 86), (-14, 96), (-60, 120), (-66, 110)])); L.part(a, skin[0], skin[1], light, 5 * k, seed + 5, line=skin[3], lw=max(1, 1.6 * k))
        neck = shape(H_, W_, P([(-8, 50), (8, 50), (9, 70), (-9, 70)])); L.part(neck, skin[0], skin[1], light, 4 * k, seed + 2, line=skin[3], lw=max(1, 1.4 * k))
        hy = 34 + 8 * bowed
        hd = ell(H_, W_, ox, hy * k, 17 * k, 21 * k)
        if front:
            L.part(hd, skin[0], skin[1], light, 7 * k, seed + 3, line=skin[3], lw=max(1, 1.6 * k))
            L.part(shape(H_, W_, P([(-18, hy - 4), (-12, hy - 20), (12, hy - 20), (18, hy - 4), (14, hy - 14), (-14, hy - 14)])), hair[0], hair[1], light, 4 * k, seed + 6, line=hair[3], lw=max(1, 1.4 * k))
            if k > 0.7:
                for sx in (-1, 1): L.fill(ell(H_, W_, ox + sx * 6 * k, (hy + 1) * k, 1.8 * k, 2.2 * k), "#1A0C06")
            if beard: L.part(shape(H_, W_, P([(-14, hy + 6), (14, hy + 6), (10, hy + 26), (0, hy + 32), (-10, hy + 26)])), hair[0], hair[1], light, 4 * k, seed + 7, line=hair[3], lw=max(1, 1.2 * k))
        else:
            L.part(hd, hair[0], hair[1], light, 7 * k, seed + 3, line=hair[3], lw=max(1, 1.6 * k), hi=hair[2], hi_depth=4 * k)
        L.part(ell(H_, W_, ox + 2 * k, (hy - 20) * k, 10 * k, 8 * k), hair[0], hair[1], light, 4 * k, seed + 4, line=hair[3], lw=max(1, 1.4 * k))
    if rim: L.rim(light, max(2, 3 * k), rim, 0.8, seed + 9)
    return L.finish(seed + 10, 0.03)


def silhouette_person(s=1.0, col="#120A14", weapon=None, seed=0, stride=0.0):
    H_, W_ = int(260 * s), int(170 * s); L = Layer(H_, W_); ox = W_ / 2; k = s
    P = lambda pts: [(ox + x * k, y * k) for x, y in pts]
    L.fill(shape(H_, W_, P([(-28, 66), (28, 66), (36, 150), (24, 210), (20 + 14 * stride, 258), (6, 258), (0, 216), (-6 - 14 * stride, 258), (-20, 258), (-26, 210), (-36, 150)])), col)
    L.fill(ell(H_, W_, ox, 40 * k, 17 * k, 21 * k), col); L.fill(ell(H_, W_, ox + 2 * k, 18 * k, 10 * k, 8 * k), col)
    if weapon == "musket": L.line(P([(-40, 200), (20, 40), (34, 6)]), 6 * k, col, taper=(1, 1, 1))
    if weapon == "axe":
        L.line(P([(26, 70), (52, 10)]), 6 * k, col, taper=(1, 1, 1)); L.fill(shape(H_, W_, P([(44, 4), (70, 8), (66, 30), (50, 22)])), col)
    if weapon == "club": L.line(P([(26, 76), (50, 6)]), 9 * k, col, taper=(0.6, 1, 1.4))
    return L.img


def crowd_seated(w, h, rows, seed, horizon_y, front_y, s0=0.35, s1=1.05, bowed=0.0, rim="#E8D8C0"):
    """Back-view seated crowd in perspective rows (far small -> near large). Returns RGBA."""
    img = np.zeros((h, w, 4), np.float32); rng = np.random.default_rng(seed); cache = {}
    for r in range(rows):
        u = r / max(1, rows - 1); y = horizon_y + (front_y - horizon_y) * u ** 1.6; s = s0 + (s1 - s0) * u ** 1.6
        n = int(w / (105 * s)) + 2; xs = np.sort(np.linspace(-60, w + 60, n) + rng.uniform(-45, 45, n) * s)
        for x in xs:
            key = (round(s, 2), int(rng.integers(0, 4)))
            if key not in cache:
                cloak = [FLAX, SEAL, ("#8A6A4A", "#5A4028", "#B08C64", "#2A1A0C"), ("#6A5A48", "#40342A", "#8C7A64", "#1E160E")][key[1]]
                cache[key] = person("seat_back", s, cloak=cloak, seed=seed + key[1] + int(s * 100), bowed=bowed, rim=rim)
            f = cache[key]; over(img, f, int(x - f.shape[1] / 2), int(y - f.shape[0] + rng.uniform(-10, 10) * s))
    return img


# ------------------------------------------------------------------ paper vignettes
class Vignette:
    def __init__(self, art, cx, cy, rx, ry, t_in, dur=1.2, seed=0, rough=60):
        h, w = art.shape[:2]; self.art = art; self.t_in = t_in; self.dur = dur; self.seed = seed
        self.base = warp(ellipse_mask(h, w, cx, cy, rx, ry), rx * 0.09, 50, seed) * (art[..., 3] if art.shape[2] == 4 else 1)
        self.rough = rough

    def layer(self, t):
        p = (t - self.t_in) / self.dur
        if p <= 0: return None
        v = self.art.copy(); v[..., 3] = pt.bloom_mask(self.base, min(1.0, ease(p)), self.seed + 5, self.rough) if p < 1 else self.base
        e = np.clip(v[..., 3] - blur(v[..., 3], 9), 0, 1) * 2.2
        v[..., :3] *= (1 - 0.35 * np.clip(e, 0, 1))[..., None]              # wet drying edge
        return v


def paper_bg(w, h, seed=7):
    return np.dstack([pt.paper(h, w, seed, "#F4ECD8"), np.ones((h, w), np.float32)])


# ------------------------------------------------------------------ watcher eyes, ribbons, titles
def eyes(f, centers, open_, glow=1.0, hw=150, hh=62, iris="#E07A1F"):
    yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]].astype(np.float32)
    for (x, y) in centers:
        h2 = hh * max(0.04, open_); m = np.zeros(f.shape[:2], np.float32)
        pts = [(x - hw, y)] + [(x + hw * np.cos(a), y - h2 * np.sin(a)) for a in np.linspace(np.pi, 0, 20)] + [(x + hw * np.cos(a), y + h2 * 0.8 * np.sin(a)) for a in np.linspace(0, np.pi, 20)]
        cv2.fillPoly(m, [np.int32(pts)], 1.0, cv2.LINE_AA); m = blur(m, 3)
        r = np.hypot(xx - x + 10, yy - y); col = np.zeros_like(f[..., :3]) + hexc("#FBE9D8")
        ir = np.clip(hh * 0.84 - r, 0, 1); pu = np.clip(hh * 0.32 - r, 0, 1)
        col = col * (1 - ir[..., None]) + hexc(iris) * ir[..., None]; col = col * (1 - pu[..., None]) + hexc("#1A0A06") * pu[..., None]
        g = np.exp(-np.hypot(xx - x, (yy - y) * 2) / 140) * 0.45 * glow
        f[..., :3] = np.clip(f[..., :3] + g[..., None] * hexc("#FF9A4A"), 0, 1)
        f[..., :3] = f[..., :3] * (1 - m[..., None]) + col * m[..., None]
    return f


def blink(t, t0, close=2, shut=5, opn=2):
    q = (t - t0) * 24
    if q < 0 or q > close + shut + opn: return 0.0
    return q / close if q < close else (1.0 if q < close + shut else 1 - (q - close - shut) / opn)


def tab(text, fill, tail, size=64, seed=1, sub=None):
    return pt.ribbon(text, fill, tail, size=size, seed=seed, sub=sub, sub_size=int(size * 0.45), sub_color="#2A1A10")


def put(f, rgba, x, y, alpha=1.0):
    tmp = np.zeros((H, W, 4), np.float32); over(tmp, rgba, int(x), int(y), alpha); return comp(f, tmp)


def title_layer(lines, scales, color, size=170, drips=24, seed=70):
    m, letters = pt.text_mask("", pt.F_MARKER, size, lines=lines, line_scales=scales, pad=60, leading=1.02)
    return pt.paint_text(m, color, seed, drips=drips, drip_len=70), letters


def bleed(a, b, p, field):
    """Watercolour bleed transition: b grows into a through a noise threshold with a soft wet edge."""
    m = np.clip((p * 1.25 - field) / 0.12, 0, 1)[..., None]
    edge = np.clip(1 - np.abs(p * 1.25 - field - 0.06) / 0.06, 0, 1)[..., None] * (0 < p < 1)
    return (a * (1 - m) + b * m) * (1 - 0.18 * edge)
