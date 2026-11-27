"""P01 — painted coast (register A, template T1 + T3 title + date tab).
Layers (back -> front, parallax p): FAR_sky_horizon (0.5), TITLE_sky (0.9), SEA_near (0.8), MID_cliffs_actors (1.0),
FG_grass (1.4), BIRDS (screen), LIGHT_rays (screen), DATE_tab (parented to FAR)."""
import numpy as np, cv2
import pt
from pt import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over, view, comp

CAM_X, CAM_Y = 1400, 420          # total camera travel (mid-layer px)


def lsize(p):
    return int(W + p * (CAM_X + 300) + 120), int(H + p * (CAM_Y + 40) + 80)


def cam(t):
    """Camera top-left in mid-layer px. t in seconds (scene-local)."""
    drift = 0.35 * t * 24 * 0.5                                    # never fully still
    tilt = pt.ease_io((t - 3.6) / 4.6, 0.45, 0.45) * CAM_Y if t > 3.6 else 0.0
    truck = pt.ease_io((t - 4.6) / 8.4, 0.55, 0.40) * CAM_X if t > 4.6 else 0.0
    return 60 + truck + drift, tilt


# ---------------------------------------------------------------- FAR: sky, clouds, horizon, headland, tower
def build_far(seed=10):
    w, h = lsize(0.5); HZ = 742
    sky = pt.gradient_v(h, w, [(0, "#4F86B5"), (0.25, "#7FAFCF"), (0.42, "#B9D3DA"), (HZ / h - 0.08, "#F2D3B0"),
                               (HZ / h, "#F8DFBE"), (1, "#F8DFBE")])
    sky *= (1 + 0.05 * (noise(h, w, 260, seed, 3)[..., None] - 0.5))
    img = np.dstack([sky, np.ones((h, w), np.float32)])
    sx, sy = 2060, HZ - 120                                   # sun
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); r = np.hypot(xx - sx, yy - sy)
    img[..., :3] += (np.exp(-r / 260)[..., None] * hexc("#FFE6B0") * 0.55 + np.exp(-r / 900)[..., None] * hexc("#FFD9A8") * 0.25)
    img = over(img, wash(blur(ellipse_mask(h, w, sx, sy, 58, 58), 15), "#FFF6DC", seed + 1, var=0.0, edge=0.0, gran=0.0))
    # cloud banks: watercolour blobs, lit tops, lilac undersides
    rng = np.random.default_rng(seed + 2)
    for i in range(16):
        cx, cy = rng.uniform(-100, w + 100), rng.uniform(90, HZ - 210)
        rx, ry = rng.uniform(180, 420), rng.uniform(40, 90)
        m = np.zeros((h, w), np.float32)
        for k in range(7):
            m = np.maximum(m, ellipse_mask(h, w, cx + rng.uniform(-rx, rx) * 0.8, cy + rng.uniform(-ry, ry) * 0.4,
                                           rx * rng.uniform(0.3, 0.6), ry * rng.uniform(0.6, 1.1)))
        m = warp(blur(m, 9), 14, 50, seed + 30 + i)
        under = np.clip(m - np.roll(m, -26, 0), 0, 1)
        cl = wash(m, "#FBF1E6", seed + 40 + i, var=0.05, edge=0.10, gran=0.0, alpha=0.9, color2="#F3E4E2")
        strokes(cl, np.clip(m * 1.3, 0, 1), ["#FFF8EE", "#EBDCE4", "#F7E9DA"], 140, (30, 90), (6, 14), -8, 10, 0.35, seed + 80 + i, batches=3)
        img = over(img, cl)
        img = over(img, wash(blur(under, 21), "#B7A3C6", seed + 60 + i, var=0.1, edge=0.0, alpha=0.55))
    # far sea band
    sea_m = np.zeros((h, w), np.float32); sea_m[HZ:] = 1
    sea = pt.gradient_v(h, w, [(0, "#8FD0CC"), (HZ / h, "#9AD4CC"), (HZ / h + 0.05, "#5FB2C0"), (1, "#3D8FB4")])
    img[..., :3] = img[..., :3] * (1 - sea_m[..., None]) + sea * sea_m[..., None]
    reg = sea_m.copy(); strokes(img, reg, ["#B6E2DA", "#4E9DB6", "#7CC4C6"], 900, (40, 140), (2, 4), 0, 2, 0.35, seed + 3)
    gl = np.zeros((h, w), np.float32); gl[HZ + 4:HZ + 120, sx - 260:sx + 260] = 1
    strokes(img, gl * sea_m, ["#FFF4D6", "#FFE3B0"], 260, (16, 60), (2, 4), 0, 1, 0.7, seed + 4)
    # far headland (left-mid) with lantern tower
    hd = [(1000, HZ + 2), (1080, HZ - 40), (1200, HZ - 78), (1330, HZ - 96), (1470, HZ - 88), (1600, HZ - 50), (1720, HZ - 14), (1760, HZ + 2)]
    hm = warp(pt.poly_mask(h, w, hd), 4, 30, seed + 5)
    img = over(img, wash(hm, "#7E86A8", seed + 6, var=0.1, edge=0.3, color2="#9A8FB0"))
    strokes(img, hm, ["#6C7499", "#8D93B2", "#A59FBE"], 220, (10, 34), (2, 4), -20, 30, 0.45, seed + 7)
    tx, ty = 1390, HZ - 96                                    # tower base
    tower = [(tx - 15, ty + 4), (tx - 11, ty - 92), (tx + 11, ty - 92), (tx + 15, ty + 4)]
    img = over(img, wash(warp(poly_mask(h, w, tower), 0.8, 8, 1), "#E9E2D6", seed + 8, var=0.05, edge=0.3))
    img = over(img, wash(poly_mask(h, w, [(tx + 2, ty + 4), (tx + 2, ty - 92), (tx + 11, ty - 92), (tx + 15, ty + 4)]), "#B4AFC4", 3, alpha=0.6))
    img = over(img, wash(poly_mask(h, w, [(tx - 14, ty - 92), (tx, ty - 112), (tx + 14, ty - 92)]), "#A8402E", seed + 9))
    img = over(img, wash(ellipse_mask(h, w, tx, ty - 99, 7, 6), "#FFD27A", seed + 11, edge=0.0))
    for k in range(3):
        img = over(img, wash(poly_mask(h, w, [(tx - 16, ty - 30 - 25 * k), (tx + 16, ty - 30 - 25 * k), (tx + 16, ty - 24 - 25 * k), (tx - 16, ty - 24 - 25 * k)]), "#A8402E", 20 + k, alpha=0.85))
    # distant sail (story object) right of headland
    s0x, s0y = 960, HZ - 4
    img = over(img, wash(poly_mask(h, w, [(s0x, s0y - 4), (s0x + 4, s0y - 58), (s0x + 30, s0y - 6)]), "#FBF5E8", 31, edge=0.15))
    img = over(img, wash(poly_mask(h, w, [(s0x - 10, s0y - 4), (s0x + 36, s0y - 4), (s0x + 28, s0y + 3), (s0x - 4, s0y + 3)]), "#5B3A2B", 32))
    return np.clip(img, 0, 1), HZ


