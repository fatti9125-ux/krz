"""Original characters for the pilot, painted procedurally with volume shading, washes and brush strokes.
- mother_back / child_back: witnesses on the cliff (back views, eyeline to the sail)
- ElderMaren: 3/4 close-up with an editable eye rig (upper/lower lids, iris offset) for blinks and darts."""
import numpy as np, cv2
import pt
from pt import hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over


def volume(mask, light=(-0.6, -0.55), soft=0.5):
    """Lambert-like shading from an 'inflated' height field (distance transform) -> 0..1."""
    m8 = (mask > 0.5).astype(np.uint8)
    d = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(d / (d.max() + 1e-6)); hgt = blur(hgt, 9)
    gy, gx = np.gradient(hgt * 40)
    n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    L = np.array([light[0], light[1], soft], np.float32); L /= np.linalg.norm(L)
    return np.clip((n @ L), 0, 1)


def part(mask, base, shadow, hi, seed, light=(-0.6, -0.55), stroke_ang=90, n_strokes=80, slen=(8, 26), sw=(2, 4), edge=0.3, var=0.08, gran=0.03):
    m = np.clip(mask, 0, 1); s = volume(m, light)[..., None]
    col = hexc(shadow) * (1 - s) + hexc(base) * s
    col = col + (hexc(hi) - col) * np.clip((s - 0.82) / 0.18, 0, 1) * 0.6
    lay = wash(m, col, seed, var=var, edge=edge, gran=gran)
    if n_strokes:
        strokes(lay, m, [shadow, base, hi], n_strokes, slen, sw, stroke_ang, 25, 0.22, seed + 1, batches=3)
    return lay


def rim(img, side=1, width=7, color="#FFD7A0", amt=0.6):
    sil = np.clip(img[..., 3], 0, 1); r = np.clip(sil - np.roll(sil, side * width, 1), 0, 1) * sil
    img[..., :3] = img[..., :3] * (1 - amt * r[..., None]) + hexc(color) * amt * r[..., None]; return img


