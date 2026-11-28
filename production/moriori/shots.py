"""Shots for 'Moriori' part 1 (0:00-2:09). Each shot: __init__ builds layers once; frame(t) -> float RGB HxWx3 (t = global seconds).
Timings come from the Hindi VO transcript (transcript_hi_0_150.json) via cue()."""
import os, sys, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, pt, toon
import paintchar
from kit import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over, view, comp, ease, ease_io, Layer, shape, ell, spline
sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import faces

_T = json.load(open(os.path.join(HERE, "transcript_hi_0_150.json")))
WORDS = [w for s in _T for w in s["words"]]


def cue(word, near):
    c = [w for w in WORDS if w["w"].strip(".,।?") == word and abs(w["s"] - near) < 3]
    if not c: raise KeyError((word, near))
    return min(c, key=lambda w: abs(w["s"] - near))["s"]


def rgb(a): return a[..., :3] if a.shape[2] == 4 else a


# ================================================================== A. island in the mist (0 - 8.3)
class Island:
    def __init__(self):
        w, h = W + 400, H + 200; s = 11
        img = kit.sky(h, w, [(0, "#7F95A6"), (0.45, "#A9B6BC"), (0.6, "#C9CDC8"), (1, "#C9CDC8")], s, clouds=9, cloud_col="#DDE0DC", under="#8A8FA0", band=(0.05, 0.5))
        img = kit.sea(img, 700, ("#7E9AA0", "#4E7584", "#2E5268"), s + 1, n=2600)
        isl = [(560, 702), (640, 640), (760, 600), (900, 560), (1040, 548), (1180, 566), (1320, 600), (1440, 640), (1560, 690), (1600, 706), (560, 706)]
        img, _ = kit.land(img, isl, "#5E6E62", "#3A4842", "#8A9A84", s + 2, light=(-0.6, -0.6), depth=30, grass=("#6E8058", "#55684A", "#8C9C70"), n=1200)
        cl = [(1310, 610), (1440, 640), (1560, 690), (1600, 706), (1330, 706)]
        img, _ = kit.land(img, cl, "#7A6858", "#4E4038", "#A08A72", s + 3, depth=14, n=300)
        rng = np.random.default_rng(s)
        for _ in range(40):
            x = rng.uniform(620, 1580); y = 704 + rng.uniform(-2, 6); cv2.line(img, (int(x), int(y)), (int(x + rng.uniform(10, 40)), int(y)), (0.92, 0.95, 0.94, 1), 2, cv2.LINE_AA)
        self.bg = img; self.mists = [kit.mist(h, w, s + 5 + k, "#E4E8EA", 0.65 - 0.15 * k) for k in range(2)]
        self.tab = kit.tab("DECEMBER 1835", "#E04A9C", "#7A3B9E", 60, 5)
        self.t_tab = cue("1835", 1) + 2 / 24

    def frame(self, t):
        z = 1.0 + 0.06 * ease_io(t / 8.6, 0.3, 0.3); cx = 120 + t * 24 * 0.6
        f = view(self.bg, cx, 100, z)[..., :3].copy()
        for k, m in enumerate(self.mists):
            comp(f, view(m, (cx + t * 24 * (1.2 + 0.8 * k)) % 380, 100 + 40 * k, z))
        for i, (x0, y0, v) in enumerate([(300, 300, 1.4), (360, 330, 1.2), (1500, 260, -1.0)]):
            x = x0 + v * t * 24; y = y0 + 5 * np.sin(t * 1.2 + i); fl = np.sin(t * 7 + i); ww = 22
            cv2.polylines(f, [np.int32([[x - ww, y - 12 * fl], [x - 8, y - 3], [x, y], [x + 8, y - 3], [x + ww, y - 12 * fl]])], False, (0.25, 0.27, 0.3), 3, cv2.LINE_AA)
        if t >= self.t_tab:
            kit.put(f, pt.unfold(self.tab, min(1, (t - self.t_tab) * 4)), 150, 110)
        return f


# ================================================================== B/G. the gathering in the field (8.3 - 17.2, 56.3 - 59.2)
class Field:
    def __init__(self, bowed=False):
        w, h = W + 500, H + 120; s = 21
        img = kit.sky(h, w, [(0, "#8E9DA8"), (0.4, "#B4BDBE"), (0.55, "#CFCFC6"), (1, "#CFCFC6")], s, clouds=8, cloud_col="#E2E2DC", under="#8E90A0", band=(0.04, 0.35))
        img = kit.sea(img, 470, ("#8AA0A2", "#6A8A90", "#4E727E"), s + 1, n=900, foam=False)
        hill = [(-60, 520), (300, 470), (700, 455), (1200, 462), (1700, 470), (2100, 470), (w + 60, 480), (w + 60, h), (-60, h)]
        img, _ = kit.land(img, hill, "#7C8A56", "#5A6840", "#A2AE70", s + 2, light=(-0.4, -0.8), depth=24, grass=("#8E9A60", "#6E7C48", "#B0B880"), n=2600, ang=-80)
        # elders standing at the front (far), facing the crowd
        for k, x in enumerate((1020, 1100, 1180, 1260)):
            p = kit.person("stand_front", 0.42, cloak=kit.SEAL if k % 2 else kit.FLAX, seed=40 + k, beard=True, white=k in (1, 2), light=(-0.6, -0.4), rim="#F4EBDD")
            over(img, p, x, 548 - p.shape[0])
        crowd = kit.crowd_seated(w, h, 8, 31 + bowed, 560, h + 40, s0=0.28, s1=1.25, bowed=1.0 if bowed else 0.0, rim="#F0E6D4")
        img = over(img, crowd)
        if bowed:   # clubs laid down on the grass in front
            L = Layer(h, w); rng = np.random.default_rng(5)
            for k in range(26):
                x = rng.uniform(300, 1900); y = rng.uniform(h - 110, h - 40); a = rng.uniform(-0.25, 0.25); ln = rng.uniform(120, 190)
                L.line([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))], rng.uniform(9, 13), "#6A4828", taper=(0.7, 1, 1.5))
            L.rim((-0.6, -0.8), 2, "#E8C898", 0.8); img = over(img, L.finish(6))
        self.bg = img; self.fg = [kit.grass_fg(h, w, l, s + 7 + k) for k, l in enumerate((-1, 1))]
        self.mist = kit.mist(h, w, s + 9, "#E6E8E6", 0.45); self.w = w

    def frame(self, t, t0):
        u = t - t0; cx = 60 + u * 24 * 1.6; z = 1.0 + 0.004 * u
        f = view(self.bg, cx, 60 - u * 24 * 0.15, z)[..., :3].copy()
        comp(f, view(self.mist, (cx * 0.6 + u * 30) % 400, 40, z))
        s = 0.5 + 0.5 * np.sin(u * 2 * np.pi / 2.4)
        g = view(self.fg[0], cx * 1.35, 120, z) * (1 - s) + view(self.fg[1], cx * 1.35, 120, z) * s
        return comp(f, g)


# ================================================================== C. paper montage: ship, hungry guests, food, shelter (17.2 - 27.3)
def art_canvas(): return np.zeros((H, W + 1400, 4), np.float32)


def scene_box(w, h, sky_stops, seed, sea_top=None, sea_cols=None):
    img = kit.sky(h, w, sky_stops, seed, clouds=3, band=(0.05, 0.4))
    if sea_top: img = kit.sea(img, sea_top, sea_cols, seed + 1, n=400)
    return img


def brig(s=1.0, seed=0, sails="#EFE4CC"):
    """European two-masted brig (1830s)."""
    h, w = int(420 * s), int(520 * s); L = Layer(h, w); k = s; P = lambda pts: [(x * k, y * k) for x, y in pts]
    L.part(shape(h, w, P([(40, 340), (480, 330), (440, 392), (90, 396)])), "#4A3022", "#24160E", (-0.6, -0.5), 12 * k, seed, line="#140A04", lw=2)
    L.fill(shape(h, w, P([(60, 352), (462, 344), (456, 356), (66, 364)]), smooth=False), "#C8A040")
    for mx, top in ((170, 40), (330, 60)):
        L.line(P([(mx, 340), (mx, top)]), 5 * k, "#2A1A0E", taper=(1, 1, 1))
        for j in range(3):
            y0 = top + 20 + j * 86; wd = 74 - j * 6
            sm = shape(h, w, P([(mx - wd, y0), (mx + wd, y0 + 4), (mx + wd + 6, y0 + 74), (mx, y0 + 80), (mx - wd - 6, y0 + 72)]))
            L.part(sm, sails, "#B0A084", (-0.7, -0.3), 18 * k, seed + mx + j, line="#6A5A44", lw=1.6)
    L.line(P([(330, 60), (500, 330)]), 2, "#2A1A0E", taper=(1, 1, 1)); L.line(P([(170, 40), (20, 330)]), 2, "#2A1A0E", taper=(1, 1, 1))
    return L.finish(seed + 9)