# ---------------------------------------------------------------- TITLE (brush caps painted on the sky)
def build_title(seed=70):
    m, letters = pt.text_mask("", pt.F_MARKER, 170, lines=["THE", "LANTERN ISLE"], line_scales=[0.5, 1.0], pad=60, leading=1.02)
    paint = pt.paint_text(m, "#E36F28", seed, drips=26, drip_len=70)
    return paint, letters


# ---------------------------------------------------------------- NEAR SEA
def build_sea(seed=90):
    w, h = lsize(0.8)
    sea = pt.gradient_v(h, w, [(0, "#5FB2C0"), (0.35, "#3E95B9"), (0.62, "#2C73A3"), (1, "#1D5287")])
    img = np.dstack([sea, np.ones((h, w), np.float32)])
    full = np.ones((h, w), np.float32)
    strokes(img, full, ["#5AAFC2", "#2F7FAE", "#7CC8CC", "#24639A"], 5200, (50, 180), (3, 7), 0, 3, 0.32, seed, batches=10)
    strokes(img, full, ["#A9DFD8", "#E8F6EF"], 900, (20, 70), (2, 4), 0, 3, 0.35, seed + 1)
    return img


def build_foam(variant, seed=110):
    """Animated foam/whitecaps: 3 variants cross-faded cyclically (cheap, painterly)."""
    w, h = lsize(0.8); img = np.zeros((h, w, 4), np.float32)
    reg = np.ones((h, w), np.float32); reg[:350] = 0
    tmp = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    rng = np.random.default_rng(seed + variant * 17)
    for _ in range(420):
        x, y = rng.uniform(0, w), rng.uniform(380, h); L = rng.uniform(30, 110) * (0.5 + y / h); t = rng.uniform(2, 5) * (0.6 + y / h)
        cv2.ellipse(a, (int(x), int(y)), (int(L / 2), max(1, int(t / 2))), rng.normal(0, 3), 0, 360, rng.uniform(0.3, 0.8), -1, cv2.LINE_AA)
    img[..., :3] = hexc("#F4FBF6"); img[..., 3] = np.clip(blur(a, 3), 0, 1) * 0.75
    return img


