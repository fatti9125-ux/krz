"""P02 map, P03 paper montage + storm, P04 portrait, P05 particle dissolve + finale, plus the flax occlusion wipe."""
import numpy as np, cv2
import pt, characters as ch, characters_v2 as ch2
from pt import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over, view, comp, ease, ease_io
from characters import spline, smask, sline, paint_on, part

PAPER_W = W + 1800


def blink_val(t, t0, close=3, shut=1, opn=2):
    f = (t - t0) * 24
    if f < 0 or f > close + shut + opn: return 0.0
    if f < close: return f / close
    if f < close + shut: return 1.0
    return 1 - (f - close - shut) / opn


def path_pts(pts, n=400):
    P = spline(pts, 40, closed=False); seg = np.hypot(*np.diff(P, axis=0).T); s = np.r_[0, np.cumsum(seg)]
    u = np.linspace(0, s[-1], n); return np.c_[np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])]


# ------------------------------------------------------------------ flax occlusion wipe (FG occluder, screen space)
class FlaxWipe:
    def __init__(self, seed=700):
        w, h = int(W * 2.8), H; img = np.zeros((h, w, 4), np.float32); x0, x1 = int(W * 0.85), int(W * 1.95)
        core = np.zeros((h, w), np.float32); core[:, x0:x1] = 1; core = warp(blur(core, 41), 60, 120, seed)
        lay = wash(core, "#1E2A1C", seed, color2="#121A12", edge=0.2); img = over(img, lay)
        rng = np.random.default_rng(seed); tmp = np.zeros((h, w, 3), np.float32); a = np.zeros((h, w), np.float32)
        cols = [hexc(c) for c in ("#1C2A18", "#2C4022", "#3B5A2A", "#13200F", "#4E3A2A")]
        for _ in range(240):
            x = rng.uniform(x0 - 700, x1 + 700); base = (x, h + 40); L = rng.uniform(500, 1300)
            lean = rng.normal(0, 0.45) * L * 0.5; tip = (x + lean, h - L)
            mid = (x + lean * 0.3 + rng.normal(0, 40), h - L * 0.55); wd = rng.uniform(24, 70)
            P = spline([base, mid, tip], 20, closed=False); n = len(P); left = []; right = []
            for i in range(n - 1):
                d = P[i + 1] - P[i]; nrm = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-6); k = wd * (1 - i / (n - 1)) ** 0.8
                left.append(P[i] + nrm * k / 2); right.append(P[i] - nrm * k / 2)
            poly = np.array(left + [P[-1]] + right[::-1], np.int32); c = cols[rng.integers(len(cols))]
            cv2.fillPoly(tmp, [poly], c.tolist(), cv2.LINE_AA); cv2.fillPoly(a, [poly], 1.0, cv2.LINE_AA)
            cv2.polylines(tmp, [np.int32(P)], False, (c * 1.5).tolist(), 2, cv2.LINE_AA)
        img = over(img, np.dstack([tmp, np.clip(a, 0, 1)]))
        rim = np.clip(img[..., 3] - np.roll(img[..., 3], 5, 1), 0, 1); paint_on(img, rim, "#E8B070", 0.35)
        self.img = img; self.x0, self.x1 = x0, x1

    def frame(self, f, t, t0, t1):
        p = ease_io((t - t0) / (t1 - t0), 0.3, 0.3); xoff = W - p * (self.img.shape[1])
        tmp = np.zeros((H, W, 4), np.float32); over(tmp, self.img, int(xoff), 0); comp(f, tmp)
        return xoff

    def switch_time(self, t0, t1):
        """First time the solid core spans the whole screen."""
        for t in np.linspace(t0, t1, 400):
            p = ease_io((t - t0) / (t1 - t0), 0.3, 0.3); xoff = W - p * self.img.shape[1]
            if xoff + self.x0 + 60 <= 0 and xoff + self.x1 - 60 >= W: return t
        return (t0 + t1) / 2


