"""Full-body characters in the approved face-sheet style (faces.py): the same SDF head, cel shadow, coloured line, rim and
lash-flick eyes, extended with neck, torso, arms, hands, legs, a fur cape and a flax kilt. Poses: stand, seat (cross-legged),
walk; arms: down, knees, raise, offer. Rendered with faces.render_face, so close-ups, groups and crowds share one style.
figure(...) returns RGBA with the feet/seat on the bottom edge, height ~ `height` px."""
import os, hashlib
import numpy as np, cv2
import faces
from faces import ellip, sph, capsule, V

SKIN = ("#A8693F", "#6E3A22", "#D08E5E", "#3E1A0C")
CAPES = [("#D8CCB4", "#9E8E74", "#F2EADA", "#4A3E2E"), ("#6A5240", "#3E2C20", "#8E7058", "#1E140C"),
         ("#8A6A4A", "#5A4028", "#B08C64", "#2A1A0C"), ("#B89A6A", "#7A623A", "#DCC08E", "#3A2A10")]
KILT = ("#9A8A4A", "#66582C", "#C2B06A", "#2E2810")
HAIRS = [("#241812", "#0E0806", "#4A3428", "#060302"), ("#2E2018", "#140C08", "#5A4232", "#080402")]
WHITE = ("#D8D2CC", "#9A928C", "#F2EEEA", "#4A4440")
CACHE = os.environ.get("KRZ_FIG_CACHE", os.path.expanduser("~/.cache/krz_figs"))


# extra acting poses (elbow, wrist) for the side they are applied to; x is mirrored per side
POSE_ARMS = {"point": ((2.55, -1.95, 0.35), (3.65, -1.85, 0.8)), "up": ((2.0, -0.8, 0.0), (2.15, 0.9, 0.1)),
             "carry": ((1.6, -3.3, 0.6), (0.55, -3.1, 1.4)), "face": ((1.5, -2.6, 0.9), (0.45, -0.6, 1.1)),
             "reach": ((2.0, -2.9, 0.8), (2.6, -3.3, 1.9)), "hip": ((2.25, -3.0, -0.2), (1.35, -4.2, 0.2)),
             "staff": ((1.9, -3.1, 0.5), (2.0, -2.3, 1.1)), "chest": ((1.5, -3.0, 0.7), (0.3, -2.3, 0.9))}


HANDS2 = os.environ.get("KRZ_HANDS", "2") == "2"     # v2: palm + four fingers + thumb (big storybook hands); v1: one ellipsoid
BODY_PARTS = ("neck", "chest", "abd", "pelvis", "shoulders", "kilt", "cape", "collar")


def _unit(v): v = np.asarray(v, np.float32); return v / max(1e-6, float(np.linalg.norm(v)))


def _hand(add, k, sx, a, wr, d):
    """A readable hand for the painter to follow: palm, four slightly spread fingers and a thumb. Hanging hands face the
    thigh (thumb forward); every other pose shows the palm/back to camera (thumb toward the body midline)."""
    hanging = a in ("down", None) or (isinstance(a, str) and a not in POSE_ARMS and a not in ("raise", "offer", "knees", "fist"))
    side = V(0, 0, 1) if hanging else V(-sx, 0, 0)
    lat = side - d * float(np.dot(side, d)); lat = _unit(lat if np.linalg.norm(lat) > 1e-3 else V(1, 0, 0))
    nrm = _unit(np.cross(d, lat))
    pc = wr + d * 0.30
    add(f"hand{k}", (lambda c, d_, l_, n_: (lambda p: _oriented_ellip(p, c, d_, l_, n_, (0.31, 0.25, 0.12))))(pc, d, lat, nrm), "skin")
    if a == "fist":                                     # closed fist: a knuckle roll instead of open fingers
        add(f"hand{k}_k", (lambda a_, b_: (lambda p: capsule(p, a_, b_, 0.13)))(pc + d * 0.22 - lat * 0.17, pc + d * 0.22 + lat * 0.17), "skin")
        return
    curl = 0.25 if a in ("carry", "staff", "chest", "face") else 0.0
    for j, off in enumerate((-0.165, -0.055, 0.055, 0.165)):
        ln = (0.40, 0.46, 0.44, 0.34)[j] * (1 - 0.35 * curl)
        base = pc + d * 0.27 + lat * off
        tip_dir = _unit(d + lat * off * 0.55 + nrm * curl * 1.4)
        add(f"hand{k}_f{j}", (lambda a_, b_: (lambda p: capsule(p, a_, b_, 0.058)))(base, base + tip_dir * ln), "skin")
    tb = pc - d * 0.10 + lat * 0.22
    add(f"hand{k}_t", (lambda a_, b_: (lambda p: capsule(p, a_, b_, 0.066)))(tb, tb + _unit(d * 0.75 + lat * 0.65 + nrm * 0.25) * 0.34), "skin")


