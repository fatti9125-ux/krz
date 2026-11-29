"""Moriori — rest of the story (127.6 s -> end). Generic krz scene types + the timeline SEQ.
Characters are painted with paintchar.paint_hq (clip style); close-ups with paintchar.repaint + painted_lids.
All times are absolute seconds on the user's Hindi VO (transcript_hi_full.json)."""
import os, sys, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import kit, pt, toon, faces, paintchar, shots
from kit import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over, view, comp, ease, ease_io, Layer, shape, ell

_T = json.load(open(os.path.join(HERE, "transcript_hi_full.json"))); WORDS = [w for s in _T for w in s["words"]]


def cue(word, near, tol=6):
    c = [w for w in WORDS if w["w"].strip(".,।?") == word and abs(w["s"] - near) < tol]
    return min(c, key=lambda w: abs(w["s"] - near))["s"] if c else near


M_WARRIOR = "Maori warrior with tattooed face and topknot, flax cloak, carrying a musket"
M_SICK = "exhausted thin Maori traveller wrapped in a woven blanket, tired face"
SAILOR = "British sailor 1791, blue jacket, white trousers, round black hat"
OFFICER = "British naval officer 1791, blue coat with gold buttons, white breeches, bicorne hat"
TRADER = "European trader 1820s, brown coat, white shirt, hat, holding a musket"
M_WOMAN = "Polynesian woman, long black hair, flax cloak, green flax skirt"
M_CHILD = "Polynesian child, curly black hair, small flax skirt"


def fig(h, seed, pose="stand", view="front", arms="down", who=None, white=False, beard=None, cape=0, stride=0.0):
    return paintchar.paint_hq(int(h), pose=pose, view=view, arms=arms, cape=cape, white=white, beard=beard, seed=seed, who=who, stride=stride)


def flag_union(h=120, w=200):
    L = Layer(h, w); L.fill(np.ones((h, w), np.float32), "#1E3A7A")
    for a, b, wd, c in (((0, 0), (w, h), 20, "#FFFFFF"), ((w, 0), (0, h), 20, "#FFFFFF"), ((0, 0), (w, h), 7, "#C8202E"), ((w, 0), (0, h), 7, "#C8202E")):
        L.line([a, b], wd, c, taper=(1, 1, 1))
    L.fill(shape(h, w, [(w / 2 - 18, 0), (w / 2 + 18, 0), (w / 2 + 18, h), (w / 2 - 18, h)], smooth=False), "#FFFFFF")
    L.fill(shape(h, w, [(0, h / 2 - 18), (w, h / 2 - 18), (w, h / 2 + 18), (0, h / 2 + 18)], smooth=False), "#FFFFFF")
    L.fill(shape(h, w, [(w / 2 - 10, 0), (w / 2 + 10, 0), (w / 2 + 10, h), (w / 2 - 10, h)], smooth=False), "#C8202E")
    L.fill(shape(h, w, [(0, h / 2 - 10), (w, h / 2 - 10), (w, h / 2 + 10), (0, h / 2 + 10)], smooth=False), "#C8202E")
    return L.img