# ---------------------------------------------------------------- MID: cliffs, stones, actors
def figure_mother(seed=200):
    """Back view, left arm pointing toward the sail (left). Returns RGBA ~ (260 x 420), feet at bottom centre."""
    h, w = 440, 300; ox = 150; img = np.zeros((h, w, 4), np.float32)
    skirt = warp(poly_mask(h, w, [(ox - 38, 200), (ox + 38, 200), (ox + 66, 420), (ox + 20, 428), (ox - 30, 428), (ox - 70, 418)]), 2, 18, seed)
    torso = warp(poly_mask(h, w, [(ox - 48, 104), (ox + 50, 104), (ox + 44, 212), (ox - 42, 212)]), 2, 18, seed + 1)
    shawl = warp(poly_mask(h, w, [(ox - 56, 100), (ox + 58, 100), (ox + 30, 190), (ox + 4, 236), (ox - 26, 190)]), 2.5, 16, seed + 2)
    arm = warp(poly_mask(h, w, [(ox - 44, 112), (ox - 22, 124), (ox - 96, 150), (ox - 168, 134), (ox - 172, 120), (ox - 100, 126)]), 1.5, 12, seed + 3)
    arm = arm[:, :]  # extends left beyond ox-150 -> clipped at 0; acceptable (we pad)
    head = ellipse_mask(h, w, ox, 62, 30, 36); bun = ellipse_mask(h, w, ox + 2, 28, 20, 16)
    hand = ellipse_mask(h, w, ox - 160, 126, 13, 9, -10)
    rarm = warp(poly_mask(h, w, [(ox + 44, 110), (ox + 58, 120), (ox + 52, 206), (ox + 38, 204)]), 1.5, 12, seed + 4)
    parts = [(skirt, "#2E5A60", "#22464C"), (torso, "#8C3A2A", "#6E2C20"), (rarm, "#9A4330", "#74301F"),
             (arm, "#9A4330", "#74301F"), (hand, "#B98262", "#8E5E44"), (shawl, "#B3523A", "#86382A"),
             (head, "#3A2A22", "#2A1D17"), (bun, "#3E2D24", "#2A1D17")]
    for i, (m, c, c2) in enumerate(parts):
        lay = wash(m, c, seed + 10 + i, var=0.12, edge=0.35, color2=c2)
        strokes(lay, m, [c, c2], 60, (8, 26), (2, 4), 80, 20, 0.35, seed + 30 + i)
        img = over(img, lay)
    sil = np.clip(img[..., 3], 0, 1)
    shade = np.clip(np.linspace(0.78, 1.04, w)[None, :], 0, 1.05)                 # light from the right
    img[..., :3] *= shade[..., None]
    rim = np.clip(sil - np.roll(sil, 7, 1), 0, 1) * sil
    img[..., :3] = img[..., :3] * (1 - 0.65 * rim[..., None]) + hexc("#FFD7A0") * 0.65 * rim[..., None]
    return img


