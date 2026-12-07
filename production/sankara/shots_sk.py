"""Sankara, part 1 (0:00 - 5:01). One composition per VO beat, reference grammar: big figures, over-the-shoulder foregrounds,
face close-ups that blink and tilt, groups that touch, objects that act, organic transitions. SEQ = [(name, t0, factory, tin)].
Cast: cast.paint (locked designs, clean matte); acting: acting.Puppet / acting.Closeup; sets: moriori/sets.py + local helpers."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "moriori")); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import kit, pt, props, sets, stage, cast, acting
from kit import W, H, hexc, wash, blur, ellipse_mask, warp, poly_mask, over
from stage import Sprite as S, FX, Tab, Title, Text, Shot
from shots3 import ISO, tint, silh, blob, P

SEQ = []
END = 301.2
_W = [w for s in json.load(open(os.path.join(HERE, "transcript_en_full.json"))) for w in s["words"]]


def C(word, near):
    """Start time of the spoken word nearest to `near` (falls back to `near`)."""
    c = [w["s"] for w in _W if word.lower() in w["w"].lower() and abs(w["s"] - near) < 4]
    return min(c, key=lambda s: abs(s - near)) if c else near


def shot(name, t0, tin=("bleed", 0.7)):
    def deco(fn): SEQ.append((name, t0, fn, tin)); return fn
    return deco


def CH(name, h, view="3q", arms="down", seed=1, pose="stand", expr="neutral", **kw):
    return cast.paint(name, int(h), pose=pose, view=view, arms=arms, seed=seed, expr=expr, **kw)


def A(img, x, y, amp=1.8, period=5.5, neck=None, keys=None, phase=0.0, **kw):
    """Sprite with the reference idle acting (head tilt on the neck + breathing)."""
    nk = neck if neck is not None else (0.35 if img.shape[0] < img.shape[1] * 1.3 else 0.19)
    return S(img, x, y, fx=acting.Puppet(img, neck=nk, amp=amp, period=period, phase=phase, keys=keys), **kw)


def col4(h): return tuple(float(v) for v in hexc(h)) + (1.0,)


def CU(c, x, y, **kw): return S(c.img, x, y, fx=c.fx, **kw)


# ------------------------------------------------------------------ palettes & sets
DUSK = [(0, "#3A1E3E"), (0.45, "#B4483A"), (0.75, "#F09A4A"), (1, "#F6C878")]
HAZE = [(0, "#C88A4A"), (0.5, "#E8B070"), (1, "#F2D49A")]           # dry-season harmattan haze
SAHEL_DAY = [(0, "#8AB4D0"), (0.55, "#E8D8B0"), (1, "#F0DCA8")]
NIGHT = [(0, "#0C0E22"), (0.6, "#1E2448"), (1, "#2E3058")]
DIRT = ("#C08A50", "#8A5A30", "#E0AE70")
RED = "#C8302C"


def _plaster(img, region, colors, n, length, width, angle, jitter, alpha, seed, **kw):
    if angle != 90: return pt.strokes(img, region, colors, n, length, width, angle, jitter, alpha, seed, **kw)   # floorboards keep their grain
    return pt.strokes(img, region, colors, n, (18, 50), (12, 26), 0, 90, alpha * 0.6, seed, **kw)


def room(*a, **k):
    """sets.room with mottled plaster walls (the long vertical strokes read as rain)."""
    old = sets.strokes; sets.strokes = _plaster
    try: return sets.room(*a, **k)
    finally: sets.strokes = old


def mottled(h, w, stops, cols, seed):
    bg = np.dstack([pt.gradient_v(h, w, stops), np.ones((h, w), np.float32)])
    pt.strokes(bg, np.ones((h, w), np.float32), cols, int(w * h / 1800), (18, 50), (12, 26), 0, 90, 0.18, seed); return bg


def flag_bwr(w=300, h=200):
    """Upper Volta flag (1959-84): black / white / red horizontal bands, gently waving, on a pole."""
    f = np.zeros((h, w, 4), np.float32)
    for k, c in enumerate(("#151515", "#F4F2EC", "#C8202A")): f[k * h // 3:(k + 1) * h // 3, :] = col4(c)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); my = yy + 10 * np.sin(xx / w * 2 * np.pi) * (xx / w)
    f = cv2.remap(f, xx, my, cv2.INTER_LINEAR, borderValue=0); pole = np.zeros((h + 260, w + 12, 4), np.float32); pole[:, :10] = col4("#5A3A22")
    over(pole, f, 10, 0); return pole


def unwhite(img, thr=0.66):
    """Remove the pale paper slab a prop sometimes sits on: pale, low-saturation pixels connected to the image border."""
    rgb = img[..., :3]; pale = ((rgb.min(-1) > thr) & (rgb.max(-1) - rgb.min(-1) < 0.16)) | (img[..., 3] < 0.3)
    n, lab = cv2.connectedComponents(pale.astype(np.uint8), connectivity=4)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    m = np.isin(lab, list(edge)).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 2)
    o = img.copy(); o[..., 3] *= np.clip(1 - m * 1.5, 0, 1); return o


def ground(w, h, y, col=DIRT, seed=1, amp=14):
    return [(sets.hills(w, y, amp, seed), *col)]


def sahel(w, h, seed, stops=SAHEL_DAY, y=700, sun=None, col=DIRT, clouds=4):
    return sets.coast(w, h, stops, seed, lands=ground(w, h, y, col, seed), sun=sun, clouds=clouds, cloud_col="#F2E6D0", under="#C8A88A")


def africa_xy(w, h, lon0=8.0, lat0=2.0, ppd=22.0):
    return lambda lo, la: (w / 2 + (lo - lon0) * ppd, h / 2 - (la - lat0) * ppd)


AFRICA = [(-17.5, 14.7), (-16.8, 19.5), (-13, 27.5), (-9.8, 30), (-5.9, 35.8), (-1, 35.2), (3, 36.8), (10, 37.3), (11.1, 33.2), (20, 31), (25, 31.6),
          (32.3, 31.3), (34.2, 27.8), (37.2, 21), (39, 16), (43.3, 12.6), (51.2, 11.8), (51.1, 10.5), (47.9, 4.5), (41.5, -1.7), (39.2, -4.7),
          (40.3, -10.5), (40.6, -15.5), (35.5, -24), (32.9, -26), (32.4, -28.6), (27.5, -33.5), (22.5, -34), (18.4, -34.2), (17.9, -31),
          (15.2, -27), (14.5, -22.7), (11.8, -17.3), (12.3, -13), (13.4, -9.3), (12.2, -6), (9.4, -0.3), (9.6, 2.9), (8.5, 4.5), (5.6, 4.4),
          (4.1, 6.4), (1.5, 6.1), (-2, 4.8), (-4, 5.2), (-7.5, 4.4), (-9.3, 5.6), (-11.5, 6.9), (-13.2, 8.9), (-15, 11), (-16.8, 12.4)]
MADAGASCAR = [(49.3, -12), (50.5, -15.5), (49.7, -17), (48.2, -22), (47.1, -24.9), (45.2, -25.6), (43.6, -23.3), (43.3, -21.6), (44.4, -16.2),
              (46.3, -15.6), (48, -13.5)]
BURKINA = [(-5.5, 11.0), (-5.2, 11.9), (-4.4, 12.6), (-3.6, 13.4), (-2.8, 14.2), (-2.0, 14.7), (-0.8, 15.1), (0.2, 14.9), (0.9, 14.4), (1.6, 13.4),
           (2.2, 12.6), (2.4, 11.9), (1.4, 11.4), (0.9, 11.0), (0.0, 11.0), (-0.6, 10.9), (-1.2, 11.0), (-2.3, 10.9), (-2.8, 9.7), (-3.6, 9.6),
           (-4.3, 9.6), (-5.0, 10.3), (-5.5, 10.6)]
MALI = [(-12.2, 14.6), (-11.4, 12.4), (-8.5, 11.3), (-8.0, 10.1), (-5.5, 10.6), (-5.5, 11.0), (-5.2, 11.9), (-4.4, 12.6), (-3.6, 13.4), (-2.8, 14.2),
        (-2.0, 14.7), (-0.8, 15.1), (0.2, 14.9), (1.3, 15.3), (3.6, 15.6), (4.2, 16.9), (4.2, 19.1), (1.2, 20.7), (-4.8, 24.9), (-6.5, 24.9),
        (-5.5, 16.4), (-11.0, 15.4)]
YAKO = (-2.26, 12.95); OUAGA = (-1.52, 12.37)


def paint_poly(img, pts, col, seed, edge=0.5, line="#4A2E14", lw=5, alpha=0.9):
    h, w = img.shape[:2]; m = warp(poly_mask(h, w, pts), 2, 30, seed)
    img = over(img, wash(m, col, seed, var=0.15, edge=edge, alpha=alpha))
    ln = np.clip(m - cv2.erode(m, np.ones((lw, lw), np.uint8)), 0, 1); img[..., :3] = img[..., :3] * (1 - ln[..., None]) + hexc(line) * ln[..., None]
    return img


def ink_text(text, col, size=60, seed=3):
    m, _ = pt.text_mask(text, pt.F_MARKER, size, pad=6); return pt.paint_text(m, col, seed)


def route(img, pts, col="#8A2A1E", dash=26, lw=6):
    """Dashed travel line along a list of points."""
    acc = 0.0
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = float(np.hypot(x1 - x0, y1 - y0)); n = max(1, int(L / 4))
        for k in range(n):
            a = acc + L * k / n
            if int(a / dash) % 2 == 0:
                x, y = x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n; cv2.circle(img, (int(x), int(y)), lw // 2, col4(col), -1, cv2.LINE_AA)
        acc += L
    return img


def reveal_mask_fx(pts_xy, t0, t1):
    """Sprite fx that reveals a drawn line along its points over [t0, t1] (pen drawing a route)."""
    xs = np.array([p[0] for p in pts_xy]); ys = np.array([p[1] for p in pts_xy])
    def fx(rgba, t):
        q = np.clip((t - t0) / (t1 - t0), 0, 1); n = max(2, int(len(xs) * q))
        m = np.zeros(rgba.shape[:2], np.float32)
        for k in range(n - 1): cv2.line(m, (int(xs[k]), int(ys[k])), (int(xs[k + 1]), int(ys[k + 1])), 1, 40)
        o = rgba.copy(); o[..., 3] *= m; return o
    return fx


def vignette_card(art, w, h, seed, col="#F2E8D2"):
    """Art inside a ragged watercolour card (paper montage register)."""
    m = warp(ellipse_mask(h, w, w / 2, h / 2, w * 0.46, h * 0.44), min(w, h) * 0.05, 60, seed); card = wash(m, col, seed, var=0.1, edge=0.6)
    a = cv2.resize(art, (int(art.shape[1] * min(w * 0.8 / art.shape[1], h * 0.8 / art.shape[0])), int(art.shape[0] * min(w * 0.8 / art.shape[1], h * 0.8 / art.shape[0]))))
    over(card, a, (w - a.shape[1]) // 2, (h - a.shape[0]) // 2); card[..., 3] *= m; return card


# ================================================================== COLD OPEN (0 - 105)
@shot("S01_brothers", 0.0, ("cut", 0))
def s01():
    t0, t1 = 0.0, 8.3; w, h = W + 400, H + 120
    bg = sets.coast(w, h, DUSK, 101, sun=(1250, 640, 120, "#FFE0A0"), clouds=5, cloud_col="#E8A880", under="#8A3A4A",
                    lands=[(sets.hills(w, 760, 40, 2), "#4A2A2E", "#2A161C", "#6A3A3A"), (sets.hills(w, 900, 70, 5), "#24141A", "#140A0E", "#3A2028")])
    a = silh(CH("sankara", 560, view="back", arms=["down", "down"], seed=3), "#140A10")      # relaxed arms: the folded-arm back view read as stumps
    b = silh(CH("compaore", 580, view="back", arms=["down", "down"], seed=4), "#140A10")
    sh = b.copy(); sh[..., :3] = 0; sh = cv2.resize(sh, (int(sh.shape[1] * 2.6), sh.shape[0] // 3)); sh[..., 3] *= 0.55
    tb = C("brother", 4.8)
    sp = [S(sh, 1200, 1020, anchor="top", t_in=tb, intro="wipe", dur=2.5, p=1.0, pivot=(0.0, 0.0)),
          A(a, 1080, 1010, amp=1.2), A(b, 1300, 1010, amp=1.0, phase=1.4, t_out=tb + 1.0, outro="fade", dur_out=1.8),
          S(silh(b, "#3A1E26"), 1300, 1010, t_in=tb + 1.0, intro="fade", dur=1.8, alpha=0.9)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 80, 1.15), (t1, W / 2 + 230, H / 2 + 60, 1.0)], sp,
                fx=[FX("birds", y=260, count=5, seed=1)], name="brothers")


@shot("S02_ouaga", 8.3, ("smoke", 0.9))
def s02():
    t0, t1 = 8.3, 16.1; w, h = W + 1400, H + 80
    bg = sets.coast(w, h, HAZE, 201, sun=(2300, 330, 70, "#FFF2D0"), clouds=3, cloud_col="#F6E2C0", under="#D8A878",
                    lands=[(sets.hills(w, 720, 12, 3), "#C89A60", "#9A7040", "#E8BC80")])
    city = [ISO("row of low ochre concrete and mud-brick buildings with flat roofs, West African city 1980s, side view", 300, 300 + k, 3.2) for k in range(3)]
    sp = [S(tint(city[0], "#E8B070", 0.35), 600, 760, p=0.75), S(tint(city[1], "#E8B070", 0.2), 1700, 770, p=0.85), S(city[2], 2700, 790, p=0.95)]
    sp += [S(ISO("single flat-topped acacia tree, savanna", 330, 310 + k, 1.2), x, 820, p=1.0, sway=0.6, seed=k) for k, x in enumerate((300, 1350, 2400))]
    clock = ISO("round white wall clock with black hands showing four o'clock", 200, 320, 1.0)
    labs = [Tab(kit.tab("OCTOBER 1987", "#E04A9C", "#7A3B9E", 58, 11), C("October", 10.2), 120, 90),
            Tab(kit.tab("OUAGADOUGOU", "#E8862F", "#9E4A1C", 56, 12, sub="BURKINA FASO"), C("Ouagadougou", 13.8) - 0.2, 1250, 250)]
    sp += [S(clock, 1700, 300, anchor="center", t_in=C("four", 8.6), intro="pop", dur=0.4, t_out=C("1987", 11.9), outro="fade", p=0.0)]
    fx = [FX("dust", seed=2, n=140, col="#F6DCA8"), FX("birds", y=200, count=4, seed=2)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 1250, H / 2 + 40, 1.0)], sp, fx=fx, labels=labs, name="ouaga")


@shot("S03_renault", 16.1, ("bleed", 0.7))
def s03():
    t0, t1 = 16.1, 25.2; w, h = W + 700, H + 60
    bg = sets.coast(w, h, HAZE, 301, clouds=2, lands=ground(w, h, 820, ("#B88A58", "#86603A", "#D8AA70"), 4))
    wall = ISO("long whitewashed compound wall with a closed metal gate and a guard hut, side view", 520, 330, 3.4)
    villa = ISO("modest one-storey white villa with a flat roof and shuttered windows, West Africa, side view", 380, 331, 2.0)
    car = ISO("small white Renault 5 hatchback car 1980s, side view", 210, 332, 2.1)
    stop = C("compound", 20.5)
    sp = [S(villa, 1650, 640, p=0.85), S(wall, 1250, 860, p=0.95),
          S(car, -400, 950, path=[(t0, -400, 950), (stop, 1300, 950)], p=1.0, bob=(2, 4)),
          S(tint(ISO("single tall palm tree", 520, 333, 0.6), "#3A2A1A", 0.1), 2150, 900, p=1.05, sway=0.8)]
    fx = [FX("dust", seed=3, n=90, col="#E8C898", t1=stop + 1.5)]
    txt = Text(lambda t: "NO MOTORCADE" if t < C("sirens", 23.5) else "NO MOTORCADE · NO SIRENS", "#3A2418", 520, 160, size=58, t=C("motorcade", 22.6))
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (stop, W / 2 + 350, H / 2 + 50, 1.04), (t1, W / 2 + 380, H / 2 + 50, 1.06)], sp,
                fx=fx, labels=[txt], name="renault")


@shot("S04_steps_out", 25.2, ("wipe", 0.7))
def s04():
    t0, t1 = 25.2, 29.6; w, h = W + 200, H + 500
    bg = sets.coast(w, h, HAZE, 401, clouds=3, lands=ground(w, h, 1180, ("#B88A58", "#86603A", "#D8AA70"), 5))
    car = ISO("small white Renault 5 hatchback car 1980s, driver door open, three-quarter rear view", 620, 334, 1.5)
    sk = CH("sankara_track", 1100, view="3q", arms=["down", "down"], seed=5, expr="smile")
    sp = [S(car, 620, 1420, p=0.95), A(sk, 1250, 1500, amp=1.4, t_in=t0 + 0.4, intro="rise", dur=0.8)]
    # low angle tilt: camera starts on the trainers and tracksuit, tilts up to the face (reference: low angles on leaders)
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 450, 1.1), (C("red", 27.2), W / 2 + 120, H / 2 + 260, 1.0), (t1, W / 2 + 130, H / 2 + 120, 1.0)], sp,
                fx=[FX("dust", seed=4, n=60, col="#E8C898")], name="steps_out")


@shot("S05_president", 29.6, ("iris", 0.6))
def s05():
    t0, t1 = 29.6, 33.5; w, h = W + 200, H + 60
    bg = sets.coast(w, h, HAZE, 501, clouds=4, lands=ground(w, h, 900, ("#B88A58", "#86603A", "#D8AA70"), 6))
    cu = acting.Closeup("sankara_track", 980, yaw=-0.4, expr="smile", seed=51, t0=t0, t1=t1)
    labs = [Tab(kit.tab("AGE 37", "#E8862F", "#9E4A1C", 58, 13), C("37", 30.3), 1280, 260),
            Tab(kit.tab("PRESIDENT", "#E04A9C", "#7A3B9E", 58, 14, sub="BURKINA FASO"), C("president", 32.0) - 0.1, 1280, 400)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 120, H / 2 + 30, 1.0), (t1, W / 2 + 100, H / 2 + 30, 1.05)], [CU(cu, 760, H + 60)], labels=labs, name="president")


@shot("S06_watch", 33.5, ("cut", 0))
def s06():
    t0, t1 = 33.5, 36.4; w, h = W, H
    bg = np.dstack([pt.gradient_v(h, w, [(0, "#C8302C"), (1, "#8A1E1E")]), np.ones((h, w), np.float32)])
    kit.strokes(bg, np.ones((h, w), np.float32), ["#B02828", "#D84038", "#7A1818"], 1600, (60, 220), (6, 14), 75, 12, 0.3, 601)
    arm = ISO("a forearm in a red tracksuit sleeve with a simple wristwatch, hand, side view", 700, 340, 1.8)
    face = ISO("round wristwatch face, white dial, black numbers, no hands", 300, 341, 1.0)
    def hands(rgba, t):
        o = rgba.copy(); c = (o.shape[1] // 2, o.shape[0] // 2); a = np.deg2rad(-90 + (t - t0) * 40)
        cv2.line(o, c, (int(c[0] + 95 * np.cos(a)), int(c[1] + 95 * np.sin(a))), (0.1, 0.06, 0.05, 1), 7, cv2.LINE_AA)
        cv2.line(o, c, (int(c[0] + 60 * np.cos(np.deg2rad(30))), int(c[1] + 60 * np.sin(np.deg2rad(30)))), (0.1, 0.06, 0.05, 1), 9, cv2.LINE_AA); return o
    sp = [S(arm, 900, 1000, rot=[(t0, 4), (t1, -2)]), S(face, 1180, 520, anchor="center", fx=hands, scale=[(t0, 0.9), (t1, 1.05)])]
    labs = [Text(lambda t: "LATE", "#F6E6C8", 1500, 200, size=110, t=C("late", 34.8))]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2 + 40, H / 2 - 20, 1.08)], sp, labels=labs, name="watch")


@shot("S07_aides", 36.4, ("bleed", 0.6))
def s07():
    t0, t1 = 36.4, 42.2; w, h = W + 600, H + 60
    bg = room(w, h, 701, wall="#D8C8A0", wall2="#B8A47A", floor="#6A4A2E", panel="#8A6A44", windows=[(300, 150, 200, 380), (2100, 150, 200, 380)])
    table = unwhite(ISO("long wooden meeting table with papers, cups and an ashtray, three-quarter view", 300, 350, 3.6))
    aides = [CH(n, 560, pose="seat", view=v, arms=a, seed=70 + k) for k, (n, (v, a)) in enumerate(zip(("aide", "student", "farmer", "soldier", "aide"), [("3q", "chest"), ("3qr", "down"), ("front", "knees"), ("3q", "reach"), ("3qr", "point")]))]
    sp = [A(aides[k], 520 + k * 360, 820, amp=1.5, phase=k, neck=0.35, p=0.95) for k in range(5)] + [S(table, 1250, 1010, p=1.0)]
    # over-the-shoulder: two big dark heads/backs in the foreground (reference clip 17 grammar)
    fgA = silh(CH("aide", 1100, pose="seat", view="back", seed=78), "#2A1C14"); fgB = silh(CH("soldier", 1150, pose="seat", view="back", seed=79), "#2A1C14")
    sp += [S(fgA, 250, 1500, p=1.35), S(fgB, 2250, 1520, p=1.35)]
    doorlight = FX("glow", at=(1750, 400), col="#FFE8B0", r=420, amp=0.0, t0=C("table", 40.5))
    sk = CH("sankara_track", 760, view="front", arms=["down", "raise"], seed=7, expr="smile")
    sp += [A(sk, 2050, 940, amp=1.4, t_in=C("table", 40.6), intro="fade", dur=0.6, p=0.9, path=[(C("table", 40.6), 2200, 940), (t1, 2000, 940)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 30, 1.0), (t1, W / 2 + 450, H / 2 + 40, 1.04)], sp, fx=[doorlight], name="aides")


@shot("S08_table_top", 42.2, ("dissolve", 0.5))
def s08():
    t0, t1 = 42.2, 51.6; w, h = W + 300, H + 300
    bg = sets.desk(w, h, 801)
    paper = ISO("folded newspaper with a bold red masthead and columns of text, top view", 520, 360, 0.8)
    rep = sets.parchment(420, 560, 802)
    for k in range(10):
        cv2.line(rep, (50, 80 + k * 42), (370 - (k % 3) * 40, 80 + k * 42), (0.25, 0.18, 0.1, 1), 4, cv2.LINE_AA)
    ticket = ISO("airline boarding pass and a small passport, top view", 220, 361, 1.6)
    cups = [ISO("cup of coffee on a saucer, top view", 150, 362 + k, 1.0) for k in range(3)]
    hands = [ISO("a brown hand reaching to slide a paper, seen from above", 300, 365 + k, 1.2) for k in range(2)]
    tn, tr, tb = C("newspaper", 44.0), C("report", 46.0), C("business", 49.5)
    sp = [S(cups[0], 350, 300), S(cups[1], 1900, 1000), S(cups[2], 1500, 250),
          S(paper, 900, 620, anchor="center", t_in=tn - 0.5, intro="drop", dur=0.4, rot=[(t0, -8)], shadow=0.5),
          S(hands[0], 600, 900, anchor="center", t_in=tn - 0.2, path=[(tn - 0.2, 300, 1150), (tn + 0.8, 640, 830), (tn + 2.2, 300, 1200)], rot=[(t0, 30)]),
          S(rep, 1500, 640, anchor="center", t_in=tr - 0.5, intro="drop", dur=0.4, rot=[(t0, 6)], shadow=0.5),
          S(ticket, 1700, 860, anchor="center", t_in=tr + 0.3, intro="pop", dur=0.3, rot=[(t0, -14)]),
          S(hands[1], 1600, 400, anchor="center", t_in=tb - 0.5, path=[(tb - 0.5, 2000, 150), (tb + 0.6, 1550, 480), (t1, 2100, 150)], rot=[(t0, 200)])]
    labs = [Tab(kit.tab("A YOUNG REVOLUTION", "#E8862F", "#9E4A1C", 54, 15), C("young", 49.8), 760, 120)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 150, 1.08), (t1, W / 2 + 150, H / 2 + 150, 0.98)], sp, labels=labs, name="table_top")


@shot("S09_army_meeting", 51.6, ("smoke", 0.9))
def s09():
    t0, t1 = 51.6, 60.0; w, h = W + 300, H + 60
    bg = room(w, h, 901, wall="#3A3E52", wall2="#22263A", floor="#2A2420", panel="#3A3028", windows=[(1700, 120, 220, 420)], dark=0.15)
    table = tint(unwhite(ISO("long wooden meeting table with papers, cups and an ashtray, three-quarter view", 300, 350, 3.6)), "#1E2440", 0.25)
    caps = [ISO("military peaked cap, side view", 90, 371 + k, 1.5) for k in range(4)]
    chair = ISO("single empty wooden chair at the head of a table, front view", 420, 375, 0.8)
    tl = C("army", 55.9)
    sp = [S(table, 1150, 920, s=1.35)] + [S(caps[k], 800 + k * 230, 760, t_in=tl - 0.3 + 0.25 * k, intro="drop", dur=0.3) for k in range(4)]
    fx = [FX("lantern", at=(1150, 300), r=560, dark=0.35), FX("grade", keys=[(t0, "#2A3A6A", 0.25), (C("never", 57.9), "#2A3A6A", 0.25), (t1, "#101428", 0.55)])]
    labs = [Text(lambda t: "TONIGHT · THE ARMY", "#E8D8B0", 1180, 170, size=60, t=C("tonight", 52.0))]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2, 1.0), (C("never", 57.9), W / 2 - 90, H / 2 + 30, 1.12), (t1, W / 2 - 110, H / 2 + 30, 1.16)], sp,
                fx=fx, labels=labs, name="army_meeting")


@shot("S10_outside", 60.0, ("cut", 0))
def s10():
    t0, t1 = 60.0, 68.5; w, h = W + 500, H + 60
    bg = sets.coast(w, h, HAZE, 1001, clouds=2, lands=ground(w, h, 860, ("#A87A48", "#7A5430", "#C89A60"), 7))
    wall = ISO("long whitewashed compound wall with a closed metal gate, side view", 520, 330, 3.4)
    tree = ISO("single large leafy neem tree", 640, 380, 1.1)
    door = C("slams", 62.5); fire = C("burst", 64.4)
    sh = silh(ISO("dark car parked behind a wall, only the roof visible, side view", 160, 381, 2.4), "#2A1E18")
    sp = [S(tree, 1900, 800, p=0.85, sway=0.5), S(wall, 1150, 900, p=0.95)]
    fx = [FX("flash", times=[door], amt=0.35), FX("birds", y=330, count=12, seed=9, speed=9, t0=fire),
          FX("sparkle", n=40, seed=10, col="#FFF2C0", t0=fire, t1=fire + 3.0), FX("dust", n=80, seed=11, col="#E8C898", t0=fire)]
    fl = [FX("flash", times=[fire + 0.4 * k for k in range(6)], amt=0.22)]   # <= 2.5 flashes/s (photosensitivity: never above 3/s)
    labs = [Text(lambda t: "SLAM", "#3A2418", 520, 520, size=90, t=door), Text(lambda t: "", "#000000", 0, 0, t=99)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 120, H / 2 + 20, 1.0), (door, W / 2 + 200, H / 2 + 20, 1.02), (fire, W / 2 + 230, H / 2 + 20, 1.08),
                             (fire + 0.1, W / 2 + 222, H / 2 + 26, 1.08), (fire + 0.2, W / 2 + 236, H / 2 + 14, 1.08), (t1, W / 2 + 260, H / 2 + 20, 1.12)],
                sp, fx=fx + fl, labels=labs[:1], name="outside")


@shot("S11_chaos", 68.5, ("flash", 0.3))
def s11():
    t0, t1 = 68.5, 75.6; w, h = W + 300, H + 60
    bg = room(w, h, 1101, wall="#D8C8A0", wall2="#B8A47A", floor="#6A4A2E", panel="#8A6A44", windows=[(1500, 150, 260, 380)])
    tdrop, tglass, tholes = C("throw", 68.9), C("glass", 72.1), C("bullets", 73.7)
    aides = [CH(n, 860, view=v, arms=a, seed=110 + k) for k, (n, v, a) in enumerate([("aide", "3q", "face"), ("soldier", "3qr", "up"), ("student", "front", "face")])]
    duck = [CH(n, 560, pose="kneel", view=v, arms="face", seed=114 + k) for k, (n, v) in enumerate((("aide", "3q"), ("soldier", "3qr"), ("student", "front")))]
    sp = []
    for k in range(3):
        x = 450 + k * 600
        sp += [A(aides[k], x, 1080, amp=1.0, t_out=tdrop + 0.4 + 0.15 * k, outro="fade", dur_out=0.15),
               S(duck[k], x, 1090, t_in=tdrop + 0.4 + 0.15 * k, intro="drop", dur=0.2)]
    paper = [ISO("single sheet of paper, slightly curled, top view", 120, 390 + k, 0.8) for k in range(3)]
    sp += [S(paper[k % 3], 1100 + 200 * k, 760, anchor="center", t_in=tdrop, path=[(tdrop, 1000 + 150 * k, 800), (t1, 500 + 300 * k, 200 + 60 * k)],
             rot=[(tdrop, 0), (t1, 400 - 160 * k)], p=1.1) for k in range(5)]
    holes = np.zeros((h, w, 4), np.float32); rng = np.random.default_rng(11); hp = []
    for k in range(9):
        x, y = int(rng.uniform(250, 2000)), int(rng.uniform(180, 560)); hp.append((x, y))
    def holes_fx(f, t, cam):
        n = int(np.clip((t - tholes) / 0.12, 0, 9))
        for k in range(n):
            x, y, _ = stage.to_screen(hp[k][0], hp[k][1], cam, 1.0); x, y = int(x), int(y)
            cv2.circle(f, (x, y), 9, (0.12, 0.08, 0.06), -1, cv2.LINE_AA)
            beam = np.zeros(f.shape[:2], np.float32); cv2.line(beam, (x, y), (x + 260, y + 520), 1, 18, cv2.LINE_AA); beam = cv2.GaussianBlur(beam, (0, 0), 9)
            f[..., :3] = np.clip(f[..., :3] + beam[..., None] * np.array([1.0, 0.92, 0.7]) * 0.25, 0, 1)
        return f
    glass = FX("sparkle", n=120, seed=12, col="#E8F4FF", t0=tglass, t1=tglass + 2.2)
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 30, 1.0), (tglass, W / 2 + 180, H / 2 + 30, 1.05), (t1, W / 2 + 200, H / 2 + 30, 1.1)], sp,
                fx=[glass, FX("flash", times=[tglass], amt=0.3)], post=holes_fx, name="chaos")


@shot("S12_stands", 75.6, ("bleed", 0.5))
def s12():
    t0, t1 = 75.6, 83.5; w, h = W + 200, H + 400
    bg = room(w, h, 1201, wall="#B8A880", wall2="#8A7A58", floor="#4A3420", panel="#6A5034", windows=[(1500, 260, 260, 400)], dark=0.25)
    tup, tsay = C("stands", 76.5), C("want", 82.0)
    sk = CH("sankara_track", 1250, view="front", arms=["down", "down"], seed=12)
    cu = acting.Closeup("sankara_track", 1000, yaw=-0.15, expr="neutral", seed=121, t0=t0, t1=t1, expr2="stern", t2=C("me", 81.3), amp=0.8)
    sp = [A(sk, 1100, 1700, amp=0.8, t_in=tup - 0.2, intro="rise", dur=1.2, t_out=C("tells", 77.8) + 1.6, outro="fade", dur_out=0.6, p=1.0),
          CU(cu, 1050, 1270, t_in=C("tells", 77.8) + 1.4, intro="fade", dur=0.7, p=1.0)]
    def beams(f, t, cam):
        for k, x in enumerate((300, 800, 1500)):
            b = np.zeros(f.shape[:2], np.float32); cv2.line(b, (x, 0), (x + 380, H), 1, 30, cv2.LINE_AA); b = cv2.GaussianBlur(b, (0, 0), 16)
            f[..., :3] = np.clip(f[..., :3] + b[..., None] * np.array([1.0, 0.9, 0.7]) * (0.18 + 0.05 * np.sin(t * 3 + k)), 0, 1)
        return f
    labs = [Text(lambda t: '"IT\'S ME THEY WANT."', "#F6E6C8", 520, 180, size=64, t=C("me", 81.3))]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 380, 1.0), (tup + 1.5, W / 2 + 100, H / 2 + 160, 1.0), (t1, W / 2 + 100, H / 2 + 150, 1.05)],
                sp, fx=[FX("dust", n=90, seed=13, col="#F2E0B8")], post=beams, labels=labs, name="stands")


@shot("S13_door", 83.5, ("dissolve", 0.5))
def s13():
    t0, t1 = 83.5, 88.8; w, h = W, H
    bg = room(w, h, 1301, wall="#4A3E30", wall2="#2A2218", floor="#2A2018", panel="#3A2C1E", dark=0.35)
    door = np.zeros((h, w, 4), np.float32); cv2.rectangle(door, (800, 160), (1120, 900), (1.0, 0.97, 0.88, 1), -1)
    door = over(np.zeros_like(door), door); door[..., 3] = cv2.GaussianBlur(door[..., 3], (0, 0), 3)
    th, tout = C("raises", 85.1), C("steps", 86.6)
    sk = silh(CH("sankara_track", 760, view="back", arms="down", seed=13), "#1A1210")
    sku = silh(CH("sankara_track", 760, view="back", arms="up", seed=13), "#1A1210")
    sp = [S(door, W / 2, H / 2, anchor="center"),
          S(sk, 960, 1250, path=[(t0, 960, 1250), (th, 960, 1080)], scale=[(t0, 1.35), (th, 1.0)], swaps=[(th, sku)], t_out=tout + 0.8, outro="fade", dur_out=0.6)]
    def flood(f, t, cam):
        q = float(np.clip((t - tout) / 1.6, 0, 1)) ** 1.5
        return f * (1 - q) + np.array([1.0, 0.97, 0.9]) * q
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2, H / 2 - 20, 1.18)], sp, post=flood, name="door")


@shot("S14_35years", 88.8, ("cut", 0))
def s14():
    t0, t1 = 88.8, 96.0; w, h = W + 500, H
    bg = sets.paper(w, h, 1401)
    clips = []
    for k, (yr, hl) in enumerate([("1987", "COUP IN OUAGADOUGOU"), ("1998", "STILL NO ANSWERS"), ("2014", "THE QUESTION RETURNS"), ("2022", "THE TRIAL")]):
        c = sets.parchment(420, 300, 1410 + k, col="#EEE2C4"); m, _ = pt.text_mask(yr, pt.F_MARKER, 80, pad=4); tp = pt.paint_text(m, "#7A1E1E", 3); over(c, tp, 40, 30)
        m2, _ = pt.text_mask(hl, pt.F_MARKER, 34, pad=4); tp2 = pt.paint_text(m2, "#2A1A12", 3)
        if tp2.shape[1] > 350: tp2 = cv2.resize(tp2, (350, max(1, int(tp2.shape[0] * 350 / tp2.shape[1]))), interpolation=cv2.INTER_AREA)   # whole headline on the card
        over(c, tp2, 40, 150 + (tp2.shape[0] < 40) * 6)
        for j in range(3): cv2.line(c, (40, 215 + j * 24), (380 - j * 50, 215 + j * 24), (0.3, 0.22, 0.14, 1), 3, cv2.LINE_AA)
        clips.append(c)
    tq = C("who", 93.4)
    sp = [S(clips[k], 560 + k * 500, 520 + (k % 2) * 90, anchor="center", t_in=t0 + 0.5 + k * 1.0, intro="drop", dur=0.3, rot=[(t0, (-7, 5, -4, 8)[k])], shadow=0.5)
          for k in range(4)]
    q = ink_text("?", "#8A1E1E", 300, 5)
    sp += [S(q, 1310, 900, anchor="center", t_in=tq, intro="bloom", dur=0.8, p=1.0)]   # below the cards, not over their headlines
    labs = [Text(lambda t: f"{min(35, int((t - t0) * 9))} YEARS", "#3A2418", 1250, 140, size=80, t=t0 + 0.3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 50, H / 2, 1.0), (t1, W / 2 + 420, H / 2, 1.0)], sp, labels=labs, name="35years")


@shot("S15_beside", 96.0, ("bleed", 0.8))
def s15():
    t0, t1 = 96.0, 105.1; w, h = W + 200, H + 60
    bg = room(w, h, 1501, wall="#6A5240", wall2="#3A2C22", floor="#2E241C", panel="#4A3626", dark=0.25)
    sk = CH("sankara", 700, pose="seat", view="3q", arms=["down", "reach"], seed=15, expr="smile")
    cp = CH("compaore", 720, pose="seat", view="3qr", arms=["down", "chest"], seed=16)
    tf = C("friend", 103.6); tb = C("beside", 100.5)
    shadow_cp = silh(cp, "#120C10")
    sp = [A(sk, 760, 1000, amp=1.4, neck=0.35, p=1.0),
          A(shadow_cp, 1250, 1010, amp=0.8, neck=0.35, phase=2.0, t_in=tb - 0.4, intro="fade", dur=1.2, t_out=tf - 0.2, outro="fade", dur_out=0.6),
          A(cp, 1250, 1010, amp=0.8, neck=0.35, phase=2.0, t_in=tf - 0.2, intro="fade", dur=0.8)]
    eyes = FX("glow", at=(1260, 420), col="#FFE8A0", r=60, amt=0.0, t0=99)
    labs = [Tab(kit.tab("HIS BEST FRIEND", "#4A6A3A", "#2A3E22", 54, 16), tf + 0.2, 1350, 200)]
    return Shot(t0, t1, bg, [(t0, W / 2 - 100, H / 2 + 30, 1.12), (tb, W / 2, H / 2 + 30, 1.06), (t1, W / 2 + 120, H / 2 + 30, 1.0)], sp,
                fx=[FX("lantern", at=(560, -60), len=120, r=700, dark=0.45)], labels=labs, name="beside")


# ================================================================== THE BOY FROM YAKO (105 - 204)
@shot("S16_title_yako", 105.1, ("wipe", 0.8))
def s16():
    t0, t1 = 105.1, 107.3; w, h = W + 500, H + 60
    bg = sahel(w, h, 1601, stops=[(0, "#E8A050"), (0.5, "#F6CE8A"), (1, "#F8E0B0")], y=760, sun=(1600, 520, 90, "#FFF4D8"))
    baob = ISO("single huge baobab tree with a thick trunk, West African savanna", 900, 400, 1.0)
    title = Title(["THE BOY", "FROM YAKO"], "#7A2A1E", t0 + 0.15, 1000, 330, size=120, scales=[0.8, 1.15], seed=72)
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2 + 30, 1.0), (t1, W / 2 + 300, H / 2 + 30, 1.0)], [S(baob, 1950, 900, p=1.1, sway=0.3)],
                labels=[title], fx=[FX("birds", y=300, count=6, seed=16)], name="title_yako")


@shot("S17_map_birth", 107.3, ("bleed", 0.8))
def s17():
    t0, t1 = 107.3, 119.7; w, h = W + 300, H + 300
    bg = sets.parchment(w, h, 1701, col="#E8D8B0")
    xy = africa_xy(w, h, lon0=-1.5, lat0=12.6, ppd=150)
    P_ = lambda pts: [xy(*p) for p in pts]
    mapimg = bg.copy(); mapimg = paint_poly(mapimg, P_(MALI), "#D8C090", 1702, alpha=0.6); mapimg = paint_poly(mapimg, P_(BURKINA), "#C8A060", 1703)
    bf = np.zeros((h, w, 4), np.float32); bf = paint_poly(bf, P_(BURKINA), "#C8522E", 1704, alpha=0.8)
    yx, yy = xy(*YAKO); ox, oy = xy(*OUAGA)
    pin = ISO("small red map pin", 90, 410, 0.6)
    hut = ISO("small round mud hut with a conical straw roof", 150, 411, 1.0)
    tc = C("colony", 116.8)
    sp = [S(bf, w / 2, h / 2, anchor="center", t_in=tc - 0.3, intro="bloom", dur=1.2, alpha=0.55),
          S(pin, yx, yy, t_in=C("Yakko", 112.9) - 0.2, intro="drop", dur=0.3), S(hut, yx - 110, yy + 20, t_in=C("small", 114.1), intro="pop", dur=0.4)]
    labs = [Tab(kit.tab("21 DECEMBER 1949", "#E04A9C", "#7A3B9E", 56, 17), C("21st", 109.6), 120, 90),
            Tab(kit.tab("YAKO", "#E8862F", "#9E4A1C", 56, 18), C("Yakko", 112.9), yx + 60, yy - 140, world=True),
            Tab(kit.tab("UPPER VOLTA", "#4A6A3A", "#2A3E22", 56, 19, sub="FRENCH COLONY"), tc, ox - 80, oy + 160, world=True),
            Tab(kit.tab("MALI", "#8A7A5A", "#5A4A30", 44, 20), C("colony", 116.8) + 0.6, xy(-4.5, 16.5)[0], xy(-4.5, 16.5)[1], world=True)]
    return Shot(t0, t1, [(mapimg, 1.0)], [(t0, yx + 200, yy + 80, 1.35), (C("colony", 116.8), w / 2, h / 2, 1.0), (t1, w / 2 + 20, h / 2, 0.97)], sp,
                labels=labs, name="map_birth")


@shot("S18_millet", 119.7, ("bleed", 0.8))
def s18():
    t0, t1 = 119.7, 129.7; w, h = W + 800, H + 60
    bg = sahel(w, h, 1801, stops=[(0, "#D8A060"), (0.5, "#F0C888"), (1, "#F6DCA8")], y=640, col=("#C8984E", "#8E6430", "#E8BC74"), sun=(2200, 260, 80, "#FFF8E0"))
    field = ISO("rows of tall millet stalks, dry season, side view", 360, 420, 3.6)
    farm = [CH("farmer", 640, view="3q", arms=["down", "up"], seed=180), CH("farmer_w", 600, view="3qr", arms=["down", "reach"], seed=181)]
    hoe = ISO("simple wooden hoe with an iron blade", 300, 421, 0.4)
    ts = C("Sahara", 127.0)
    dune = np.zeros((h, w, 4), np.float32); m = warp(poly_mask(h, w, [(-60, 300), (w * 0.4, 520), (w * 0.65, 600), (w + 60, 560), (w + 60, 760), (-60, 760)]), 30, 120, 7)
    dune = over(dune, wash(m, "#E8C07A", 1802, var=0.2, edge=0.5))
    sp = [S(field, 900, 820, p=0.95), S(field, 2100, 830, p=0.95, flip=True),
          A(farm[0], 700, 960, amp=1.4), S(hoe, 830, 760, rot=[(t0 + k * 0.8, (35 if k % 2 else -10)) for k in range(14)], pivot=(0.5, 0.0), anchor="top"),
          A(farm[1], 1700, 960, amp=1.2, phase=1), S(dune, w / 2, h, t_in=ts - 1.0, intro="wipe", dur=3.0, path=[(ts - 1, w / 2, h - 300), (t1, w / 2, h - 120)], p=0.9)]
    labs = [Tab(kit.tab("ONE OF THE POOREST PLACES ON EARTH", "#8A2A1E", "#5A1A12", 48, 21), C("poorest", 121.0), 140, 90),
            Tab(kit.tab("SAHARA", "#C8902E", "#8A5A1A", 52, 22), ts, 2050, 330, world=True)]
    fx = [FX("dust", seed=18, n=160, col="#F2D8A0", t0=ts - 0.5), FX("birds", y=240, count=3, seed=18)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 700, H / 2 + 40, 1.0)], sp, fx=fx, labels=labs, name="millet")


@shot("S19_read", 129.7, ("bleed", 0.6))
def s19():
    t0, t1 = 129.7, 133.0; w, h = W + 200, H + 200
    bg = sahel(w, h, 1901, stops=[(0, "#E09A68"), (0.5, "#F2C898"), (1, "#F6DCB0")], y=820, col=("#B87848", "#84522C", "#D89A64"), clouds=2)
    kid = CH("thomas_child", 900, view="3q", arms=["carry", "down"], seed=190)
    slate = np.zeros((230, 320, 4), np.float32); cv2.rectangle(slate, (0, 0), (319, 229), col4("#8A5A30"), -1); cv2.rectangle(slate, (18, 18), (301, 211), col4("#22262A"), -1)
    lt = ink_text("A B C", "#F6F2E8", 54, 6)
    def fade_letters(rgba, t):
        o = rgba.copy(); q = np.clip((t - t0 - 1.0) / 1.6, 0, 1); o[..., 3] *= 1 - q; return o
    sp = [A(kid, 900, 1220, amp=1.2), S(slate, 1050, 860, anchor="center", rot=[(t0, -6)]),
          S(lt, 1050, 860, anchor="center", fx=fade_letters, rot=[(t0, -6)])]
    fx = [FX("dust", seed=19, n=60, col="#F6F2E8", t0=t0 + 1.0, t1=t0 + 3.0)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 80, H / 2 + 120, 1.05), (t1, W / 2 + 80, H / 2 + 100, 1.12)], sp, fx=fx, name="read")


@shot("S20_paris", 133.0, ("smoke", 0.7))
def s20():
    t0, t1 = 133.0, 141.6; w, h = W + 300, H + 200
    bg = mottled(h, w, [(0, "#1E3A2E"), (1, "#2E5240")], ["#24443A", "#355E4A", "#1A3226"], 2001)   # green leather blotter: a Paris ministry, not the Ouagadougou table
    docs = []
    for k, nm in enumerate(("TAXES", "BORDERS", "SCHOOLS", "ARMY")):
        c = sets.parchment(330, 420, 2010 + k, col="#EEE2C4"); tp = ink_text(nm, "#2A1A12", 46, k); over(c, tp, (330 - tp.shape[1]) // 2, 40)
        for j in range(6): cv2.line(c, (40, 140 + j * 36), (290 - (j % 2) * 60, 140 + j * 36), (0.3, 0.22, 0.14, 1), 3, cv2.LINE_AA)
        docs.append(c)
    stamp = ISO("old wooden rubber stamp with a brass handle, side view", 300, 440, 0.6)
    ink = np.zeros((150, 260, 4), np.float32); m, _ = pt.text_mask("PARIS", pt.F_MARKER, 60, pad=4); tp = pt.paint_text(m, "#B8282A", 4)
    cv2.ellipse(ink, (130, 75), (124, 68), 0, 0, 360, col4("#B8282A"), 6, cv2.LINE_AA); over(ink, tp, (260 - tp.shape[1]) // 2, (150 - tp.shape[0]) // 2)
    words = [("taxes", 135.0), ("borders", 136.0), ("schools", 137.0), ("army", 138.4)]
    sp = []
    for k, (wd, nt) in enumerate(words):
        ts = C(wd, nt); x = 420 + k * 470
        sp += [S(docs[k], x, 640, anchor="center", t_in=ts - 0.4, intro="drop", dur=0.3, rot=[(t0, (-5, 4, -3, 6)[k])], shadow=0.4),
               S(ink, x, 760, anchor="center", t_in=C("Paris", 140.3) + 0.15 * k, intro="pop", dur=0.12, rot=[(t0, -12)], alpha=0.9)]
    tp_ = C("Paris", 140.3)
    sp += [S(stamp, 420, 300, path=[(tp_ - 0.3 + 0.15 * k + d, 420 + k * 470, 300 + (230 if d == 0.12 else 0)) for k in range(4) for d in (0.0, 0.12)], p=1.1)]
    eif = silh(ISO("Eiffel tower, simple silhouette", 520, 441, 0.45), "#3A2A20")
    sp = [S(eif, 2050, 560, alpha=0.5, p=0.6)] + sp
    labs = [Tab(kit.tab("DECIDED IN PARIS", "#3A4A8A", "#1E2A5A", 54, 23), tp_ + 0.3, 760, 120)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 100, 1.04), (t1, W / 2 + 150, H / 2 + 100, 0.98)], sp, labels=labs, name="paris")


@shot("S21_parents", 141.6, ("bleed", 0.8))
def s21():
    t0, t1 = 141.6, 148.3; w, h = W + 400, H + 100
    bg = sahel(w, h, 2101, stops=[(0, "#88B0CC"), (0.5, "#E8DCC0"), (1, "#F2E2B8")], y=780)
    church = ISO("small mud-brick village church with a wooden cross on top, West Africa, front view", 560, 450, 1.3)
    fa = CH("father", 760, view="3qr", arms=["down", "chest"], seed=210)
    mo = CH("mother", 720, view="3q", arms=["reach", "down"], seed=211)
    kid = CH("thomas_child", 470, view="3q", arms="down", seed=212)
    kid2 = CH("thomas_child", 470, view="3qr", arms="down", seed=213)
    tp_ = C("priest", 146.6)
    robe = vignette_card(ISO("black priest's cassock with a white collar hanging on a hanger", 360, 451, 0.7), 420, 380, 2102)
    sp = [S(church, 1650, 820, p=0.9), A(fa, 700, 1020, amp=1.0), A(mo, 1200, 1020, amp=1.2, phase=1.0),
          A(kid, 960, 1030, amp=1.6, swaps=[(tp_ + 0.6, kid2)], phase=2.0),
          S(robe, 1300, 360, anchor="center", t_in=tp_ - 0.4, intro="bloom", dur=0.6, p=1.0)]
    labs = [Tab(kit.tab("DEVOUT CATHOLICS", "#4A6A3A", "#2A3E22", 52, 24), C("Catholics", 143.0), 160, 120)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 60, 1.0), (t1, W / 2 + 230, H / 2 + 60, 1.06)], sp, labels=labs, name="parents")


@shot("S22_soldier_dream", 148.3, ("iris", 0.6))
def s22():
    t0, t1 = 148.3, 155.4; w, h = W + 200, H + 60
    bg = sahel(w, h, 2201, stops=[(0, "#E09048"), (0.5, "#F2C080"), (1, "#F6D8A0")], y=880)
    cu = acting.Closeup("thomas_child", 980, yaw=-0.3, expr="neutral", seed=221, t0=t0, t1=t1, expr2="smile", t2=C("soldier", 151.0), amp=2.0)
    ghost = tint(CH("sankara_cadet", 900, view="front", arms=["down", "raise"], seed=222), "#FFE8C0", 0.45)
    flag = flag_bwr()
    sp = [S(ghost, 1450, 1000, alpha=0.55, t_in=C("soldier", 151.0) - 0.4, intro="bloom", dur=1.0, p=0.8),
          S(flag, 1720, 640, t_in=C("soldier", 151.0), intro="pop", dur=0.4, sway=2.0, p=0.8, pivot=(0.0, 1.0)), CU(cu, 650, H + 60)]
    labs = [Text(lambda t: "OTHER IDEAS", "#7A2A1E", 1400, 140, size=70, t=C("ideas", 149.5))]
    return Shot(t0, t1, bg, [(t0, W / 2 + 60, H / 2 + 30, 1.06), (t1, W / 2 + 100, H / 2 + 30, 1.0)], sp, labels=labs, name="soldier_dream")


@shot("S23_ladder", 155.4, ("sketch", 0.9))
def s23():
    t0, t1 = 155.4, 165.3; w, h = W + 200, H + 1600
    bg = sets.coast(w, h, [(0, "#4A78B8"), (0.4, "#9AC0DC"), (0.8, "#F0DCB0"), (1, "#E8C890")], 2301, clouds=14, band=(0.05, 0.75),
                    lands=ground(w, h, h - 300, ("#C08A50", "#8A5A30", "#E0AE70"), 9))
    village = ISO("cluster of small round mud huts with straw roofs, West African village", 360, 470, 2.6)
    lad = np.zeros((h - 200, 360, 4), np.float32)
    for x in (40, 320): cv2.line(lad, (x, 0), (x, h - 200), col4("#8A5A30"), 22, cv2.LINE_AA)
    for y in range(60, h - 200, 160): cv2.line(lad, (40, y), (320, y), col4("#A06A38"), 16, cv2.LINE_AA)
    icons = [(ISO("clay bowl full of steaming millet porridge", 200, 471, 1.2), C("feeds", 161.3)),
             (ISO("open school book with a pencil", 200, 472, 1.3), C("educates", 162.6)),
             (ISO("small propeller airplane 1960s, side view", 200, 473, 2.0), C("abroad", 164.0))]
    climber = CH("sankara_cadet", 420, view="back", arms="up", seed=230)
    yb = h - 300
    tl = C("ladders", 159.0)
    sp = [S(village, 700, yb + 40, p=0.95), S(lad, 1150, yb, t_in=tl - 0.6, intro="wipe", dur=1.6, pivot=(0.5, 1.0)),
          S(climber, 1150, yb, path=[(tl, 1150, yb + 100), (t1, 1150, yb - 1900)], bob=(8, 2.2), p=1.0)]
    sp += [S(im, 1500 if k % 2 == 0 else 800, yb - 600 - k * 520, anchor="center", t_in=ti, intro="pop", dur=0.4) for k, (im, ti) in enumerate(icons)]
    labs = [Tab(kit.tab("FEEDS YOU", "#E8862F", "#9E4A1C", 46, 25), icons[0][1], 1500, yb - 820, world=True),
            Tab(kit.tab("EDUCATES YOU", "#4A6A3A", "#2A3E22", 46, 26), icons[1][1], 500, yb - 1340, world=True),
            Tab(kit.tab("SENDS YOU ABROAD", "#3A4A8A", "#1E2A5A", 46, 27), icons[2][1], 1350, yb - 1860, world=True)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, yb - 300, 1.0), (tl, W / 2 + 100, yb - 400, 1.0), (t1, W / 2 + 100, yb - 1600, 1.0)], sp, labels=labs, name="ladder")


@shot("S24_route", 165.3, ("bleed", 0.8))
def s24():
    t0, t1 = 165.3, 173.2; w, h = W + 400, H + 400
    xy = africa_xy(w, h, lon0=18, lat0=-2, ppd=24)
    P_ = lambda pts: [xy(*p) for p in pts]
    img = np.dstack([pt.gradient_v(h, w, [(0, "#6AA8C8"), (1, "#3A7AA0")]), np.ones((h, w), np.float32)])
    kit.strokes(img, np.ones((h, w), np.float32), ["#5A98B8", "#7AB8D0", "#4A88A8"], 2600, (40, 120), (4, 9), 0, 10, 0.25, 2401)
    img = paint_poly(img, P_(AFRICA), "#D8B070", 2402); img = paint_poly(img, P_(MADAGASCAR), "#C89A58", 2403)
    img = paint_poly(img, P_(BURKINA), "#C8522E", 2404, alpha=0.8)
    a, b = xy(-1.5, 12.4), xy(47.0, -19.9)
    pts = [(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q - 260 * np.sin(np.pi * q)) for q in np.linspace(0, 1, 60)]
    line = np.zeros((h, w, 4), np.float32); line = route(line, pts, "#7A1E1E")
    plane = ISO("small propeller airplane 1960s, top view", 120, 480, 1.4)
    tm = C("Madagascar", 171.5)
    sp = [S(line, w / 2, h / 2, anchor="center", fx=reveal_mask_fx(pts, t0 + 0.8, tm + 0.3)),
          S(plane, a[0], a[1], anchor="center", path=[(t0 + 0.8 + (tm - t0 - 0.5) * q, x, y) for q, (x, y) in zip(np.linspace(0, 1, 12), pts[::5][:12])], rot=[(t0, 60)])]
    labs = [Tab(kit.tab("UPPER VOLTA", "#4A6A3A", "#2A3E22", 46, 28), t0 + 0.4, a[0] - 120, a[1] - 120, world=True),
            Tab(kit.tab("MADAGASCAR", "#E8862F", "#9E4A1C", 52, 29, sub="MILITARY ACADEMY"), tm, b[0] - 360, b[1] + 60, world=True)]
    keep = lambda t, x, y, z: (t, float(np.clip(x, W / 2 / z + 4, w - W / 2 / z - 4)), float(np.clip(y, H / 2 / z + 4, h - H / 2 / z - 4)), z)   # view stays on the painting
    return Shot(t0, t1, [(img, 1.0)], [keep(t0, a[0] + 150, a[1] + 80, 1.2), keep(tm, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0.92), keep(t1, b[0] - 300, b[1] - 100, 1.0)],
                sp, labels=labs, name="route")


@shot("S25_protests", 173.2, ("bleed", 0.7))
def s25():
    t0, t1 = 173.2, 180.2; w, h = W + 900, H + 60
    bg = sets.coast(w, h, [(0, "#8AA8C8"), (0.5, "#E0D8C8"), (1, "#E8DCC4")], 2501, clouds=5,
                    lands=ground(w, h, 860, ("#8A7A6A", "#5A4E44", "#A8988A"), 10))
    town = ISO("street of colonial two-storey buildings with balconies and red tile roofs, Madagascar 1970s, side view", 480, 490, 3.4)
    crowd = [CH("student", 520, view=v, arms=a, seed=250 + k, stride=0.4) for k, (v, a) in enumerate([("3q", ["down", "raise"]), ("3qr", ["raise", "down"]),
                                                                                                   ("3q", ["down", "up"]), ("side", ["down", "raise"])])]
    banner = ISO("long cloth protest banner held on two poles, blank, side view", 220, 491, 3.0)
    sp = [S(town, 1300, 780, p=0.85), S(town, 2900, 790, p=0.85, flip=True)]
    for k in range(10):
        im = crowd[k % 4]; x0 = 500 - k * 260
        sp.append(S(im, x0, 960 + (k % 3) * 18, path=[(t0, x0, 960 + (k % 3) * 18), (t1, x0 + 1300, 960 + (k % 3) * 18)], bob=(6, 2.2), seed=k, p=0.97,
                    fx=acting.Puppet(im, amp=2.5, period=1.6, phase=k)))
    sp.append(S(banner, -600, 700, path=[(t0, -600, 700), (t1, 900, 700)], p=0.97, sway=1.5))
    cad = silh(CH("sankara_cadet", 1250, view="back", arms="down", seed=255), "#1E1A24")
    sp.append(A(cad, 1800, 1400, amp=1.0, p=1.35))
    labs = [Tab(kit.tab("1972", "#E04A9C", "#7A3B9E", 58, 30), C("streets", 177.0), 140, 90),
            Tab(kit.tab("THE GOVERNMENT FALLS", "#8A2A1E", "#5A1A12", 48, 31), C("government", 178.8), 800, 200)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 300, H / 2 + 30, 1.0), (t1, W / 2 + 600, H / 2 + 30, 1.03)], sp, labels=labs,
                fx=[FX("dust", seed=25, n=70, col="#E8DCC4")], name="protests")


@shot("S26_reads", 180.2, ("smoke", 0.8))
def s26():
    t0, t1 = 180.2, 188.8; w, h = W + 200, H + 60
    bg = room(w, h, 2601, wall="#3A3446", wall2="#22202E", floor="#2A2420", panel="#3A3028", dark=0.2)
    cad = CH("sankara_cadet", 640, pose="seat", view="3q", arms=["carry", "carry"], seed=260)
    book = ISO("open thick book, pages glowing, three-quarter view", 200, 500, 1.5)
    lamp = ISO("old brass oil lamp, lit", 220, 501, 0.6)
    tm, tr, tq = C("Marx", 180.9), C("revolutions", 183.4), C("dangerous", 186.4)
    sym = [(ISO("raised fist, simple flat drawing", 150, 502, 0.8), tr), (ISO("broken iron chain, simple flat drawing", 150, 503, 1.6), tr + 0.6),
           (ISO("small waving flag with a star, simple flat drawing", 150, 504, 1.0), tr + 1.2)]
    sp = [S(lamp, 560, 820, p=1.0), A(cad, 1000, 1000, amp=1.2, neck=0.35), S(book, 1060, 830, anchor="center")]
    sp += [S(tint(im, "#FFE8B0", 0.35), 1250, 780, anchor="center", t_in=ti, path=[(ti, 1250, 780), (ti + 3, 1350 + k * 260, 260)], intro="fade", dur=0.5,
             alpha=0.85, t_out=ti + 3.2, outro="smoke", dur_out=0.8) for k, (im, ti) in enumerate(sym)]
    labs = [Text(lambda t: "MARX", "#E8D8B0", 1500, 300, size=80, t=tm), Text(lambda t: "?", "#E8862F", 1500, 520, size=180, t=tq)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 60, H / 2 + 30, 1.0), (t1, W / 2 + 60, H / 2, 1.1)], sp,
                fx=[FX("lantern", at=(560, 640), r=640, dark=0.4), FX("embers", n=30, seed=26, col="#FFD890")], labels=labs, name="reads")


@shot("S27_permission", 188.8, ("iris", 0.6))
def s27():
    t0, t1 = 188.8, 194.1; w, h = W + 100, H + 60
    bg = mottled(h, w, [(0, "#1A1626"), (0.6, "#3A2A2E"), (1, "#6A3A2A")], ["#2A2232", "#4A3238", "#5A3A30"], 2701)
    cu = acting.Closeup("sankara_cadet", 1000, yaw=-0.25, expr="neutral", seed=271, t0=t0, t1=t1, expr2="stern", t2=C("permission", 192.5), amp=1.0,
                        rim_col="#FFC080")
    stamp = ink_text("PERMISSION?", "#B8282A", 70, 9)
    sp = [CU(cu, 640, H + 60), S(stamp, 1450, 520, anchor="center", t_in=C("permission", 192.5) - 0.3, intro="pop", dur=0.2, rot=[(t0, -10)])]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2 + 30, 1.0), (t1, W / 2 - 40, H / 2 + 30, 1.08)], sp, fx=[FX("glow", at=(300, 700), col="#FFB060", r=500, amt=0.3)],
                name="permission")


@shot("S28_choices", 194.1, ("bleed", 0.9))
def s28():
    t0, t1 = 194.1, 204.2; w, h = W + 700, H + 60
    bg = sahel(w, h, 2801, stops=[(0, "#141A3A"), (0.55, "#3A3A6A"), (1, "#6A5A7A")], y=600, col=("#8A6A58", "#5A4438", "#A88A74"), clouds=3)
    rng = np.random.default_rng(28); prints = []
    foot = np.zeros((44, 26, 4), np.float32); cv2.ellipse(foot, (13, 26), (9, 15), 0, 0, 360, (0.2, 0.14, 0.12, 0.8), -1, cv2.LINE_AA)
    cv2.circle(foot, (13, 8), 7, (0.2, 0.14, 0.12, 0.8), -1, cv2.LINE_AA)
    for k in range(18):
        q = k / 17
        for br, dx in ((0, -1), (1, 1)):
            x = 700 + q * 1400 * (0.6 + 0.3 * br) + dx * q * 500; y = 1040 - q * 380 + (k % 2) * 14
            prints.append(S(foot, x, y, anchor="center", t_in=t0 + 0.5 + k * 0.32, intro="fade", dur=0.3, rot=[(t0, -60 - 25 * dx * q)], s=1 - 0.5 * q))
    eyes = ISO("pair of glowing watching eyes in the darkness", 120, 510, 2.2)
    labs = [Text(lambda t: "CHOICES", "#E8D8B0", 1200, 200, size=100, t=C("choices", 198.5))]
    sp = prints + [S(eyes, 2000, 420, anchor="center", t_in=C("nobody", 201.9), intro="fade", dur=0.8, alpha=0.8, p=0.7)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 60, 1.0), (t1, W / 2 + 600, H / 2 + 30, 1.0)], sp, fx=[FX("sparkle", n=90, seed=28, col="#F6F2E8")],
                labels=labs, name="choices")


# ================================================================== A SOLDIER WITH A GUITAR (204 - 279)
@shot("S29_guitar", 204.2, ("wipe", 0.8))
def s29():
    t0, t1 = 204.2, 214.8; w, h = W + 300, H + 60
    bg = room(w, h, 2901, wall="#5A2A3A", wall2="#2A1220", floor="#2A1A14", panel="#4A2A20", dark=0.1)
    title = Title(["A SOLDIER", "WITH A GUITAR"], "#F2C04A", t0 + 0.2, 960, 280, size=110, scales=[0.85, 1.1], seed=73, t_out=t0 + 3.4)
    stiff = CH("sankara", 860, view="front", arms="down", seed=290)
    gt = CH("sankara_guitar", 860, view="3q", arms=["carry", "carry"], seed=291, expr="grin", extra=", playing an acoustic guitar")
    band = [CH("aide", 640, view="3qr", arms=["carry", "carry"], seed=292, extra=", playing a saxophone"),
            CH("farmer", 600, pose="seat", view="3q", arms=["knees", "knees"], seed=293, extra=", playing a drum")]
    ts = C("stiff", 209.0); tg = C("guitar", 213.0)
    strum = acting.Puppet(gt, amp=3.0, period=0.9)
    sp = [S(tint(stiff, "#B8B0A0", 0.5), 960, 1040, t_in=ts - 0.5, intro="fade", dur=0.4, t_out=C("imagine", 211.0), outro="smoke", dur_out=0.8),
          S(gt, 960, 1040, fx=strum, t_in=C("imagine", 211.0) + 0.3, intro="bloom", dur=0.8),
          A(band[0], 1500, 1040, amp=2.0, period=1.1, t_in=tg - 0.5, intro="rise", dur=0.5, p=0.95),
          A(band[1], 420, 1040, amp=2.0, period=0.8, neck=0.35, t_in=tg - 0.3, intro="rise", dur=0.5, p=0.95)]
    notes = FX("sparkle", n=60, seed=29, col="#F2C04A", t0=tg - 0.5)
    spot = FX("glow", at=(960, 520), col="#FFD890", r=520, amt=0.35, t0=C("imagine", 211.0))
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 30, 1.0), (t1, W / 2 + 150, H / 2 + 30, 1.06)], sp, fx=[spot, notes], labels=[title], name="guitar")


@shot("S30_motorbike", 214.8, ("bleed", 0.6))
def s30():
    t0, t1 = 214.8, 222.8; w, h = W + 3000, H + 60
    bg = sets.coast(w, h, [(0, "#5A8AC0"), (0.55, "#E8B0A0"), (1, "#F4D0A8")], 3001, clouds=6, cloud_col="#F6E0E0", under="#B8889A", lands=ground(w, h, 820, ("#A8603A", "#784022", "#C8805A"), 11))
    city = [ISO("row of low ochre concrete buildings with shop signs and flat roofs, West African city 1970s, side view", 340, 520 + k, 3.4) for k in range(3)]
    moto = ISO("old 1970s motorcycle, no rider, side view", 300, 523, 1.8)
    rider = CH("sankara_guitar", 470, pose="seat", view="side", arms=["reach", "reach"], seed=304, expr="grin")
    bike = np.zeros((560, 640, 4), np.float32); over(bike, cv2.resize(moto, (560, int(moto.shape[0] * 560 / moto.shape[1]))), 40, 560 - int(moto.shape[0] * 560 / moto.shape[1]))
    over(bike, rider, 320 - rider.shape[1] // 2 - 20, max(0, 560 - int(moto.shape[0] * 560 / moto.shape[1]) * 0.55 - rider.shape[0] + 40).__int__())
    friends = [CH("farmer_w", 520, view="3q", arms=["down", "face"], seed=301, expr="grin"), CH("aide", 540, view="3qr", arms=["hip", "down"], seed=302, expr="grin")]
    sp = [S(city[k % 3], 700 + k * 1250, 800, p=0.8 + 0.05 * (k % 2)) for k in range(4)]
    tf = C("funny", 218.3)
    sp += [S(bike, 0, 980, path=[(t0, 0, 980), (tf, 2300, 980), (t1, 3400, 980)], bob=(4, 6), p=1.0),
           A(friends[0], 2600, 990, amp=2.5, period=1.2), A(friends[1], 3000, 990, amp=2.5, period=1.4, phase=1)]
    cu = acting.Closeup("sankara_guitar", 760, yaw=-0.45, expr="grin", seed=303, t0=t0, t1=t1, amp=2.5, period=2.0)
    sp += [CU(cu, 3500, 1000, t_in=C("impossible", 220.6) - 0.3, intro="pop", dur=0.4, p=1.0)]
    labs = [Tab(kit.tab("FUNNY · FAST-TALKING", "#E8862F", "#9E4A1C", 46, 32), tf, 2700, 300, world=True)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 30, 1.0), (tf, W / 2 + 2100, H / 2 + 30, 1.0), (t1, W / 2 + 2750, H / 2 + 30, 1.05)], sp,
                fx=[FX("dust", seed=30, n=110, col="#E8C898")], labels=labs, name="motorbike")


@shot("S31_mali", 222.8, ("sketch", 0.8))
def s31():
    t0, t1 = 222.8, 228.9; w, h = W + 300, H + 300
    bg = mottled(h, w, [(0, "#2A3226"), (1, "#3A4232")], ["#30382A", "#424A36", "#262C20"], 3101)   # army war-room board
    xy = africa_xy(w, h, lon0=-2.5, lat0=14.3, ppd=140)
    P_ = lambda pts: [xy(*p) for p in pts]
    img = paint_poly(bg.copy(), P_(MALI), "#8A8A5A", 3102, line="#C8302C"); img = paint_poly(img, P_(BURKINA), "#6E7A4A", 3103, line="#E8E0C8")
    bx = [xy(-1.2 + k * 0.5, 14.8 - 0.1 * k) for k in range(5)]
    fl = [S(ISO("small orange explosion flash, cartoon", 120, 530 + k % 2, 1.0), x, y, anchor="center", t_in=C("war", 226.5) + 0.3 * k, intro="pop", dur=0.2,
            t_out=C("war", 226.5) + 0.3 * k + 1.2, outro="smoke", dur_out=0.6) for k, (x, y) in enumerate(bx)]
    labs = [Tab(kit.tab("1974", "#E04A9C", "#7A3B9E", 58, 33), C("1974", 223.6), 140, 90),
            Tab(kit.tab("MALI", "#8A7A5A", "#5A4A30", 52, 34), C("Mali", 227.6), *xy(-4.0, 17.0), world=True),
            Tab(kit.tab("UPPER VOLTA", "#4A6A3A", "#2A3E22", 50, 35), C("border", 225.6), *xy(-1.5, 12.0), world=True)]
    return Shot(t0, t1, [(img, 1.0)], [(t0, w / 2, h / 2, 0.95), (t1, xy(-1.5, 14.6)[0], xy(-1.5, 14.6)[1], 1.06)], fl, labels=labs, name="mali")


@shot("S32_hero", 228.9, ("bleed", 0.6))
def s32():
    t0, t1 = 228.9, 232.6; w, h = W + 400, H + 200
    bg = sahel(w, h, 3201, stops=SAHEL_DAY, y=900)
    sk = CH("sankara", 900, view="front", arms=["down", "raise"], seed=320, expr="grin")
    crowd = [silh(CH(n, 900, view="back", arms=a, seed=321 + k), "#3A2418") for k, (n, a) in enumerate([("farmer", "up"), ("farmer_w", ["down", "raise"]), ("aide", "up")])]
    sp = [A(sk, 1150, 1100, amp=2.0, p=1.0)] + [A(im, 400 + k * 700, 1450, amp=3, period=1.3, phase=k, p=1.35) for k, im in enumerate(crowd)]
    labs = [Tab(kit.tab("A NATIONAL HERO", "#E8862F", "#9E4A1C", 54, 36), C("hero", 231.4) - 0.3, 1180, 220)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 150, 1.08), (t1, W / 2 + 200, H / 2 + 130, 1.0)], sp,
                fx=[FX("sparkle", n=80, seed=32, col="#F6E6A0")], labels=labs, name="hero")


@shot("S33_morocco", 232.6, ("bleed", 0.8))
def s33():
    t0, t1 = 232.6, 243.4; w, h = W + 400, H + 1300
    bg = sets.coast(w, h, [(0, "#B8582E"), (0.5, "#E89060"), (0.8, "#F2C08A"), (1, "#E8A868")], 3301, clouds=9, band=(0.05, 0.6),
                    lands=ground(w, h, h - 330, ("#D89A58", "#A86A34", "#F0B878"), 12))
    chute = ISO("paratrooper hanging under an open olive parachute, cartoon", 360, 540, 0.8)
    sp = [S(chute, 900 + k * 380, 200, path=[(t0, 900 + k * 380, 300 + k * 90), (t0 + 6, 1000 + k * 380, h - 600)], sway=3, seed=k, p=0.9 + 0.05 * k) for k in range(4)]   # top-left kept clear for the MOROCCO tab
    sk = CH("sankara", 760, view="3qr", arms=["down", "reach"], seed=330)
    cp = CH("compaore", 780, view="3q", arms=["down", "down"], seed=331)
    tm = C("meets", 236.8); tq = C("quieter", 239.4)
    yb = h - 300
    sp += [A(sk, 900, yb, amp=1.4, t_in=tm - 0.6, intro="fade", dur=0.5),
           A(cp, 1500, yb, amp=0.6, period=7, t_in=tm, intro="fade", dur=0.6, keys=[(tq, 0), (tq + 0.2, -4), (C("calculating", 242.0), -4), (C("calculating", 242.0) + 0.2, 2)])]
    shade = FX("grade", keys=[(t0, "#1E2A3A", 0.0), (tq, "#1E2A3A", 0.0), (t1, "#1E2A3A", 0.3)])
    labs = [Tab(kit.tab("MOROCCO", "#E8862F", "#9E4A1C", 54, 37, sub="PARATROOPER TRAINING"), C("Morocco", 235.3), 140, 120),
            Tab(kit.tab("QUIETER", "#4A6A3A", "#2A3E22", 44, 38), tq, 1700, yb - 980, world=True),
            Tab(kit.tab("MORE CAREFUL", "#4A6A3A", "#2A3E22", 44, 39), C("careful", 240.6), 1700, yb - 880, world=True),
            Tab(kit.tab("MORE CALCULATING", "#4A6A3A", "#2A3E22", 44, 40), C("calculating", 241.7), 1700, yb - 780, world=True)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 100, 1.0), (tm - 0.5, W / 2 + 200, yb - 420, 1.0), (t1, W / 2 + 350, yb - 400, 1.06)], sp,
                fx=[shade], labels=labs, name="morocco")


@shot("S34_compaore", 243.4, ("iris", 0.6))
def s34():
    t0, t1 = 243.4, 246.1; w, h = W + 100, H + 60
    bg = mottled(h, w, [(0, "#22303A"), (0.6, "#3A4A3E"), (1, "#5A5A40")], ["#2A3A3A", "#4A5A48", "#3A4A3A"], 3401)
    cu = acting.Closeup("compaore", 1000, yaw=0.35, expr="neutral", seed=341, t0=t0, t1=t1, amp=0.7, period=8, rim_col="#C8E0B0")
    labs = [Tab(kit.tab("BLAISE COMPAORÉ", "#4A6A3A", "#2A3E22", 60, 41), C("Blaise", 244.5) - 0.2, 1120, 330)]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2 + 30, 1.08), (t1, W / 2 + 30, H / 2 + 30, 1.0)], [CU(cu, 760, H + 60)], labels=labs, name="compaore")


@shot("S35_nights", 246.1, ("bleed", 0.8))
def s35():
    t0, t1 = 246.1, 256.6; w, h = W + 400, H + 60
    bg = sets.coast(w, h, NIGHT, 3501, moon=(1700, 220, 50), stars=160, clouds=2, cloud_col="#4A4A6A", lands=ground(w, h, 780, ("#3A2E2A", "#221A18", "#4A3A32"), 13))
    sk = CH("sankara", 620, pose="seat", view="3qr", arms=["reach", "down"], seed=350, expr="smile")
    cp = CH("compaore", 640, pose="seat", view="3q", arms=["down", "carry"], seed=351)
    book = ISO("closed hardback book, side view", 120, 550, 1.4)
    tb = C("books", 250.0); tc = C("country", 255.3)
    dream = vignette_card(ISO("West African village with a new school, a water well and young trees, cheerful, flat illustration", 400, 551, 1.6), 620, 420, 3502)
    sp = [A(sk, 900, 1000, amp=1.6, neck=0.35, keys=[(tb, 0), (tb + 0.3, -4)]), A(cp, 1350, 1000, amp=0.9, neck=0.35, phase=2),
          S(book, 1250, 800, anchor="center", t_in=tb - 0.2, path=[(tb - 0.2, 1250, 800), (tb + 0.8, 1050, 760)], rot=[(tb, 0), (tb + 0.8, -25)]),
          S(dream, 1150, 360, anchor="center", t_in=C("talking", 252.6), intro="bloom", dur=1.2, alpha=0.95, p=0.6)]
    fire = FX("glow", at=(1130, 930), col="#FF9A40", r=360, amt=0.5)
    labs = [Tab(kit.tab("INSEPARABLE", "#E8862F", "#9E4A1C", 52, 42), C("inseparable", 247.6), 160, 120)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 60, 1.06), (t1, W / 2 + 200, H / 2 + 0, 1.0)], sp,
                fx=[fire, FX("embers", n=40, seed=35, col="#FFB060")], labels=labs, name="nights")


@shot("S36_voice_shadow", 256.6, ("wipe", 0.8))
def s36():
    t0, t1 = 256.6, 264.3; w, h = W + 300, H + 200
    bg = sets.coast(w, h, [(0, "#F0B860"), (0.6, "#F6D8A0"), (1, "#F2E0B8")], 3601, clouds=3, lands=ground(w, h, 980, ("#C89A60", "#9A7040", "#E8BC80"), 14))
    sk = CH("sankara", 1000, view="front", arms=["down", "point"], seed=360, expr="grin")
    cp = CH("compaore", 900, view="3q", arms=["down", "chest"], seed=361)
    ts = C("strategist", 261.5)
    dark = np.zeros((h, 900, 4), np.float32); dark[..., :3] = hexc("#141018"); dark[..., 3] = np.clip(np.linspace(0, 1.4, 900)[None, :], 0, 0.85)
    sp = [S(dark, 1950, h, p=0.95, t_in=ts - 1.0, intro="fade", dur=1.0), A(tint(cp, "#2A2030", 0.45), 1780, 1080, amp=0.5, period=8, p=0.96),
          A(sk, 900, 1180, amp=2.2, period=3.0, p=1.0)]
    labs = [Tab(kit.tab("THE VOICE", "#E8862F", "#9E4A1C", 54, 43), C("voice", 258.0), 560, 220),
            Tab(kit.tab("THE DREAMER", "#E04A9C", "#7A3B9E", 50, 44), C("dreamer", 259.0), 560, 330),
            Tab(kit.tab("THE STRATEGIST", "#4A6A3A", "#2A3E22", 50, 45), ts, 1500, 220)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 50, H / 2 + 150, 1.04), (ts - 0.5, W / 2 + 120, H / 2 + 150, 1.0), (t1, W / 2 + 330, H / 2 + 140, 1.06)], sp,
                fx=[FX("sparkle", n=40, seed=36, col="#FFF2C0", t1=ts)], labels=labs, name="voice_shadow")


@shot("S37_family", 264.3, ("bleed", 0.8))
def s37():
    t0, t1 = 264.3, 271.7; w, h = W + 300, H + 60
    bg = room(w, h, 3701, wall="#E0C898", wall2="#C0A070", floor="#7A5A3A", panel="#9A7448", windows=[(1550, 140, 240, 380)])
    table = ISO("low wooden table with a big shared bowl of rice and sauce, cups, three-quarter view", 260, 560, 2.6)
    sk = CH("sankara", 640, pose="seat", view="3qr", arms=["reach", "down"], seed=370, expr="grin")
    cp = CH("compaore", 660, pose="seat", view="3q", arms=["down", "reach"], seed=371, expr="smile")
    mo = CH("mother", 800, view="3qr", arms=["carry", "carry"], seed=372, expr="smile")
    kid = CH("thomas_child", 420, pose="seat", view="3q", arms="knees", seed=373, extra=", little sister in a yellow dress")
    sp = [A(mo, 1650, 1000, amp=1.4, p=0.95), A(sk, 650, 1010, amp=2.0, neck=0.35, period=1.6), A(cp, 1150, 1010, amp=1.6, neck=0.35, period=1.9, phase=1),
          A(kid, 1450, 1020, amp=2.0, neck=0.35, phase=2), S(table, 950, 1060, p=1.02)]
    labs = [Tab(kit.tab("LIKE BROTHERS", "#E8862F", "#9E4A1C", 52, 46), C("brothers", 265.6), 160, 120)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 80, H / 2 + 30, 1.0), (t1, W / 2 + 250, H / 2 + 30, 1.05)], sp,
                fx=[FX("smoke", at=(950, 860), col="#F2E8D8", size=40, puffs=8, rise=260, speed=0.25)], labels=labs, name="family")


@shot("S38_omen", 271.7, ("smoke", 1.0))
def s38():
    t0, t1 = 271.7, 279.0; w, h = W + 300, H + 120
    bg = sets.coast(w, h, [(0, "#1A0A14"), (0.5, "#6A1A22"), (0.8, "#B8382A"), (1, "#D86A3A")], 3801, clouds=4, cloud_col="#6A2A2E", under="#2A0A14",
                    lands=[(sets.hills(w, 820, 60, 3), "#1E0E12", "#0E0608", "#3A1A1E")])
    a = silh(CH("sankara", 600, view="back", arms=["down", "down"], seed=3), "#0E0608")
    b = silh(CH("compaore", 620, view="back", arms=["down", "down"], seed=4), "#0E0608")
    to = C("order", 276.0); te = C("ends", 276.8)
    shadow = b.copy(); shadow[..., :3] = 0; shadow = cv2.resize(shadow, (int(shadow.shape[1] * 3.4), int(shadow.shape[0] * 0.32))); shadow[..., 3] *= 0.7
    sp = [A(a, 1050, 1000, amp=1.0, p=1.0, t_out=te + 0.6, outro="smoke", dur_out=1.4), A(b, 1380, 1000, amp=0.5, phase=1.2, p=1.0),
          S(shadow, 1380, 1000, anchor="top", pivot=(1.0, 0.0), t_in=to - 0.3, intro="wipe", dur=1.0, p=1.0)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 260, H / 2 + 60, 1.0), (t1, W / 2 + 230, H / 2 + 80, 1.12)], sp,
                fx=[FX("embers", n=60, seed=38, col="#FF7A40")], name="omen")


# ================================================================== THE COUP (279 - 301)
@shot("S39_revolving", 279.0, ("cut", 0))
def s39():
    t0, t1 = 279.0, 290.5; w, h = W + 300, H + 60
    bg = room(w, h, 3901, wall="#B8A888", wall2="#8A7A60", floor="#5A4A3A", panel="#6A5A44", windows=[(250, 120, 200, 420), (1900, 120, 200, 420)])
    title = Title(["THE COUP"], "#8A1E1E", t0 + 0.2, 1150, 230, size=150, seed=74, t_out=t0 + 2.8)
    frame_ = ISO("grand wooden revolving door with brass frame, front view", 900, 570, 0.9)
    gens = [silh(CH("soldier", 620, view=v, arms="down", seed=390 + k, extra=", army general with peaked cap and medals"), c)
            for k, (v, c) in enumerate([("side", "#2A3A2A"), ("3q", "#3A2A2A"), ("side", "#2A2A3A"), ("3qr", "#3A3A2A")])]
    sk = CH("sankara", 640, view="3q", arms=["reach", "down"], seed=395)
    tr = C("revolving", 284.0); tp = C("pulled", 288.0)
    def spin(k):
        def fx(rgba, t):
            ph = (t - tr) * 0.55 + k * 0.25
            sx = np.cos(2 * np.pi * ph); o = rgba.copy()
            ww = max(4, int(abs(sx) * o.shape[1])); o = cv2.resize(o, (ww, o.shape[0])); pad = np.zeros_like(rgba); x0 = (rgba.shape[1] - ww) // 2
            pad[:, x0:x0 + ww] = o; pad[..., 3] *= 0.4 + 0.6 * abs(sx); return pad
        return fx
    sp = [S(frame_, 1150, 1050, p=0.95)]
    sp += [S(g, 1150 + 260 * np.sin(2 * np.pi * k / 4), 1020, t_in=tr - 0.5 + 0.4 * k, intro="fade", dur=0.3, fx=spin(k)) for k, g in enumerate(gens)]
    sp += [A(sk, 450, 1030, amp=1.4, t_in=tp - 0.6, intro="fade", dur=0.4, path=[(tp - 0.6, 450, 1030), (t1, 950, 1030)], rot=[(tp, 0), (tp + 0.6, 6), (t1, 4)])]
    labs = [Tab(kit.tab("1980 · 1982 · 1983", "#E04A9C", "#7A3B9E", 52, 47), C("1980s", 283.6), 140, 90),
            Tab(kit.tab("MILITARY GOVERNMENTS", "#4A6A3A", "#2A3E22", 50, 48), C("military", 285.2), 1400, 980)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 30, 1.0), (t1, W / 2 + 150, H / 2 + 30, 1.06)], sp, labels=[title] + labs, name="revolving")


@shot("S40_minister", 290.5, ("bleed", 0.6))
def s40():
    t0, t1 = 290.5, 294.2; w, h = W + 200, H + 60
    bg = room(w, h, 4001, wall="#C8B890", wall2="#A89870", floor="#5A4430", panel="#7A5A3A", windows=[(1600, 120, 220, 400)])
    desk = unwhite(ISO("large wooden office desk with a black telephone and papers, front view", 420, 581, 2.2))
    plate = ink_text("MINISTER", "#F2E2B8", 52, 11); pl = np.zeros((plate.shape[0] + 30, plate.shape[1] + 60, 4), np.float32); pl[..., :3] = hexc("#2A1E18"); pl[..., 3] = 1
    over(pl, plate, 30, 15)
    sk = CH("sankara", 700, pose="seat", view="front", arms=["down", "chest"], seed=400, expr="smile")
    sp = [A(sk, 1000, 980, amp=1.2, neck=0.35, p=0.98), S(desk, 1000, 1080, p=1.0), S(pl, 1000, 860, anchor="center", t_in=C("minister", 292.9) - 0.2, intro="drop", dur=0.3, p=1.0)]
    labs = [Tab(kit.tab("1981", "#E04A9C", "#7A3B9E", 58, 49), C("1981", 290.9), 140, 90)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 30, 1.06), (t1, W / 2 + 100, H / 2 + 30, 1.0)], sp, labels=labs, name="minister")


@shot("S41_radio", 294.2, ("iris", 0.6))
def s41():
    t0, t1 = 294.2, END + 0.5; w, h = W + 300, H + 60
    bg = room(w, h, 4101, wall="#3A3A46", wall2="#22222E", floor="#2A2420", panel="#3A3028", dark=0.1)
    mic = ISO("big old 1980s radio studio microphone on a stand, side view", 560, 590, 0.6)
    onair = np.zeros((150, 380, 4), np.float32); cv2.rectangle(onair, (0, 0), (379, 149), col4("#3A1010"), -1); cv2.rectangle(onair, (12, 12), (367, 137), col4("#E0302A"), -1)
    _t = ink_text("ON AIR", "#FFF2D8", 74, 12); over(onair, _t, (380 - _t.shape[1]) // 2, (150 - _t.shape[0]) // 2)
    cu = acting.Closeup("sankara", 1000, yaw=-0.45, expr="stern", seed=411, t0=t0, t1=t1, expr2="grin", t2=C("denouncing", 298.4), amp=2.4, period=1.6)
    tr = C("radio", 297.0)
    def waves(f, t, cam):
        if t < tr: return f
        for k in range(5):
            r = ((t - tr) * 380 + k * 240) % 1300
            cv2.circle(f, (1560, 640), int(r), (0.95, 0.75, 0.4), 4, cv2.LINE_AA)
        return f
    sp = [S(onair, 1550, 200, anchor="center", t_in=tr - 0.3, intro="pop", dur=0.2), CU(cu, 760, H + 60), S(mic, 1560, 1120, p=1.05)]
    labs = [Tab(kit.tab("RESIGNS · LIVE ON AIR", "#C0392B", "#7A1E16", 50, 50), C("resigns", 295.6), 80, 60)]   # clear wall, off the mic stand; brighter red
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 30, 1.0), (t1, W / 2 + 100, H / 2 + 30, 1.06)], sp, post=waves, labels=labs, name="radio")


SEQ.sort(key=lambda s: s[1])