class PaperMontage:
    def __init__(self):
        self.t0 = 17.2; self.paper = kit.paper_bg(W + 1400, H, 17)
        cw = W + 1400; V = []
        # 1. ship arrives at the island shore (cue: जहाज)
        a = art_canvas(); box = scene_box(cw, H, [(0, "#8FB4C4"), (0.6, "#D8E2DC"), (1, "#D8E2DC")], 101, sea_top=560, sea_cols=("#6EA2B0", "#3E7890", "#2A5A78"))
        box, _ = kit.land(box, [(80, 600), (200, 520), (380, 500), (520, 560), (560, 640), (80, 660)], "#6E7C50", "#4A5638", "#98A672", 102, n=400)
        over(box, brig(0.95, 3), 330, 180); a = box; a[..., 3] = 1
        V.append(kit.Vignette(a, 560, 470, 420, 330, cue("कुछ", 17.4) + 0.1, 1.3, 11))
        # 2. hundreds of hungry, sick people come ashore (flat lilac de-emphasised crowd + rowboats) (cue: सैकड़ों)
        a = art_canvas(); box = scene_box(cw, H, [(0, "#B8C4CC"), (1, "#E4E2DA")], 111, sea_top=600, sea_cols=("#7AA6B2", "#5A8A9C", "#3E6E84"))
        box, _ = kit.land(box, [(780, 760), (1100, 690), (1500, 680), (1600, 760), (1600, 1080), (780, 1080)], "#C8B48C", "#9A8662", "#E2D0A8", 112, depth=10, n=300)
        L = Layer(H, cw); rng = np.random.default_rng(4)
        for bx in (900, 1120):
            L.part(shape(H, cw, [(bx - 90, 640), (bx + 90, 640), (bx + 70, 672), (bx - 70, 672)]), "#5A3A26", "#2E1C10", (-0.6, -0.5), 6, bx, line="#1A0C04", lw=2)
        for k in range(46):
            x = rng.uniform(820, 1560); y = rng.uniform(650, 900) if k > 12 else rng.uniform(620, 650)
            sp = kit.silhouette_person(rng.uniform(0.32, 0.48), col=["#8E7EA6", "#7A6A94", "#9A8CB2"][k % 3], stride=rng.uniform(0, 1))
            if y > 680: sp = np.roll(sp, 0, 0)
            over(L.img, sp, int(x), int(y - sp.shape[0] * (0.95 if y > 680 else 0.55)))
        box = over(box, L.img); box[..., 3] = 1
        V.append(kit.Vignette(box, 1220, 720, 430, 300, cue("सैकड़ों", 20.6) - 0.2, 1.1, 12))
        # 3. an islander offers a basket of fish (cue: खाना)
        a = Layer(H, cw)
        a.fill(warp(ellipse_mask(H, cw, 1760, 500, 360, 280), 16, 40, 5), "#E7C98E")
        giver = kit.person("stand_front", 1.35, cloak=kit.FLAX, seed=61, arm="offer", light=(-0.6, -0.4), rim="#FFF0D0")
        over(a.img, giver, 1740, 730 - giver.shape[0])
        bk = shape(H, cw, [(1630, 550), (1710, 550), (1696, 602), (1644, 602)]); a.part(bk, "#9A7A44", "#6A5028", (-0.6, -0.4), 8, 7, line="#3A2A10", lw=2)
        for k in range(4): a.line([(1636 + k * 4, 564 + k * 10), (1706 - k * 4, 564 + k * 10)], 2, "#6A5028", taper=(1, 1, 1), clip=bk)
        for k in range(3):
            fm = ell(H, cw, 1650 + k * 22, 542 - k * 3, 20, 8, -10 + k * 8); a.part(fm, "#7AA8C0", "#4A7890", (-0.6, -0.5), 4, 9 + k, line="#203848", lw=1.5)
        taker = kit.silhouette_person(1.25, col="#8E7EA6"); over(a.img, taker, 1450, 730 - taker.shape[0])
        V.append(kit.Vignette(a.finish(8), 1720, 520, 400, 320, cue("खाना", 24) - 0.2, 1.0, 13))
        # 4. shelter: a whare with warm light, guests resting inside (cue: जगह)
        a = Layer(H, cw)
        a.fill(warp(ellipse_mask(H, cw, 2540, 520, 360, 280), 16, 40, 6), "#2E3A5A")
        hut = shape(H, cw, [(2340, 700), (2340, 560), (2540, 430), (2740, 560), (2740, 700)]); a.part(hut, "#8A6A42", "#5A4026", (-0.5, -0.6), 30, 21, line="#2A1A0A", lw=2.5, hi="#B08A58")
        for k in range(10): a.line([(2540, 436), (2340 + k * 44, 700)], 2, "#5A4026", taper=(0.2, 1, 1), clip=hut)
        door = shape(H, cw, [(2490, 700), (2490, 600), (2590, 600), (2590, 700)], smooth=False); a.fill(door, "#FFC46A")
        for k in range(3):
            sp = kit.silhouette_person(0.34, col="#3A2414"); over(a.img, sp, 2482 + k * 30, 700 - int(sp.shape[0] * 0.6))
        yy, xx = np.mgrid[0:H, 2200:2900].astype(np.float32); g = np.exp(-np.hypot(xx - 2540, yy - 650) / 120) * 0.55
        a.img[:, 2200:2900, :3] = np.clip(a.img[:, 2200:2900, :3] + g[..., None] * hexc("#FFB45A") * a.img[:, 2200:2900, 3:4], 0, 1)
        rng = np.random.default_rng(9)
        for _ in range(60):
            x, y = rng.uniform(2200, 2880), rng.uniform(260, 420); cv2.circle(a.img, (int(x), int(y)), 2, (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
        V.append(kit.Vignette(a.finish(10), 2540, 540, 360, 280, cue("जगह", 26.6) - 0.4, 1.0, 14))
        self.V = V

    def frame(self, t):
        u = t - self.t0; px = np.interp(u, [0, 1.8, 3.4, 6.8, 9.0, 10.5], [0, 160, 300, 640, 900, 960])
        lay = self.paper.copy()
        for v in self.V:
            l = v.layer(t)
            if l is not None: over(lay, l)
        return view(lay, px, 0, 1.0 + 0.01 * u)[..., :3]


# ================================================================== D. the guests turn: guns, axes, fire (27.3 - 34.66)
class Threat:
    def __init__(self):
        h, w = H, W + 300; s = 41
        bg = pt.gradient_v(h, w, [(0, "#1A0A1E"), (0.4, "#4A1230"), (0.62, "#B03A24"), (0.7, "#E8742A"), (0.72, "#1A0C10"), (1, "#0A0608")])
        img = np.dstack([bg, np.ones((h, w), np.float32)])
        for k, (x, y, rx, ry, c) in enumerate([(500, 280, 520, 200, "#8A1C3E"), (1500, 240, 600, 220, "#6A1440"), (1000, 560, 800, 120, "#F08A2A")]):
            img = over(img, wash(warp(blur(ellipse_mask(h, w, x, y, rx, ry), 61), 40, 120, s + k), c, s + 10 + k, var=0.25, edge=0.5, alpha=0.55))
        strokes(img, np.ones((h, w), np.float32) * (np.arange(h)[:, None] < 0.65 * h), ["#2A0F2E", "#4C1840", "#1A0A1E"], 1200, (60, 200), (6, 16), -10, 25, 0.3, s + 20)
        # burning huts on the horizon (silhouette + flame)
        L = Layer(h, w)
        for k, x in enumerate((260, 760, 1500, 1900)):
            L.fill(shape(h, w, [(x - 90, 780), (x - 90, 700), (x, 630), (x + 90, 700), (x + 90, 780)]), "#0C0608")
        self.huts = L.img
        self.fig = []
        for k, (x, wpn, sc) in enumerate([(380, "musket", 1.6), (640, "axe", 1.9), (1120, "musket", 2.2), (1420, "axe", 1.7), (1720, "musket", 1.5)]):
            self.fig.append((x, kit.silhouette_person(sc, "#080406", wpn, k, stride=0.6 * (k % 2))))
        ground = np.zeros((h, w, 4), np.float32); ground[int(0.71 * h):, :, 3] = 1; ground[..., :3] = hexc("#0A0608")
        self.bg = over(img, ground); self.field = np.clip((1 - np.arange(h, dtype=np.float32)[:, None] / h) * 0.7 + noise(h, w, 90, s, 4) * 0.3, 0, 1)
        rng = np.random.default_rng(s); self.splat = [(rng.uniform(0, w), rng.uniform(0, 1), rng.uniform(4, 24)) for _ in range(220)]
        self.embers = [(rng.uniform(0, w), rng.uniform(0, h), rng.uniform(0.6, 1.8), rng.uniform(0, 6.3)) for _ in range(90)]
        self.t0 = 27.25; self.t_gun = cue("बंदूकें", 28.6); self.t_kill = cue("मार", 33.8)

    def frame(self, t, under):
        u = t - self.t0; f = self.bg.copy()
        fl = 0.85 + 0.15 * np.sin(t * 9) * np.sin(t * 5.3)
        for x in (260, 760, 1500, 1900):     # flames on huts
            for j in range(5):
                hgt = 120 + 40 * np.sin(t * 6 + x + j); xx = x - 60 + j * 30
                cv2.ellipse(f, (int(xx), int(700 - hgt / 2)), (22, int(hgt / 2)), 0, 0, 360, (1.0, 0.55 + 0.15 * fl, 0.15, 1), -1, cv2.LINE_AA)
        over(f, self.huts)
        for i, (x, sp) in enumerate(self.fig):          # figures stride in from the edges once guns are named
            p = np.clip((t - self.t_gun - 0.15 * i) / 1.2, 0, 1); dx = (1 - ease(p)) * (-500 if x < 960 else 500)
            over(f, sp, int(x + dx + u * 24 * (0.6 if i % 2 else -0.4)), int(0.76 * H - sp.shape[0]))
        for (x0, y0, v, ph) in self.embers:
            y = (y0 - t * 24 * v * 1.5) % H; x = x0 + 25 * np.sin(t + ph); cv2.circle(f, (int(x), int(y)), 2, (1, 0.7, 0.3, 1), -1, cv2.LINE_AA)
        if self.t_kill <= t < self.t_kill + 0.25: f[..., :3] = np.clip(f[..., :3] * 1.4 + 0.05, 0, 1)
        f = view(f, 150 + u * 24 * 0.8, 0, 1.0 + 0.012 * u)
        p = min(1.0, ease(u / 1.4) * 1.08)               # ink-splatter takeover from the top over the paper
        if p < 1:
            fld = self.field[:, :W]; m = np.clip((fld - (1 - p)) / 0.035, 0, 1); sp = np.zeros((H, W), np.float32)
            for x, uu, r in self.splat:
                y = (p * 1.15 - (1 - uu) * 0.25) * H
                if 0 < y < H and uu < p + 0.1 and x < W: cv2.circle(sp, (int(x), int(y)), int(r), 1.0, -1, cv2.LINE_AA)
            m = np.maximum(m, sp * 0.95)[..., None]
            return under * (1 - m) + f[..., :3] * m
        return f[..., :3]


# ================================================================== E. the young men: "we are twice their number" (34.66 - 43.65)
class YoungMen:
    def __init__(self):
        sk = kit.SKIN; self.heads = []
        specs = [dict(jaw=1.15, nose=1.05, brow=1.2, cloth=kit.SEAL, seed=1), dict(jaw=1.0, nose=1.0, cheek=1.1, beard="short", cloth=kit.FLAX, seed=2),
                 dict(jaw=1.25, chin=1.1, nose=1.1, brow=1.3, cloth=("#7A5A3A", "#4A3420", "#A07C54", "#20140A"), seed=3)]
        for sp in specs:
            sd = sp.pop("seed"); cloth = sp.pop("cloth")
            hd = faces.Head(hair="topknot", skin=sk, hair_col=kit.HAIR, cloth=cloth, blush=0.12, **sp); self.heads.append((hd, sd))
        self.kw = [dict(yaw=0.45, size=760, scale=1.75, cy=-0.5), dict(yaw=-0.35, size=620, scale=1.75, cy=-0.5), dict(yaw=0.2, size=980, scale=1.75, cy=-0.55)]
        self.light = dict(light=(-0.4, -0.5, 0.6), rim=(0.9, 0.1, -0.3), rim_col="#FFB25A", warm="#FF8A3A")
        self.place = [(150, 320), (1260, 360), (560, 150)]
        bg = pt.gradient_v(H, W, [(0, "#1E0E1A"), (0.5, "#5A1E22"), (0.8, "#B8502A"), (1, "#E07830")])
        img = np.dstack([bg, np.ones((H, W), np.float32)]); strokes(img, np.ones((H, W), np.float32), ["#3A1420", "#6A2A24", "#8A3A26"], 1400, (60, 200), (6, 14), -12, 20, 0.3, 77)
        self.bg = img[..., :3]
        self.fists = [kit.silhouette_person(2.6, "#0C0608", "club", k) for k in range(5)]
        for (hd, sd), kw in zip(self.heads, self.kw):      # warm the ray-march cache before workers fork
            faces.render_face(hd, expr="stern", seed=sd, **kw, **self.light)
        self.t0 = 34.66; self.t_twice = cue("गुने", 38.7); self.t_sea = cue("समुन्दर", 41.9)
        for i in range(3):                                       # paint every expression state once (before workers fork)
            hd, sd = self.heads[i]
            for lid_q in (0.0, 0.5, 1.0):
                for op_q in ((0.0, 0.35) if i == 2 else (0.0,)):
                    ex = dict(faces.EXPR["stern"]); ex["lid"] = max(lid_q, faces.EXPR["stern"]["lid"]) if lid_q else faces.EXPR["stern"]["lid"]; ex["open"] = op_q
                    paintchar.repaint(faces.render_face(hd, expr=ex, seed=sd, **self.kw[i], **self.light),
                                      "angry young Polynesian man with topknot, bare shoulders, fur cape, firelight", ("young", i, lid_q, op_q), seed=sd)

    def frame(self, t):
        u = t - self.t0; f = self.bg.copy()
        for k, sp in enumerate(self.fists):                    # clubs rise behind them on "push them into the sea"
            p = np.clip((t - self.t_sea + 1.4 - 0.12 * k) / 0.6, 0, 1)
            if p > 0: kit.put(f, sp, 80 + k * 380, int(H - sp.shape[0] * 0.55 * ease(p)))
        order = [1, 0, 2]
        for i in order:
            hd, sd = self.heads[i]; kw = self.kw[i]; t_in = [self.t0, self.t0 + 1.2, cue("गुने", 38.7) - 1.6][i]
            if t < t_in: continue
            ex = dict(faces.EXPR["stern"]); ex["lid"] = max(ex["lid"], kit.blink(t, t_in + 1.5 + i * 0.9, 3, 1, 2))
            if i == 2 and t > self.t_twice: ex["open"] = 0.35 * np.clip((t - self.t_twice) * 3, 0, 1) * (1 - np.clip((t - self.t_twice - 1.2) * 3, 0, 1))
            lid_q = 0.0 if ex["lid"] < 0.25 else (0.5 if ex["lid"] < 0.75 else 1.0); op_q = 0.35 if ex["open"] > 0.15 else 0.0
            ex["lid"] = max(lid_q, faces.EXPR["stern"]["lid"]) if lid_q else faces.EXPR["stern"]["lid"]; ex["open"] = op_q
            im = paintchar.repaint(faces.render_face(hd, expr=ex, seed=sd, **kw, **self.light),
                                   "angry young Polynesian man with topknot, bare shoulders, fur cape, firelight", ("young", i, lid_q, op_q), seed=sd)
            a = min(1, (t - t_in) * 3); x, y = self.place[i]
            kit.put(f, im, x - u * 4 * (1 if i != 1 else -1), y + 20 * (1 - a), a)
        return view(np.dstack([f, np.ones((H, W), np.float32)]), 0, 0, 1.0 + 0.008 * u)[..., :3]


# ================================================================== F. the elder: "No. We will not shed blood." (43.65 - 56.5)
class Elder:
    def __init__(self):
        self.head = faces.Head(hair="topknot", beard="full", age=0.85, jaw=1.1, nose=1.1, brow=1.25, skin=kit.SKIN,
                               hair_col=("#D8D2CC", "#9A928C", "#F2EEEA", "#4A4440"), brow_col="#E8E2DC", cloth=kit.SEAL, blush=0.1)
        self.kw = dict(yaw=-0.42, size=1080, scale=1.9, cy=-0.42, light=(0.7, 0.35, 0.6), rim=(-0.9, 0.2, -0.3), rim_col="#FFE2B8", seed=9)
        bg = pt.gradient_v(H, W, [(0, "#6A7A8C"), (0.5, "#9AA6AE"), (0.62, "#C8C4B8"), (0.63, "#6E8A8C"), (1, "#4A6A72")])
        img = np.dstack([bg, np.ones((H, W), np.float32)]); strokes(img, np.ones((H, W), np.float32), ["#8A96A2", "#B2B8BA", "#6E7C8A"], 1500, (60, 220), (6, 14), 0, 6, 0.25, 88)
        img = over(img, kit.mist(H, W, 89, "#E8ECEE", 0.5)); self.bg = img[..., :3]
        self.anc = []
        for k in range(7):
            p = kit.person("stand_front", 2.0 - 0.12 * abs(k - 3), cloak=kit.FLAX, seed=200 + k, beard=k % 2 == 0, white=k in (0, 3, 6), rim="#FFFFFF")
            g = p.copy(); lum = (p[..., :3] @ np.array([0.3, 0.59, 0.11], np.float32))[..., None]
            g[..., :3] = lum * hexc("#F6E6C8") * 1.15 + 0.08; g[..., 3] *= 0.55; self.anc.append(g)
        faces.render_face(self.head, **self.kw)
        self.t0 = 43.65; self.t_no = cue("नहीं", 47.2); self.t_anc = cue("पुर्खों", 50.0); self.t_vow = cue("कसम", 55.0)
        for gz in (-0.5, 0.9, -0.4):
            for lid_q in (0.0, 0.5, 1.0):
                ex = dict(faces.EXPR["stern"]); ex["brow"] = -0.5; ex["lid"] = max(lid_q, faces.EXPR["stern"]["lid"])
                paintchar.repaint(faces.render_face(self.head, expr=ex, gaze=(gz, 0), **self.kw),
                                  "old Polynesian elder with long white beard and white topknot, sealskin fur cape, calm stern face", ("elder", gz, lid_q), seed=9)

    def frame(self, t):
        u = t - self.t0; f = self.bg.copy()
        a = np.clip((t - self.t_anc) / 1.6, 0, 1)
        if a > 0:
            for k, g in enumerate(self.anc):
                x = 40 + k * 140 + (k % 2) * 30; y = 560 - g.shape[0] + 30 * abs(k - 3)
                kit.put(f, g, x - u * 3, y + 10 * np.sin(t * 0.7 + k), a * (0.7 + 0.3 * np.sin(t * 1.3 + k)))
        ex = dict(faces.EXPR["stern"]); ex["brow"] = -0.5
        ex["lid"] = max(kit.blink(t, self.t0 + 1.9, 3, 1, 2), kit.blink(t, self.t_no + 0.9, 3, 1, 2), kit.blink(t, self.t_vow + 0.5, 3, 2, 2))
        gz = -0.5 if t < self.t_no else (0.9 if t < self.t_no + 3.4 else -0.4)        # looks to camera on "No"
        lid_q = 0.0 if ex["lid"] < 0.25 else (0.5 if ex["lid"] < 0.75 else 1.0); ex["lid"] = max(lid_q, faces.EXPR["stern"]["lid"])
        im = paintchar.repaint(faces.render_face(self.head, expr=ex, gaze=(gz, 0), **self.kw),
                               "old Polynesian elder with long white beard and white topknot, sealskin fur cape, calm stern face", ("elder", gz, lid_q), seed=9)
        rise = (1 - ease(np.clip(u / 1.2, 0, 1))) * 160                                 # he stands: rises into frame
        kit.put(f, im, 760, int(0 + rise))
        return view(np.dstack([f, np.ones((H, W), np.float32)]), 0, 0, 1.0 + 0.006 * u)[..., :3]


# ================================================================== H. nine out of ten (59.2 - 65.3)
class NineOfTen:
    def __init__(self):
        self.paper = kit.paper_bg(W, H, 23)
        self.figs = [kit.person("stand_front", 1.5, cloak=[kit.FLAX, kit.SEAL][k % 2], seed=300 + k, beard=k % 3 == 0, rim=None) for k in range(10)]
        self.dark = []
        for f_ in self.figs:
            d_ = f_.copy(); d_[..., :3] = hexc("#3A2A44"); self.dark.append(d_)
        self.t_ten = cue("दस", 61.6); self.t_nine = cue("नौ", 62.2); self.t0 = 59.2
        m, _ = pt.text_mask("9 / 10", pt.F_MARKER, 150, pad=30); self.txt = pt.paint_text(m, "#B8302A", 4, drips=10)

    def frame(self, t):
        f = self.paper.copy(); u = t - self.t0
        for k in range(10):
            ti = self.t0 + 0.6 + 0.12 * k
            if t < ti: continue
            a = min(1, (t - ti) * 4); x = 120 + k * 172; y = 760 - self.figs[k].shape[0]
            over(f, self.figs[k], x, int(y + (1 - a) * 30), a)
            if k != 6:
                d = np.clip((t - self.t_nine - 0.09 * (k if k < 6 else k - 1)) / 0.3, 0, 1)
                if d > 0: over(f, self.dark[k], x, int(y), d * 0.95)
        if t > self.t_nine + 1.0:
            p = min(1, (t - self.t_nine - 1.0) * 2.5); over(f, self.txt, W // 2 - self.txt.shape[1] // 2, 800, p)
        return view(f, 0, 0, 1.0 + 0.01 * u)[..., :3]


# ================================================================== I. title over a dusk coast with a carved tree; then "who were they?" (65.3 - 79.15)
class Title:
    def __init__(self):
        w, h = W + 900, H + 80; s = 51
        img = kit.sky(h, w, [(0, "#3A3A6E"), (0.35, "#8A5A8A"), (0.55, "#E89A6A"), (0.62, "#F6C88A"), (1, "#F6C88A")], s, clouds=9, cloud_col="#F2B6A0", under="#7A4A7A", band=(0.05, 0.5))
        img = kit.sea(img, 640, ("#B87A8A", "#5A4A7A", "#2A2A4E"), s + 1, n=1600)
        img, _ = kit.land(img, [(1700, 650), (1900, 560), (2200, 520), (2500, 540), (w + 40, 560), (w + 40, h), (1700, h)], "#3E2E4A", "#221830", "#6A4A6A", s + 2, n=900)
        img, _ = kit.land(img, [(-40, 760), (400, 720), (900, 740), (1500, 760), (2000, 780), (w + 40, 800), (w + 40, h), (-40, h)], "#5A4A3A", "#3A2C22", "#8A7050", s + 3, grass=("#7A6A3A", "#5A4A2A", "#A08A50"), n=1400)
        L = Layer(h, w)                                       # carved kopi tree (rakau momori) in the foreground
        tr = shape(h, w, [(240, h + 20), (250, 640), (220, 470), (260, 300), (320, 180), (370, 160), (350, 300), (330, 470), (360, 640), (380, h + 20)])
        L.part(tr, "#5E4A3C", "#2E221A", (0.8, -0.4), 30, 9, line="#140C08", lw=3, hi="#8A7058")
        for pts in ([(290, 520), (300, 560), (292, 600)], [(330, 520), (322, 560), (330, 600)], [(276, 610), (346, 610)], [(286, 640), (336, 640)], [(292, 670), (330, 670)]):
            L.line(pts, 4, "#C8A880", taper=(0.6, 1, 0.6), clip=tr)
        L.fill(ell(h, w, 310, 486, 26, 30) * tr, "#2E221A"); L.fill(ell(h, w, 300, 482, 5, 5), "#E8D0A8"); L.fill(ell(h, w, 322, 482, 5, 5), "#E8D0A8")
        canopy = warp(np.maximum.reduce([ellipse_mask(h, w, x, y, rx, ry) for x, y, rx, ry in [(320, 160, 230, 110), (180, 230, 150, 90), (470, 220, 170, 90), (330, 70, 170, 80)]]), 14, 40, 3)
        L.part(canopy, "#3A4A2A", "#1E2A16", (0.8, -0.4), 40, 10, line="#0E140A", lw=2.5, hi="#5E6E3A")
        self.tree = L.finish(11); self.bg = img; self.w = w
        self.title, self.letters = kit.title_layer(["MORIORI"], [1.0], "#F07A2A", 210, 30, 71)
        self.t_title = cue("मोरियोरी", 66.0) + 0.05; self.t_dark = cue("लेकिन", 75.8); self.t_who = cue("कौन", 78.5)
        self.ink = Threat(); self.t0 = 65.28
        rng = np.random.default_rng(3); self.raiders = [kit.silhouette_person(rng.uniform(0.5, 0.7), "#0A0610", ["musket", "axe", None][k % 3], k) for k in range(9)]

    def frame(self, t):
        u = t - self.t0; cx = 40 + ease_io(u / 13.5, 0.4, 0.3) * 800
        f = view(self.bg, cx, 40, 1.0)[..., :3].copy()
        tf = (t - self.t_title) * 24
        if tf > 0:
            tl = pt.reveal_letters(self.title, self.letters, tf, 1.7, 3); kit.put(f, tl, 960 - tl.shape[1] / 2 - 0.9 * (cx - 40) + 160, 120 - u * 3)
        d = np.clip((t - self.t_dark) / 1.6, 0, 1)
        if d > 0:                                              # sky darkens; raiders appear on the far headland
            f = f * (1 - 0.55 * d) + hexc("#2A0E22") * 0.55 * d
            for k, sp in enumerate(self.raiders):
                p = np.clip((t - self.t_dark - 0.6 - 0.12 * k) / 0.5, 0, 1)
                if p > 0: kit.put(f, sp, 1720 - (cx - 40) * 0.0 + k * 34 - (cx - 40) + 900 - 700, int(560 - sp.shape[0] * ease(p) * 0.9), p)
            if t > self.t_who - 0.3:
                op = np.clip((t - self.t_who + 0.3) * 24 / 12, 0, 1); fa = np.zeros((H, W, 4), np.float32); fa[..., 3] = 0
                f = kit.eyes(np.dstack([f, np.ones((H, W), np.float32)]), [(820, 240), (1180, 240)], op, glow=op)[..., :3]
        g = view(self.tree, cx * 1.5, 40, 1.0); comp(f, g)
        return f


# ================================================================== J. peace or mistake: the balance (79.15 - 84.9)
class Scale:
    def __init__(self):
        self.paper = kit.paper_bg(W, H, 31); self.t0 = cue("क्यों", 79.8) - 0.6
        self.t_peace = cue("अमन", 81.8); self.t_mist = cue("गलती", 84.3)
        L = Layer(H, W)                                        # albatross feather (peace) and a club (war), drawn once
        fe = shape(H, W, [(0, -90), (16, -60), (20, 0), (12, 60), (0, 90), (-12, 60), (-18, 0), (-14, -60)]); self.feather_m = fe
        F = Layer(220, 80); fm = shape(220, 80, [(40, 10), (58, 50), (62, 110), (52, 170), (40, 210), (28, 170), (20, 110), (24, 50)])
        F.part(fm, "#FBF8F2", "#C9C4BE", (-0.6, -0.5), 8, 1, line="#7A746E", lw=1.6); F.line([(40, 14), (40, 210)], 2, "#8A847E", taper=(0.3, 1, 1))
        for k in range(9): F.line([(40, 40 + k * 18), (24 if k % 2 else 58, 54 + k * 18)], 1.2, "#B8B2AC", clip=fm)
        self.feather = F.finish(2)
        C = Layer(240, 90); cm = shape(240, 90, [(36, 10), (54, 10), (60, 60), (70, 150), (64, 220), (26, 220), (20, 150), (30, 60)])
        C.part(cm, "#7A5632", "#4A3018", (-0.6, -0.5), 10, 3, line="#24140A", lw=2, hi="#A07848"); self.club = C.finish(4)
        m1, _ = pt.text_mask("PEACE", pt.F_MARKER, 64, pad=10); self.l1 = pt.paint_text(m1, "#3A7A9A", 5)
        m2, _ = pt.text_mask("MISTAKE?", pt.F_MARKER, 64, pad=10); self.l2 = pt.paint_text(m2, "#B8302A", 6)

    def frame(self, t):
        f = self.paper.copy(); u = t - self.t0; draw = np.clip(u / 1.1, 0, 1)
        if t < self.t_peace: ang = 0.0
        elif t < self.t_mist - 0.4: ang = -0.16 * ease(np.clip((t - self.t_peace) / 0.8, 0, 1))
        else: ang = -0.16 + 0.30 * ease(np.clip((t - self.t_mist + 0.4) / 0.9, 0, 1)) + 0.03 * np.sin((t - self.t_mist) * 6) * np.exp(-max(0, t - self.t_mist))
        cx, cy, L = 960, 330, 380; c, s = np.cos(ang), np.sin(ang)
        Ly = Layer(H, W); Ly.line([(cx, 820), (cx, cy)], 10, "#4A2E18", taper=(1, 1, 1)); Ly.fill(ell(H, W, cx, 830, 120, 22), "#4A2E18")
        a = (cx - L * c, cy - L * s); b = (cx + L * c, cy + L * s); n_ = max(2, int(draw * 20))
        Ly.line([(a[0] + (b[0] - a[0]) * k / 19, a[1] + (b[1] - a[1]) * k / 19) for k in range(n_)], 9, "#5A3A20", taper=(1, 1, 1))
        Ly.fill(ell(H, W, cx, cy, 16, 16), "#C8A040")
        for (px, py), item, lab, lx in ((a, self.feather, self.l1, -1), (b, self.club, self.l2, 1)):
            if draw < 1: continue
            Ly.line([(px, py), (px - 90, py + 210)], 2.5, "#3A2A18", taper=(1, 1, 1)); Ly.line([(px, py), (px + 90, py + 210)], 2.5, "#3A2A18", taper=(1, 1, 1))
            pan = shape(H, W, [(px - 120, py + 210), (px + 120, py + 210), (px + 80, py + 250), (px - 80, py + 250)]); Ly.part(pan, "#C8A040", "#8A6A20", (-0.6, -0.5), 10, 3, line="#4A3410", lw=2)
            over(Ly.img, item, int(px - item.shape[1] / 2), int(py + 210 - item.shape[0] * 0.92))
            over(Ly.img, lab, int(px - lab.shape[1] / 2), int(py + 270))
        over(f, Ly.finish(7))
        return view(f, 0, 0, 1.0 + 0.012 * u)[..., :3]


# ================================================================== K. night: a twist you won't expect (84.9 - 93.4)
class Twist:
    def __init__(self):
        w, h = W + 300, H; s = 61
        img = kit.sky(h, w, [(0, "#081430"), (0.45, "#1A3A66"), (0.62, "#2E5A80"), (1, "#2E5A80")], s, clouds=7, cloud_col="#2A4A72", under="#0E1E3A", band=(0.1, 0.45), alpha=0.9)
        rng = np.random.default_rng(s)
        for _ in range(240):
            x, y = rng.uniform(0, w), rng.uniform(0, 0.6 * h); cv2.circle(img, (int(x), int(y)), int(rng.uniform(1, 2.6)), (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
        img = kit.sea(img, 680, ("#244A70", "#14304E", "#0A1E36"), s + 1, n=1400, foam=False)
        img = over(img, wash(blur(ellipse_mask(h, w, 1400, 230, 56, 56), 5), "#FFF2D0", 2, edge=0.05, gran=0))
        img, _ = kit.land(img, [(-40, 760), (300, 700), (700, 690), (1000, 720), (1160, 800), (1200, 1080), (-40, 1080)], "#141828", "#080A14", "#2A3050", s + 2, n=900)
        el = kit.person("stand_back", 1.2, cloak=kit.SEAL, seed=7, white=True, light=(0.8, -0.3), rim="#BCD4FF"); over(img, el, 760, 700 - el.shape[0] + 10)
        self.bg = img; self.t0 = cue("इस", 84.9); self.t_twist = cue("मोड", 89.2); self.t_begin = cue("शुरू", 92.2)

    def albatross(self, f, t):
        u = t - self.t0; x = 1900 - u * 24 * 3.4; y = 360 + 40 * np.sin(u * 0.8); fl = 0.25 * np.sin(u * 2.2)
        wing = np.int32([[x - 170, y - 30 * fl - 10], [x - 80, y - 18], [x - 10, y], [x + 10, y], [x + 80, y - 18], [x + 170, y - 30 * fl - 10]])
        cv2.polylines(f, [wing], False, (0.95, 0.95, 0.92), 7, cv2.LINE_AA); cv2.ellipse(f, (int(x), int(y + 2)), (26, 8), 0, 0, 360, (0.97, 0.97, 0.95), -1, cv2.LINE_AA)
        cv2.line(f, (int(x - 26), int(y + 2)), (int(x - 40), int(y + 6)), (0.95, 0.8, 0.5), 3, cv2.LINE_AA)

    def frame(self, t):
        u = t - self.t0; f = view(self.bg, 60 + u * 24 * 0.9, 0, 1.0 + 0.01 * u)[..., :3].copy()
        self.albatross(f, t)
        if t > self.t_twist - 0.2:
            op = np.clip((t - self.t_twist + 0.2) * 2, 0, 1) * (1 - kit.blink(t, self.t_twist + 1.6, 2, 5, 2))
            f = kit.eyes(np.dstack([f, np.ones((H, W), np.float32)]), [(780, 250), (1140, 250)], op, glow=0.8 * op, iris="#7AA8E0")[..., :3]
        return f


# ================================================================== L. map: 800 km east of New Zealand, Chatham Islands = Rekohu (93.4 - 107.6)
NZ_N = [(172.68, -34.43), (173.0, -34.42), (174.1, -35.2), (174.5, -35.8), (174.8, -36.3), (175.5, -36.5), (175.9, -37.1), (176.2, -37.6), (177.0, -37.95),
        (178.55, -37.69), (178.0, -38.7), (177.9, -39.15), (176.9, -39.5), (176.6, -40.5), (176.2, -40.9), (175.3, -41.6), (174.8, -41.35), (174.95, -40.98),
        (175.2, -40.45), (175.0, -39.95), (174.3, -39.6), (173.75, -39.28), (174.05, -39.05), (174.6, -38.7), (174.8, -38.07), (174.85, -37.8),
        (174.6, -37.05), (174.2, -36.4), (173.8, -35.9), (173.35, -35.5), (173.0, -35.0)]
NZ_S = [(172.7, -40.5), (173.3, -41.27), (173.9, -40.8), (174.27, -41.73), (173.7, -42.4), (173.1, -43.75), (172.9, -43.85), (171.25, -44.4), (171.0, -45.1),
        (170.7, -45.88), (169.8, -46.45), (168.35, -46.6), (167.6, -46.2), (166.6, -46.15), (166.5, -45.5), (167.0, -45.0), (167.9, -44.6), (169.0, -43.88),
        (170.95, -42.7), (171.2, -42.45), (171.6, -41.75), (172.1, -40.8)]
CHAT = [(183.15, -43.75), (183.4, -43.72), (183.6, -43.78), (183.75, -43.9), (183.7, -44.05), (183.55, -44.0), (183.45, -44.1), (183.3, -44.05), (183.25, -43.95), (183.1, -43.9)]
PITT = [(183.72, -44.22), (183.82, -44.24), (183.8, -44.3), (183.7, -44.29)]


class Map:
    SC = 2                                                    # plate at 2x for the push-in
    def __init__(self):
        S = self.SC; w, h = W * S, H * S; self.w, self.h = w, h
        self.ppd = 67.5 * S; self.lon0, self.lat0 = 176.0, -40.9
        P = lambda pts: [self.xy(lo, la) for lo, la in pts]
        paper = kit.paper_bg(w, h, 41)
        seab = warp(ellipse_mask(h, w, w / 2, h / 2, w * 0.47, h * 0.46), 60, 220, 42)
        sea = wash(seab, "#5FA8C4", 43, var=0.15, edge=0.5, color2="#2E78A8"); strokes(sea, seab, ["#78C0D4", "#3A88B4", "#A0D8E0"], 1400, (40, 140), (4, 8), 0, 6, 0.22, 44)
        self.sea_base, self.sea = seab, sea
        nz = np.maximum(poly_mask(h, w, P(NZ_N)), poly_mask(h, w, P(NZ_S))); nz = np.maximum(nz, ellipse_mask(h, w, *self.xy(167.9, -47.0), 14 * S, 10 * S))
        nz = warp(nz, 2 * S, 30, 45); self.nz_m = nz
        L = Layer(h, w); L.part(nz, "#B8C27A", "#7E8A4A", (-0.6, -0.5), 10 * S, 46, line="#4A5228", lw=2 * S, hi="#D8D898")
        strokes(L.img, nz, ["#9AAE62", "#C8C080", "#7E9A52"], 900, (8, 26), (2, 4), -60, 30, 0.4, 47); self.nz = L.finish(48)
        ch = np.maximum(poly_mask(h, w, P(CHAT)), poly_mask(h, w, P(PITT))); ch = warp(ch, 1.2, 10, 49); self.ch_m = ch
        L = Layer(h, w); L.part(ch, "#D8B86A", "#9A7A3A", (-0.6, -0.5), 4 * S, 50, line="#5A4218", lw=1.6 * S, hi="#F0D898")
        lx, ly = self.xy(183.55, -43.9); L.fill(ell(h, w, lx, ly, 10 * S, 7 * S) * ch, "#6AB0C4")        # Te Whanga lagoon
        self.ch = L.finish(51)
        self.a = np.array(self.xy(173.15, -43.8)); self.b = np.array(self.xy(183.1, -43.85))
        self.nzt = kit.tab("NEW ZEALAND", "#F2C230", "#B8861E", 46 * S, 61)
        self.kmt = kit.tab("800 KM", "#F4ECD8", "#B8A880", 38 * S, 62)
        self.cht = kit.tab("CHATHAM ISLANDS", "#E8862F", "#9E4A1C", 46 * S, 63)
        self.rek = kit.tab("RĒKOHU", "#E04A9C", "#7A3B9E", 64 * S, 64)
        self.t0 = cue("न्यूजी", 93.4); self.t_800 = cue("800", 94.7); self.t_isl = cue("द्वीप", 99.1); self.t_ch = cue("Chatham", 100.9)
        self.t_name = cue("नाम", 105.7) - 1.6; self.t_rek = cue("रेको", 106.7)
        rng = np.random.default_rng(5); self.clouds = []
        for k in range(5):
            m = np.zeros((300 * S // 2, 600 * S // 2), np.float32); hh, ww = m.shape
            for j in range(6): m = np.maximum(m, ellipse_mask(hh, ww, ww / 2 + (j - 2.5) * ww * 0.12, hh * 0.55 + (j % 2) * -hh * 0.1, ww * 0.16, hh * 0.25))
            m = warp(blur(m, 7), 6, 30, 70 + k); self.clouds.append((rng.uniform(0, w), rng.uniform(0, h), wash(m, "#FFFFFF", 80 + k, edge=0.12, var=0.03, gran=0), wash(m, "#2E5F9A", 90 + k, edge=0, alpha=0.35)))

    def xy(self, lon, lat):
        return (self.w / 2 + (lon - self.lon0) * self.ppd * np.cos(np.radians(41)), self.h / 2 - (lat - self.lat0) * self.ppd)

    def frame(self, t):
        S = self.SC; u = t - self.t0; f = np.dstack([pt.paper(1, 1, 1)[0, 0] * np.ones((self.h, self.w, 3), np.float32), np.ones((self.h, self.w), np.float32)]) if False else None
        lay = kit.paper_bg(self.w, self.h, 41) if not hasattr(self, "_paper") else self._paper.copy()
        if not hasattr(self, "_paper"): self._paper = lay.copy()
        p = np.clip(u / 1.0, 0, 1); s = self.sea.copy(); s[..., 3] *= pt.bloom_mask(self.sea_base, ease(p), 7, 80) if p < 1 else 1; over(lay, s)
        p = np.clip((u - 0.3) / 0.8, 0, 1)
        if p > 0: n = self.nz.copy(); n[..., 3] *= pt.bloom_mask(self.nz_m, ease(p), 8, 40) if p < 1 else 1; over(lay, n)
        if t > self.t0 + 0.9:
            q = np.clip((t - self.t0 - 0.9) * 4, 0, 1); r = pt.unfold(self.nzt, q); over(lay, r, int(self.xy(170.5, -38.2)[0] - r.shape[1] / 2), int(self.xy(170.5, -38.2)[1]))
        p = np.clip((t - self.t_800 + 0.3) / 1.6, 0, 1)
        if p > 0:                                               # dotted measuring line east
            Lm = Layer(self.h, self.w); e = self.a + (self.b - self.a) * ease(p); n = int(np.linalg.norm(e - self.a) / (14 * S))
            for k in range(0, n, 2):
                q0 = self.a + (self.b - self.a) * (k / max(1, n)) * ease(p); q1 = self.a + (self.b - self.a) * ((k + 1) / max(1, n)) * ease(p)
                Lm.line([tuple(q0), tuple(q1)], 5 * S, "#FFF8E8", taper=(1, 1, 1))
            Lm.fill(ell(self.h, self.w, *self.a, 7 * S, 7 * S), "#B8302A"); over(lay, Lm.img)
            if t > self.t_800 + 0.2:
                r = pt.unfold(self.kmt, min(1, (t - self.t_800 - 0.2) * 4)); mid = (self.a + self.b) / 2; over(lay, r, int(mid[0] - r.shape[1] / 2), int(mid[1] - r.shape[0] - 14 * S))
        p = np.clip((t - self.t_isl + 0.4) / 0.8, 0, 1)
        if p > 0: c = self.ch.copy(); c[..., 3] *= pt.bloom_mask(self.ch_m, ease(p), 9, 20) if p < 1 else 1; over(lay, c)
        for (x, y, c, sh) in self.clouds:
            dx = u * 24 * 1.2 * S; over(lay, sh, int((x + dx) % self.w - 300) + 26 * S, int(y) + 20 * S); over(lay, c, int((x + dx) % self.w - 300), int(y))
        cxy = np.array(self.xy(183.45, -43.95))
        if t > self.t_ch:
            q = min(1, (t - self.t_ch) * 4) * (1 - np.clip((t - self.t_rek + 0.3) * 3, 0, 1))
            if q > 0: r = pt.unfold(self.cht, q); over(lay, r, int(cxy[0] - r.shape[1] / 2), int(cxy[1] - r.shape[0] - 40 * S))
        if t > self.t_rek - 0.4:                                # pin grows, RĒKOHU flag pops
            p = np.clip((t - self.t_rek + 0.4) / 0.4, 0, 1); top = cxy[1] - 150 * S * ease(p)
            Lp = Layer(self.h, self.w); Lp.line([tuple(cxy), (cxy[0], top)], 4 * S, "#7A2A5A", taper=(1, 1, 1)); Lp.fill(ell(self.h, self.w, *cxy, 6 * S, 6 * S), "#7A2A5A"); over(lay, Lp.img)
            if t > self.t_rek: r = pt.unfold(self.rek, min(1, (t - self.t_rek) * 4)); over(lay, r, int(cxy[0] - r.shape[1] / 2), int(top - r.shape[0] + 10 * S))
        # camera: whole map, then push toward the Chathams after the islands are named
        z = 1.0 / S * (1.0 + 0.02 * u); fx, fy = self.w / 2 - W / 2, self.h / 2 - H / 2
        pz = ease_io(np.clip((t - self.t_ch - 1.0) / 4.5, 0, 1), 0.4, 0.4)
        zoom = z * (1 + 0.9 * pz); target = cxy * pz + np.array([self.w / 2, self.h / 2]) * (1 - pz)
        return view(lay, target[0] - W / 2, target[1] - H / 2 - 150 * S * pz, zoom)[..., :3]


# ================================================================== M. the voyage (107.6 - 115.3)
def waka(s=1.0, seed=0):
    h, w = int(360 * s), int(560 * s); L = Layer(h, w); k = s; P = lambda pts: [(x * k, y * k) for x, y in pts]
    for dy in (0, 24):
        hull = shape(h, w, P([(30, 290 + dy), (520, 284 + dy), (548, 270 + dy), (500, 312 + dy), (70, 318 + dy)])); L.part(hull, "#6A4226", "#3A2212", (-0.6, -0.5), 10 * k, seed + dy, line="#1A0C04", lw=2, hi="#8E5E38")
    L.fill(shape(h, w, P([(120, 282), (430, 280), (430, 292), (120, 294)]), smooth=False), "#8A6A42")
    for mx, sw_ in ((210, 1), (360, 1)):
        sail = shape(h, w, P([(mx, 280), (mx - 70, 40), (mx - 10, 30), (mx + 60, 120), (mx + 20, 280)]))
        L.part(sail, "#E8D2A0", "#B49A68", (-0.6, -0.5), 20 * k, seed + mx, line="#5A4420", lw=2)
        L.line(P([(mx - 70, 40), (mx + 60, 120)]), 3, "#C8501E", taper=(1, 1, 1)); L.line(P([(mx, 280), (mx - 70, 40)]), 4, "#4A2E14", taper=(1, 1, 1))
    for k2 in range(6):
        sp = kit.silhouette_person(0.28 * s, "#2A1A12"); over(L.img, sp, int((120 + k2 * 60) * k), int(286 * k - sp.shape[0] * 0.55))
    return L.finish(seed + 7)


class Voyage:
    def __init__(self):
        w, h = W + 600, H; s = 71
        img = kit.sky(h, w, [(0, "#5A90C0"), (0.5, "#A8CCE0"), (0.62, "#E0E8E4"), (1, "#E0E8E4")], s, clouds=10, band=(0.05, 0.5))
        self.bg = kit.sea(img, 640, ("#5AA0B8", "#2E7898", "#1A5070"), s + 1, n=2600)
        self.storm = kit.sky(h, w, [(0, "#3A4A5A"), (0.5, "#6A7A86"), (0.62, "#8A9496"), (1, "#8A9496")], s + 5, clouds=12, cloud_col="#9AA2A8", under="#4A5260", band=(0.05, 0.55))
        self.waka = waka(1.3, 3)
        self.waves = []
        for k in range(3):
            L = Layer(h, w + 400); m = np.zeros((h, w + 400), np.float32); y0 = 820 + k * 90
            xs = np.arange(w + 400); top = y0 + 26 * np.sin(xs / (120 + 30 * k) + k) + 12 * np.sin(xs / 47 + 2 * k)
            m = (np.arange(h)[:, None] > top[None, :]).astype(np.float32); m = blur(m, 3)
            L.fill(m, ["#3A88A8", "#2A6E90", "#1A5476"][k]); strokes(L.img, m, ["#5AA8C0", "#1E5E80", "#E8F6F4"], 900, (30, 120), (3, 7), 0, 4, 0.35, s + 10 + k)
            crest = np.clip(m - np.roll(m, 8, 0), 0, 1); L.fill(warp(crest, 3, 10, k), "#F2FAF8", 0.9); self.waves.append(L.img)
        self.t0 = 107.4; self.t_hard = cue("आसान", 114.1)

    def frame(self, t):
        u = t - self.t0; cx = 120 + u * 24 * 1.2
        f = view(self.bg, cx * 0.5, 0, 1.0)[..., :3].copy()
        d = np.clip((t - self.t_hard + 0.6) / 1.4, 0, 1)
        if d > 0: f = f * (1 - d) + view(self.storm, cx * 0.5, 0, 1.0)[..., :3] * d
        comp(f, view(self.waves[0], (cx * 0.8 + u * 24 * 2) % 400, 0))
        bob = 14 * np.sin(u * 1.6); rock = 2.5 * np.sin(u * 1.6 + 0.8)
        M = cv2.getRotationMatrix2D((self.waka.shape[1] / 2, self.waka.shape[0] * 0.8), rock, 1.0)
        wk = cv2.warpAffine(self.waka, M, (self.waka.shape[1], self.waka.shape[0])); kit.put(f, wk, 700 + u * 10, 520 + bob)
        for k in (1, 2): comp(f, view(self.waves[k], (cx * (1.0 + 0.3 * k) + u * 24 * (3 + k)) % 400, 0))
        return f


# ================================================================== N. the hard land: cold, wind, poor soil (115.3 - 121.2)
class HardLand:
    def __init__(self):
        w, h = W + 500, H + 60; s = 81
        img = kit.sky(h, w, [(0, "#4E5A66"), (0.5, "#7E8890"), (1, "#9AA2A6")], s, clouds=12, cloud_col="#A6ACB0", under="#5A6270", band=(0.02, 0.5))
        img = kit.sea(img, 620, ("#6A8088", "#4A6470", "#2E4A58"), s + 1, n=1600)
        img, _ = kit.land(img, [(-40, 700), (500, 650), (1000, 670), (1500, 700), (w + 40, 690), (w + 40, h), (-40, h)], "#6A6448", "#46402E", "#8E8660", s + 2, grass=("#7A7A50", "#5A5A3A", "#9A9A68"), n=1800)
        rng = np.random.default_rng(s); L = Layer(h, w)
        for k in range(5):                                       # wind-bent trees
            x = 300 + k * 420 + rng.uniform(-60, 60); y = 690 + rng.uniform(-10, 20)
            tr = shape(h, w, [(x - 10, y), (x - 6, y - 80), (x + 40, y - 150), (x + 110, y - 170), (x + 60, y - 130), (x + 14, y - 70), (x + 12, y)])
            L.part(tr, "#4A3A2E", "#2A1E16", (0.6, -0.5), 8, k, line="#140C08", lw=2)
            can = warp(np.maximum(ellipse_mask(h, w, x + 120, y - 170, 90, 34, -12), ellipse_mask(h, w, x + 60, y - 160, 60, 28, -8)), 6, 20, k)
            L.part(can, "#4A5A3A", "#2A3622", (0.6, -0.5), 14, k + 10, line="#141C0E", lw=2)
        for k in range(14):
            x = rng.uniform(0, w); y = rng.uniform(760, h); r = rng.uniform(30, 90)
            L.part(warp(ellipse_mask(h, w, x, y, r, r * 0.6), 6, 20, k + 30), "#6E6A66", "#3E3A38", (-0.6, -0.5), r * 0.3, k + 40, line="#1E1C1A", lw=2, hi="#9A9690")
        self.bg = over(img, L.finish(5)); self.fg = [kit.grass_fg(h, w, l, s + 7 + k, cols=("#5A5A3A", "#7A7A50", "#9A9A68", "#3A3A28")) for k, l in enumerate((0.6, 1.8))]
        self.rain = rng.uniform(0, 1, (500, 3)); self.t0 = cue("यहाँ", 115.3)

    def frame(self, t):
        u = t - self.t0; cx = 60 + u * 24 * 1.0
        f = view(self.bg, cx, 30, 1.0 + 0.006 * u)[..., :3].copy()
        g = 0.5 + 0.5 * np.sin(u * 2 * np.pi / 0.9); comp(f, view(self.fg[0], cx * 1.4, 60) * (1 - g) + view(self.fg[1], cx * 1.4, 60) * g)
        for x0, y0, v in self.rain:
            y = (y0 * H + t * 24 * (30 + 20 * v)) % H; x = (x0 * W + t * 24 * 12) % W
            cv2.line(f, (int(x), int(y)), (int(x - 10), int(y - 34)), (0.82, 0.86, 0.9), 1, cv2.LINE_AA)
        f = f * 0.97 + 0.03 * np.array([0.6, 0.65, 0.7], np.float32)
        return f


# ================================================================== O. fish, seals, seabirds (121.2 - 124.6)
class Food:
    def __init__(self):
        self.paper = kit.paper_bg(W, H, 51); V = []
        a = Layer(H, W); a.fill(warp(ellipse_mask(H, W, 400, 520, 300, 230), 14, 40, 1), "#6AA8C4")
        for k in range(5):
            x, y = 300 + (k % 3) * 110, 420 + (k // 3) * 120 + (k % 2) * 30
            fm = shape(H, W, [(x - 70, y), (x - 20, y - 30), (x + 40, y - 20), (x + 70, y), (x + 40, y + 20), (x - 20, y + 28)])
            a.part(fm, "#3E6E8E", "#1E4A66", (-0.6, -0.5), 8, k, line="#0E2434", lw=2, hi="#7AA8C8"); a.fill(shape(H, W, [(x + 60, y), (x + 100, y - 30), (x + 96, y + 30)]), "#2E5E7E")
            a.fill(ell(H, W, x - 46, y - 6, 5, 5), "#F4F0E8")
        V.append(kit.Vignette(a.finish(2), 400, 520, 300, 230, cue("मचलियों", 121.2) - 0.25, 0.8, 21))
        a = Layer(H, W); a.fill(warp(ellipse_mask(H, W, 960, 560, 300, 230), 14, 40, 2), "#9AB8C0")
        rock = shape(H, W, [(760, 760), (820, 650), (1000, 620), (1160, 660), (1200, 760)]); a.part(rock, "#7A746E", "#4A4644", (-0.6, -0.5), 20, 3, line="#22201E", lw=2)
        seal = shape(H, W, [(820, 640), (880, 590), (980, 560), (1060, 540), (1100, 500), (1130, 510), (1120, 560), (1080, 600), (990, 640)])
        a.part(seal, "#6A5A50", "#3E322C", (-0.6, -0.5), 14, 4, line="#1A1410", lw=2.2, hi="#9A8A7E"); a.fill(ell(H, W, 1112, 518, 5, 5), "#0A0604")
        V.append(kit.Vignette(a.finish(3), 960, 560, 300, 230, cue("सील", 121.9) - 0.2, 0.8, 22))
        a = Layer(H, W); a.fill(warp(ellipse_mask(H, W, 1520, 500, 300, 230), 14, 40, 3), "#C8D8E0")
        self.birds = [(1420 + k * 60, 420 + (k % 3) * 50, k) for k in range(5)]
        V.append(kit.Vignette(a.finish(4), 1520, 500, 300, 230, cue("पक्षियों", 123.0) - 0.3, 0.8, 23))
        self.V = V; self.t_b = cue("पक्षियों", 123.0) - 0.1

    def frame(self, t):
        f = self.paper.copy()
        for v in self.V:
            l = v.layer(t)
            if l is not None: over(f, l)
        if t > self.t_b:
            for x0, y0, k in self.birds:
                x = x0 + (t - self.t_b) * 24 * 1.4; y = y0 + 6 * np.sin(t * 2 + k); fl = np.sin(t * 6 + k)
                cv2.polylines(f, [np.int32([[x - 30, y - 14 * fl], [x - 10, y - 4], [x, y], [x + 10, y - 4], [x + 30, y - 14 * fl]])], False, (0.15, 0.15, 0.18, 1), 4, cv2.LINE_AA)
        return view(f, 0, 0, 1.0 + 0.012 * (t - 121.0))[..., :3]


# ================================================================== P. the people who became Moriori (124.6 - 129)
class Family:
    def __init__(self):
        w, h = W + 400, H; s = 91
        img = kit.sky(h, w, [(0, "#5A7AA8"), (0.4, "#C8A8A8"), (0.58, "#F6C88A"), (0.62, "#FBE0A8"), (1, "#FBE0A8")], s, clouds=8, cloud_col="#F8D8C0", under="#B88A9A", band=(0.05, 0.45))
        img = kit.sea(img, 600, ("#E8B890", "#7A8AA0", "#4A5A7A"), s + 1, n=1600)
        img = over(img, wash(blur(ellipse_mask(h, w, 1300, 560, 60, 60), 7), "#FFF2C8", 1, edge=0, gran=0))
        img, _ = kit.land(img, [(-40, 820), (500, 760), (1100, 740), (1500, 780), (w + 40, 800), (w + 40, h), (-40, h)], "#7A6A3A", "#4E4226", "#A89060", s + 2, light=(0.8, -0.4), grass=("#9A8A4A", "#7A6A3A", "#C8B070"), n=1500)
        spec = [("stand_back", 2.3, kit.SEAL, False, 0), ("stand_back", 2.1, kit.FLAX, False, 1), ("stand_back", 1.35, kit.FLAX, False, 2), ("stand_back", 1.15, ("#8A6A4A", "#5A4028", "#B08C64", "#2A1A0C"), False, 3)]
        self.people = [(kit.person(k_, s_, cloak=c_, seed=400 + i, light=(0.8, -0.3), rim="#FFE4B0"), 640 + i * 150 + (40 if i > 1 else 0)) for k_, s_, c_, b_, i in spec]
        self.bg = img; self.tab = kit.tab("MORIORI", "#E8862F", "#9E4A1C", 70, 71)
        self.t0 = 124.5; self.t_name = cue("मोरियोरी", 126.6)

    def frame(self, t):
        u = t - self.t0; f = view(self.bg, 100 + u * 24 * 0.8, 0, 1.0 + 0.008 * u)[..., :3].copy()
        for p, x in self.people:
            kit.put(f, p, x - u * 24 * 0.8, 790 - p.shape[0])
        if t > self.t_name: kit.put(f, pt.unfold(self.tab, min(1, (t - self.t_name) * 4)), 1080, 220)
        return f