# ------------------------------------------------------------------ paper map + montage (one wide sheet of paper)
class PaperSheet:
    def __init__(self, ev, seed=800):
        self.ev = ev; h, w = H, PAPER_W; self.paper = pt.paper(h, w, seed)
        self.sea_base = warp(ellipse_mask(h, w, 990, 560, 830, 440), 40, 160, seed + 1)
        self.sea = wash(self.sea_base, "#5FB6C9", seed + 2, var=0.18, edge=0.55, color2="#2F7FB0")
        strokes(self.sea, self.sea_base, ["#7CCAD3", "#3B8CB8", "#9ED8DA"], 900, (30, 120), (3, 7), 0, 6, 0.25, seed + 3)
        isl = [(1080, 520), (1130, 430), (1240, 392), (1330, 420), (1420, 400), (1470, 470), (1440, 560), (1380, 640), (1270, 690), (1160, 660), (1090, 600)]
        self.island_m = smask(h, w, isl, 6, seed + 4)
        shal = blur(cv2.dilate((self.island_m > 0.5).astype(np.uint8), np.ones((55, 55), np.uint8)).astype(np.float32), 41)
        self.shallows = wash(np.clip(shal - self.island_m, 0, 1), "#A9E2DC", seed + 5, edge=0.1, alpha=0.8)
        il = part(self.island_m, "#9BBE6A", "#5F7E3E", "#C9D88A", seed + 6, (-0.5, -0.6), 30, 500, (8, 26), (2, 4), 0.7)
        oc = wash(np.clip(self.island_m - np.roll(self.island_m, (6, 6), (0, 1)), 0, 1), "#C9A25E", seed + 7, alpha=0.6)
        il = over(il, oc)
        for k, (x, y, r) in enumerate([(1500, 640, 22), (1530, 600, 14), (1060, 700, 16)]):
            mm = warp(ellipse_mask(h, w, x, y, r, r * 0.7), 3, 10, seed + 10 + k); il = over(il, part(mm, "#9BBE6A", "#5F7E3E", "#C9D88A", seed + 20 + k, (-0.5, -0.6), 0, 0))
        tw = poly_mask(h, w, [(1428, 432), (1432, 394), (1442, 394), (1446, 432)]); il = over(il, wash(tw, "#F4EEE2", 3, edge=0.2))
        il = over(il, wash(ellipse_mask(h, w, 1437, 392, 6, 6), "#FFC94A", 4, edge=0))
        self.island = il
        main = smask(h, w, [(-40, -40), (150, -40), (210, 150), (170, 330), (250, 520), (210, 700), (280, 880), (230, 1120), (-40, 1120)], 8, seed + 30)
        self.main_m = main; self.mainland = part(main, "#C9A86A", "#8E7448", "#E9D29A", seed + 31, (-0.5, -0.6), 80, 700, (10, 30), (2, 5), 0.7)
        self.clouds = []
        for k, (x, y, rx) in enumerate([(640, 250, 170), (1560, 290, 200), (420, 860, 150), (1800, 820, 160)]):
            m = np.zeros((360, rx * 3), np.float32)
            for j in range(6):
                m = np.maximum(m, ellipse_mask(360, rx * 3, rx * 1.5 + (j - 2.5) * rx * 0.33, 190 + (j % 2) * -22, rx * 0.42, 70))
            m = warp(blur(m, 9), 8, 30, seed + 40 + k)
            c = wash(m, "#FFFFFF", seed + 50 + k, edge=0.15, var=0.03, gran=0.0)
            sh = wash(m, "#2E5F9A", seed + 60 + k, edge=0.0, alpha=0.38)
            self.clouds.append((x - rx * 1.5, y - 190, c, sh))
        self.route = path_pts([(240, 760), (600, 880), (1000, 870), (1420, 770), (1700, 560), (1900, 330), (2150, 160)])
        self.flag = pt.ribbon("LANTERN ISLE", "#E04A9C", "#7A3B9E", size=58, seed=11)
        self.road = pt.ribbon("THE WHALING ROAD", "#F2C230", "#B8861E", size=46, seed=12)
        self.build_montage(seed + 100)

    # ---- montage vignettes (right half of the sheet)
    def build_montage(self, seed):
        h, w = H, PAPER_W
        self.tower_m = smask(h, w, [(1880, 260), (2050, 140), (2300, 150), (2460, 300), (2480, 560), (2420, 820), (2200, 930), (1960, 860), (1860, 620)], 30, seed)
        sky = pt.gradient_v(h, w, [(0, "#0F1E3F"), (0.55, "#24497A"), (0.8, "#3C6F8E"), (1, "#3C6F8E")])
        tv = np.dstack([sky, np.ones((h, w), np.float32)])
        rng = np.random.default_rng(seed)
        for _ in range(140):
            x, y = rng.uniform(1850, 2500), rng.uniform(140, 650); r = rng.uniform(1, 2.6); cv2.circle(tv, (int(x), int(y)), int(r + 0.5), (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
        moon = ellipse_mask(h, w, 2340, 260, 30, 30) * (1 - ellipse_mask(h, w, 2354, 252, 28, 28)); tv = over(tv, wash(moon, "#FFF3D2", 1, edge=0))
        cliff = smask(h, w, [(1840, 940), (1880, 760), (2000, 700), (2140, 690), (2260, 720), (2380, 780), (2500, 900), (2500, 1000), (1840, 1000)], 6, seed + 1)
        tv = over(tv, part(cliff, "#3E3A55", "#1C1A2C", "#6A6390", seed + 2, (-0.6, -0.5), 60, 500, (10, 30), (3, 6)))
        tx, ty = 2180, 700
        tower = smask(h, w, [(tx - 46, ty), (tx - 32, ty - 330), (tx + 32, ty - 330), (tx + 46, ty)], 0.8, seed + 3)
        tl = part(tower, "#E4DED4", "#8C8AA6", "#FFFFFF", seed + 4, (-0.6, -0.4), 90, 80)
        for k in range(3):
            band = poly_mask(h, w, [(tx - 50, ty - 70 - 90 * k), (tx + 50, ty - 70 - 90 * k), (tx + 50, ty - 46 - 90 * k), (tx - 50, ty - 46 - 90 * k)]) * tower
            tl[..., :3] = tl[..., :3] * (1 - band[..., None] * 0.85) + hexc("#A9402F") * band[..., None] * 0.85
        tv = over(tv, tl)
        lamp = poly_mask(h, w, [(tx - 26, ty - 330), (tx - 26, ty - 380), (tx + 26, ty - 380), (tx + 26, ty - 330)])
        tv = over(tv, wash(lamp, "#2B2A3A", 5, edge=0.1))
        tv = over(tv, wash(poly_mask(h, w, [(tx - 38, ty - 380), (tx, ty - 420), (tx + 38, ty - 380)]), "#A9402F", 6))
        keeper = smask(h, w, [(tx - 120, ty + 10), (tx - 112, ty - 50), (tx - 100, ty - 62), (tx - 88, ty - 50), (tx - 82, ty + 10)], 0.5, 7)
        kh = ellipse_mask(h, w, tx - 100, ty - 74, 11, 12); tv = over(tv, wash(np.maximum(keeper, kh), "#151320", 8, edge=0))
        self.tower_v = tv; self.lamp_xy = (tx, ty - 355); self.torch_xy = (tx - 80, ty - 60)
        self.ship_m = smask(h, w, [(2520, 470), (2760, 400), (3100, 410), (3380, 500), (3420, 720), (3300, 920), (2980, 980), (2650, 940), (2500, 760)], 30, seed + 10)
        sv = np.dstack([pt.gradient_v(h, w, [(0, "#1B2E55"), (0.5, "#35608C"), (0.62, "#4D86A0"), (0.63, "#21507E"), (1, "#14355E")]), np.ones((h, w), np.float32)])
        sea = np.zeros((h, w), np.float32); sea[int(0.63 * h):] = 1
        strokes(sv, sea, ["#2D6A99", "#1A4473", "#5A9AB8"], 800, (30, 100), (2, 5), 0, 3, 0.4, seed + 11)
        self.ship_bg = sv
        S = 1.0; sw, sh = 520, 460; shp = np.zeros((sh, sw, 4), np.float32); bx, by = 260, 380
        hull = smask(sh, sw, [(bx - 200, by - 40), (bx + 210, by - 50), (bx + 170, by + 20), (bx - 160, by + 24)], 1, 1)
        shp = over(shp, part(hull, "#5A3A2A", "#2C1A12", "#8A5E40", 2, (-0.6, -0.5), 0, 0))
        for k, (mx, top) in enumerate([(-110, 120), (10, 60), (120, 110)]):
            mast = poly_mask(sh, sw, [(bx + mx - 3, by - 44), (bx + mx - 3, top), (bx + mx + 3, top), (bx + mx + 3, by - 44)])
            shp = over(shp, wash(mast, "#3A2618", 3 + k, edge=0))
            for j in range(3):
                y0 = top + 20 + j * (by - 70 - top) / 3; y1 = y0 + (by - 70 - top) / 3 - 10; wd = 62 - j * 4 + (12 if k == 1 else 0)
                sail = smask(sh, sw, [(bx + mx - wd, y0), (bx + mx + wd, y0), (bx + mx + wd + 6, y1), (bx + mx, y1 + 6), (bx + mx - wd - 6, y1)], 0.8, 10 + k * 3 + j)
                sl = wash(sail, "#F1E6CF", 20 + k * 3 + j, var=0.06, edge=0.35, color2="#D9CBB0"); sl[..., :3] *= np.linspace(1.04, 0.86, sw)[None, :, None]; shp = over(shp, sl)
        self.ship = shp

    def frame(self, t):
        ev = self.ev; f = self.paper.copy(); h, w = H, PAPER_W
        lay = np.zeros((h, w, 4), np.float32)
        p = (t - ev["map_sea_bloom"][0]) / (ev["map_sea_bloom"][1] - ev["map_sea_bloom"][0])
        if p > 0:
            m = pt.bloom_mask(self.sea_base, min(1, ease(p)), 801, 60); s = self.sea.copy(); s[..., 3] *= m; over(lay, s)
        p = (t - ev["island_reveal"][0]) / (ev["island_reveal"][1] - ev["island_reveal"][0])
        if p > 0:
            ys = np.arange(h, dtype=np.float32)[:, None]; thr = 700 - ease(min(1, p)) * 330
            rv = np.clip((ys - thr + 40 * noise(h, w, 30, 5, 2)) / 20, 0, 1) if p < 1 else 1
            sh = self.shallows.copy(); sh[..., 3] *= rv; over(lay, sh); il = self.island.copy(); il[..., 3] *= rv; over(lay, il)
        p = (t - ev["mainland_bloom"][0]) / (ev["mainland_bloom"][1] - ev["mainland_bloom"][0])
        if p > 0:
            mm = self.mainland.copy(); mm[..., 3] *= pt.bloom_mask(self.main_m, min(1, ease(p)), 807, 50); over(lay, mm)
        # route (dotted, drawn on), vessel + wake
        p = (t - ev["route_draw"][0]) / (ev["route_draw"][1] - ev["route_draw"][0])
        if p > 0:
            n = int(len(self.route) * min(1, ease(p))); rm = np.zeros((h, w), np.float32)
            for i in range(0, n - 4, 9): cv2.line(rm, tuple(np.int32(self.route[i])), tuple(np.int32(self.route[i + 4])), 1.0, 5, cv2.LINE_AA)
            over(lay, pt.rgba(np.zeros((h, w, 3), np.float32) + hexc("#FFF8E6"), rm * 0.9))
        p = (t - ev["vessel_move"][0]) / (ev["vessel_move"][1] - ev["vessel_move"][0])
        if p > 0:
            u = min(1, p) * 0.8; i = int(u * (len(self.route) - 1)); x, y = self.route[i]; d = self.route[min(i + 3, len(self.route) - 1)] - self.route[max(i - 3, 0)]
            ang = np.arctan2(d[1], d[0]); back = -np.array([np.cos(ang), np.sin(ang)]); nr = np.array([-back[1], back[0]])
            wk = np.zeros((h, w), np.float32)
            for sgn in (-1, 1):
                pts = np.int32([[x + back[0] * 14 * k + nr[0] * sgn * 3 * k, y + back[1] * 14 * k + nr[1] * sgn * 3 * k] for k in range(0, 10)])
                cv2.polylines(wk, [pts], False, 1.0, 3, cv2.LINE_AA)
            wk *= np.clip(1 - np.hypot(np.arange(w)[None, :] - x, np.arange(h)[:, None] - y) / 150, 0, 1)
            over(lay, pt.rgba(np.zeros((h, w, 3), np.float32) + hexc("#F6FFFF"), blur(wk, 3)))
            hull = np.int32([[x - 16, y], [x + 16, y], [x + 10, y + 7], [x - 10, y + 7]]); sail = np.int32([[x - 2, y - 2], [x + 2, y - 40], [x + 22, y - 4]])
            cv2.fillPoly(lay, [hull], (0.33, 0.22, 0.16, 1), cv2.LINE_AA); cv2.fillPoly(lay, [sail], (0.98, 0.96, 0.9, 1), cv2.LINE_AA)
        for (x, y, c, sh) in self.clouds:
            dx = (t - 15) * 24 * 1.1; over(lay, sh, int(x + dx + 30), int(y + 26)); over(lay, c, int(x + dx), int(y))
        p = (t - ev["pin_grow"][0]) / (ev["pin_grow"][1] - ev["pin_grow"][0])
        if p > 0:
            top = 470 - 150 * min(1, ease(p)); cv2.line(lay, (1262, 470), (1262, int(top)), (0.55, 0.2, 0.45, 1), 4, cv2.LINE_AA)
            cv2.circle(lay, (1262, 470), 7, (0.55, 0.2, 0.45, 1), -1, cv2.LINE_AA)
            if t >= ev["flag_lantern_isle"]:
                rb = pt.unfold(self.flag, min(1, (t - ev["flag_lantern_isle"]) * 4)); over(lay, rb, 1262 - rb.shape[1] // 2, int(top) - rb.shape[0] + 8)
        if t >= ev["ribbon_whaling_road"]:
            q = min(1, (t - ev["ribbon_whaling_road"]) * 2); s = 0.4 + 0.6 * ease(q)
            rb = cv2.resize(self.road, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); rb[..., 3] *= ease(min(1, q * 2))
            over(lay, rb, 760 - rb.shape[1] // 2, 960 - rb.shape[0] // 2)
        # montage vignettes
        p = (t - ev["tower_bloom"][0]) / (ev["tower_bloom"][1] - ev["tower_bloom"][0])
        if p > 0:
            tv = self.tower_v.copy(); tv[..., 3] *= pt.bloom_mask(self.tower_m, min(1, ease(p)), 811, 70)
            ig = t - ev["lantern_ignite"]
            if ig > 0:
                g = min(1, ig * 2.5) * (0.92 + 0.08 * np.sin(t * 9)); lx, ly = self.lamp_xy
                yy, xx = np.mgrid[0:h, 1700:2700].astype(np.float32); r = np.hypot(xx - lx, yy - ly)
                glow = (np.exp(-r / 26) * 1.0 + np.exp(-r / 160) * 0.45) * g
                a = np.arctan2(yy - ly, xx - lx); sweep = 0.35 * np.sin(ig * 0.9)
                beam = (np.exp(-((a - sweep) / 0.07) ** 2) + np.exp(-((a - np.pi - sweep) / 0.07) ** 2)) * np.clip(1 - r / 900, 0, 1) * 0.55 * g
                add = (glow + beam)[..., None] * hexc("#FFD98A") * self.tower_m[:, 1700:2700, None] * tv[:, 1700:2700, 3:4]
                tv[:, 1700:2700, :3] = np.clip(tv[:, 1700:2700, :3] + add, 0, 1)
            over(lay, tv)
        p = (t - ev["ship_bloom"][0]) / (ev["ship_bloom"][1] - ev["ship_bloom"][0])
        if p > 0:
            sv = self.ship_bg.copy(); over(sv, self.ship, int(2700 + (t - ev["ship_bloom"][0]) * 24 * 0.8 - 260), 690 - 380)
            yy, xx = np.mgrid[0:h, 2480:3440].astype(np.float32)
            beam = np.exp(-((yy - (560 + (xx - 2480) * -0.05)) / 60) ** 2) * np.clip(1 - (xx - 2480) / 900, 0, 1) * 0.35
            sv[:, 2480:3440, :3] = np.clip(sv[:, 2480:3440, :3] + beam[..., None] * hexc("#FFE2A0") * max(0, min(1, t - ev["lantern_ignite"])), 0, 1)
            sv[..., 3] = pt.bloom_mask(self.ship_m, min(1, ease(p)), 812, 70); over(lay, sv)
        comp(f, lay[..., :] if True else lay)
        # camera: slow push on the map, then pan right to the montage
        pp = ease_io((t - ev["pan_to_montage"][0]) / (ev["pan_to_montage"][1] - ev["pan_to_montage"][0]), 0.45, 0.45)
        cx = 60 + pp * 1540 + (t - 15) * 24 * 0.3
        zoom = 1.0 + 0.04 * min(1, max(0, (t - 15.3) / 7)) * (1 - pp)
        sheet = np.dstack([f, np.ones((h, w), np.float32)])
        return view(sheet, cx, 0, zoom)[..., :3]


# ------------------------------------------------------------------ storm (ink-splatter dark reveal + watcher eyes)
class Storm:
    def __init__(self, seed=900):
        h, w = H, W; yy = np.arange(h, dtype=np.float32)[:, None] / h
        self.field = np.clip((1 - yy) * 0.7 + noise(h, w, 90, seed, 4) * 0.3, 0, 1)
        bg = pt.gradient_v(h, w, [(0, "#14091C"), (0.45, "#3A1238"), (0.7, "#5A1A40"), (0.72, "#120A18"), (1, "#0A0610")])
        img = np.dstack([bg, np.ones((h, w), np.float32)])
        for k, (x, y, rx, ry, c) in enumerate([(500, 300, 520, 200, "#B0245A"), (1500, 260, 600, 220, "#8A1C5E"), (960, 520, 700, 140, "#C8343F")]):
            m = warp(blur(ellipse_mask(h, w, x, y, rx, ry), 61), 40, 120, seed + k)
            img = over(img, wash(m, c, seed + 10 + k, var=0.25, edge=0.5, alpha=0.55))
        strokes(img, (yy < 0.7) * np.ones((1, w), np.float32), ["#2A0F2E", "#4C1840", "#1A0A1E"], 1400, (60, 200), (6, 16), -10, 25, 0.35, seed + 20)
        sea = (yy > 0.72) * np.ones((1, w), np.float32)
        strokes(img, sea, ["#2A1A3A", "#3A2650", "#120A18"], 900, (40, 160), (3, 8), 0, 6, 0.5, seed + 21)
        shp = np.zeros((h, w), np.float32); bx, by = 1060, 790
        cv2.fillPoly(shp, [np.int32([[bx - 230, by - 30], [bx + 230, by - 40], [bx + 180, by + 20], [bx - 190, by + 22]])], 1.0, cv2.LINE_AA)
        for mx, top in ((-120, 520), (0, 470), (120, 530)):
            cv2.line(shp, (bx + mx, by - 34), (bx + mx, top), 1.0, 6, cv2.LINE_AA)
            for j in range(3):
                y0 = top + 20 + j * 80; cv2.fillPoly(shp, [np.int32([[bx + mx - 60, y0], [bx + mx + 60, y0 + 6], [bx + mx + 54, y0 + 66], [bx + mx - 58, y0 + 62]])], 0.95, cv2.LINE_AA)
        img = over(img, pt.rgba(np.zeros((h, w, 3), np.float32) + hexc("#07040A"), warp(shp, 2, 20, 3)))
        self.img = img
        rng = np.random.default_rng(seed); self.splat = [(rng.uniform(0, w), rng.uniform(0, 1), rng.uniform(4, 22)) for _ in range(260)]
        self.eyes = [(760, 300), (1160, 300)]

    def frame(self, f, t, ev):
        t0, t1 = ev["storm_erupt"]; p = (t - t0) / (t1 - t0)
        if p <= 0: return f
        prog = min(1.0, ease(p) * 1.08)
        m = np.clip((self.field - (1 - prog)) / 0.035, 0, 1)
        if prog < 1:
            sp = np.zeros((H, W), np.float32)
            for x, u, r in self.splat:
                y = (prog * 1.15 - (1 - u) * 0.25) * H
                if 0 < y < H and u < prog + 0.1: cv2.circle(sp, (int(x), int(y)), int(r), 1.0, -1, cv2.LINE_AA)
            m = np.maximum(m, sp * (1 - m) * 0.95)
        img = self.img.copy()
        if t > t1 and (int((t - t1) * 24) in (2, 3, 9)):                     # lightning flicker
            img[..., :3] = np.clip(img[..., :3] * 1.35 + 0.06, 0, 1)
        # watcher eyes in the storm cloud: open over 12 f, slow 9-frame blink (2/5/2)
        eo = (t - ev["watcher_eyes_open"]) * 24
        if eo > 0:
            open_ = min(1, eo / 12) * (1 - blink_val(t, ev["watcher_blink"], 2, 5, 2))
            for (x, y) in self.eyes:
                hw, hh = 150, 62 * max(0.04, open_)
                eye = np.zeros((H, W), np.float32)
                pts = [(x - hw, y)] + [(x + hw * np.cos(a), y - hh * np.sin(a)) for a in np.linspace(np.pi, 0, 20)] + [(x + hw * np.cos(a), y + hh * 0.8 * np.sin(a)) for a in np.linspace(0, np.pi, 20)]
                cv2.fillPoly(eye, [np.int32(pts)], 1.0, cv2.LINE_AA); eye = blur(eye, 3)
                yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot(xx - x + 10, yy - y)
                col = np.zeros((H, W, 3), np.float32) + hexc("#FBE9D8")
                iris = np.clip(52 - r, 0, 1); pup = np.clip(20 - r, 0, 1)
                col = col * (1 - iris[..., None]) + (hexc("#E07A1F") * (0.7 + 0.3 * np.clip(1 - r / 52, 0, 1))[..., None]) * iris[..., None]
                col = col * (1 - pup[..., None]) + hexc("#1A0A06") * pup[..., None]
                glow = np.exp(-np.hypot(xx - x, (yy - y) * 2) / 140) * 0.45 * min(1, eo / 12)
                img[..., :3] = np.clip(img[..., :3] + glow[..., None] * hexc("#FF9A4A"), 0, 1)
                img[..., :3] = img[..., :3] * (1 - eye[..., None]) + col * eye[..., None]
        img[..., 3] = m
        return comp(f, img)


# ------------------------------------------------------------------ portrait shot (P04)
class Portrait:
    def __init__(self, seed=1000):
        self.E = ch2.ElderMaren3Q(); h, w = H, W
        bg = pt.gradient_v(h, w, [(0, "#0B1630"), (0.55, "#1E3A63"), (0.7, "#2F5878"), (0.705, "#14304F"), (1, "#0D2038")])
        xs = np.linspace(1, 0, w, dtype=np.float32)[None, :, None]
        bg = bg + hexc("#FF9C4A") * 0.32 * xs ** 2.2
        img = np.dstack([bg, np.ones((h, w), np.float32)])
        strokes(img, np.ones((h, w), np.float32), ["#1A3256", "#28456E", "#132748"], 1500, (60, 200), (5, 12), 0, 8, 0.25, seed)
        rng = np.random.default_rng(seed)
        for _ in range(120):
            x, y = rng.uniform(0, w), rng.uniform(0, 0.55 * h); cv2.circle(img, (int(x), int(y)), int(rng.uniform(1, 2.5)), (1, 0.96, 0.85, 1), -1, cv2.LINE_AA)
        self.bg = img[..., :3]
        self.tab = pt.ribbon("ELDER MAREN", "#E8862F", "#9E4A1C", size=66, seed=21)
        self.embers = [(rng.uniform(0, 900), rng.uniform(0, H), rng.uniform(0.5, 1.6), rng.uniform(0, 6.28), rng.uniform(1.5, 3.5)) for _ in range(60)]
        self.place = (560, 20, 1.14)                               # x, y, scale of the 1200x1080 elder layer

    def frame(self, t, ev):
        lid = max(blink_val(t, ev["blink_1"]), blink_val(t, ev["blink_2"]))
        g0, g1 = ev["gaze_to_camera"], ev["gaze_back"]
        gz = -7.0
        if t >= g0: gz = -7 + 15 * min(1, (t - g0) * 12)
        if t >= g1: gz = 8 - 15 * min(1, (t - g1) * 12)
        el = self.E.render(lid, gz)
        hd = getattr(self.E, "hand", None)
        if hd is not None:          # lantern hand: pendulum sway about the grip, drawn in front of the cloak
            ang = 2.2 * np.sin(t * 1.25); M = cv2.getRotationMatrix2D((210, 46), ang, 1.0)
            hr = cv2.warpAffine(hd, M, (hd.shape[1], hd.shape[0])); el = over(el.copy(), hr, 40, 560)
        x, y, s = self.place; elr = cv2.resize(el, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        f = self.bg.copy()
        for (x0, y0, v, ph, r) in self.embers:
            yy = (y0 - (t * 24) * v * 1.2) % H; xx = x0 + 30 * np.sin(t * 0.8 + ph)
            cv2.circle(f, (int(xx), int(yy)), int(r), (1.0, 0.72, 0.35), -1, cv2.LINE_AA)
        tmp = np.zeros((H, W, 4), np.float32); over(tmp, elr, int(x), int(y)); comp(f, tmp)
        if hd is not None:          # lantern glow (additive), flickers
            gx, gy = x + (40 + 210) * s, y + (560 + 250) * s; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
            fl = 0.9 + 0.06 * np.sin(t * 11) + 0.04 * np.sin(t * 17.3)
            g = (np.exp(-np.hypot(xx - gx, yy - gy) / 70) * 0.35 + np.exp(-np.hypot(xx - gx, yy - gy) / 420) * 0.22) * fl
            f = np.clip(f + g[..., None] * pt.hexc("#FFB45A"), 0, 1)
        if t >= ev["ribbon_elder_maren"]:
            p = min(1, (t - ev["ribbon_elder_maren"]) * 4)
            q = max(0, min(1, (t - ev["ribbon_collapse"]) * 2))
            rb = pt.unfold(self.tab, p * (1 - q)) if q < 1 else None
            if rb is not None:
                tmp = np.zeros((H, W, 4), np.float32); over(tmp, rb, 150, 250); comp(f, tmp)
        t0 = ev["cut_portrait"]; z = 1.0 + 0.05 * min(1, (t - t0) / 9.0)
        return view(np.dstack([f, np.ones((H, W), np.float32)]), 0, 0, z)[..., :3]


# ------------------------------------------------------------------ finale (P05) + particle dissolve
class Finale:
    def __init__(self, seed=1100):
        h, w = H, W + 200
        sky = pt.gradient_v(h, w, [(0, "#081430"), (0.4, "#163460"), (0.6, "#2D5A80"), (0.62, "#3B6C8C"), (0.63, "#10294A"), (1, "#081A30")])
        img = np.dstack([sky, np.ones((h, w), np.float32)]); rng = np.random.default_rng(seed)
        strokes(img, np.ones((h, w), np.float32), ["#183A66", "#0E2246", "#22507A"], 1600, (60, 220), (5, 12), 0, 6, 0.25, seed)
        for _ in range(260):
            x, y = rng.uniform(0, w), rng.uniform(0, 0.58 * h); cv2.circle(img, (int(x), int(y)), int(rng.uniform(1, 2.8)), (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
        moon = ellipse_mask(h, w, 520, 210, 46, 46); img = over(img, wash(moon, "#FFF4D8", 3, edge=0.05, gran=0))
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        img[..., :3] += (np.exp(-np.hypot(xx - 520, yy - 210) / 140) * 0.25)[..., None] * hexc("#CFE0FF")
        gl = np.zeros((h, w), np.float32); gl[int(0.64 * h):, 380:660] = 1
        strokes(img, gl, ["#E6EEFF", "#AFC6EE"], 260, (14, 50), (2, 4), 0, 1, 0.6, seed + 1)
        head = smask(h, w, [(1300, 690), (1380, 600), (1520, 560), (1700, 560), (1880, 600), (2010, 660), (2130, 690)], 4, seed + 2)
        img = over(img, part(head, "#2B3352", "#141A30", "#4A567E", seed + 3, (-0.6, -0.5), 60, 400, (10, 30), (3, 6)))
        tx, ty = 1640, 572
        tower = smask(h, w, [(tx - 30, ty), (tx - 22, ty - 230), (tx + 22, ty - 230), (tx + 30, ty)], 0.6, seed + 4)
        tl = part(tower, "#DCD6CC", "#6E6C88", "#FFFFFF", seed + 5, (-0.6, -0.4), 90, 40)
        for k in range(3):
            band = poly_mask(h, w, [(tx - 34, ty - 50 - 62 * k), (tx + 34, ty - 50 - 62 * k), (tx + 34, ty - 34 - 62 * k), (tx - 34, ty - 34 - 62 * k)]) * tower
            tl[..., :3] = tl[..., :3] * (1 - band[..., None] * 0.85) + hexc("#A9402F") * band[..., None] * 0.85
        img = over(img, tl); img = over(img, wash(poly_mask(h, w, [(tx - 26, ty - 230), (tx, ty - 262), (tx + 26, ty - 230)]), "#A9402F", 6))
        self.lamp = (tx, ty - 244)
        rocks = smask(h, w, [(-40, 1120), (-40, 820), (120, 780), (330, 800), (520, 880), (640, 1000), (700, 1120)], 6, seed + 6)
        img = over(img, part(rocks, "#1A1A28", "#0A0A12", "#3A3A58", seed + 7, (-0.6, -0.5), 50, 400, (10, 30), (3, 6)))
        self.img = np.clip(img, 0, 1)
        # heron guide (original motif): black silhouette facing us, two glowing eyes
        hh, hw = 520, 300; hr = np.zeros((hh, hw, 4), np.float32); ox = 150
        body = smask(hh, hw, [(ox - 70, 300), (ox - 40, 230), (ox + 30, 220), (ox + 80, 270), (ox + 70, 360), (ox + 10, 400), (ox - 60, 380)], 1.5, 1)
        neck = smask(hh, hw, [(ox - 18, 240), (ox - 26, 170), (ox - 4, 110), (ox + 6, 70), (ox + 24, 80), (ox + 18, 120), (ox + 8, 180), (ox + 16, 240)], 1, 2)
        headm = ellipse_mask(hh, hw, ox + 12, 62, 30, 26)
        beak = poly_mask(hh, hw, [(ox - 6, 70), (ox - 70, 92), (ox - 4, 80)])
        crest = poly_mask(hh, hw, [(ox + 30, 50), (ox + 74, 34), (ox + 34, 58)])
        legs = np.zeros((hh, hw), np.float32)
        for lx in (-14, 16): cv2.line(legs, (ox + lx, 390), (ox + lx + 4, 500), 1.0, 5, cv2.LINE_AA)
        sil = np.clip(body + neck + headm + beak + crest + legs, 0, 1)
        hr[..., :3] = hexc("#07070D"); hr[..., 3] = sil
        r = np.clip(sil - np.roll(sil, -4, 1), 0, 1); paint_on(hr, r, "#6E78B8", 0.6)
        self.heron = hr; self.heron_xy = (300, 820 - 500 + 40); self.heron_eyes = [(ox + 2, 58), (ox + 24, 58)]

    def frame(self, t, ev, t0):
        f = view(self.img, 100 + (t - t0) * 24 * 0.35, 0)[..., :3].copy()
        lx, ly = self.lamp; lx -= 100 + (t - t0) * 24 * 0.35
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot(xx - lx, yy - ly) + 1
        ang = np.arctan2(yy - ly, xx - lx); sw = 2 * np.pi * (t / ev["beam_period_s"])
        d = np.angle(np.exp(1j * (ang - sw)))
        beam = np.exp(-(d / 0.09) ** 2) * np.clip(1 - r / 1500, 0, 1) * (0.5 + 0.5 * np.cos(sw) ** 2) * 0.45
        glow = np.exp(-r / 22) + np.exp(-r / 120) * 0.4
        f = np.clip(f + (beam + glow)[..., None] * hexc("#FFD98A"), 0, 1)
        hx, hy = self.heron_xy; tmp = np.zeros((H, W, 4), np.float32); over(tmp, self.heron, hx, hy); comp(f, tmp)
        op = 1 - max(blink_val(t, ev["heron_blink_1"], 2, 5, 2), blink_val(t, ev["heron_blink_2"], 2, 5, 2))
        for (ex, ey) in self.heron_eyes:
            cx, cy = hx + ex, hy + ey
            cv2.ellipse(f, (cx, cy), (6, max(1, int(6 * op))), 0, 0, 360, (1, 0.98, 0.9), -1, cv2.LINE_AA)
            g = np.exp(-np.hypot(xx - cx, yy - cy) / 14) * 0.5 * max(op, 0.15); f = np.clip(f + g[..., None] * hexc("#FFF2C8"), 0, 1)
        return f


class Dissolve:
    """Noise-matte sweep (right -> left) removes the source; flakes sample its colour and drift up-left."""
    def __init__(self, seed=1200, cell=16):
        rng = np.random.default_rng(seed); n = noise(H, W, 120, seed, 4)
        self.field = np.clip((np.linspace(1, 0, W)[None, :] * 0.72 + n * 0.28), 0, 1).astype(np.float32)   # high = survives longest (right edge goes first)
        ys, xs = np.mgrid[cell // 2:H:cell, cell // 2:W:cell]; xs = xs + rng.uniform(-5, 5, xs.shape); ys = ys + rng.uniform(-5, 5, ys.shape)
        self.p = np.c_[xs.ravel(), ys.ravel()].astype(np.float32); k = len(self.p)
        self.fv = self.field[np.clip(self.p[:, 1].astype(int), 0, H - 1), np.clip(self.p[:, 0].astype(int), 0, W - 1)]
        self.v = np.c_[rng.uniform(-6, -2, k), rng.uniform(-4.5, -1.2, k)].astype(np.float32)
        self.sz = rng.uniform(8, 22, k); self.rot = rng.uniform(0, np.pi, k); self.spin = rng.uniform(-0.12, 0.12, k)
        self.life = rng.uniform(36, 64, k); self.ph = rng.uniform(0, 6.28, k)

    def frame(self, src, dst, t, t0, t1):
        prog = (t - t0) / (t1 - t0) * 1.12 - 0.06
        m = np.clip((self.field - prog) / 0.03, 0, 1)[..., None]       # 1 = source still intact (right side goes first)
        f = dst * (1 - m) + src * m
        born = t0 + (self.fv + 0.06) / 1.12 * (t1 - t0)
        age = (t - born) * 24; act = (age > 0) & (age < self.life)
        idx = np.nonzero(act)[0]
        for i in idx:
            a = age[i]; x0, y0 = self.p[i]
            x = x0 + self.v[i, 0] * a + 6 * np.sin(a * 0.12 + self.ph[i]); y = y0 + self.v[i, 1] * a - 0.02 * a * a
            if not (-30 < x < W + 30 and -30 < y < H + 30): continue
            c = src[int(np.clip(y0, 0, H - 1)), int(np.clip(x0, 0, W - 1))]
            s = self.sz[i] * (1 - 0.4 * a / self.life[i]); r = self.rot[i] + self.spin[i] * a
            pts = np.array([[np.cos(r + k * 1.75) * s * (0.6 if k % 2 else 1), np.sin(r + k * 1.75) * s * (0.6 if k % 2 else 1)] for k in range(4)]) / 2 + [x, y]
            alpha = 1 - (a / self.life[i]) ** 2
            x0i, y0i = int(max(0, pts[:, 0].min() - 1)), int(max(0, pts[:, 1].min() - 1)); x1i, y1i = int(min(W, pts[:, 0].max() + 2)), int(min(H, pts[:, 1].max() + 2))
            if x1i <= x0i or y1i <= y0i: continue
            roi = f[y0i:y1i, x0i:x1i]; mk = np.zeros(roi.shape[:2], np.float32)
            cv2.fillConvexPoly(mk, np.int32(pts - [x0i, y0i]), 1.0, cv2.LINE_AA)
            roi[:] = roi * (1 - mk[..., None] * alpha) + c * mk[..., None] * alpha
        return f