def _oriented_ellip(p, c, ax, ay, az, r):
    q = p - c
    u = (q @ ay) / r[0]; v = (q @ ax) / r[1]; w = (q @ az) / r[2]
    k = np.sqrt(u * u + v * v + w * w); return (k - 1.0) * min(r)


class Body(faces.Head):
    def __init__(self, pose="stand", arms="down", stride=0.0, bow=0.0, build=1.0, costume=None, beret=False, **kw):
        kw.setdefault("neck", False); super().__init__(**kw)
        if bow:                                            # bowed head: translate head parts down/forward
            off = V(0, -0.35 * bow, 0.45 * bow)
            self.parts = [(nm, (lambda f: (lambda p: f(p - off)))(f), m) for nm, f, m in self.parts]
        add = lambda nm, f, m: self.parts.append((nm, f, m)); bw = build
        add("neck", lambda p: capsule(p, V(0, -0.55, -0.12), V(0, -1.45, -0.12), 0.36), "skin")
        add("chest", lambda p: ellip(p, V(0, -2.35, -0.1), V(1.38 * bw, 1.05, 0.7)), "skin")
        add("abd", lambda p: ellip(p, V(0, -3.5, -0.05), V(1.1 * bw, 1.0, 0.6)), "skin")
        add("pelvis", lambda p: ellip(p, V(0, -4.45, -0.05), V(1.12 * bw, 0.6, 0.62)), "skin")
        sh = [V(-1.45 * bw, -1.8, -0.1), V(1.45 * bw, -1.8, -0.1)]
        add("shoulders", lambda p: np.minimum(sph(p, sh[0], 0.5), sph(p, sh[1], 0.5)), "skin")
        # arms
        for k, sx in enumerate((-1, 1)):
            a = arms if not isinstance(arms, (list, tuple)) else arms[k]
            if a == "raise" and sx > 0: el, wr = V(2.05 * bw, -0.75, -0.05), V(2.1, 0.95, 0.1)
            elif a == "offer" and sx < 0: el, wr = V(-1.8 * bw, -3.15, 0.55), V(-1.9, -3.2, 1.75)
            elif a == "knees": el, wr = V(sx * 1.75 * bw, -3.4, 0.45), V(sx * 1.65, -4.3, 1.15)
            elif a == "fist" and sx > 0: el, wr = V(1.6 * bw, -2.0, 0.6), V(1.3, -0.4, 0.9)
            elif a in POSE_ARMS: e_, w_ = POSE_ARMS[a]; el, wr = V(sx * e_[0] * bw, e_[1], e_[2]), V(sx * w_[0], w_[1], w_[2])
            else: el, wr = V(sx * 1.72 * bw, -3.4, -0.05), V(sx * 1.8 * bw, -4.85, 0.15)
            s0 = sh[k]
            add(f"uarm{k}", (lambda s0, el: (lambda p: capsule(p, s0, el, 0.4)))(s0, el), "skin")
            add(f"farm{k}", (lambda el, wr: (lambda p: capsule(p, el, wr, 0.33)))(el, wr), "skin")
            d = wr - el; d = d / np.linalg.norm(d)
            if not HANDS2:
                add(f"hand{k}", (lambda c: (lambda p: ellip(p, c, V(0.26, 0.34, 0.18))))(wr + d * 0.3), "skin")
            else:
                _hand(add, k, sx, a, wr, d)
        # legs
        if pose == "seat":
            for k, sx in enumerate((-1, 1)):
                hip, kn, an = V(sx * 0.5, -4.6, 0.1), V(sx * 1.6, -4.85, 1.1), V(-sx * 0.45, -4.95, 1.65)
                add(f"thigh{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.45)))(hip, kn), "skin")
                add(f"shin{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.34)))(kn, an), "skin")
            add("kilt", lambda p: np.maximum(ellip(p, V(0, -4.55, 0.4), V(1.75, 0.55, 1.25)), p[..., 1] + 4.15 - 0.0 * p[..., 2]) if False else
                np.maximum(ellip(p, V(0, -4.6, 0.35), V(1.7, 0.6, 1.2)), -(p[..., 1] + 5.05)), "kilt")
        elif pose == "kneel":
            for k, sx in enumerate((-1, 1)):
                hip, kn, an = V(sx * 0.58, -4.6, -0.05), V(sx * 0.62, -7.05, 0.95), V(sx * 0.5, -7.35, -1.55)
                add(f"thigh{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.52)))(hip, kn), "skin")
                add(f"shin{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.34)))(kn, an), "skin")
            add("kilt", lambda p: np.maximum(np.maximum(ellip(p, V(0, -5.6, 0.2), V(1.42 * bw, 1.95, 1.0)), -(p[..., 1] + 6.9)), p[..., 1] + 4.05), "kilt")
        else:
            for k, sx in enumerate((-1, 1)):
                fwd = stride * (1 if k == 0 else -1)
                hip, kn, an = V(sx * 0.58, -4.6, -0.05), V(sx * 0.55, -7.3, 0.05 + 0.9 * fwd), V(sx * 0.52, -9.9, -0.05 + 1.5 * fwd)
                add(f"thigh{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.52)))(hip, kn), "skin")
                add(f"shin{k}", (lambda a, b: (lambda p: capsule(p, a, b, 0.34)))(kn, an), "skin")
                add(f"foot{k}", (lambda c: (lambda p: ellip(p, c, V(0.26, 0.16, 0.46))))(an + V(0, -0.22, 0.3)), "skin")
            add("kilt", lambda p: np.maximum(np.maximum(ellip(p, V(0, -5.9, -0.05), V(1.42 * bw, 2.25, 0.9)), -(p[..., 1] + 7.2)), p[..., 1] + 4.05), "kilt")
        # fur cape over the shoulders
        def cape(p):   # shawl: wraps the shoulders, longer at the back, open at the chest
            outer = ellip(p, V(0, -2.2, -0.15), V(2.0 * bw, 1.5, 1.0)); inner = ellip(p, V(0, -2.3, -0.1), V(1.62 * bw, 1.4, 0.82))
            shell = np.maximum(outer, -inner)
            hem = -(p[..., 1] + 2.75 + 0.9 * np.clip(-p[..., 2], 0, 1)) + 0.06 * np.sin(p[..., 0] * 22)
            front = p[..., 2] - 0.62 - 0.0 * np.abs(p[..., 0]) + 0.55 * np.clip(1.0 - np.abs(p[..., 0]), 0, 1) * np.clip(-(p[..., 1] + 1.7), 0, 1)
            return np.maximum(np.maximum(shell, hem), front)
        add("cape", cape, "cloth")
        if costume:                                       # modern dress: re-tag the body as clothing instead of cape + kilt
            long_sleeve = costume in ("uniform", "tracksuit", "suit", "shirt")
            keep = []
            for nm, f, m in self.parts:
                if nm == "cape" or (nm == "kilt" and costume != "dress"): continue
                if nm in ("chest", "abd", "shoulders", "uarm0", "uarm1") or (long_sleeve and nm in ("farm0", "farm1")) or (nm == "pelvis" and costume == "dress"): m = "cloth"
                elif nm == "pelvis" or nm.startswith("thigh") or nm.startswith("shin"): m = "kilt" if costume != "dress" else "skin"
                elif nm == "kilt": m = "kilt"
                elif nm.startswith("foot"): m = "shoe"
                keep.append((nm, f, m))
            self.parts = keep
            if costume == "suit":                         # collar band at the neck
                self.parts.append(("collar", lambda p: capsule(p, V(0, -1.35, -0.05), V(0, -1.55, 0.05), 0.42), "cloth"))



def pal(hexcol, dark=0.62, light=1.22, line=0.32):
    """Four-tone palette (base, shadow, highlight, line) from one colour."""
    c = np.array([int(hexcol[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    f = lambda k: "#%02X%02X%02X" % tuple(int(np.clip(v, 0, 255)) for v in (c * k if k <= 1 else c + (255 - c) * (k - 1)))
    return (hexcol, f(dark), f(light), f(line))


def _dress_kw(d):
    """dress = dict(costume=uniform|tracksuit|suit|shirt|tee|dress, top=#hex, pants=#hex, beret=#hex, shoe=#hex, skin=#hex,
    hair=short|curly|..., stache=bool, beard=..., age=0..1, build=float) -> Body/Head keyword arguments."""
    if not d: return {}
    kw = dict(costume=d.get("costume", "shirt"))
    if d.get("top"): kw["cloth"] = pal(d["top"])
    if d.get("pants"): kw["kilt"] = pal(d["pants"])
    if d.get("beret"): kw["cap"] = pal(d["beret"])
    kw["shoe"] = pal(d.get("shoe", "#2A1E18"))
    if d.get("skin"): kw["skin"] = pal(d["skin"], 0.66, 1.18, 0.3)
    if d.get("stache"): kw["stache"] = d["stache"]
    for k in ("age", "jaw", "nose", "brow", "hair_vol"):
        if k in d: kw[k] = d[k]
    return kw


def _key(*a): return hashlib.md5(repr(a).encode()).hexdigest()[:16]


def figure(height, pose="stand", view="front", arms="down", cape=0, white=False, beard=None, seed=0, light=(-0.6, -0.5),
           rim_col="#FFE0B0", bow=0.0, stride=0.0, expr="neutral", fill=None, hair="topknot", warm=None, dress=None, parts=False):
    """Render a full-body figure. view: front | 3q | 3qr | back | side. height: output px (feet/seat at bottom).
    light: 2D screen direction toward the light (x right, y down). fill: flat colour for silhouettes/de-emphasised people."""
    os.makedirs(CACHE, exist_ok=True)
    k = _key(height, pose, view, arms, cape, white, beard, seed, light, rim_col, bow, stride, expr, fill, hair, warm, 3) if not dress else \
        _key(height, pose, view, arms, cape, white, beard, seed, light, rim_col, bow, stride, expr, fill, hair, warm, sorted(dress.items()), 4,
             "hands2" if HANDS2 else "")
    fn = os.path.join(CACHE, k + ".npy"); fp = os.path.join(CACHE, k + "_parts.npz")
    if os.path.exists(fn) and (not parts or os.path.exists(fp)):
        return np.load(fn) if not parts else (np.load(fn), dict(np.load(fp)))
    rng = np.random.default_rng(seed)
    yaw = dict(front=0.25, **{"3q": 0.6, "3qr": -0.6, "back": np.pi, "side": 1.35})[view]
    bk = dict(pose=pose, arms=arms, stride=stride, bow=bow, build=float(rng.uniform(0.92, 1.1)), hair=hair,
              jaw=float(rng.uniform(0.9, 1.25)), nose=float(rng.uniform(0.95, 1.15)), brow=float(rng.uniform(1.0, 1.3)),
              beard=beard, age=0.8 if white else float(rng.uniform(0, 0.3)), skin=SKIN,
              hair_col=WHITE if white else HAIRS[seed % 2], brow_col="#E8E2DC" if white else None,
              cloth=CAPES[cape % len(CAPES)], kilt=KILT, blush=0.1)
    bk.update(_dress_kw(dress))
    if dress and "build" in dress: bk["build"] = dress["build"]
    b = Body(**bk)
    _al = list(arms) if isinstance(arms, (list, tuple)) else [arms]
    top, bot = (2.75 if "raise" in _al else 1.45), {"seat": -5.2, "kneel": -7.75}.get(pose, -10.3)
    half = (top - bot) / 2 * 1.04; cy = (top + bot) / 2
    size = int(height * 1.04 / 0.99)
    lx, ly = light; L3 = (lx, -ly, 0.55); R3 = (lx * 0.9, -ly * 0.9, -0.35)
    im = faces.render_face(b, yaw=yaw, size=size, scale=half, cy=cy, light=L3, rim=R3, rim_col=rim_col, expr=expr, seed=seed, warm=warm)
    a = im[..., 3]; ys, xs = np.nonzero(a > 0.02)
    if len(xs) == 0: return np.zeros((height, height // 2, 4), np.float32)
    y0_, y1_, x0_, x1_ = ys.min(), ys.max() + 1, max(0, xs.min() - 2), xs.max() + 3
    im = im[y0_:y1_, x0_:x1_]
    if fill is not None: im[..., :3] = faces.hexc(fill) if isinstance(fill, str) else fill
    s = height / im.shape[0]; ow_ = max(1, int(im.shape[1] * s)); im = cv2.resize(im, (ow_, height), interpolation=cv2.INTER_AREA)
    np.save(fn, im.astype(np.float32))
    # part masks (head / each hand) in the same crop, so a painter can re-detail faces and hands
    hit, _, _, ids, _, _ = next(iter(b.__dict__["_rc"].values()))
    names = [nm for nm, _, _ in b.parts]; ids = np.clip(ids, 0, len(names) - 1)
    body = lambda nm: nm in BODY_PARTS or nm.startswith(("uarm", "farm", "hand", "thigh", "shin", "foot"))
    lut = lambda pred: np.array([bool(pred(nm)) for nm in names])
    out = {}
    for key_, pred in (("head", lambda nm: not body(nm)), ("hand0", lambda nm: nm.startswith("hand0")), ("hand1", lambda nm: nm.startswith("hand1"))):
        m = (hit & lut(pred)[ids]).astype(np.float32)[y0_:y1_, x0_:x1_]
        out[key_] = cv2.resize(m, (ow_, height), interpolation=cv2.INTER_AREA)
    np.savez_compressed(fp, **out)
    return im if not parts else (im, out)
