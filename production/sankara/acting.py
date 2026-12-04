"""Character acting, as measured in the reference clips (clip 14 face close-up, frame by frame):
- the head tilts slowly on the neck (a few degrees over ~4-6 s) while the body holds: a puppet-pin warp, not a cut-out head,
  so the head can never come apart from the body (weights fade smoothly across the neck);
- breathing: the chest rises ~1 %;
- blinks every ~2.5-3.5 s (6 f: 3 close, 1 shut, 2 open) on close-ups; eye/brow holds between;
- held drawings with pose/expression swaps on story beats.
puppet(...) returns a Sprite fx; closeup(...) returns (img, fx) for a painted head-and-shoulders with blinking lids."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "pilot")); sys.path.insert(0, os.path.join(HERE, "..", "moriori"))
import numpy as np, cv2
import faces, paintchar, bodies, kit
import cast


def _smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def neck_point(img, frac):
    """Pivot under the head: row at `frac` of the height, column = centre of mass of the head rows above it."""
    h = img.shape[0]; y = int(h * frac); a = img[:max(2, y), :, 3]
    xs = np.nonzero(a.sum(0) > 0.5)[0]; cx = float((a.sum(0) * np.arange(a.shape[1])).sum() / max(1e-3, a.sum())) if len(xs) else img.shape[1] / 2
    return cx, float(y)


class Puppet:
    """fx(rgba, t): head tilt about the neck (idle sway + keyed looks) and breathing. Seamless: one smooth displacement field."""
    def __init__(self, img, neck=0.19, amp=2.2, period=5.5, phase=0.0, keys=None, breathe=0.012, nod=None):
        self.cx, self.cy = neck_point(img, neck); self.h, self.w = img.shape[:2]
        self.amp, self.period, self.phase, self.keys, self.breathe, self.nod = amp, period, phase, keys or [], breathe, nod or []
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32); self.xx, self.yy = xx, yy
        band = self.h * 0.045
        self.wh = _smooth((self.cy + band - yy) / (2 * band))                     # 1 on the head, 0 below the collar
        self.wc = _smooth((yy - self.cy) / (self.h * 0.12)) * _smooth((self.cy + self.h * 0.42 - yy) / (self.h * 0.12))   # chest band
        self._c = {}

    def angle(self, t):
        a = self.amp * np.sin(2 * np.pi * (t / self.period) + self.phase) + 0.35 * self.amp * np.sin(2 * np.pi * t / (self.period * 2.7) + 1.3)
        if self.keys:
            from stage import keyed
            a += keyed(self.keys, t)
        return a

    def __call__(self, rgba, t):
        if rgba.shape[0] != self.h or rgba.shape[1] != self.w: return rgba
        ang = round(float(self.angle(t)), 1); br = round(float(np.sin(2 * np.pi * t / 3.6)) * self.breathe, 4)
        key = (ang, br)
        if key not in self._c:
            if len(self._c) > 80: self._c.clear()
            th = np.deg2rad(ang) * self.wh; c, s = np.cos(th), np.sin(th)
            dx, dy = self.xx - self.cx, self.yy - self.cy
            mx = self.cx + c * dx + s * dy; my = self.cy - s * dx + c * dy                   # inverse rotation (sample source)
            my = my + br * self.h * 0.5 * self.wc - br * self.h * 0.3 * self.wh                # chest rises, head rides up with it
            self._c[key] = (mx.astype(np.float32), my.astype(np.float32))
        mx, my = self._c[key]
        return cv2.remap(rgba, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def blinks(t0, t1, seed, every=(2.4, 3.8)):
    rng = np.random.default_rng(seed); out = []; t = t0 + rng.uniform(0.6, 1.8)
    while t < t1: out.append(t); t += rng.uniform(*every)
    return out


def head_kw(name, white=False):
    d = cast.CAST[name]["dress"]
    kw = dict(hair="short", skin=bodies.pal(d.get("skin", cast.SKIN), 0.66, 1.18, 0.3), cloth=bodies.pal(d.get("top", "#6E6A3E")),
              stache=bool(d.get("stache")), jaw=d.get("jaw", 1.0), age=d.get("age", 0.1), blush=0.1, ears=True)
    if d.get("beret"): kw["cap"] = bodies.pal(d["beret"])
    if white: kw["hair_col"] = bodies.WHITE; kw["brow_col"] = "#E8E2DC"
    return kw


class Closeup:
    """Painted head-and-shoulders of a cast member with registered blink lids, an optional second expression, and the puppet tilt.
    Use as Sprite(img=c.img, fx=c.fx, anchor='bottom'). expr2/t2: swap to a second painted expression at t2 (e.g. smile -> stern)."""
    def __init__(self, name, size=980, yaw=-0.35, expr="neutral", seed=0, extra="", t0=0.0, t1=999.0, expr2=None, t2=None, strength=0.66,
                 amp=1.6, period=6.0, light=(-0.6, -0.3, 0.6), rim_col="#FFD9A0", head=None):
        hk = head_kw(name) if head is None else head; hd = faces.Head(**hk)
        kw = dict(yaw=yaw, size=size, scale=1.9, cy=-0.42, light=light, rim=(0.9, 0.2, -0.3), rim_col=rim_col, seed=seed)
        prompt = f"head and shoulders portrait of {cast.CAST[name]['who']}{extra}"
        self.states = []
        for ex in [expr] + ([expr2] if expr2 else []):
            e = dict(faces.EXPR[ex]); g0 = faces.render_face(hd, expr=e, **kw); ec = dict(e); ec["lid"] = 1.0; gc = faces.render_face(hd, expr=ec, **kw)
            p0 = paintchar.repaint(g0, prompt + f", {ex} expression", ("sk_cu", name, seed, ex, yaw, extra), seed=seed, strength=strength)
            self.states.append((p0, g0, gc))
        self.img = self.states[0][0]; self.t2 = t2; self.bl = blinks(t0, t1, seed)
        self.pup = Puppet(self.img, neck=0.62, amp=amp, period=period, phase=seed * 0.7, breathe=0.006)

    def fx(self, rgba, t):
        p0, g0, gc = self.states[1] if (self.t2 is not None and t >= self.t2 and len(self.states) > 1) else self.states[0]
        lid = max([kit.blink(t, b, 3, 1, 2) for b in self.bl] + [0.0])
        im = paintchar.painted_lids(p0, g0, gc, lid) if lid > 0 else p0
        return self.pup(im, t)
