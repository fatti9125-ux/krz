"""krz stage engine (v5): one Shot = a painted set + animated sprites + camera + fx + labels.
Every beat of the film is a Shot with its own composition. Sprites act (paths, pose swaps, rotation, breathing, walk bob),
objects animate, and shots hand over with story-driven transitions (bleed, sketch-to-colour, smoke, iris, occluder wipe).

Coordinates: world px of the midground plane; the camera key (t, cx, cy, zoom) puts world (cx, cy) at screen centre.
A layer/sprite with parallax p sees the camera at W/2 + (cx - W/2) * p and zoom 1 + (zoom - 1) * p."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import kit, pt
from kit import W, H, hexc, noise, blur, wash, ellipse_mask, warp, over, ease, ease_io


def keyed(keys, t, smooth=True):
    """Piecewise interpolation over [(t, value...), ...]; values may be tuples."""
    if not keys: return None
    if t <= keys[0][0]: return keys[0][1:] if len(keys[0]) > 2 else keys[0][1]
    for (ta, *va), (tb, *vb) in zip(keys, keys[1:]):
        if t <= tb:
            p = (t - ta) / max(1e-6, tb - ta); p = ease_io(p, 0.5, 0.5) if smooth else p
            v = [a + (b - a) * p for a, b in zip(va, vb)]
            return tuple(v) if len(v) > 1 else v[0]
    return keys[-1][1:] if len(keys[-1]) > 2 else keys[-1][1]


def cam_at(cam, t):
    if callable(cam): return cam(t)
    v = keyed(cam, t); return v if len(v) == 3 else (*v, 1.0)


def layer_xform(cam, p):
    cx, cy, z = cam; cxp = W / 2 + (cx - W / 2) * p; cyp = H / 2 + (cy - H / 2) * p; zp = 1 + (z - 1) * p
    return cxp, cyp, zp


def warp_layer(img, cam, p):
    cxp, cyp, zp = layer_xform(cam, p)
    M = np.array([[zp, 0, W / 2 - cxp * zp], [0, zp, H / 2 - cyp * zp]], np.float32)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if img.shape[2] == 3 else cv2.BORDER_CONSTANT)


def to_screen(x, y, cam, p):
    cxp, cyp, zp = layer_xform(cam, p); return (x - cxp) * zp + W / 2, (y - cyp) * zp + H / 2, zp


# ------------------------------------------------------------------ sprites
class Sprite:
    """img: RGBA. (x, y) = world anchor (bottom-centre by default). intro: fade|rise|pop|grow|drop|wipe|bloom|sketch|none.
    path: [(t, x, y)], scale: [(t, s)], rot: [(t, deg)] about the anchor (or pivot=(fx, fy) fractions), swaps: [(t, img)],
    bob=(px, hz) walk bounce, breathe=fraction, sway=deg, fx=callable(rgba, t)->rgba, t_out/outro: fade|smoke|sink."""
    def __init__(self, img, x, y, p=1.0, s=1.0, t_in=None, intro="fade", dur=0.5, t_out=None, outro="fade", dur_out=0.5,
                 path=None, scale=None, rot=None, pivot=(0.5, 1.0), swaps=None, bob=None, breathe=0.0, sway=0.0, flip=False,
                 anchor="bottom", fx=None, alpha=1.0, seed=0, shadow=0.0, blend=None):
        self.img = img; self.x, self.y = x, y; self.p, self.s = p, s; self.t_in, self.intro, self.dur = t_in, intro, dur
        self.t_out, self.outro, self.dur_out = t_out, outro, dur_out; self.path, self.scale, self.rot = path, scale, rot
        self.pivot = pivot; self.swaps = sorted(swaps or [], key=lambda a: a[0]); self.bob = bob; self.breathe = breathe
        self.sway = sway; self.flip = flip; self.anchor = anchor; self.fx = fx; self.alpha = alpha; self.seed = seed
        self.shadow = shadow; self.blend = blend; self._cache = {}; self._nz = None

    def current_img(self, t):
        im = self.img
        for (ts, alt) in self.swaps:
            if t >= ts: im = alt
        return im

    def _resized(self, im, s):
        key = (id(im), int(round(im.shape[0] * s / 2)))
        if key not in self._cache:
            if len(self._cache) > 6: self._cache.clear()
            hh = max(2, int(round(im.shape[0] * s))); ww = max(2, int(round(im.shape[1] * s)))
            self._cache[key] = cv2.resize(im, (ww, hh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        return self._cache[key]

    def draw(self, f, t, cam):
        if self.t_in is not None and t < self.t_in: return
        a = self.alpha; u_in = 1.0 if self.t_in is None else np.clip((t - self.t_in) / max(1e-3, self.dur), 0, 1)
        if self.t_out is not None and t > self.t_out:
            q = np.clip((t - self.t_out) / max(1e-3, self.dur_out), 0, 1)
            if q >= 1: return
            if self.outro == "fade": a *= 1 - q
        x, y = (keyed(self.path, t) if self.path else (self.x, self.y))
        s = self.s * (keyed(self.scale, t) if self.scale else 1.0)
        im = self.current_img(t)
        if self.flip: im = im[:, ::-1]
        dy = 0.0; sy = 1.0
        if self.intro == "rise": dy = 40 * (1 - ease(u_in)); a *= ease(u_in)
        elif self.intro == "fade": a *= u_in
        elif self.intro == "pop": s *= (0.0 if u_in <= 0 else min(1.12, 1.12 * ease(min(1, u_in / 0.7))) - 0.12 * np.clip((u_in - 0.7) / 0.3, 0, 1)); a *= min(1, u_in * 3)
        elif self.intro == "grow": s *= max(0.01, ease(u_in))
        elif self.intro == "drop": dy = -700 * (1 - u_in) ** 2 if u_in < 1 else 0; a *= min(1, u_in * 4)
        if self.bob: dy += -abs(np.sin(np.pi * self.bob[1] * t)) * self.bob[0]
        if self.breathe: sy = 1 + self.breathe * np.sin(2 * np.pi * t / 3.4 + self.seed)
        sx_, sy_, zp = to_screen(x, y + dy, cam, self.p); s *= zp
        if s * im.shape[0] < 2: return
        if self.fx:                                             # per-frame effect on the source image (resolution independent)
            im = self.fx(im.copy(), t); r = cv2.resize(im, (max(2, int(im.shape[1] * s)), max(2, int(im.shape[0] * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR)
        else:
            r = self._resized(im, s)
        if sy != 1.0: r = cv2.resize(r, (r.shape[1], max(2, int(r.shape[0] * sy))), interpolation=cv2.INTER_LINEAR)
        ang = (keyed(self.rot, t) if self.rot else 0.0) + (self.sway * np.sin(2 * np.pi * t / 2.7 + self.seed) if self.sway else 0.0)
        hh, ww = r.shape[:2]
        if self.anchor == "bottom": ox, oy = ww / 2, hh
        else: ox, oy = ww / 2, hh / 2
        if abs(ang) > 0.05:
            px, py = self.pivot[0] * ww, self.pivot[1] * hh; pad = int(max(hh, ww) * 0.75)
            big = np.zeros((hh + 2 * pad, ww + 2 * pad, 4), np.float32); big[pad:pad + hh, pad:pad + ww] = r
            M = cv2.getRotationMatrix2D((px + pad, py + pad), -ang, 1.0); r = cv2.warpAffine(big, M, (big.shape[1], big.shape[0]))
            ox += pad; oy += pad
        if u_in < 1 and self.intro in ("wipe", "bloom", "sketch"):
            r = r.copy(); q = ease(u_in)
            if self.intro == "wipe":
                xs = np.linspace(0, 1, r.shape[1], dtype=np.float32); r[..., 3] *= np.clip((q * 1.2 - xs) / 0.2, 0, 1)[None, :]
            else:
                if self._nz is None or self._nz.shape != r.shape[:2]: self._nz = noise(r.shape[0], r.shape[1], max(8, r.shape[1] // 10), self.seed + 3, 3)
                m = np.clip((q * 1.3 - self._nz) / 0.15, 0, 1)
                if self.intro == "sketch":
                    line = sketch_lines(r[..., :3]) * (r[..., 3] > 0.2); lm = np.clip(u_in * 3, 0, 1)
                    lines = np.dstack([np.ones_like(r[..., :3]) * hexc("#3A2414"), line * lm])
                    col = r.copy(); col[..., 3] *= np.clip(((u_in - 0.3) / 0.7) * 1.3 - self._nz, 0, 1) / 0.3 if u_in > 0.3 else 0
                    col[..., 3] = np.clip(col[..., 3], 0, 1) * r[..., 3]
                    r = lines; over(r, col)
                else: r[..., 3] *= m
        if self.shadow:
            sh = np.zeros_like(r); sh[..., 3] = cv2.GaussianBlur(r[..., 3], (0, 0), 6) * self.shadow
            over(f, sh, int(sx_ - ox + 10), int(sy_ - oy + 8))
        if self.t_out is not None and t > self.t_out and self.outro == "smoke":
            q = np.clip((t - self.t_out) / self.dur_out, 0, 1); r = r.copy()
            if self._nz is None or self._nz.shape != r.shape[:2]: self._nz = noise(r.shape[0], r.shape[1], max(8, r.shape[1] // 10), self.seed + 3, 3)
            r[..., 3] *= np.clip((self._nz - q * 1.2) / 0.15 + 1, 0, 1)
        over(f, r, int(round(sx_ - ox)), int(round(sy_ - oy)), float(np.clip(a, 0, 1)))


def sketch_lines(rgb):
    g = cv2.cvtColor((np.clip(rgb, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.6), 30, 80)
    e = cv2.dilate(e, np.ones((2, 2), np.uint8)); return cv2.GaussianBlur(e.astype(np.float32) / 255, (0, 0), 0.8)


# ------------------------------------------------------------------ fx
class FX:
    """Particle / light effects drawn in screen space. kind: rain|embers|dust|soil|smoke|birds|flash|lightning|mist|sparkle|glow|lantern|snow"""
    def __init__(self, kind, t0=None, t1=None, seed=0, **kw):
        self.kind, self.t0, self.t1, self.kw = kind, t0, t1, kw; rng = np.random.default_rng(seed); self.r = rng.random((kw.get("n", 300), 5))

    def draw(self, f, t, cam):
        if self.t0 is not None and t < self.t0: return f
        if self.t1 is not None and t > self.t1: return f
        k = self.kind; kw = self.kw; u = t - (self.t0 or 0)
        if k == "rain":
            c = hexc(kw.get("col", "#D8DEE6")); ang = kw.get("ang", 12)
            for x0, y0, v, _, _ in self.r:
                y = (y0 * H + t * 24 * (30 + 18 * v)) % (H + 60) - 30; x = (x0 * W + t * 24 * ang) % W
                cv2.line(f, (int(x), int(y)), (int(x - ang * 0.9), int(y - 34)), tuple(float(a) for a in c), 1, cv2.LINE_AA)
        elif k in ("embers", "sparkle"):
            c = hexc(kw.get("col", "#FFB050"))
            for x0, y0, v, ph, _ in self.r:
                y = (y0 * H - t * 24 * (0.8 + 1.6 * v)) % H; x = x0 * W + 30 * np.sin(t * (1 + v) + ph * 6)
                rr = 1 + int(2.5 * v); tw = 0.5 + 0.5 * np.sin(t * 9 + ph * 20) if k == "sparkle" else 1
                cv2.circle(f, (int(x), int(y)), rr, tuple(float(a * tw + (1 - tw) * b) for a, b in zip(c, f[min(H - 1, max(0, int(y))), min(W - 1, max(0, int(x)))])), -1, cv2.LINE_AA)
        elif k == "dust":
            c = hexc(kw.get("col", "#F2E6C8"))
            for x0, y0, v, ph, _ in self.r:
                x = (x0 * W + t * 24 * (1 + 3 * v)) % W; y = y0 * H + 20 * np.sin(t * 0.7 + ph * 5)
                cv2.circle(f, (int(x), int(y)), 1 + int(v * 2), tuple(float(a) for a in c), -1, cv2.LINE_AA)
        elif k == "soil":                       # grains falling from a screen point
            x0_, y0_ = kw["at"]; c = hexc(kw.get("col", "#5A3A22"))
            for x0, y0, v, ph, d in self.r[:160]:
                age = (u * 1.3 + ph * 2) % 2.0; xx = x0_ + (x0 - 0.5) * 60 + kw.get("wind", 90) * age * age * (0.5 + v); yy = y0_ + 380 * age * age * (0.6 + 0.4 * d)
                cv2.circle(f, (int(xx), int(yy)), 2 + int(v * 2), tuple(float(a) for a in c), -1, cv2.LINE_AA)
        elif k == "smoke":                      # puffs from a screen point
            x0_, y0_ = kw["at"]; c = hexc(kw.get("col", "#3A3434")); sz = kw.get("size", 60)
            ov = np.zeros((H, W), np.float32)
            for x0, y0, v, ph, d in self.r[:kw.get("puffs", 16)]:
                age = (u * kw.get("speed", 0.35) + ph) % 1.0; xx = x0_ + (x0 - 0.5) * 80 * age + kw.get("drift", 120) * age; yy = y0_ - kw.get("rise", 420) * age
                cv2.circle(ov, (int(xx), int(yy)), int(sz * (0.4 + 1.6 * age) * (0.7 + 0.5 * v)), float(0.55 * (1 - age) ** 1.2), -1, cv2.LINE_AA)
            ov = cv2.GaussianBlur(ov, (0, 0), 9)[..., None]; f[..., :3] = f[..., :3] * (1 - ov) + c * ov
        elif k == "birds":
            c = hexc(kw.get("col", "#2A2A30"))
            for x0, y0, v, ph, _ in self.r[:kw.get("count", 7)]:
                x = (x0 * W * 0.6 + u * 24 * kw.get("speed", 4) * (0.8 + 0.4 * v)) % (W + 200) - 100; y = kw.get("y", 260) + y0 * 160 + 10 * np.sin(u * 2 + ph * 6)
                fl = np.sin(u * 10 + ph * 20) * 8; s = 10 + 8 * v
                cv2.polylines(f, [np.int32([(x - s, y - fl), (x, y), (x + s, y - fl)])], False, tuple(float(a) for a in c), 2, cv2.LINE_AA)
        elif k == "flash":                      # one flash at a time (no compounding), strength from amt
            q = max([1 - (t - ft) / 0.25 for ft in kw["times"] if ft <= t < ft + 0.25] or [0.0])
            if q > 0:
                am = kw.get("amt", 0.3); f[..., :3] = np.clip(f[..., :3] * (1 + 1.3 * am * q) + 0.35 * am * q, 0, 1)
        elif k == "lightning":
            for ft in kw["times"]:
                if ft <= t < ft + 0.3:
                    q = 1 - (t - ft) / 0.3; f[..., :3] = np.clip(f[..., :3] + 0.35 * q, 0, 1)
                    rng = np.random.default_rng(int(ft * 10)); x = kw.get("x", 1200); y = 0; pts = [(x, y)]
                    while y < kw.get("y1", 600): x += rng.uniform(-60, 60); y += rng.uniform(40, 90); pts.append((x, y))
                    cv2.polylines(f, [np.int32(pts)], False, (1, 1, 0.95), 4, cv2.LINE_AA)
        elif k == "glow":                       # pulsing radial light at a screen point
            x0_, y0_ = kw["at"]; c = hexc(kw.get("col", "#FFB060")); rad = kw.get("r", 400)
            if not hasattr(self, "_g"):
                yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); self._g = np.exp(-((xx - x0_) ** 2 + (yy - y0_) ** 2) / (2 * rad ** 2))[..., None]
            pul = kw.get("amt", 0.35) * (1 + 0.15 * np.sin(t * 7) + 0.1 * np.sin(t * 13.3))
            f[..., :3] = np.clip(f[..., :3] + self._g * c * pul, 0, 1)
        elif k == "lantern":                    # darkness with a swinging light pool
            px, py = kw["at"]; L = kw.get("len", 160); ang = 0.35 * np.sin(t * 1.4); lx, ly = px + L * np.sin(ang), py + L * np.cos(ang)
            yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
            g = np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / (2 * kw.get("r", 520) ** 2)); g = cv2.resize(g, (W, H))[..., None]
            f[..., :3] = f[..., :3] * (kw.get("dark", 0.25) + (1 - kw.get("dark", 0.25)) * g) + g * hexc("#FFB060") * 0.12
            cv2.line(f, (int(px), int(py)), (int(lx), int(ly)), (0.1, 0.07, 0.05), 3, cv2.LINE_AA)
            cv2.circle(f, (int(lx), int(ly)), 18, (1.0, 0.85, 0.5), -1, cv2.LINE_AA)
        elif k == "grade":                      # keyed colour wash [(t, hex, amount)]
            ks = kw["keys"]; amt = keyed([(a, c) for a, _, c in ks], t); col = ks[0][1]
            for a, cc, _ in ks:
                if t >= a: col = cc
            f[..., :3] = f[..., :3] * (1 - amt) + hexc(col) * amt
        elif k == "mist":
            if not hasattr(self, "_m"): self._m = kit.mist(H, W + 400, kw.get("seed", 3), kw.get("col", "#E6E8E6"), kw.get("amount", 0.6))
            off = int((u * kw.get("speed", 30)) % 400); m = self._m[:, off:off + W]
            f[..., :3] = f[..., :3] * (1 - m[..., 3:4]) + m[..., :3] * m[..., 3:4]
        elif k == "snow":
            for x0, y0, v, ph, _ in self.r:
                y = (y0 * H + t * 24 * (2 + 3 * v)) % H; x = (x0 * W + 30 * np.sin(t + ph * 6)) % W
                cv2.circle(f, (int(x), int(y)), 2 + int(v * 2), (0.95, 0.95, 0.97), -1, cv2.LINE_AA)
        return f


# ------------------------------------------------------------------ labels
class Tab:
    def __init__(self, rib, t, x, y, t_out=None, world=False, p=1.0):
        self.rib, self.t, self.x, self.y, self.t_out, self.world, self.p = rib, t, x, y, t_out, world, p

    def draw(self, f, t, cam):
        if t < self.t: return
        q = min(1, (t - self.t) * 4)
        if self.t_out is not None and t > self.t_out: q = max(0, 1 - (t - self.t_out) * 4)
        if q <= 0: return
        r = pt.unfold(self.rib, q)
        if self.world: x, y, _ = to_screen(self.x, self.y, cam, self.p)
        else: x, y = self.x, self.y
        X = int(x - r.shape[1] / 2) if self.world else int(x)
        import declutter
        ea = declutter.edge_alpha(X, int(y), r.shape[1], r.shape[0])
        if ea > 0: over(f, r, X, int(y), ea)


class Title:
    """Brush title written on in stroke order (pt.reveal_letters), placed in world space so it leaves with the camera."""
    def __init__(self, lines, color, t, x, y, size=150, scales=None, p=1.0, t_out=None, seed=70, drips=16):
        self.paint, self.letters = kit.title_layer(lines, scales or [1.0] * len(lines), color, size=size, drips=drips, seed=seed)
        self.t, self.x, self.y, self.p, self.t_out = t, x, y, p, t_out

    def draw(self, f, t, cam):
        if t < self.t: return
        im = pt.reveal_letters(self.paint, self.letters, (t - self.t) * 24)
        a = 1.0 if self.t_out is None else float(np.clip(1 - (t - self.t_out) * 2, 0, 1))
        if a <= 0: return
        x, y, z = to_screen(self.x, self.y, cam, self.p)
        if abs(z - 1) > 0.01: im = cv2.resize(im, (int(im.shape[1] * z), int(im.shape[0] * z)))
        import declutter
        ph, pw = int(self.paint.shape[0] * z), int(self.paint.shape[1] * z)
        a *= declutter.edge_alpha(int(x - pw / 2), int(y - ph / 2), pw, ph)
        if a > 0: over(f, im, int(x - im.shape[1] / 2), int(y - im.shape[0] / 2), a)


class Text:
    """Static painted text (counter / caption) that can change value over time: fn(t) -> string."""
    def __init__(self, fn, color, x, y, size=90, t=0.0, seed=5, ink=None):
        self.fn, self.color, self.x, self.y, self.size, self.t, self.seed = fn, color, x, y, size, t, seed; self.c = {}

    def draw(self, f, t, cam):
        if t < self.t: return
        s = self.fn(t)
        if not s: return
        if s not in self.c:
            if len(self.c) > 40: self.c.clear()
            m, _ = pt.text_mask(s, pt.F_MARKER, self.size, pad=10); self.c[s] = pt.paint_text(m, self.color, self.seed)
        im = self.c[s]; over(f, im, int(self.x - im.shape[1] / 2), int(self.y - im.shape[0] / 2), float(np.clip((t - self.t) * 3, 0, 1)))


# ------------------------------------------------------------------ shot
class Shot:
    """bg: RGBA/RGB world canvas (static) or list of (canvas, parallax). sprites/fx/labels drawn in order of their `layer`
    (default: sprites by parallax, then fx, then labels). cam: [(t, cx, cy, zoom)] or callable. pre/post: callables(f, t)."""
    def __init__(self, t0, t1, bg, cam, sprites=(), fx=(), labels=(), post=None, pre=None, tin=("bleed", 0.7), name="", front_fx=()):
        self.t0, self.t1, self.cam, self.name, self.tin = t0, t1, cam, name, tin
        self.bgs = bg if isinstance(bg, list) else [(bg, 1.0)]
        self.sprites = sorted(sprites, key=lambda s: s.p); self.fx = list(fx); self.front_fx = list(front_fx); self.labels = list(labels)
        self.post, self.pre = post, pre

    def frame(self, t):
        if not getattr(self, "_decl", False):
            self._decl = True
            import declutter
            if declutter.ON: declutter.declutter(self)
        cam = cam_at(self.cam, t); f = None
        for (bg, p) in self.bgs:
            l = warp_layer(bg, cam, p)
            if f is None: f = (l[..., :3] if l.shape[2] == 4 else l).copy()
            else: kit.comp(f, l) if l.shape[2] == 4 else None
        if self.pre: f = self.pre(f, t, cam)
        for fx in self.fx: f = fx.draw(f, t, cam)
        for s in self.sprites: s.draw(f, t, cam)
        for fx in self.front_fx: f = fx.draw(f, t, cam)
        if self.post: f = self.post(f, t, cam)
        for l in self.labels: l.draw(f, t, cam)
        return np.clip(f, 0, 1)


# ------------------------------------------------------------------ transitions
_FIELDS = {}


def _field(kind):
    if kind not in _FIELDS:
        if kind == "bleed": _FIELDS[kind] = noise(H, W, 160, 5, 4) * 0.8 + np.linspace(0, 0.2, W, dtype=np.float32)[None, :]
        elif kind == "smoke": _FIELDS[kind] = noise(H, W, 220, 11, 4)
        elif kind == "radial":
            yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.hypot(xx - W / 2, yy - H / 2) / np.hypot(W / 2, H / 2)
            _FIELDS[kind] = r * 0.8 + noise(H, W, 120, 13, 3) * 0.2
        elif kind == "paper": _FIELDS[kind] = pt.paper(H, W, 91, "#F4ECD8")
    return _FIELDS[kind]


def transition(kind, a, b, p, extra=None):
    p = float(np.clip(p, 0, 1))
    if kind == "cut" or p >= 1: return b
    if kind == "bleed": return kit.bleed(a, b, p, _field("bleed"))
    if kind == "dissolve": return a * (1 - p) + b * p
    if kind == "smoke":                     # dark ink smoke swallows a, b clears out of it
        fld = _field("smoke"); ink = hexc(extra or "#1A1018")
        m1 = np.clip((p * 2.2 - fld) / 0.2, 0, 1)[..., None]; m2 = np.clip(((p - 0.45) * 2.2 - fld) / 0.2, 0, 1)[..., None]
        mid = a * (1 - m1) + ink * m1; return mid * (1 - m2) + b * m2
    if kind == "iris":                      # b blooms from the centre (or extra=(x,y))
        fld = _field("radial"); m = np.clip((p * 1.3 - fld) / 0.12, 0, 1)[..., None]; return a * (1 - m) + b * m
    if kind == "sketch":                    # a washes to paper, b is drawn as line art, then colour washes in
        paper = _field("paper"); q1 = np.clip(p / 0.25, 0, 1)
        base = a * (1 - q1) + paper * q1
        line = sketch_lines(b); fld = _field("bleed")
        lm = np.clip(((p - 0.1) / 0.4) * 1.3 - fld, 0, 1)[..., None] * line[..., None]
        out = base * (1 - lm * 0.9) + hexc("#3A2414") * lm * 0.9
        cm = np.clip(((p - 0.45) / 0.55) * 1.3 - fld, 0, 1)[..., None]; cm = np.clip(cm / 0.25, 0, 1)
        return out * (1 - cm) + b * cm
    if kind == "wipe":                      # occluder (extra=RGBA) sweeps across left->right; b revealed behind it
        occ = extra; ow = occ.shape[1]; x = int(-ow + (W + ow) * ease_io(p, 0.4, 0.4)); edge = x + ow // 2
        out = b.copy(); out[:, max(0, edge):] = a[:, max(0, edge):] if edge < W else out[:, max(0, edge):]
        tmp = np.dstack([out, np.ones((H, W), np.float32)]); over(tmp, occ, x, H - occ.shape[0]); return tmp[..., :3]
    if kind == "flash":
        w_ = 1 - abs(p - 0.5) * 2; base = a if p < 0.5 else b; return np.clip(base + w_ * 0.85, 0, 1)
    if kind == "wave":                      # a foam line sweeps up the frame
        y = int(H * (1 - p * 1.15)); out = a.copy(); out[max(0, y):] = b[max(0, y):]
        yy = np.arange(H, dtype=np.float32)[:, None]; foam = np.exp(-((yy - y - 14 * np.sin(np.arange(W)[None, :] / 70)) ** 2) / 300)[..., None]
        return np.clip(out * (1 - foam) + foam * 0.97, 0, 1)
    return kit.bleed(a, b, p, _field("bleed"))