def figure_child(seed=260):
    h, w = 300, 200; ox = 100; img = np.zeros((h, w, 4), np.float32)
    legs = warp(poly_mask(h, w, [(ox - 24, 200), (ox + 24, 200), (ox + 22, 292), (ox + 4, 292), (ox, 236), (ox - 4, 292), (ox - 22, 292)]), 1.5, 12, seed)
    tunic = warp(poly_mask(h, w, [(ox - 30, 86), (ox + 30, 86), (ox + 40, 212), (ox - 40, 212)]), 2, 14, seed + 1)
    arm = warp(poly_mask(h, w, [(ox + 26, 96), (ox + 40, 104), (ox + 72, 150), (ox + 62, 160)]), 1.2, 10, seed + 2)
    head = ellipse_mask(h, w, ox - 4, 52, 25, 29, -12)
    parts = [(legs, "#5A4232", "#43301F"), (tunic, "#C9963F", "#A6762C"), (arm, "#C9963F", "#A6762C"), (head, "#2F2119", "#20160F")]
    for i, (m, c, c2) in enumerate(parts):
        lay = wash(m, c, seed + 10 + i, var=0.12, edge=0.35, color2=c2)
        strokes(lay, m, [c, c2], 40, (6, 18), (2, 3), 80, 20, 0.35, seed + 20 + i)
        img = over(img, lay)
    sil = img[..., 3]; img[..., :3] *= np.linspace(0.8, 1.04, w)[None, :, None]
    rim = np.clip(sil - np.roll(sil, 6, 1), 0, 1) * sil
    img[..., :3] = img[..., :3] * (1 - 0.6 * rim[..., None]) + hexc("#FFD7A0") * 0.6 * rim[..., None]
    return img


def build_mid(seed=300):
    w, h = lsize(1.0); img = np.zeros((h, w, 4), np.float32)
    # left rock outcrop with standing stones (passed mid-pan)
    rock = warp(poly_mask(h, w, [(-50, 1250), (300, 1160), (650, 1140), (980, 1190), (1260, 1300), (1300, h), (-50, h)]), 10, 60, seed)
    lay = wash(rock, "#8A6A55", seed + 1, color2="#6D4E42", edge=0.4)
    strokes(lay, rock, ["#9C7A60", "#6E5244", "#B08A6A", "#5A4038"], 1600, (14, 50), (3, 7), -35, 35, 0.45, seed + 2)
    img = over(img, lay)
    gr = rock * (np.arange(h)[:, None] < 1300) * 0
    for k, (sx, sh) in enumerate([(520, 210), (640, 160), (760, 240)]):
        st = warp(poly_mask(h, w, [(sx - 34, 1180), (sx - 26, 1180 - sh), (sx + 4, 1180 - sh - 22), (sx + 30, 1180 - sh + 6), (sx + 36, 1186)]), 3, 20, seed + 10 + k)
        l2 = wash(st, "#A79A92", seed + 20 + k, color2="#7D7380", edge=0.4)
        strokes(l2, st, ["#BDB2AA", "#857A84", "#6B6270"], 160, (8, 26), (2, 5), -80, 15, 0.45, seed + 30 + k)
        sh_m = np.clip(st - np.roll(st, -10, 1), 0, 1); l2[..., :3] = l2[..., :3] * (1 - 0.35 * sh_m[..., None])
        img = over(img, l2)
    # right cliff where the figures stand
    cliff = warp(poly_mask(h, w, [(2150, h), (2200, 1340), (2290, 1255), (2420, 1222), (2700, 1210), (3000, 1205), (w + 50, 1200), (w + 50, h)]), 10, 60, seed + 3)
    lay = wash(cliff, "#9B5A3F", seed + 4, color2="#7A4436", edge=0.4)
    strokes(lay, cliff, ["#B26B48", "#7E4535", "#C9875A", "#5E3328"], 3200, (14, 60), (3, 8), -75, 25, 0.5, seed + 5)
    img = over(img, lay)
    # grass caps
    for m0, top in ((rock, 1140), (cliff, 1200)):
        ys = np.arange(h)[:, None]
        band = m0 * np.clip(1 - (ys - top - 20) / 70, 0, 1) * (ys > top - 40)
        band = warp(band, 8, 30, seed + 6)
        lg = wash(band, "#7FA24A", seed + 7, color2="#5E8237", edge=0.3)
        strokes(lg, np.clip(band * 1.5, 0, 1), ["#A9C35E", "#5C7E34", "#C8D57A", "#46682A"], 2400, (10, 34), (2, 4), -90, 18, 0.6, seed + 8)
        img = over(img, lg)
    # actors on the cliff top (camera reveals them)
    import characters_v2 as chs
    mo = cv2.resize(chs.mother_back(), None, fx=0.68, fy=0.68, interpolation=cv2.INTER_AREA); ch = cv2.resize(chs.child_back(), None, fx=0.68, fy=0.68, interpolation=cv2.INTER_AREA)
    for f, x, y in ((mo, 2520, 1214 - mo.shape[0]), (ch, 2716, 1218 - ch.shape[0])):
        sh = ellipse_mask(h, w, x + f.shape[1] / 2, y + f.shape[0] - 4, f.shape[1] * 0.32, 10)
        img = over(img, pt.rgba(np.zeros((h, w, 3), np.float32) + hexc("#3A2A20"), blur(sh, 9) * 0.45))
        img = over(img, f, x, y)
    return img