# ================================================================== painted landscape with painted cast
class Land:
    def __init__(self, t0, t1, sky_stops, seed, sea=None, lands=(), sun=None, moon=None, figs=(), props=(), fg=False, mist=0.0,
                 cam=(0.0, 700.0, 1.0, 1.05), tabs=(), fx=(), clouds=8, cloud_col="#E8E2DC", under="#8C8AA6", grade=None, darken=None, stars=0):
        self.t0, self.t1 = t0, t1; ext = int(abs(cam[1] - cam[0]) + 260); w, h = W + ext, H + 60; self.w = w
        img = kit.sky(h, w, sky_stops, seed, clouds=clouds, cloud_col=cloud_col, under=under, band=(0.04, 0.45))
        rng = np.random.default_rng(seed)
        for _ in range(stars):
            x, y = rng.uniform(0, w), rng.uniform(0, 0.55 * h); cv2.circle(img, (int(x), int(y)), int(rng.uniform(1, 2.6)), (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
        if sun: img = over(img, wash(blur(ellipse_mask(h, w, sun[0], sun[1], sun[2], sun[2]), 9), sun[3], 1, edge=0, gran=0))
        if moon: img = over(img, wash(ellipse_mask(h, w, moon[0], moon[1], moon[2], moon[2]) * (1 - ellipse_mask(h, w, moon[0] + moon[2] * 0.35, moon[1] - moon[2] * 0.2, moon[2], moon[2])), "#FFF3D2", 1, edge=0))
        if sea: img = kit.sea(img, sea[0], sea[1], seed + 1, n=1800)
        for k, L_ in enumerate(lands):
            img, _ = kit.land(img, L_[0], L_[1], L_[2], L_[3], seed + 2 + k, grass=L_[4] if len(L_) > 4 else None, n=1400)
        for p in props:
            over(img, p[0], int(p[1]), int(p[2]))
        self.bg = img; self.figs = []
        for f in figs:                                         # dict(h, seed, x, y, t_in, p(arallax), **fig kwargs)
            d = dict(f); x, y, t_in, par = d.pop("x"), d.pop("y"), d.pop("t_in", None), d.pop("p", 1.0); hh = d.pop("h"); sd = d.pop("seed")
            self.figs.append((fig(hh, sd, **d), x, y, t_in, par))
        self.fg = [kit.grass_fg(h, w, l, seed + 7 + k) for k, l in enumerate((-1, 1))] if fg else None
        self.mist = kit.mist(h, w, seed + 9, "#E6E8E6", mist) if mist else None
        self.cam = cam; self.tabs = [(kit.tab(*tb[0]) if isinstance(tb[0], tuple) else tb[0], tb[1], tb[2], tb[3]) for tb in tabs]
        self.fx = fx; self.grade = grade; self.darken = darken
        rng = np.random.default_rng(seed); self.emb = rng.random((90, 4)); self.rain = rng.random((500, 3))

    def frame(self, t):
        u = t - self.t0; p = ease_io(np.clip(u / max(1.0, self.t1 - self.t0), 0, 1), 0.3, 0.2)
        cx = self.cam[0] + (self.cam[1] - self.cam[0]) * p; z = self.cam[2] + (self.cam[3] - self.cam[2]) * p
        lay = self.bg.copy()
        for (im, x, y, t_in, par) in self.figs:
            if par != 1.0: continue
            a = 1.0 if t_in is None else float(np.clip((t - t_in) / 0.5, 0, 1))
            if a > 0: over(lay, im, int(x - im.shape[1] / 2), int(y - im.shape[0] + (1 - a) * 25), a)
        f = view(lay, cx, 30, z)[..., :3].copy()
        for (im, x, y, t_in, par) in self.figs:                 # foreground figures with stronger parallax
            if par == 1.0: continue
            a = 1.0 if t_in is None else float(np.clip((t - t_in) / 0.5, 0, 1))
            if a > 0: kit.put(f, im, x - (cx - self.cam[0]) * (par - 1.0) - cx + self.cam[0] - im.shape[1] / 2, y - im.shape[0], a)
        if self.mist is not None: comp(f, view(self.mist, (cx * 0.6 + u * 30) % 250, 30, z))
        if self.fg:
            s = 0.5 + 0.5 * np.sin(u * 2 * np.pi / 2.4)
            comp(f, view(self.fg[0], cx * 1.35 % max(1, self.w - W), 60, z) * (1 - s) + view(self.fg[1], cx * 1.35 % max(1, self.w - W), 60, z) * s)
        for fx in self.fx:
            if fx == "embers":
                for x0, y0, v, ph in self.emb:
                    y = (y0 * H - t * 24 * (1 + 2 * v)) % H; x = x0 * W + 30 * np.sin(t + ph * 6)
                    cv2.circle(f, (int(x), int(y)), 2 + int(2 * v), (1, 0.7 + 0.2 * v, 0.3), -1, cv2.LINE_AA)
            if fx == "rain":
                for x0, y0, v in self.rain:
                    y = (y0 * H + t * 24 * (32 + 20 * v)) % H; x = (x0 * W + t * 24 * 12) % W
                    cv2.line(f, (int(x), int(y)), (int(x - 10), int(y - 36)), (0.85, 0.88, 0.92), 1, cv2.LINE_AA)
        if self.darken:
            d = np.clip((t - self.darken[0]) / self.darken[1], 0, 1) * self.darken[3]
            f = f * (1 - d) + hexc(self.darken[2]) * d
        if self.grade: f = f * (1 - self.grade[1]) + hexc(self.grade[0]) * self.grade[1]
        for (rb, tt, x, y) in self.tabs:
            if t >= tt: kit.put(f, pt.unfold(rb, min(1, (t - tt) * 4)), x, y)
        return f


# ================================================================== ink / silhouette scene (violence shown symbolically)
class Ink:
    def __init__(self, t0, seed, top="#1A0A1E", mid="#4A1230", glow="#B03A24", hot="#E8742A", sil=(), huts=(), flash=(), extra=None, net=False):
        h, w = H, W + 300; self.t0 = t0
        bg = pt.gradient_v(h, w, [(0, top), (0.4, mid), (0.62, glow), (0.7, hot), (0.72, "#1A0C10"), (1, "#0A0608")])
        img = np.dstack([bg, np.ones((h, w), np.float32)])
        for k, (x, y, rx, ry, c) in enumerate([(500, 280, 520, 200, "#8A1C3E"), (1500, 240, 600, 220, "#6A1440"), (1000, 560, 800, 120, hot)]):
            img = over(img, wash(warp(blur(ellipse_mask(h, w, x, y, rx, ry), 61), 40, 120, seed + k), c, seed + 10 + k, var=0.25, edge=0.5, alpha=0.5))
        strokes(img, np.ones((h, w), np.float32) * (np.arange(h)[:, None] < 0.65 * h), ["#2A0F2E", "#4C1840", "#1A0A1E"], 1200, (60, 200), (6, 16), -10, 25, 0.3, seed + 20)
        ground = np.zeros((h, w, 4), np.float32); ground[int(0.71 * h):, :, 3] = 1; ground[..., :3] = hexc("#0A0608"); img = over(img, ground)
        self.huts = list(huts)
        for x in self.huts:
            img = over(img, Layer(h, w).fill(shape(h, w, [(x - 90, 780), (x - 90, 700), (x, 630), (x + 90, 700), (x + 90, 780)]), "#0C0608").img)
        self.bg = img; self.sil = [(x, kit.silhouette_person(sc, "#080406", wp, k, stride=st), t_in, fall) for k, (x, sc, wp, st, t_in, fall) in enumerate(sil)]
        self.flash = flash; self.extra = extra; self.net = net
        rng = np.random.default_rng(seed); self.emb = rng.random((90, 4))

    def frame(self, t):
        u = t - self.t0; f = self.bg.copy()
        for x in self.huts:
            for j in range(5):
                hg = 120 + 40 * np.sin(t * 6 + x + j); xx = x - 60 + j * 30
                cv2.ellipse(f, (int(xx), int(700 - hg / 2)), (22, int(hg / 2)), 0, 0, 360, (1.0, 0.6, 0.15, 1), -1, cv2.LINE_AA)
        for (x, sp, t_in, fall) in self.sil:
            p = 1.0 if t_in is None else np.clip((t - t_in) / 1.0, 0, 1)
            if p <= 0: continue
            im = sp
            if fall is not None and t > fall:
                q = min(1, (t - fall) / 0.7); M = cv2.getRotationMatrix2D((sp.shape[1] / 2, sp.shape[0]), -80 * ease(q), 1.0)
                im = cv2.warpAffine(sp, M, (sp.shape[1], sp.shape[0] + 0))
            over(f, im, int(x + u * 6), int(0.76 * H - im.shape[0]), float(ease(p)))
        if self.net:
            for k in range(9):
                cv2.line(f, (900 + k * 22, 470), (840 + k * 30, 700), (0.75, 0.6, 0.4, 1), 2, cv2.LINE_AA)
                cv2.line(f, (840, 480 + k * 26), (1100, 470 + k * 26), (0.75, 0.6, 0.4, 1), 2, cv2.LINE_AA)
        for x0, y0, v, ph in self.emb:
            y = (y0 * H - t * 24 * v * 1.5) % H; x = x0 * W + 25 * np.sin(t + ph); cv2.circle(f, (int(x), int(y)), 2, (1, 0.7, 0.3, 1), -1, cv2.LINE_AA)
        for ft in self.flash:
            if ft <= t < ft + 0.22: f[..., :3] = np.clip(f[..., :3] * 1.5 + 0.08, 0, 1)
        f = view(f, 150 + u * 24 * 0.8, 0, 1.0 + 0.01 * u)[..., :3]
        if self.extra: f = self.extra(f, t)
        return f


# ================================================================== painted close-up portrait(s)
class Portrait:
    def __init__(self, t0, heads, bg_stops, seed, tabs=(), blinks=(), strokes_cols=("#2A1A2E", "#4A2A3A", "#6A3A3A"), extra=None):
        """heads: list of dict(head=faces.Head kwargs, yaw, x, y, scale, prompt, light, warm)."""
        self.t0 = t0; img = np.dstack([pt.gradient_v(H, W, bg_stops), np.ones((H, W), np.float32)])
        strokes(img, np.ones((H, W), np.float32), list(strokes_cols), 1400, (60, 200), (5, 12), -10, 15, 0.25, seed); self.bg = img[..., :3]
        self.items = []
        for k, hd in enumerate(heads):
            head = faces.Head(**hd["head"]); ex = dict(faces.EXPR[hd.get("expr", "neutral")])
            kw = dict(yaw=hd.get("yaw", -0.4), size=hd.get("size", 1000), scale=1.9, cy=-0.42, light=hd.get("light", (-0.6, -0.3, 0.6)),
                      rim=hd.get("rim", (0.9, 0.2, -0.3)), rim_col=hd.get("rim_col", "#FFD9A0"), warm=hd.get("warm"), seed=seed + k)
            g0 = faces.render_face(head, expr=ex, **kw); exc = dict(ex); exc["lid"] = 1.0; gc = faces.render_face(head, expr=exc, **kw)
            p0 = paintchar.repaint(g0, hd["prompt"], ("pt", seed, k), seed=seed + k, strength=0.72)
            self.items.append((p0, g0, gc, hd["x"], hd["y"], hd.get("t_in", t0)))
        self.tabs = [(kit.tab(*tb[0]), tb[1], tb[2], tb[3]) for tb in tabs]; self.blinks = blinks; self.extra = extra

    def frame(self, t):
        u = t - self.t0; f = self.bg.copy()
        for k, (p0, g0, gc, x, y, t_in) in enumerate(self.items):
            a = float(np.clip((t - t_in) / 0.6, 0, 1))
            if a <= 0: continue
            lid = max([kit.blink(t, b, 3, 1, 2) for b in self.blinks] + [0.0])
            im = paintchar.painted_lids(p0, g0, gc, lid)
            kit.put(f, im, x - u * 3 * (1 if k % 2 else -1), y + 20 * (1 - a), a)
        for (rb, tt, x, y) in self.tabs:
            if t >= tt: kit.put(f, pt.unfold(rb, min(1, (t - tt) * 4)), x, y)
        if self.extra: f = self.extra(f, t)
        return view(np.dstack([f, np.ones((H, W), np.float32)]), 0, 0, 1.0 + 0.008 * u)[..., :3]


# ================================================================== paper montage (cream paper vignettes, as in part 1)
class Montage:
    def __init__(self, t0, t1, vigs, seed, pan=900, texts=()):
        """vigs: list of (art RGBA on a (H, W+pan+200) canvas, cx, cy, rx, ry, t_in)."""
        self.t0, self.t1 = t0, t1; cw = W + pan + 200; self.pan = pan
        self.paper = kit.paper_bg(cw, H, seed); self.V = [kit.Vignette(a, cx, cy, rx, ry, ti, 1.1, seed + k) for k, (a, cx, cy, rx, ry, ti) in enumerate(vigs)]
        self.texts = texts

    def frame(self, t):
        u = t - self.t0; px = ease_io(np.clip(u / max(1, self.t1 - self.t0), 0, 1), 0.25, 0.3) * self.pan
        lay = self.paper.copy()
        for v in self.V:
            l = v.layer(t)
            if l is not None: over(lay, l)
        for (im, tt, x, y) in self.texts:
            if t >= tt: over(lay, im, int(x), int(y), float(np.clip((t - tt) * 3, 0, 1)))
        return view(lay, px, 0, 1.0 + 0.01 * u)[..., :3]


def blob_art(cw, cx, cy, rx, ry, col, seed, items=(), sky=None):
    """Vignette art: a coloured wash (or a small sky/sea scene) with painted items [(rgba, x, y_bottom)] on it."""
    a = Layer(H, cw)
    if sky:
        box = kit.sky(H, cw, sky[0], seed, clouds=3, band=(0.05, 0.4))
        if len(sky) > 1: box = kit.sea(box, sky[1], sky[2], seed + 1, n=500)
        box[..., 3] = 1; a.img = box
    else:
        a.fill(warp(ellipse_mask(H, cw, cx, cy, rx * 1.05, ry * 1.05), 14, 40, seed), col)
    for (im, x, yb) in items: over(a.img, im, int(x - im.shape[1] / 2), int(yb - im.shape[0]))
    return a.img


def text_paint(text, color, size=120, seed=3, drips=6):
    m, _ = pt.text_mask(text, pt.F_MARKER, size, pad=20); return pt.paint_text(m, color, seed, drips=drips)


# ================================================================== map (part-1 map geometry, configurable events)
class MapG(shots.Map):
    def __init__(self, t0, t1, labels=(), routes=(), focus=None, chat_conv=None, eyes_at=None):
        S = self.SC; w, h = W * S, H * S; self.w, self.h = w, h; self.ppd = 67.5 * S; self.lon0, self.lat0 = 176.0, -40.9
        P = lambda pts: [self.xy(lo, la) for lo, la in pts]
        self._paper = kit.paper_bg(w, h, 41)
        seab = warp(ellipse_mask(h, w, w / 2, h / 2, w * 0.47, h * 0.46), 60, 220, 42); sea = wash(seab, "#5FA8C4", 43, var=0.15, edge=0.5, color2="#2E78A8")
        strokes(sea, seab, ["#78C0D4", "#3A88B4", "#A0D8E0"], 1400, (40, 140), (4, 8), 0, 6, 0.22, 44); over(self._paper, sea)
        nz = np.maximum(poly_mask(h, w, P(shots.NZ_N)), poly_mask(h, w, P(shots.NZ_S))); nz = warp(nz, 2 * S, 30, 45)
        L = Layer(h, w); L.part(nz, "#B8C27A", "#7E8A4A", (-0.6, -0.5), 10 * S, 46, line="#4A5228", lw=2 * S, hi="#D8D898"); over(self._paper, L.finish(48))
        ch = np.maximum(poly_mask(h, w, P(shots.CHAT)), poly_mask(h, w, P(shots.PITT))); self.ch_m = warp(ch, 1.2, 10, 49)
        self.ch_green = Layer(h, w).fill(self.ch_m, "#D8B86A").img; self.ch_red = Layer(h, w).fill(self.ch_m, "#B8382A").img
        self.t0, self.t1 = t0, t1; self.labels = [(kit.tab(lb[0][0], lb[0][1], lb[0][2], (lb[0][3] if len(lb[0]) > 3 else 46) * S, 61 + k), lb[1], lb[2], lb[3]) for k, lb in enumerate(labels)]
        self.routes = routes; self.focus = focus; self.chat_conv = chat_conv; self.eyes_at = eyes_at
        if chat_conv:
            m_, _ = pt.text_mask("97%", pt.F_MARKER, 70 * S, pad=10); self.pct = pt.paint_text(m_, "#B8302A", 5)

    def frame(self, t):
        S = self.SC; lay = self._paper.copy(); u = t - self.t0
        if self.chat_conv:
            c0, c1 = self.chat_conv; p = np.clip((t - c0) / (c1 - c0), 0, 1)
            yy = np.arange(self.h, dtype=np.float32)[:, None]; cx, cy = self.xy(183.45, -43.95)
            front = (cy + 130 * S) - p * 300 * S; m = np.clip((yy - front) / (10 * S), 0, 1)
            g = self.ch_green.copy(); g[..., 3] *= (1 - m) * (1 - 0) ; r = self.ch_red.copy(); r[..., 3] *= m
            over(lay, self.ch_green); over(lay, r)
            bx, by = cx - 150 * S, cy + 170 * S; cv2.rectangle(lay, (int(bx), int(by)), (int(bx + 300 * S), int(by + 26 * S)), (1, 1, 1, 1), -1)
            cv2.rectangle(lay, (int(bx), int(by)), (int(bx + 300 * S * 0.97 * p), int(by + 26 * S)), (0.72, 0.22, 0.16, 1), -1)
            if p > 0.95: over(lay, self.pct, int(bx + 310 * S), int(by - 20 * S))
        else:
            over(lay, self.ch_green)
        for (pts, ta, tb, col) in self.routes:
            p = np.clip((t - ta) / (tb - ta), 0, 1)
            if p <= 0: continue
            P = np.array([self.xy(*q) for q in pts], np.float32); seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
            n = int(seg[-1] / (14 * S) * p)
            for k in range(0, n, 2):
                d0, d1 = k * 14 * S, (k + 1) * 14 * S
                q0 = np.array([np.interp(d0, seg, P[:, 0]), np.interp(d0, seg, P[:, 1])]); q1 = np.array([np.interp(d1, seg, P[:, 0]), np.interp(d1, seg, P[:, 1])])
                cv2.line(lay, (int(q0[0]), int(q0[1])), (int(q1[0]), int(q1[1])), tuple(float(x) for x in hexc(col)) + (1.0,), int(5 * S), cv2.LINE_AA)
            d = seg[-1] * p; hx, hy = np.interp(d, seg, P[:, 0]), np.interp(d, seg, P[:, 1])
            cv2.fillPoly(lay, [np.int32([[hx - 14 * S, hy], [hx + 14 * S, hy], [hx + 9 * S, hy + 7 * S], [hx - 9 * S, hy + 7 * S]])], (0.33, 0.22, 0.16, 1), cv2.LINE_AA)
            cv2.fillPoly(lay, [np.int32([[hx - 2 * S, hy - 2 * S], [hx + 2 * S, hy - 36 * S], [hx + 20 * S, hy - 4 * S]])], (0.98, 0.96, 0.9, 1), cv2.LINE_AA)
        for (rb, tt, lon, lat) in self.labels:
            if t >= tt:
                r = pt.unfold(rb, min(1, (t - tt) * 4)); x, y = self.xy(lon, lat); over(lay, r, int(x - r.shape[1] / 2), int(y - r.shape[0] / 2))
        zoom = 1.0 / S * (1 + 0.02 * u); target = np.array([self.w / 2, self.h / 2])
        if self.focus:
            lon, lat, zf, ta, tb = self.focus; pz = ease_io(np.clip((t - ta) / (tb - ta), 0, 1), 0.4, 0.4)
            target = np.array(self.xy(lon, lat)) * pz + target * (1 - pz); zoom = zoom * (1 + (zf - 1) * pz)
        f = view(lay, target[0] - W / 2, target[1] - H / 2, zoom)[..., :3]
        if self.eyes_at and t > self.eyes_at:
            op = np.clip((t - self.eyes_at) * 2, 0, 1)
            f = kit.eyes(np.dstack([f, np.ones((H, W), np.float32)]), [(700, 300), (1060, 300)], op * 0.95, glow=op)[..., :3]
        return f


class ChathamMap:
    """Large painted Chatham Islands (Rēkohu) map: land turns from Moriori green to red as the court hands over 97 %."""
    def __init__(self, t0, t_1840, c0, c1):
        self.t0, self.t_1840, self.c0, self.c1 = t0, t_1840, c0, c1
        w, h = W + 200, H + 120; self.w, self.h = w, h
        sea = np.ones((h, w), np.float32); lay = np.dstack([np.zeros((h, w, 3), np.float32), np.ones((h, w), np.float32)])
        lay = over(lay, wash(sea, "#4E9EC0", 3, var=0.15, edge=0.0, color2="#2A6E9E")); strokes(lay, sea, ["#78C0D4", "#3A88B4", "#A0D8E0"], 2500, (40, 160), (4, 9), 0, 6, 0.25, 4)
        lon = np.array([p[0] for p in shots.CHAT + shots.PITT]); lat = np.array([p[1] for p in shots.CHAT + shots.PITT])
        sc = 1050 / (lon.max() - lon.min()); cx, cy = (lon.max() + lon.min()) / 2, (lat.max() + lat.min()) / 2
        P = lambda pts: [((p[0] - cx) * sc * 0.75 + w / 2 + 60, -(p[1] - cy) * sc + h / 2 - 60) for p in pts]
        m = np.maximum(poly_mask(h, w, toon.spline(P(shots.CHAT), 10)), poly_mask(h, w, toon.spline(P(shots.PITT), 10))); self.m = warp(m, 6, 40, 5)
        L = Layer(h, w); L.part(self.m, "#8EB45A", "#5E7E3A", (-0.6, -0.5), 30, 6, line="#3A4A1E", lw=3, hi="#B8D07A"); self.green = L.finish(7)
        L = Layer(h, w); L.part(self.m, "#C84A32", "#8A2A1E", (-0.6, -0.5), 30, 8, line="#4A1208", lw=3, hi="#E87A5A"); self.red = L.finish(9)
        lx, ly = P([(183.55, -43.9)])[0]; self.lagoon = Layer(h, w).fill(ellipse_mask(h, w, lx, ly, 120, 80) * self.m, "#6AB0C4").img
        self.bg = lay; self.tab = kit.tab("1840", "#E04A9C", "#7A3B9E", 60, 5); self.lab = kit.tab("RĒKOHU · CHATHAM ISLANDS", "#F2C230", "#B8861E", 46, 6)
        self.pct = text_paint("97%", "#B8302A", 110, 5, 6); self.field = noise(h, w, 120, 7, 3)

    def frame(self, t):
        f = self.bg.copy(); p = float(np.clip((t - self.c0) / (self.c1 - self.c0), 0, 1))
        over(f, self.green); r = self.red.copy(); r[..., 3] *= np.clip((p * 1.2 - self.field * 0.97 - 0.03) / 0.05, 0, 1) * (self.field < 0.97 + 1) ; over(f, r); over(f, self.lagoon)
        over(f, self.lab, 150, 80)
        if t > self.t_1840: over(f, pt.unfold(self.tab, min(1, (t - self.t_1840) * 4)), self.w - 460, 90)
        bx, by = 160, self.h - 200; cv2.rectangle(f, (bx, by), (bx + 620, by + 50), (0.97, 0.95, 0.9, 1), -1); cv2.rectangle(f, (bx, by), (bx + 620, by + 50), (0.3, 0.2, 0.1, 1), 3)
        cv2.rectangle(f, (bx + 3, by + 3), (bx + 3 + int(614 * 0.97 * p), by + 47), (0.72, 0.22, 0.16, 1), -1)
        if p > 0.9: over(f, self.pct, bx + 640, by - 50, float(np.clip((p - 0.9) * 10, 0, 1)))
        return view(f, 60 + (t - self.t0) * 2, 40, 1.0 + 0.004 * (t - self.t0))[..., :3]


# ================================================================== counters (1561 / 2500, 101)
class Grid:
    def __init__(self, t0, seed, total=2500, lit_from=None, cols=100, title=None):
        self.t0 = t0; self.paper = kit.paper_bg(W, H, seed); self.total = total; self.cols = cols
        rows = int(np.ceil(total / cols)); self.rows = rows
        self.icon = cv2.resize(fig(200, 4, view="front", cape=3), (14, 22), interpolation=cv2.INTER_AREA)
        self.dark = self.icon.copy(); self.dark[..., :3] = hexc("#3A2A44")
        self.events = lit_from or []; self.texts = []
        self.title = title

    def frame(self, t):
        f = self.paper.copy(); x0, y0 = (W - self.cols * 16) / 2, 150; n_dark, n_shown = 0, self.total
        for (tt, nd, txt, col) in self.events:
            if t >= tt: n_dark = nd
        appear = np.clip((t - self.t0) / 2.0, 0, 1); n_vis = int(self.total * ease(appear))
        idx = np.arange(self.total); rng = np.random.default_rng(1); order = rng.permutation(self.total)
        darkset = set(order[:n_dark].tolist())
        for i in range(n_vis):
            r, c = divmod(i, self.cols); im = self.dark if i in darkset else self.icon
            over(f, im, int(x0 + c * 16), int(y0 + r * 26))
        for (tt, nd, txt, col) in self.events:
            if txt and t >= tt + 0.4:
                im = text_paint(txt, col, 120, 5, 6) if not hasattr(self, "_c" + txt) else getattr(self, "_c" + txt)
                setattr(self, "_c" + txt, im); over(f, im, int(W / 2 - im.shape[1] / 2), int(y0 + self.rows * 26 + 20), float(np.clip((t - tt - 0.4) * 3, 0, 1)))
        return view(f, 0, 0, 1.0 + 0.008 * (t - self.t0))[..., :3]


# ================================================================== balance scale (generic events)
class Scale2(shots.Scale):
    def __init__(self, t0, events):
        super().__init__(); self.t0 = t0; self.events = events      # [(t, angle)]

    def frame(self, t):
        f = self.paper.copy(); u = t - self.t0; draw = np.clip(u / 1.1, 0, 1)
        ang = 0.0; prev_t, prev_a = self.t0, 0.0
        for (tt, aa) in self.events:
            if t >= tt: prev_t, prev_a, ang = tt, ang, aa
        cur = [a for tt, a in self.events if t >= tt]; tgt = cur[-1] if cur else 0.0
        tstart = max([tt for tt, a in self.events if t >= tt] + [self.t0]); before = ([0.0] + [a for tt, a in self.events if tt < tstart])[-1]
        ang = before + (tgt - before) * ease(np.clip((t - tstart) / 0.9, 0, 1))
        cx, cy, L = 960, 330, 380; c, s = np.cos(ang), np.sin(ang)
        Ly = Layer(H, W); Ly.line([(cx, 820), (cx, cy)], 10, "#4A2E18", taper=(1, 1, 1)); Ly.fill(ell(H, W, cx, 830, 120, 22), "#4A2E18")
        a = (cx - L * c, cy - L * s); b = (cx + L * c, cy + L * s); n_ = max(2, int(draw * 20))
        Ly.line([(a[0] + (b[0] - a[0]) * k / 19, a[1] + (b[1] - a[1]) * k / 19) for k in range(n_)], 9, "#5A3A20", taper=(1, 1, 1))
        Ly.fill(ell(H, W, cx, cy, 16, 16), "#C8A040")
        if draw >= 1:
            for (px, py), item, lab in ((a, self.feather, self.l1), (b, self.club, self.l2)):
                Ly.line([(px, py), (px - 90, py + 210)], 2.5, "#3A2A18", taper=(1, 1, 1)); Ly.line([(px, py), (px + 90, py + 210)], 2.5, "#3A2A18", taper=(1, 1, 1))
                pan = shape(H, W, [(px - 120, py + 210), (px + 120, py + 210), (px + 80, py + 250), (px - 80, py + 250)]); Ly.part(pan, "#C8A040", "#8A6A20", (-0.6, -0.5), 10, 3, line="#4A3410", lw=2)
                over(Ly.img, item, int(px - item.shape[1] / 2), int(py + 210 - item.shape[0] * 0.92)); over(Ly.img, lab, int(px - lab.shape[1] / 2), int(py + 270))
        over(f, Ly.finish(7))
        return view(f, 0, 0, 1.0 + 0.008 * u)[..., :3]


# ================================================================== props
def marae(h=520, w=900, seed=3):
    """Wharenui-style meeting house: front gable, carved bargeboards, porch, door + window, central pou (pillar)."""
    L = Layer(h, w); cx = w / 2
    L.part(shape(h, w, [(cx - 330, h - 10), (cx - 330, 230), (cx, 40), (cx + 330, 230), (cx + 330, h - 10)], smooth=False), "#8A3A2A", "#5A2216", (-0.6, -0.5), 30, seed, line="#2A0C06", lw=3)
    for sx in (-1, 1):
        L.line([(cx, 30), (cx + sx * 360, 250)], 26, "#C8402E", taper=(1, 1, 1)); L.line([(cx, 30), (cx + sx * 360, 250)], 8, "#F2E6D0", taper=(1, 1, 1), a=0.8)
    L.fill(shape(h, w, [(cx - 250, h - 10), (cx - 250, 300), (cx + 250, 300), (cx + 250, h - 10)], smooth=False), "#3A1E14")
    L.fill(shape(h, w, [(cx - 70, h - 10), (cx - 70, 330), (cx + 70, 330), (cx + 70, h - 10)], smooth=False), "#1A0C08")
    L.fill(shape(h, w, [(cx + 120, 360), (cx + 200, 360), (cx + 200, 420), (cx + 120, 420)], smooth=False), "#E8C878")
    L.line([(cx, 60), (cx, h - 10)], 22, "#B0502E", taper=(1, 1, 1))
    return L.finish(seed + 1)


def rowboat(w=420, seed=2):
    L = Layer(120, w); L.part(shape(120, w, [(10, 50), (w - 10, 46), (w - 60, 110), (60, 112)]), "#6A4A2E", "#3A2414", (-0.6, -0.5), 10, seed, line="#1A0C04", lw=2)
    return L.finish(seed + 1)


def book_page(w=520, h=360, seed=4):
    L = Layer(h, w); L.part(shape(h, w, [(0, 10), (w, 0), (w - 6, h), (6, h - 6)], smooth=False), "#F2E8D0", "#C8B898", (-0.6, -0.5), 8, seed, line="#7A6A50", lw=2)
    for k in range(6): L.line([(60, 140 + k * 32), (w - 60, 140 + k * 32)], 3, "#8A7A60", taper=(1, 1, 1), a=0.6)
    im = L.finish(seed + 1); t1 = text_paint("MORIORI", "#3A2A1A", 64, 2, 0); t2 = text_paint("EXTINCT", "#B8302A", 70, 3, 2)
    over(im, t1, int(w / 2 - t1.shape[1] / 2), 30); over(im, t2, int(w / 2 - t2.shape[1] / 2), 190)
    return im


def document(title_lines, w=600, h=760, seed=6):
    L = Layer(h, w); L.part(shape(h, w, [(0, 0), (w, 0), (w, h), (0, h)], smooth=False), "#F4ECDA", "#D0C4A8", (-0.6, -0.5), 6, seed, line="#6A5A40", lw=3)
    for k in range(10): L.line([(70, 330 + k * 34), (w - 70, 330 + k * 34)], 3, "#8A7A60", taper=(1, 1, 1), a=0.5)
    im = L.finish(seed + 1); y = 60
    for k, ln in enumerate(title_lines):
        tm = text_paint(ln, "#2A2A4A" if k else "#7A1A1A", 54 if k else 60, seed + k, 0); over(im, tm, int(w / 2 - tm.shape[1] / 2), y); y += tm.shape[0] - 10
    return im


# ================================================================== timeline
def build_seq():
    C = cue; T = {}
    SEQ = []
    nz_hills = [(-60, 760), (400, 690), (900, 700), (1500, 740), (2100, 720), (2800, 760), (2800, 1200), (-60, 1200)]
    # 1. early wars (127.6-142.2)
    SEQ.append(("Q_war", 127.6, lambda: Ink(127.6, 301, sil=[(260, 1.7, "club", 0.6, 127.9, None), (560, 1.9, "club", 0.0, 128.2, None), (1100, 2.1, "club", 0.6, 128.5, None),
                                                      (1420, 1.8, "club", 0.0, 128.8, None), (1750, 1.6, "club", 0.6, 129.1, None)], huts=(400, 1500),
                                       flash=(C("मारे", 137.5),)), "bleed"))
    # 2. Nunuku name (142.2-149.4)
    nun = dict(head=dict(hair="topknot", beard="full", age=0.75, jaw=1.15, nose=1.1, brow=1.3, skin=kit.SKIN, hair_col=("#7A7470", "#4A4440", "#A8A29E", "#1E1A18"), cloth=kit.SEAL, blush=0.1),
               yaw=-0.35, x=620, y=40, prompt="wise Polynesian chief with grey topknot and grey beard, feather in hair, fur cape, determined face", size=1040)
    SEQ.append(("R_nunuku", 142.2, lambda: Portrait(142.2, [nun], [(0, "#2A1020"), (0.5, "#7A2A2A"), (1, "#C8602E")], 311,
                                            tabs=[(("NUNUKU-WHENUA", "#E8862F", "#9E4A1C", 66, 21), C("नुनुकू", 148.1) + 0.05, 140, 300)], blinks=(145.0, 147.2)), "bleed"))
    # 3. Nunuku stands between the fighters (149.4-163.4)
    figs = [dict(h=430, seed=501, x=1080, y=920, white=False, view="front", arms=["down", "raise"], who="wise Polynesian chief with grey topknot and grey beard, fur cape, green flax kilt")]
    for k, x in enumerate((300, 470, 640)): figs.append(dict(h=360 - k * 10, seed=510 + k, x=x, y=900 + k * 8, view="3q", arms="down", who="angry Polynesian warrior with topknot, holding a wooden club, flax kilt"))
    for k, x in enumerate((1520, 1690, 1860)): figs.append(dict(h=360 - k * 10, seed=520 + k, x=x, y=900 + k * 8, view="3qr", arms="down", who="angry Polynesian warrior with topknot, holding a wooden spear, flax kilt"))
    SEQ.append(("S_stand", 149.4, lambda: Land(149.4, 163.4, [(0, "#4A3A5A"), (0.4, "#B8706A"), (0.6, "#F0B080"), (1, "#F0B080")], 321, sea=(640, ("#C08A7A", "#6A5A7A", "#3A3A5A")),
                                       lands=[(nz_hills, "#6A6A3A", "#44441E", "#9A9A5A", ("#8A8A4A", "#6A6A3A", "#B0B070"))], figs=figs, cam=(80, 300, 1.0, 1.08), fx=("embers",)), "bleed"))
    # 4. Nunuku's Law (163.4-172.2)
    clubs = Layer(H, W + 400); rng = np.random.default_rng(5)
    for k in range(18):
        x = rng.uniform(200, 2100); y = rng.uniform(930, 1040); a = rng.uniform(-0.3, 0.3); ln = rng.uniform(130, 200)
        clubs.line([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))], rng.uniform(10, 14), "#6A4828", taper=(0.7, 1, 1.5))
    law = lambda: Land(163.4, 172.2, [(0, "#3A4A6E"), (0.45, "#C8907A"), (0.62, "#F6C88A"), (1, "#F6C88A")], 331, sea=(660, ("#E8B890", "#7A8AA0", "#4A5A7A")),
               lands=[([(-60, 880), (600, 840), (1400, 860), (2300, 880), (2300, 1200), (-60, 1200)], "#7A6A3A", "#4E4226", "#A89060", ("#9A8A4A", "#7A6A3A", "#C8B070"))],
               props=[(clubs.finish(3), 0, 0)], cam=(40, 300, 1.0, 1.05))
    T["law_title"] = kit.title_layer(["NUNUKU'S", "LAW"], [0.8, 1.0], "#E86A2A", 190, 26, 81)
    SEQ.append(("T_law", 163.4, law, "bleed"))
    # 5. everyday life without war (172.2-183.4)
    cw = W + 900 + 200
    v1 = blob_art(cw, 420, 520, 320, 260, "#9AC8D8", 1, [(fig(330, 531, view="3q", arms="offer", cape=3), 420, 700)])
    v2 = blob_art(cw, 1060, 520, 320, 260, "#E8C890", 2, [(fig(320, 532, view="front", who=M_WOMAN), 980, 700), (fig(210, 533, view="front", who=M_CHILD), 1120, 700)])
    v3 = blob_art(cw, 1700, 520, 320, 260, "#B8D0A0", 3, [(fig(300, 534, pose="seat", view="3q", white=True, beard="full", cape=1), 1620, 690), (fig(290, 535, pose="seat", view="3qr", cape=0), 1800, 690)])
    v4 = blob_art(cw, 2320, 520, 320, 260, "#D8B0A0", 4, [(fig(340, 536, view="3q", arms=["down", "raise"], cape=2), 2320, 700)])
    SEQ.append(("U_life", 172.2, lambda: Montage(172.2, 183.4, [(v1, 420, 520, 320, 260, 172.4), (v2, 1060, 520, 320, 260, 174.4), (v3, 1700, 520, 320, 260, 177.0), (v4, 2320, 520, 320, 260, 179.6)], 341), "bleed"))
    # 6. the staff duel (183.4-192.4)
    duel = [dict(h=470, seed=541, x=760, y=960, view="3q", arms=["down", "raise"], who="Polynesian man holding a long wooden staff, topknot, flax kilt"),
            dict(h=470, seed=542, x=1180, y=960, view="3qr", arms=["down", "raise"], who="Polynesian man holding a long wooden staff, topknot, flax kilt")]
    crowd = kit.crowd_seated(W + 400, H + 60, 3, 31, 640, 760, s0=0.3, s1=0.5)
    SEQ.append(("V_duel", 183.4, lambda: Land(183.4, 192.4, [(0, "#7A9AB8"), (0.5, "#C8D2D2"), (1, "#C8D2D2")], 351, sea=(560, ("#8AA0A2", "#6A8A90", "#4E727E")),
                                      lands=[([(-60, 600), (800, 570), (1600, 590), (2400, 600), (2400, 1200), (-60, 1200)], "#7C8A56", "#5A6840", "#A2AE70", ("#8E9A60", "#6E7C48", "#B0B880"))],
                                      props=[(crowd, 0, 0)], figs=duel, cam=(120, 260, 1.02, 1.1)), "bleed"))
    T["blood_t"] = C("खून", 189.8)
    # 7. empires vs a small people (192.4-207.6)
    emp = blob_art(cw, 600, 520, 420, 300, "#6A2A2A", 11, [(kit.silhouette_person(1.4, "#1A0A0A", "musket", k), 380 + k * 110, 720) for k in range(5)])
    isl = blob_art(cw, 1650, 520, 420, 300, None, 12, [(fig(260, 551, view="front", cape=3), 1600, 700), (fig(240, 552, view="front", who=M_WOMAN), 1700, 700)],
                   sky=([(0, "#7AB8D8"), (0.6, "#E8F0E8"), (1, "#E8F0E8")], 640, ("#6EA2B0", "#3E7890", "#2A5A78")))
    SEQ.append(("W_world", 192.4, lambda: Montage(192.4, 207.6, [(emp, 600, 520, 420, 300, 192.6), (isl, 1650, 520, 420, 300, C("कोने", 202.0) - 0.5)], 361, pan=600), "bleed"))
    # 8. peace won't last (207.6-213.2)
    SEQ.append(("X_calm", 207.6, lambda: Land(207.6, 213.2, [(0, "#5A7AA8"), (0.4, "#C8A8A8"), (0.58, "#F6C88A"), (1, "#FBE0A8")], 371, sea=(600, ("#E8B890", "#7A8AA0", "#4A5A7A")),
                                      lands=[([(-60, 820), (700, 760), (1400, 780), (2200, 800), (2200, 1200), (-60, 1200)], "#7A6A3A", "#4E4226", "#A89060", ("#9A8A4A", "#7A6A3A", "#C8B070"))],
                                      cam=(40, 200, 1.0, 1.04), darken=(C("अमन", 210.8), 2.0, "#2A1A3A", 0.55)), "bleed"))
    # 9. HMS Chatham on the horizon (213.2-226.0)
    watch = [dict(h=330, seed=561, x=1180, y=1000, view="back", cape=3), dict(h=300, seed=562, x=1330, y=1000, view="back", who=M_WOMAN), dict(h=200, seed=563, x=1460, y=1000, view="back", who=M_CHILD)]
    ship = shots.brig(0.55, 7)
    SEQ.append(("Y_ship", 213.2, lambda: Land(213.2, 226.0, [(0, "#8AB0C8"), (0.55, "#D8E2DC"), (1, "#D8E2DC")], 381, sea=(600, ("#7AA6B2", "#4E7890", "#2A5A78")),
                                      lands=[([(800, 1200), (900, 900), (1300, 860), (1900, 870), (2300, 900), (2300, 1200)], "#6E7C50", "#4A5638", "#98A672", ("#8E9A60", "#6E7C48", "#B0B880"))],
                                      props=[(ship, 380, 600 - ship.shape[0] + 20)], figs=watch, cam=(60, 200, 1.0, 1.1),
                                      tabs=[(("NOVEMBER 1791", "#E04A9C", "#7A3B9E", 58, 5), C("1791", 214.0) + 0.1, 120, 90), (("HMS CHATHAM", "#E8862F", "#9E4A1C", 56, 6), C("HMS", 222.1), 380, 300)]), "bleed"))
    # 10. the claim (226.0-233.8)
    sail = [dict(h=380, seed=571, x=900, y=960, view="3q", who=OFFICER), dict(h=360, seed=572, x=1080, y=960, view="3qr", who=SAILOR), dict(h=350, seed=573, x=760, y=960, view="3q", who=SAILOR)]
    fl = flag_union(); pole = Layer(H, W + 300); pole.line([(1240, 960), (1240, 520)], 8, "#4A2E18", taper=(1, 1, 1)); over(pole.img, fl, 1244, 520)
    SEQ.append(("Z_claim", 226.0, lambda: Land(226.0, 233.8, [(0, "#8AB0C8"), (0.55, "#D8E2DC"), (1, "#D8E2DC")], 391, sea=(620, ("#7AA6B2", "#4E7890", "#2A5A78")),
                                      lands=[([(-60, 820), (700, 800), (1500, 810), (2300, 830), (2300, 1200), (-60, 1200)], "#D8C08C", "#A8905E", "#F0DCAC")],
                                      props=[(rowboat(), 200, 700), (pole.img, 0, 0)], figs=sail, cam=(40, 200, 1.0, 1.06),
                                      tabs=[(("CHATHAM ISLANDS", "#F2C230", "#B8861E", 56, 7), C("चैथम", 232.0), 1220, 380)]), "bleed"))
    # 11. the net, the shot (233.8-246.7)
    t_shot = C("गोली", 237.5)
    SEQ.append(("AA_shot", 233.8, lambda: Ink(233.8, 401, top="#0A1424", mid="#2A2A4A", glow="#6A4A5A", hot="#C8804A", sil=[(500, 1.9, "musket", 0.0, None, None), (1250, 1.9, None, 0.0, None, t_shot + 0.15)],
                                     flash=(t_shot,), net=True), "bleed"))
    T["tama_tab"] = (kit.tab("TAMAKARORO", "#E8862F", "#9E4A1C", 60, 9), C("तामा", 239.5))
    # 12. sealers, whalers, sickness (246.7-263.0)
    s1 = blob_art(cw, 500, 520, 380, 280, None, 21, [(shots.brig(0.45, 11), 500, 640)], sky=([(0, "#8AA0B0"), (1, "#D8DCD8")], 600, ("#6E8A9C", "#4E6A7C", "#2E4A5C")))
    s2 = blob_art(cw, 1240, 520, 360, 270, "#B8C8D0", 22, [(fig(300, 581, view="3q", who="whaler sailor 1830s with harpoon, wool cap, striped shirt"), 1240, 700)])
    s3 = blob_art(cw, 1980, 520, 400, 280, "#C8C0B8", 23, [(fig(300, 582, pose="seat", view="3q", cape=1), 1880, 690), (fig(280, 583, pose="seat", view="3qr", who=M_WOMAN), 2080, 690)])
    SEQ.append(("AB_sick", 246.7, lambda: Montage(246.7, 263.0, [(s1, 500, 520, 380, 280, 246.9), (s2, 1240, 520, 360, 270, 249.6), (s3, 1980, 520, 400, 280, C("बिमारियों", 256.6) - 1.0)], 411), "bleed"))
    T["sick_fade"] = C("फ्लू", 256.0)
    # 13. the news travels west (263.0-276.5)
    SEQ.append(("AC_news", 263.0, lambda: MapG(263.0, 276.5, labels=[(("RĒKOHU", "#E04A9C", "#7A3B9E", 50), 263.4, 183.45, -43.4), (("FOOD · NO FIGHTING", "#F4ECD8", "#B8A880", 40), 264.6, 179.5, -42.2)],
                                       routes=[([(183.1, -43.8), (180.0, -42.6), (176.5, -41.6), (174.9, -41.3)], 263.6, 268.0, "#FFF8E8")], eyes_at=C("गलत", 268.6)), "bleed"))
    # 14. Musket Wars title (276.5-284.0)
    mw = lambda: Land(276.5, 284.0, [(0, "#2A2A3E"), (0.5, "#6A5A6A"), (0.7, "#B87A5A"), (1, "#B87A5A")], 421, lands=[(nz_hills, "#4A4A3A", "#2A2A1E", "#6A6A50")],
              cam=(40, 300, 1.0, 1.06), fx=("rain",), clouds=10, cloud_col="#6A6A7A", under="#2A2A3A")
    T["musket_title"] = kit.title_layer(["THE", "MUSKET WARS"], [0.6, 1.0], "#E84A2A", 170, 30, 82)
    SEQ.append(("AD_musket", 276.5, mw, "bleed"))
    # 15. traders bring muskets (284.0-292.0)
    tr = blob_art(cw, 900, 520, 520, 330, "#E8C890", 31, [(fig(420, 591, view="3qr", who=TRADER), 760, 760), (fig(420, 592, view="3q", who=M_WARRIOR), 1060, 760)])
    SEQ.append(("AE_trade", 284.0, lambda: Montage(284.0, 292.0, [(tr, 900, 520, 520, 330, 284.2)], 431, pan=300), "bleed"))
    # 16. the wars (292.0-298.0)
    SEQ.append(("AF_wars", 292.0, lambda: Ink(292.0, 441, sil=[(200, 1.8, "musket", 0.6, None, None), (520, 2.0, "musket", 0.0, None, None), (1000, 2.2, "musket", 0.6, None, None),
                                                      (1400, 1.9, "axe", 0.0, None, None), (1700, 1.7, "musket", 0.6, None, None)], huts=(300, 1200, 1800),
                                     flash=(292.6, 294.1, 295.3)), "bleed"))
    # 17. Ngāti Mutunga / Ngāti Tama map (298.0-312.4)
    SEQ.append(("AG_tribes", 298.0, lambda: MapG(298.0, 312.4, labels=[(("NGĀTI MUTUNGA", "#E8862F", "#9E4A1C", 28), C("गाती", 299.5), 170.9, -38.35), (("NGĀTI TAMA", "#E04A9C", "#7A3B9E", 28), C("गाती", 300.7), 170.9, -39.05),
                                                               (("TARANAKI", "#F2C230", "#B8861E", 28), C("तराना", 302.9), 176.9, -39.3), (("WELLINGTON", "#F4ECD8", "#B8A880", 28), C("वेलिंग्टन", 306.7), 176.6, -41.5)],
                                         routes=[([(174.2, -39.3), (174.6, -40.1), (174.8, -40.8), (174.8, -41.25)], C("गवा", 305.5), C("वेलिंग्टन", 306.7) + 0.8, "#B8302A")],
                                         focus=(174.6, -40.3, 1.8, 299.0, 302.0)), "bleed"))
    # 18. the plan by the fire (312.4-320.3)
    plan = [dict(h=330, seed=601, x=700, y=960, pose="seat", view="3q", who="Maori warrior with tattooed face and topknot, flax cloak"),
            dict(h=330, seed=602, x=1240, y=960, pose="seat", view="3qr", who="Maori warrior with tattooed face and topknot, flax cloak"),
            dict(h=470, seed=603, x=960, y=960, view="front", arms=["down", "raise"], who="Maori chief with tattooed face, feather cloak, pointing")]
    fire = Layer(H, W + 300); fire.fill(ell(H, W + 300, 980, 950, 90, 26), "#FFB04A")
    SEQ.append(("AH_plan", 312.4, lambda: Land(312.4, 320.3, [(0, "#0A1430"), (0.5, "#24406A"), (1, "#2A3A5A")], 451, lands=[([(-60, 900), (2300, 900), (2300, 1200), (-60, 1200)], "#3A3424", "#1E1A10", "#5A5034")],
                                       props=[(fire.img, 0, 0)], figs=plan, stars=200, cam=(80, 220, 1.02, 1.08), fx=("embers",), grade=("#FF9A40", 0.08)), "bleed"))
    # 19. seizing the Rodney (320.3-335.3)
    rod = shots.brig(0.9, 13); board = [dict(h=330, seed=611 + k, x=1100 + k * 170, y=990, view="3q", who=M_WARRIOR, stride=0.4) for k in range(4)]
    SEQ.append(("AI_rodney", 320.3, lambda: Land(320.3, 335.3, [(0, "#8A9AA8"), (0.55, "#D0D4D0"), (1, "#D0D4D0")], 461, sea=(640, ("#6E8A9C", "#4E6A7C", "#2E4A5C")),
                                         lands=[([(900, 1200), (900, 960), (2400, 960), (2400, 1200)], "#6A4A2E", "#3A2414", "#8A6A4A")],
                                         props=[(rod, 200, 680 - rod.shape[0] + 30)], figs=board, cam=(60, 280, 1.0, 1.06),
                                         tabs=[(("NOVEMBER 1835", "#E04A9C", "#7A3B9E", 58, 11), C("1835", 321.2) + 0.1, 120, 90), (("RODNEY", "#E8862F", "#9E4A1C", 56, 12), C("रौडनी", 324.0), 400, 260),
                                               (("≈ 470", "#F4ECD8", "#B8A880", 64, 13), C("470", 332.6), 1500, 200)]), "bleed"))
    # 20. the voyage (335.3-350.1)
    SEQ.append(("AJ_voyage", 335.3, lambda: Land(335.3, 350.1, [(0, "#3A4A5A"), (0.5, "#6A7A86"), (1, "#8A9496")], 471, sea=(600, ("#5A7080", "#3A5060", "#22384A")),
                                         props=[(shots.brig(0.8, 14), 600, 260)], cam=(60, 260, 1.0, 1.06), fx=("rain",), clouds=12, cloud_col="#9AA2A8", under="#4A5260",
                                         tabs=[(("+ 430", "#F4ECD8", "#B8A880", 64, 14), C("430", 347.8), 1400, 200)]), "bleed"))
    # 21. the Moriori care for them (350.1-371.5)
    care = [dict(h=300, seed=621, x=520, y=980, pose="seat", view="3q", who=M_SICK), dict(h=290, seed=622, x=760, y=985, pose="seat", view="3qr", who=M_SICK),
            dict(h=280, seed=623, x=1020, y=980, pose="seat", view="3q", who=M_SICK), dict(h=430, seed=624, x=1320, y=980, view="3qr", arms="offer", cape=3),
            dict(h=420, seed=625, x=1560, y=980, view="3qr", arms="offer", who=M_WOMAN), dict(h=440, seed=626, x=1800, y=980, view="3qr", white=True, beard="full", cape=1)]
    SEQ.append(("AK_care", 350.1, lambda: Land(350.1, 371.5, [(0, "#8AA8C0"), (0.55, "#E0E0D4"), (1, "#E0E0D4")], 481, sea=(600, ("#7AA6B2", "#5A8A9C", "#3E6E84")),
                                       lands=[([(-60, 820), (700, 800), (1500, 810), (2400, 830), (2400, 1200), (-60, 1200)], "#D8C08C", "#A8905E", "#F0DCAC")],
                                       figs=care, cam=(40, 420, 1.0, 1.08)), "bleed"))
    # 22. dividing the land (371.5-387.9)
    walk = [dict(h=420, seed=631 + k, x=500 + k * 300, y=980, view="3q", stride=0.5, who="Maori warrior with tattooed face, topknot, flax cloak, carrying an axe") for k in range(3)]
    walk += [dict(h=300, seed=635, x=1700, y=960, view="back", cape=3), dict(h=280, seed=636, x=1860, y=960, view="back", who=M_WOMAN)]
    stakes = Layer(H, W + 500)
    for k in range(6): stakes.line([(420 + k * 260, 990), (420 + k * 260, 900)], 9, "#5A3A20", taper=(1, 1, 1))
    SEQ.append(("AL_divide", 371.5, lambda: Land(371.5, 387.9, [(0, "#7A8A98"), (0.5, "#C0C4C0"), (1, "#C0C4C0")], 491, sea=(600, ("#7E9AA0", "#4E7584", "#2E5268")),
                                         lands=[([(-60, 760), (800, 730), (1600, 750), (2500, 760), (2500, 1200), (-60, 1200)], "#7C8A56", "#5A6840", "#A2AE70", ("#8E9A60", "#6E7C48", "#B0B880"))],
                                         props=[(stakes.finish(2), 0, 0)], figs=walk, cam=(40, 460, 1.0, 1.06), darken=(C("गुलाम", 383.4), 1.6, "#2A1A2A", 0.45)), "bleed"))
    # 23-26 reprises are added by the renderer (Field / YoungMen / chiefs / bowed)
    chiefs = [dict(head=dict(hair="topknot", beard="full", age=0.7, jaw=1.2, nose=1.1, brow=1.25, skin=kit.SKIN, hair_col=("#5A5450", "#2A2420", "#8A8480", "#100C0A"), cloth=kit.SEAL, blush=0.1),
                   yaw=0.4, x=40, y=140, size=920, prompt="Polynesian chief with dark grey topknot and beard, fur cape, calm resolute face"),
              dict(head=dict(hair="topknot", beard="short", age=0.6, jaw=1.1, nose=1.15, brow=1.3, skin=kit.SKIN, hair_col=("#3A2A22", "#1A100C", "#6A5040", "#080402"), cloth=kit.FLAX, blush=0.1),
                   yaw=-0.4, x=980, y=150, size=920, prompt="Polynesian chief with black topknot and short beard, straw cape, calm resolute face", t_in=C("तापाता", 401.1))]
    SEQ.append(("AO_chiefs", 400.4, lambda: Portrait(400.4, chiefs, [(0, "#6A7A8C"), (0.6, "#B8BCB8"), (1, "#8A9AA0")], 501, strokes_cols=("#8A96A2", "#B2B8BA", "#6E7C8A"),
                                             tabs=[(("TŌREA", "#E8862F", "#9E4A1C", 60, 31), C("तोरिया", 400.5), 120, 120), (("TAPATA", "#E04A9C", "#7A3B9E", 60, 32), C("तापाता", 401.1) + 0.1, 1500, 120)],
                                             blinks=(403.0, 406.5)), "bleed"))
    # 27. the atrocity, symbolically (416.8-429.0)
    def bound(f, t):                                           # bound wrists + covered mouth symbols over the ink
        a = np.clip((t - C("घुलाम", 418.5)) / 0.6, 0, 1)
        if a > 0:
            L = Layer(H, W); L.fill(shape(H, W, [(700, 560), (860, 520), (900, 600), (740, 640)]), "#2A1410"); L.fill(shape(H, W, [(900, 600), (1060, 540), (1100, 620), (940, 660)]), "#2A1410")
            for k in range(4): L.line([(820 + k * 30, 520), (860 + k * 30, 660)], 6, "#C8A878", taper=(1, 1, 1))
            kit.put(f, L.img, 0, 0, a)
        b = np.clip((t - C("जबान", 421.5)) / 0.6, 0, 1)
        if b > 0:
            L = Layer(H, W); L.fill(ell(H, W, 1400, 380, 90, 110), "#1A0C10"); L.fill(shape(H, W, [(1330, 420), (1480, 400), (1490, 450), (1340, 470)]), "#6A4030")
            kit.put(f, L.img, 0, 0, b)
        return f
    SEQ.append(("AQ_atrocity", 416.8, lambda: Ink(416.8, 511, sil=[(300, 1.8, "musket", 0.0, None, None), (650, 1.8, "axe", 0.0, None, None)], extra=bound), "bleed"))
    # 28. the elders' record + 1561 / 2500 (429.0-448.5)
    rec = blob_art(cw, 700, 540, 460, 320, "#E8D8B0", 41, [(fig(380, 641, pose="seat", view="3q", white=True, beard="full", cape=1), 700, 760)])
    SEQ.append(("AR_record", 429.0, lambda: Montage(429.0, 436.9, [(rec, 700, 540, 460, 320, 429.2)], 521, pan=200), "bleed"))
    SEQ.append(("AR2_grid", 436.9, lambda: Grid(436.9, 531, total=2500, lit_from=[(C("1561", 437.0), 1561, "1,561 / 2,500", "#B8302A")]), "bleed"))
    # 29. 101 (448.5-457.3)
    SEQ.append(("AS_101", 448.5, lambda: Grid(448.5, 541, total=2500, lit_from=[(448.5, 1561, None, None), (C("101", 451.0), 2399, "101", "#2A2A4A")]), "bleed"))
    # 30. land court, 97 % (457.3-477.4)
    SEQ.append(("AT_land", 457.3, lambda: ChathamMap(457.3, C("1840", 461.0), C("97", 469.2) - 1.5, C("97", 469.2) + 0.6), "bleed"))
    # 31. forgotten: Tommy Solomon (477.4-494.0)
    tom = dict(head=dict(hair="long", hair_vol=0.6, beard=None, age=0.6, jaw=1.35, nose=1.1, brow=1.2, cheek=1.3, skin=kit.SKIN, hair_col=("#3A3A3A", "#1A1A1A", "#6A6A6A", "#0A0A0A"),
                                cloth=("#4A4A5A", "#2A2A3A", "#6A6A7A", "#10101A"), blush=0.1),
               yaw=-0.3, x=640, y=60, size=1000, prompt="large heavy-set Polynesian man around 1920, dark suit and white shirt, short grey hair, gentle face")
    def schoolbook(f, t):
        a = np.clip((t - C("किताबों", 490.2) + 0.3) / 0.7, 0, 1)
        if a > 0:
            bp = T.setdefault("book", book_page()); kit.put(f, bp, 1300, 1080 - bp.shape[0] * ease(a) - 60)
        return f
    SEQ.append(("AU_tommy", 477.4, lambda: Portrait(477.4, [tom], [(0, "#6A5A4A"), (0.6, "#B8A890"), (1, "#8A7A60")], 551, strokes_cols=("#8A7A60", "#B8A890", "#6A5A4A"),
                                            tabs=[(("TOMMY SOLOMON", "#E8862F", "#9E4A1C", 58, 41, "TAME HOROMONA REHE · d. 1933"), C("1933", 482.7) - 1.4, 110, 760)], blinks=(480.5, 486.0),
                                            extra=schoolbook), "bleed"))
    # 33. keeping the names (501.2-514.6)
    keep = [dict(h=330, seed=651, x=760, y=980, pose="seat", view="3qr", white=True, beard="full", cape=1),
            dict(h=230, seed=652, x=1020, y=985, pose="seat", view="3q", who=M_CHILD), dict(h=220, seed=653, x=1180, y=985, pose="seat", view="3q", who=M_CHILD),
            dict(h=300, seed=654, x=1380, y=980, pose="seat", view="3q", who=M_WOMAN)]
    fire2 = Layer(H, W + 300); fire2.fill(ell(H, W + 300, 900, 960, 80, 24), "#FFB04A")
    SEQ.append(("AW_keep", 501.2, lambda: Land(501.2, 514.6, [(0, "#0A1430"), (0.5, "#24406A"), (1, "#2A3A5A")], 561, lands=[([(-60, 920), (2300, 920), (2300, 1200), (-60, 1200)], "#3A3424", "#1E1A10", "#5A5034")],
                                       props=[(fire2.img, 0, 0)], figs=keep, stars=220, cam=(60, 200, 1.02, 1.08), fx=("embers",), grade=("#FF9A40", 0.08)), "bleed"))
    # 34. Kōpinga Marae (514.6-537.5)
    mar = marae(); crowd2 = [dict(h=300, seed=661 + k, x=500 + k * 180, y=1010, view="back", cape=k % 4, who=(M_WOMAN if k % 3 == 1 else None)) for k in range(7)]
    SEQ.append(("AX_marae", 514.6, lambda: Land(514.6, 537.5, [(0, "#6AA0D0"), (0.55, "#D8E8F0"), (1, "#D8E8F0")], 571, sea=(640, ("#6EA2B0", "#3E7890", "#2A5A78")),
                                        lands=[([(-60, 760), (800, 740), (1600, 750), (2500, 760), (2500, 1200), (-60, 1200)], "#7C8A56", "#5A6840", "#A2AE70", ("#8E9A60", "#6E7C48", "#B0B880"))],
                                        props=[(mar, 760, 760 - mar.shape[0] + 20)], figs=crowd2, cam=(80, 380, 1.0, 1.08),
                                        tabs=[(("2005", "#E04A9C", "#7A3B9E", 58, 51), C("2005", 515.1) + 0.1, 120, 90), (("KŌPINGA MARAE", "#E8862F", "#9E4A1C", 56, 52), C("मराय", 518.5), 1300, 240),
                                              (("1,500+ NAMES", "#F4ECD8", "#B8A880", 50, 53), C("1500", 524.6), 1300, 380)]), "bleed"))
    # 35. 2021 apology (537.5-558.4)
    par = blob_art(cw, 650, 520, 440, 320, None, 61, [], sky=([(0, "#7AA6C8"), (1, "#E0E8EC")],))
    bee = Layer(H, cw)
    for k in range(7): bee.fill(ell(H, cw, 650, 700 - k * 40, 200 - k * 22, 40), ["#E8E0D0", "#C8C0B0"][k % 2])
    bee.fill(shape(H, cw, [(420, 740), (880, 740), (880, 700), (420, 700)], smooth=False), "#8A8478"); over(par, bee.finish(2))
    doc = document(["MORIORI CLAIMS", "SETTLEMENT ACT", "2021"])
    SEQ.append(("AY_2021", 537.5, lambda: Montage(537.5, 558.4, [(par, 650, 520, 440, 320, 537.7)], 581, pan=200,
                                          texts=[(doc, C("कानून", 542.0), 1380, 160), (kit.tab("$18 MILLION", "#F2C230", "#B8861E", 64, 55), C("18", 553.35), 1420, 900),
                                                 (kit.tab("2021", "#E04A9C", "#7A3B9E", 58, 54), C("2021", 538.5) + 0.1, 420, 90)]), "bleed"))
    # 36. Maui Solomon (558.4-565.4)
    hands = Layer(H, W + 300)
    hands.part(shape(H, W + 300, [(600, 1080), (700, 820), (1000, 760), (1500, 780), (1700, 1080)]), "#F4ECDA", "#D0C4A8", (-0.6, -0.5), 8, 2, line="#6A5A40", lw=3)
    for k in range(8): hands.line([(780, 860 + k * 26), (1480, 860 + k * 26)], 3, "#8A7A60", taper=(1, 1, 1), a=0.5)
    T["sig_t0"] = C("मावी", 558.4) + 0.6
    SEQ.append(("AZ_maui", 558.4, lambda: Land(558.4, 565.4, [(0, "#5A4A3A"), (1, "#8A7A60")], 591, props=[(hands.finish(4), 0, 0)], clouds=0, cam=(60, 140, 1.0, 1.06),
                                       tabs=[(("MAUI SOLOMON", "#E8862F", "#9E4A1C", 58, 61, "GRANDSON OF TOMMY SOLOMON"), C("मावी", 558.4) + 0.2, 120, 100)]), "bleed"))
    # 37. the question again (565.4-585.4): scale
    SEQ.append(("BA_scale", 565.4, lambda: Scale2(565.4, [(C("गलती", 572.1) - 0.3, 0.16), (C("दूसरी", 578.2), -0.18), (C("बिना", 584.1), -0.22)]), "bleed"))
    return SEQ, T