def mother_back(seed=200):
    """Back view, left arm raised pointing at the sail. Light from the right (sun). Feet at bottom centre."""
    h, w = 600, 420; ox = 250; img = np.zeros((h, w, 4), np.float32); L = (0.7, -0.4)
    skirt = smask(h, w, [(ox - 50, 270), (ox + 50, 270), (ox + 70, 400), (ox + 92, 585), (ox + 30, 596), (ox - 30, 596), (ox - 96, 586), (ox - 74, 400)], 2, seed)
    torso = smask(h, w, [(ox - 62, 140), (ox, 132), (ox + 64, 140), (ox + 52, 220), (ox + 48, 286), (ox - 46, 286), (ox - 52, 220)], 2, seed + 1)
    shawl = smask(h, w, [(ox - 76, 132), (ox - 20, 116), (ox + 24, 116), (ox + 78, 134), (ox + 66, 200), (ox + 36, 266), (ox + 6, 318), (ox - 28, 262), (ox - 62, 196)], 2.5, seed + 2)
    upper = smask(h, w, [(ox - 62, 142), (ox - 44, 178), (ox - 104, 182), (ox - 150, 166), (ox - 152, 142), (ox - 104, 138)], 1.5, seed + 3)
    fore = smask(h, w, [(ox - 152, 140), (ox - 140, 168), (ox - 176, 150), (ox - 206, 122), (ox - 214, 104), (ox - 196, 108)], 1.5, seed + 4)
    hand = smask(h, w, [(ox - 206, 104), (ox - 222, 96), (ox - 246, 82), (ox - 244, 78), (ox - 222, 86), (ox - 214, 98), (ox - 200, 118)], 0.8, seed + 5)
    rarm = smask(h, w, [(ox + 58, 146), (ox + 76, 160), (ox + 84, 250), (ox + 96, 300), (ox + 78, 304), (ox + 62, 258)], 1.5, seed + 6)
    rhand = ellipse_mask(h, w, ox + 88, 312, 11, 13)
    neck = poly_mask(h, w, [(ox - 14, 96), (ox + 14, 96), (ox + 16, 128), (ox - 16, 128)])
    head = ellipse_mask(h, w, ox, 70, 38, 46); bun = ellipse_mask(h, w, ox + 4, 26, 27, 21)
    order = [(skirt, "#31636A", "#1F4247", "#4F8A88", 90), (torso, "#93412E", "#5F2A1E", "#C0664A", 90),
             (rarm, "#9A4632", "#5F2A1E", "#C66A4C", 75), (rhand, "#B7805F", "#7F5340", "#E0A982", 0),
             (neck, "#A8724F", "#7A4E38", "#D29A73", 0), (shawl, "#B8563C", "#7A3424", "#E08A62", 70),
             (upper, "#A44B34", "#6A2E20", "#D07A58", 10), (fore, "#A44B34", "#6A2E20", "#D07A58", -30),
             (hand, "#BC8562", "#7F5340", "#E8B48C", -30), (head, "#3C2B22", "#20150F", "#6A4A38", 80),
             (bun, "#3F2D24", "#20150F", "#6E4C3A", 30)]
    for i, (m, c, sh, hi, ang) in enumerate(order):
        img = over(img, part(m, c, sh, hi, seed + 10 * i, L, ang, 50 if m.sum() > 3000 else 0))
    # skirt folds, shawl fringe, hair strands
    fold = np.zeros((h, w), np.float32)
    for k, x in enumerate((-40, -12, 18, 44)):
        cv2.line(fold, (ox + x, 300), (ox + int(x * 1.6), 590), 1.0, 3, cv2.LINE_AA)
    img[..., :3] *= 1 - 0.22 * blur(fold, 5)[..., None] * skirt[..., None]
    fr = np.zeros((h, w), np.float32)
    for k in range(18):
        x = ox - 60 + k * 7; y = 196 + int(abs(k - 9) * -7 + 70) if False else int(np.interp(k, [0, 9, 17], [200, 316, 200]))
        cv2.line(fr, (x, y), (x - 1, y + 16), 1.0, 2, cv2.LINE_AA)
    img = over(img, pt.rgba(np.zeros((h, w, 3), np.float32) + hexc("#E6A24A"), fr * 0.85))
    hs = np.zeros((h, w), np.float32); rng = np.random.default_rng(seed)
    for k in range(40):
        a = rng.uniform(-0.9, 0.9); r0 = rng.uniform(8, 34)
        p0 = (int(ox + np.sin(a) * r0), int(70 - np.cos(a) * r0)); p1 = (int(ox + np.sin(a) * 40), int(70 - np.cos(a) * 44))
        cv2.line(hs, p0, p1, 1.0, 1, cv2.LINE_AA)
    img[..., :3] = img[..., :3] * (1 - 0.35 * hs[..., None] * head[..., None]) + hexc("#8A6248") * 0.35 * hs[..., None] * head[..., None]
    img = rim(img, -1, 4, "#FFD9A6", 0.45)
    return img