# ---------------------------------------------------------------- FG grass (two sway poses)
def build_fg(lean, seed=400):
    w, h = lsize(1.4); img = np.zeros((h, w, 4), np.float32)
    ys = np.arange(h)[:, None]
    base = (ys > h - 230).astype(np.float32) * np.ones((1, w), np.float32)
    rocks = warp(poly_mask(h, w, [(-40, h - 160), (240, h - 250), (520, h - 210), (700, h - 120), (720, h + 10), (-40, h + 10)]), 8, 40, seed)
    rocks = np.maximum(rocks, warp(poly_mask(h, w, [(w - 900, h + 10), (w - 820, h - 170), (w - 560, h - 240), (w - 300, h - 190), (w + 20, h - 120), (w + 20, h + 10)]), 8, 40, seed + 1))
    lay = wash(rocks, "#3F3B45", seed + 2, color2="#2B2932", edge=0.3)
    strokes(lay, rocks, ["#4C4757", "#2E2B36", "#5C5468"], 700, (14, 40), (3, 7), -30, 40, 0.5, seed + 3)
    rim = np.clip(rocks - np.roll(rocks, 6, 1), 0, 1); lay[..., :3] = lay[..., :3] * (1 - 0.5 * rim[..., None]) + hexc("#E9B98A") * 0.5 * rim[..., None]
    img = over(img, lay)
    rng = np.random.default_rng(seed + 9); tmp = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
    cols = [hexc(c) for c in ("#47672C", "#5E8034", "#7EA244", "#344F22", "#9DB85A")]
    for _ in range(2600):
        x = rng.uniform(-20, w + 20); y0 = h - rng.uniform(0, 140); L = rng.uniform(60, 200)
        bend = (lean * 0.35 + rng.normal(0, 0.18)) * L
        p0 = (x, y0); p1 = (x + bend * 0.4, y0 - L * 0.55); p2 = (x + bend, y0 - L)
        pts = np.array([[(1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]] for t in np.linspace(0, 1, 6)], np.int32)
        c = cols[rng.integers(len(cols))]
        cv2.polylines(tmp, [pts], False, c.tolist(), int(rng.uniform(2, 5)), cv2.LINE_AA); cv2.polylines(a, [pts], False, 1.0, int(rng.uniform(2, 5)), cv2.LINE_AA)
    a = np.clip(a, 0, 1)
    gl = np.dstack([tmp, a]); img = over(img, gl)
    return img


# ---------------------------------------------------------------- screen-space overlays
def rays(t):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ang = np.arctan2(yy + 200, xx - 2300)
    band = 0.5 + 0.5 * np.sin(ang * 38 + 0.25 * np.sin(t * 0.6))
    fall = np.clip(1 - np.hypot(xx - 2300, yy + 200) / 2600, 0, 1)
    return (band ** 8 * fall * 0.12)[..., None] * hexc("#FFE9C2")


