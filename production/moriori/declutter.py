"""Label de-clutter for stage.Shot (user review: "text must not be over other elements, text must be clearly visible and
no other element must appear over text or vice versa").

Labels (Tab, Title, Text) are already drawn last, so nothing paints over them. This pass makes sure they do not sit on
characters, props or each other, and are not clipped by the frame: for every label it samples the label's readable window,
rasterises the sprites' screen coverage at those times (by routing pt.over into a coverage mask), and moves the label to
the nearest offset that is clear of sprites, of labels already placed, and of the frame edge.

Backdrop-sized sprites (> 75 % of the frame) and foreground occluders (parallax >= 1.3) are not obstacles.
Results are cached on disk keyed by the shot's geometry, so render workers do not repeat the search."""
import os, sys, json, hashlib
import numpy as np
import pt
from kit import W, H

DS = 4                                   # coverage mask downsample
SAFE = 24                                # px kept clear of the frame edge
CACHE = os.environ.get("KRZ_DECL_CACHE", os.path.expanduser("~/.cache/krz_paint/declutter"))
ON = os.environ.get("KRZ_DECLUTTER", "1") == "1"


# ------------------------------------------------------------------ coverage raster
class _Cov:
    def __init__(self): self.m = np.zeros((H // DS, W // DS), np.float32)


def _mask_over(dst, src, x=0, y=0, opacity=1.0):
    if not isinstance(dst, _Cov): return _REAL(dst, src, x, y, opacity)
    h, w = src.shape[:2]
    if src.shape[2] < 4 or w * h > 0.75 * W * H: return dst
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return dst
    a = src[y0 - y:y1 - y, x0 - x:x1 - x, 3] * float(opacity)
    a = (a[::DS, ::DS] > 0.12).astype(np.float32); X0, Y0 = x0 // DS, y0 // DS   # faint ghosts and hazy figures are still obstacles
    hh, ww = min(a.shape[0], dst.m.shape[0] - Y0), min(a.shape[1], dst.m.shape[1] - X0)
    reg = dst.m[Y0:Y0 + hh, X0:X0 + ww]; np.maximum(reg, a[:hh, :ww], out=reg)
    return dst


_REAL = pt.over


def coverage(shot, t, cam):
    """Screen coverage (H/DS x W/DS, 0..1) of the shot's sprites at time t."""
    cov = _Cov(); patched = []
    for mod in list(sys.modules.values()):
        try:
            if getattr(mod, "over", None) is _REAL: setattr(mod, "over", _mask_over); patched.append(mod)
        except Exception: pass
    try:
        for s in shot.sprites:
            if getattr(s, "p", 1.0) >= 1.3: continue            # foreground occluder wipes / cropped observers
            try: s.draw(cov, t, cam)
            except Exception: pass
    finally:
        for mod in patched: setattr(mod, "over", _REAL)
    return cov.m


# ------------------------------------------------------------------ label geometry
def _label_info(l, shot):
    """(kind, t_start, t_end, w, h, box_fn(t, cam, dx, dy) -> (x0, y0, x1, y1) screen px). dx, dy are screen px."""
    import stage
    name = type(l).__name__
    t_end = shot.t1
    if name == "Tab":
        h, w = l.rib.shape[:2]
        if l.t_out is not None: t_end = min(t_end, l.t_out)
        def box(t, cam, dx, dy):
            if l.world:
                x, y, _ = stage.to_screen(l.x, l.y, cam, l.p); x0 = x - w / 2
            else:
                x, y = l.x, l.y; x0 = x
            return x0 + dx, y + dy, x0 + w + dx, y + h + dy
        return name, l.t, t_end, w, h, box
    if name == "Title":
        h0, w0 = l.paint.shape[:2]
        ys, xs = np.nonzero(l.paint[..., 3] > 0.2)               # tight box of the painted letters (canvas has pad + drip room)
        bx0, by0, bx1, by1 = (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else (0, 0, w0, h0)
        if l.t_out is not None: t_end = min(t_end, l.t_out)
        def box(t, cam, dx, dy):
            x, y, z = stage.to_screen(l.x, l.y, cam, l.p); X0, Y0 = x - w0 * z / 2, y - h0 * z / 2
            return X0 + bx0 * z + dx, Y0 + by0 * z + dy, X0 + bx1 * z + dx, Y0 + by1 * z + dy
        return name, l.t, t_end, w0, h0, box
    if name == "Text":
        def box(t, cam, dx, dy):
            s = l.fn(t)
            if not s: return None
            if s not in l.c:
                m, _ = pt.text_mask(s, pt.F_MARKER, l.size, pad=10); l.c[s] = pt.paint_text(m, l.color, l.seed)
            im = l.c[s]; w, h = im.shape[1], im.shape[0]
            return l.x - w / 2 + dx, l.y - h / 2 + dy, l.x + w / 2 + dx, l.y + h / 2 + dy
        return name, l.t, t_end, 0, 0, box
    return None


def _apply(l, dx, dy, cam_z):
    name = type(l).__name__
    if name == "Tab":
        if l.world: l.x += dx / cam_z; l.y += dy / cam_z
        else: l.x += dx; l.y += dy
    elif name == "Title": l.x += dx / cam_z; l.y += dy / cam_z
    elif name == "Text": l.x += dx; l.y += dy


def _key(shot, infos):
    sig = ["v4", shot.name, round(shot.t0, 3), round(shot.t1, 3)]
    for s in shot.sprites:
        sig.append((round(float(s.x), 1), round(float(s.y), 1), round(float(s.p), 3), tuple(s.img.shape), s.t_in, s.t_out))
    for l, inf in infos: sig.append((inf[0], round(float(l.t), 3), round(float(getattr(l, "x", 0)), 1), round(float(getattr(l, "y", 0)), 1), inf[3], inf[4]))
    return hashlib.md5(repr(sig).encode()).hexdigest()[:20]


def _rect_sum(ii, x0, y0, x1, y1):
    """Sum of the coverage mask over a screen-px rect via the integral image ii (shape (H/DS+1, W/DS+1))."""
    X0 = int(np.clip(x0 / DS, 0, ii.shape[1] - 1)); X1 = int(np.clip(x1 / DS, 0, ii.shape[1] - 1))
    Y0 = int(np.clip(y0 / DS, 0, ii.shape[0] - 1)); Y1 = int(np.clip(y1 / DS, 0, ii.shape[0] - 1))
    if X1 <= X0 or Y1 <= Y0: return 0.0
    return float(ii[Y1, X1] - ii[Y0, X1] - ii[Y1, X0] + ii[Y0, X0]) * DS * DS


def _out_frac(b, lr=True):
    x0, y0, x1, y1 = b; area = max(1.0, (x1 - x0) * (y1 - y0))
    ix0, iy0 = (max(x0, SAFE), max(y0, SAFE)) if lr else (x0, max(y0, SAFE))
    ix1, iy1 = (min(x1, W - SAFE), min(y1, H - SAFE)) if lr else (x1, min(y1, H - SAFE))
    inside = max(0, ix1 - ix0) * max(0, iy1 - iy0)
    return 1 - inside / area


def _inter(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))


def declutter(shot):
    import stage
    labs = [(l, _label_info(l, shot)) for l in shot.labels]
    labs = [(l, inf) for l, inf in labs if inf is not None]
    if not labs: return
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, _key(shot, labs) + ".json")
    if os.path.exists(fn):
        try:
            for (l, inf), (dx, dy, z) in zip(labs, json.load(open(fn))): _apply(l, dx, dy, z)
            return
        except Exception: pass
    # sample times: the readable window of every label
    samples = {}
    for l, (kind, ts, te, w, h, box) in labs:
        a = max(shot.t0, ts + 0.3); b = min(shot.t1 - 0.05, te)
        if b <= a: b = a
        for t in np.linspace(a, b, int(min(14, max(2, (b - a) / 0.5)))): samples[round(float(t) * 4) / 4] = None
    ii = {}
    for t in sorted(samples):
        cam = stage.cam_at(shot.cam, t); m = coverage(shot, t, cam)
        ii[t] = (np.pad(m, ((1, 0), (1, 0))).cumsum(0).cumsum(1), cam)
    placed = []; result = []
    DX = np.arange(-720, 721, 40); DY = np.arange(-540, 541, 30)
    for l, (kind, ts, te, w, h, box) in sorted(labs, key=lambda q: q[1][1]):
        a = max(shot.t0, ts + 0.3); b = min(shot.t1 - 0.05, te)
        mine = sorted({k for k in ii if a - 0.13 <= k <= max(a, b) + 0.13}) or [min(ii, key=lambda k: abs(k - a))]
        zs = [1 + (ii[t][1][2] - 1) * getattr(l, 'p', 1.0) for t in mine]
        best = None
        for dy in DY:
            for dx in DX:
                d = float(np.hypot(dx, dy)); c = d / 1500.0
                if best is not None and c >= best[0]: continue
                for t in mine:
                    bb = box(t, ii[t][1], dx, dy)
                    if bb is None: continue
                    area = max(1.0, (bb[2] - bb[0]) * (bb[3] - bb[1])); wgt = 1.0 if t - ts < 4.5 else 0.35
                    early = t - ts < 3.0                     # edges matter while the label is read; later it may leave with the camera
                    c += wgt * (4.0 * _rect_sum(ii[t][0], *bb) / area + (8.0 * _out_frac(bb) if early else 0.0)) / len(mine)
                    for (pl, pbox, pa, pb) in placed:
                        if pa - 0.1 <= t <= pb + 0.1:
                            pbb = pbox(t, ii[t][1])
                            if pbb is not None: c += wgt * 6.0 * _inter(bb, pbb) / area / len(mine)
                    if best is not None and c >= best[0]: break
                if best is None or c < best[0]: best = (c, float(dx), float(dy))
        _, dx, dy = best
        zmid = float(np.mean(zs)) if zs else 1.0
        cam_scale = zmid if type(l).__name__ in ("Title",) or (type(l).__name__ == "Tab" and l.world) else 1.0
        _apply(l, dx, dy, cam_scale)
        result.append((l, dx, dy, cam_scale))
        placed.append((l, (lambda t, cam, box=box: box(t, cam, 0, 0)), a, max(a, b)))
    order = {id(l): (dx, dy, z) for l, dx, dy, z in result}
    try: json.dump([order[id(l)] for l, _ in labs], open(fn, "w"))
    except Exception: pass


def edge_alpha(x0, y0, w, h):
    """Labels fade out as they leave the frame instead of showing a clipped half-word."""
    if w <= 0 or h <= 0: return 1.0
    ix = max(0, min(x0 + w, W) - max(x0, 0)); iy = max(0, min(y0 + h, H) - max(y0, 0))
    vis = ix * iy / float(w * h)
    return float(np.clip((vis - 0.82) / 0.16, 0, 1))