def child_back(seed=260):
    h, w = 400, 260; ox = 130; img = np.zeros((h, w, 4), np.float32); L = (0.7, -0.4)
    legs = smask(h, w, [(ox - 28, 262), (ox + 28, 262), (ox + 26, 384), (ox + 6, 386), (ox + 1, 310), (ox - 4, 386), (ox - 26, 384)], 1.5, seed)
    feet = np.maximum(ellipse_mask(h, w, ox - 16, 388, 13, 6), ellipse_mask(h, w, ox + 16, 388, 13, 6))
    tunic = smask(h, w, [(ox - 38, 114), (ox + 38, 114), (ox + 50, 280), (ox - 50, 280)], 2, seed + 1)
    belt = poly_mask(h, w, [(ox - 46, 218), (ox + 46, 218), (ox + 47, 232), (ox - 47, 232)])
    arm = smask(h, w, [(ox - 34, 124), (ox - 20, 134), (ox - 64, 196), (ox - 80, 190)], 1.2, seed + 2)
    hand = ellipse_mask(h, w, ox - 76, 198, 10, 10)
    rarm = smask(h, w, [(ox + 32, 124), (ox + 46, 132), (ox + 52, 220), (ox + 38, 222)], 1.2, seed + 3)
    head = ellipse_mask(h, w, ox - 6, 70, 34, 39, -14)
    order = [(legs, "#5B4434", "#3A2A1E", "#7E604A", 90), (feet, "#A97455", "#6E4A36", "#D19A76", 0),
             (tunic, "#CB9A43", "#8C6326", "#EEC26C", 85), (belt, "#5A3A26", "#3A2416", "#7A5238", 0),
             (rarm, "#C9963F", "#8C6326", "#EEC26C", 85), (arm, "#C9963F", "#8C6326", "#EEC26C", 40),
             (hand, "#B07A58", "#734C38", "#D9A27E", 0), (head, "#33241B", "#1A110C", "#5A4030", 80)]
    for i, (m, c, sh, hi, ang) in enumerate(order):
        img = over(img, part(m, c, sh, hi, seed + 10 * i, L, ang, 40 if m.sum() > 2500 else 0))
    return rim(img, -1, 4, "#FFD9A6", 0.45)


def spline(pts, n=16, closed=True):
    """Catmull-Rom through control points -> smooth hand-drawn contour."""
    P = np.asarray(pts, np.float32); out = []
    N = len(P); rng = range(N) if closed else range(N - 1)
    for i in rng:
        p0, p1, p2, p3 = P[(i - 1) % N], P[i], P[(i + 1) % N], P[(i + 2) % N]
        if not closed:
            p0 = P[max(i - 1, 0)]; p3 = P[min(i + 2, N - 1)]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    if not closed: out.append(P[-1])
    return np.array(out)


def smask(h, w, pts, wob=0.0, seed=0):
    m = poly_mask(h, w, spline(pts)); return warp(m, wob, 18, seed) if wob else m


def sline(h, w, pts, width, closed=False, ss=3, taper=True):
    """Tapered ink/brush line along a spline."""
    P = spline(pts, 12, closed); m = np.zeros((h * ss, w * ss), np.float32); n = len(P)
    for i in range(n - 1):
        t = i / max(1, n - 2); wd = width * (np.sin(np.pi * t) * 0.8 + 0.2 if taper else 1)
        cv2.line(m, tuple(np.int32(P[i] * ss)), tuple(np.int32(P[i + 1] * ss)), 1.0, max(1, int(wd * ss)), cv2.LINE_AA)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA)


def paint_on(img, mask, color, amt=1.0):
    m = np.clip(mask, 0, 1)[..., None] * amt
    img[..., :3] = img[..., :3] * (1 - m) + hexc(color) * m; return img