def gulls(frame, t):
    for i, (x0, y0, vx, ph, s) in enumerate([(300, 260, 1.6, 0.0, 1.0), (420, 220, 1.4, 1.3, 0.8), (1500, 180, -1.2, 2.1, 0.7)]):
        x = x0 + vx * t * 24; y = y0 + 6 * np.sin(t * 1.3 + i)
        flap = np.sin(t * 7 + ph); wy = 14 * s * flap; ww = 26 * s
        pts = np.array([[x - ww, y - wy], [x - ww * 0.4, y - wy * 0.2 - 4], [x, y], [x + ww * 0.4, y - wy * 0.2 - 4], [x + ww, y - wy]], np.int32)
        cv2.polylines(frame, [pts], False, (0.22, 0.22, 0.27), max(2, int(3 * s)), cv2.LINE_AA)
    return frame


# ---------------------------------------------------------------- assembly
class Coast:
    TITLE_IN = 1.0            # s: first brush mark (lands before VO1, in the music intro)
    TAB_AT = 13.35            # s: "1846" tab unfold (VO3 stress) -- overwritten from cues

    def __init__(self):
        self.far, self.hz = build_far(); self.title, self.letters = build_title()
        self.sea = build_sea(); self.foam = [build_foam(v) for v in range(3)]
        self.mid = build_mid(); self.fg = [build_fg(-1), build_fg(1)]
        self.tab = pt.ribbon("1846", "#E04A9C", "#7A3B9E", size=70, seed=5)

    def frame(self, t):
        cx, cy = cam(t); f = np.zeros((H, W, 3), np.float32)
        comp(f, view(self.far, 0.5 * cx, 0.5 * cy))
        hz_screen = self.hz - 0.5 * cy
        # title on the sky (p=0.9): written on stroke by stroke, leaves with the camera
        tf = (t - self.TITLE_IN) * 24
        if tf > 0:
            tl = pt.reveal_letters(self.title, self.letters, tf, f_per_letter=1.7, overlap=3)
            tx = 960 - tl.shape[1] / 2 + 0.9 * (60 - cx) * 0 ; tx = int(960 - tl.shape[1] / 2 - 1.3 * (cx - 60)); ty = int(150 - 1.3 * cy)
            tmp = np.zeros((H, W, 4), np.float32); over(tmp, tl, tx, ty); comp(f, tmp)
        # near sea + foam, clipped below the horizon
        sv = view(self.sea, 0.8 * cx, 0.8 * cy - (self.hz - 0.8 * 0) + 0) if False else view(self.sea, 0.8 * cx, 0.8 * cy - self.hz - 40 + 0.5 * cy * 0)
        ph = (t * 24 / 30.0) % 3; i0 = int(ph); a = ph - i0
        fv = view(self.foam[i0], 0.8 * cx, 0.8 * cy - self.hz - 40) * (1 - a) + view(self.foam[(i0 + 1) % 3], 0.8 * cx, 0.8 * cy - self.hz - 40) * a
        ys = np.arange(H, dtype=np.float32)[:, None]
        clipm = np.clip((ys - hz_screen - 30) / 160, 0, 1)
        sv[..., 3] *= clipm; fv[..., 3] *= clipm * np.clip((ys - hz_screen - 120) / 200, 0, 1)
        comp(f, sv); comp(f, fv)
        comp(f, view(self.mid, cx, cy + 0))
        # date tab, anchored in the sky (far layer)
        if t >= self.TAB_AT:
            p = min(1, (t - self.TAB_AT) * 24 / 6); rb = pt.unfold(self.tab, p)
            tmp = np.zeros((H, W, 4), np.float32); over(tmp, rb, int(170 - 0.5 * (cx - cam(self.TAB_AT)[0])), int(96)); comp(f, tmp)
        # foreground grass, sway = cross-fade between two lean poses
        s = 0.5 + 0.5 * np.sin(t * 2 * np.pi / 2.6)
        g = view(self.fg[0], 1.4 * cx, 1.4 * cy + 0) * (1 - s) + view(self.fg[1], 1.4 * cx, 1.4 * cy) * s
        f[..., :3] += rays(t) * (1 - 0.0)
        gulls(f, t)
        comp(f, g)
        return np.clip(f, 0, 1)