class ElderMaren:
    """3/4 close-up facing left, warm key from the lantern (screen left), cool night fill/rim on the right.
    Eye rig: lid p (0 open .. 1 closed), gaze dx (px). Name tab is parented to this layer by the renderer."""
    Wc, Hc = 1200, 1080

    def __init__(self, seed=500):
        h, w = self.Hc, self.Wc; L = (-0.8, -0.3); s = seed; img = np.zeros((h, w, 4), np.float32)
        hood = smask(h, w, [(420, 300), (430, 220), (500, 150), (610, 112), (740, 122), (850, 210), (905, 360), (930, 540), (985, 730),
                             (1080, 900), (1160, 1090), (200, 1090), (240, 940), (330, 830), (430, 770), (520, 748), (640, 700), (712, 580),
                             (728, 400), (700, 300), (610, 246), (500, 248), (452, 268)], 2.5, s)
        drape = smask(h, w, [(250, 1090), (300, 900), (420, 820), (560, 800), (700, 760), (820, 860), (900, 1090)], 2.5, s + 1)
        collar = smask(h, w, [(446, 742), (500, 760), (540, 800), (586, 752), (630, 730), (600, 800), (540, 850), (470, 800)], 1.0, s + 2)
        neck = smask(h, w, [(468, 660), (590, 646), (612, 720), (580, 770), (520, 790), (480, 760)], 1.0, s + 3)
        face = smask(h, w, [(486, 250), (430, 282), (404, 340), (398, 392), (388, 420), (372, 458), (346, 504), (344, 520), (366, 530),
                             (380, 548), (374, 566), (384, 590), (380, 610), (394, 642), (418, 672), (462, 694), (540, 686), (612, 642),
                             (680, 556), (708, 440), (702, 336), (660, 272), (580, 240)], 0.6, s + 4)
        hair = smask(h, w, [(440, 276), (486, 238), (580, 228), (668, 252), (712, 318), (716, 370), (690, 330), (640, 290), (570, 272), (500, 280), (456, 298)], 1.0, s + 5)
        self.face_mask = face
        img = over(img, part(hood, "#2E5662", "#142A33", "#4D8088", s + 10, L, 70, 1100, (24, 80), (4, 10), 0.3))
        img = over(img, part(drape, "#264A55", "#11232B", "#3F6F78", s + 11, L, 60, 600, (30, 90), (5, 11), 0.3))
        img = over(img, part(neck, "#AE7656", "#62402F", "#DDA07A", s + 12, L, 80, 0, var=0.025, gran=0.01))
        img = over(img, part(collar, "#E6D8BE", "#9F8D7A", "#FFF4DD", s + 13, L, 20, 40))
        img = over(img, part(face, "#C48C66", "#7C503D", "#F3C29A", s + 14, L, 80, 0, edge=0.15, var=0.025, gran=0.01))
        # occlusion where face meets hood/hair, and under the chin
        occ = blur(np.clip(hood - face, 0, 1), 45) * face
        img[..., :3] *= 1 - 0.45 * occ[..., None]
        chin_sh = blur(smask(h, w, [(450, 650), (600, 640), (630, 700), (480, 720)]), 31) * neck
        img[..., :3] *= 1 - 0.18 * chin_sh[..., None]
        # nose: bridge line, shadow on the near (right) side, nostril wing
        nose_sh = smask(h, w, [(452, 400), (436, 456), (404, 506), (420, 520), (452, 500), (464, 450)])
        img[..., :3] *= 1 - 0.30 * blur(nose_sh, 21)[..., None] * face[..., None]
        paint_on(img, sline(h, w, [(400, 526), (414, 534), (428, 528), (430, 514)], 3.2) * face, "#5E3A2C", 0.75)
        paint_on(img, blur(ellipse_mask(h, w, 382, 522, 10, 6, 15), 3), "#4A2C22", 0.6)
        paint_on(img, sline(h, w, [(372, 470), (356, 500), (350, 512)], 2.5) * face, "#FFD2A8", 0.6)     # lit nose ridge
        # cheekbone warmth + highlight, under-eye softness
        paint_on(img, blur(ellipse_mask(h, w, 470, 548, 48, 30), 51) * face, "#D9786A", 0.20)
        paint_on(img, blur(ellipse_mask(h, w, 452, 520, 30, 16, -20), 25) * face, "#FFD1A6", 0.28)
        # mouth: closed, slight downturn; lower-lip highlight
        lips = smask(h, w, [(384, 600), (414, 592), (452, 598), (474, 610), (446, 620), (406, 618)])
        paint_on(img, lips, "#A85F58", 0.45)
        paint_on(img, sline(h, w, [(384, 603), (414, 600), (448, 604), (476, 614)], 3.4), "#3E241C", 0.8)
        paint_on(img, sline(h, w, [(404, 622), (430, 624)], 2.2), "#E7A88C", 0.5)
        # gentle age lines: nasolabial, crow's feet, two forehead lines
        for pts, wd, amt in [([(452, 532), (440, 566), (448, 600), (462, 628)], 2.6, 0.32),
                             ([(586, 434), (602, 428), (616, 420)], 2.0, 0.3), ([(588, 452), (606, 452), (622, 448)], 2.0, 0.3),
                             ([(586, 470), (602, 476), (616, 482)], 1.8, 0.25),
                             ([(452, 336), (500, 326), (560, 330), (610, 342)], 2.2, 0.22), ([(462, 358), (510, 350), (566, 354)], 2.0, 0.18),
                             ([(498, 482), (526, 488), (556, 484)], 2.0, 0.25)]:
            paint_on(img, sline(h, w, pts, wd) * face, "#6E4434", amt)
        img = over(img, part(hair, "#CBC4BC", "#878079", "#F5F0EA", s + 20, L, 15, 160, (14, 46), (1, 3), 0.15))
        rng = np.random.default_rng(s); st = np.zeros((h, w), np.float32)
        for k in range(34):
            x = rng.uniform(452, 700); y = rng.uniform(236, 262)
            st = np.maximum(st, sline(h, w, [(x, y), (x - rng.uniform(8, 20), y + rng.uniform(14, 26)), (x - rng.uniform(16, 40), y + rng.uniform(28, 46))], 1.3, taper=False))
        paint_on(img, st * (1 - 0.6 * face), "#EEE8E0", 0.75)
        # brows: tapered grey shapes with darker underside
        for pts, wd in [([(470, 400), (500, 386), (540, 378), (578, 382), (598, 394)], 14), ([(400, 400), (418, 390), (442, 386)], 10)]:
            b = sline(h, w, pts, wd); paint_on(img, blur(np.roll(b, 5, 0), 7) * face, "#5C3A2C", 0.35); paint_on(img, b, "#D9D2CA", 0.95)
            paint_on(img, sline(h, w, [(p[0], p[1] - 2) for p in pts], wd * 0.35), "#F7F3EE", 0.6)
        # lighting pass: warm key left, cool fill right; rims (warm left edges, cool right edges)
        xs = np.linspace(0, 1, w, dtype=np.float32)[None, :, None]
        img[..., :3] = img[..., :3] * (1 - 0.32 * xs) + hexc("#26365C") * 0.32 * xs
        img[..., :3] = img[..., :3] * (1 + 0.10 * (1 - xs) * hexc("#FFB060"))
        sil = np.clip(img[..., 3], 0, 1)
        rl = np.clip(sil - np.roll(sil, 8, 1), 0, 1) * sil
        img[..., :3] = img[..., :3] * (1 - 0.7 * rl[..., None]) + hexc("#FFC27A") * 0.7 * rl[..., None]
        rr = np.clip(sil - np.roll(sil, -6, 1), 0, 1) * sil
        img[..., :3] = img[..., :3] * (1 - 0.5 * rr[..., None]) + hexc("#86ACDB") * 0.5 * rr[..., None]
        self.base = np.clip(img, 0, 1)
        self.eyes = [dict(cx=530, cy=448, hw=44, hh=19, iris=17, k=1.0), dict(cx=426, cy=444, hw=24, hh=15, iris=12, k=0.6)]
        for e in self.eyes:   # lid colour sampled from the painted skin just above each eye
            y0 = e["cy"] - e["hh"] - 18; e["lid"] = self.base[y0:y0 + 10, e["cx"] - e["hw"] // 2:e["cx"] + e["hw"] // 2, :3].reshape(-1, 3).mean(0)

    def eye_layer(self, lid, gaze):
        h, w = self.Hc, self.Wc; out = np.zeros((h, w, 4), np.float32)
        for e in self.eyes:
            pad = 16; x0, y0 = e["cx"] - e["hw"] - pad, e["cy"] - e["hh"] - 30; sw, sh = 2 * (e["hw"] + pad), e["hh"] * 2 + 50
            cx, cy, hw, hh = e["cx"] - x0, e["cy"] - y0, e["hw"], e["hh"]; ss = 3
            yy = np.arange(sh, dtype=np.float32)[:, None]; xs = np.arange(sw, dtype=np.float32)[None, :]
            u = np.clip((xs - cx) / hw, -1, 1)
            top_c = cy - hh * np.sqrt(np.clip(1 - u ** 2, 0, 1)) * (1.0 - 0.15 * pt.smooth(u, -0.4, 0.6))   # upper opening curve (no seam)
            bot_c = cy + hh * 0.72 * np.sqrt(np.clip(1 - u ** 2, 0, 1))
            inside = (np.abs(xs - cx) < hw).astype(np.float32)
            scl = np.clip(np.minimum(yy - top_c, bot_c - yy) + 0.5, 0, 1) * inside
            ix = cx + gaze * e["k"] - hw * 0.15; iy = cy + 2
            r = np.hypot(xs - ix, yy - iy)
            iris = np.clip(e["iris"] - r + 0.5, 0, 1) * scl; pup = np.clip(e["iris"] * 0.45 - r + 0.5, 0, 1) * scl
            hlr = np.hypot(xs - (ix - e["iris"] * 0.35), yy - (iy - e["iris"] * 0.38)); hl = np.clip(e["iris"] * 0.24 - hlr + 0.5, 0, 1) * scl
            patch = np.zeros((sh, sw, 4), np.float32); patch[..., :3] = hexc("#EAE0D2"); patch[..., 3] = scl
            patch[..., :3] *= 1 - 0.38 * np.clip((top_c + hh * 0.9 - yy) / (hh * 0.9), 0, 1)[..., None]   # lid shadow on the eyeball
            patch[..., :3] = patch[..., :3] * (1 - iris[..., None]) + (hexc("#6B4A2E") * (0.75 + 0.25 * np.clip((yy - iy) / e["iris"], -1, 1))[..., None]) * iris[..., None]
            patch[..., :3] = patch[..., :3] * (1 - pup[..., None]) + hexc("#140C08") * pup[..., None]
            patch[..., :3] = patch[..., :3] * (1 - hl[..., None]) + hexc("#FFF6E8") * hl[..., None]
            # upper lid: edge travels from the top curve to the bottom curve as lid -> 1
            edge = top_c + (bot_c - top_c) * lid
            cover = np.clip(edge - yy + 0.5, 0, 1) * inside * (yy >= top_c - 1)
            patch[..., :3] = patch[..., :3] * (1 - cover[..., None]) + e["lid"] * cover[..., None]
            patch[..., 3] = np.maximum(patch[..., 3], cover * scl)
            near = np.clip(1.25 - np.abs(u), 0, 1) * (np.abs(xs - cx) < hw + 3)
            lash = np.clip(1 - np.abs(yy - edge) / (3.4 * e["k"] + 0.6), 0, 1) * near
            crease = np.clip(1 - np.abs(yy - (top_c - 8 - 3 * (1 - lid))) / 1.5, 0, 1) * (np.abs(u) < 0.85) * 0.45
            lower = np.clip(1 - np.abs(yy - bot_c) / 1.3, 0, 1) * (np.abs(u) < 0.85) * 0.35
            ink = np.clip(lash + crease + lower, 0, 1)
            patch[..., :3] = patch[..., :3] * (1 - ink[..., None]) + hexc("#2A1B14") * ink[..., None]
            patch[..., 3] = np.clip(np.maximum(patch[..., 3], ink), 0, 1)
            over(out, patch, x0, y0)
        return out

    def render(self, lid=0.0, gaze=-6.0):
        img = self.base.copy(); return over(img, self.eye_layer(lid, gaze))
