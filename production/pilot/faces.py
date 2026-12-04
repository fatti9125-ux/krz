"""Parametric face builder in the reference character style (see .claude/skills/krz/references/character_style.md).

Construction (researched conventions):
- Loomis: cranium ball + jaw/face mass; hairline / brow / nose base / chin split the face into equal thirds;
  eyes on the head's vertical middle, one eye-width apart; nose ~ one eye wide; mouth 1/3 nose->chin.
- 3/4 view: far side compresses, far eye narrows, features wrap the head's curve.
- Cel shadow follows the planes: above the eyes, under the nose, upper lip, under the chin, far side.
Implementation: a small signed-distance head (smooth-union primitives) is rotated and ray-marched;
normals drive a hard cel shadow (brushed edge), hard highlight, crisp rim and coloured outlines; 2D features
(lash-flick eyes, brows, mouth, age lines) are drawn at projected 3D anchors, occluded by the nose."""
import numpy as np, cv2
import pt, toon
from pt import hexc, noise, warp, blur, over
from toon import Layer, stroke, spline


# ------------------------------------------------------------------ SDF primitives
def ellip(p, c, r):
    q = (p - c) / r; k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / r, axis=-1)
    return k0 * (k0 - 1.0) / (k1 + 1e-6)


def sph(p, c, r): return np.linalg.norm(p - c, axis=-1) - r


def capsule(p, a, b, r):
    pa = p - a; ba = b - a; h = np.clip((pa @ ba) / (ba @ ba), 0, 1)
    return np.linalg.norm(pa - h[..., None] * ba, axis=-1) - r


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def ssub(a, b, k):  # a minus b, smooth
    h = np.clip(0.5 - 0.5 * (a + b) / k, 0, 1); return a * (1 - h) + (-b) * h + k * h * (1 - h)


V = lambda *a: np.array(a, np.float32)


class Head:
    """Design parameters (all optional) describe an original character."""
    DEF = dict(jaw=1.0, chin=1.0, nose=1.0, nose_len=1.0, cheek=1.0, brow=1.0, lips=1.0, eye_size=1.0, age=0.0,
               hair="bun", hair_vol=1.0, beard=None, skin=("#C9845A", "#8E4630", "#EDAA76", "#5A2716"),
               hair_col=("#2E1E18", "#160C08", "#5C4034", "#0C0604"), iris="#5B3220", ears=True, neck=True,
               cloth=("#2E6068", "#163640", "#4C8A8E", "#0D1F25"), brow_col=None, lip_tint="#B8604E", blush=0.2,
               feather=None, moko=False, earring=None, hood=None, kilt=None, cap=None, shoe=None, stache=False)

    def __init__(self, **kw):
        self.p = dict(self.DEF); self.p.update(kw); P = self.p
        self.parts = []   # (name, fn(points)->sdf, material)
        J, C, N = P["jaw"], P["chin"], P["nose"]

        def face_mass(p):
            q = p.copy(); t = np.clip((0.15 - q[..., 1]) / 1.0, 0, 1)          # taper toward the chin
            q[..., 0] = q[..., 0] / (1 - 0.32 * t * (2 - J))
            return ellip(q, V(0, -0.30, 0.08), V(0.58, 0.64, 0.58))
        add = lambda name, f, mat: self.parts.append((name, f, mat))
        add("cranium", lambda p: ellip(p, V(0, 0.22, -0.10), V(0.70, 0.80, 0.82)), "skin")
        add("face", face_mass, "skin")
        add("chin", lambda p: ellip(p, V(0, -0.82, 0.30), V(0.21 * C, 0.14, 0.17)), "skin")
        add("cheekL", lambda p: ellip(p, V(-0.36, -0.10, 0.34), V(0.20 * P["cheek"], 0.14, 0.17)), "skin")
        add("cheekR", lambda p: ellip(p, V(0.36, -0.10, 0.34), V(0.20 * P["cheek"], 0.14, 0.17)), "skin")
        add("brow", lambda p: ellip(p, V(0, 0.13, 0.50), V(0.50, 0.08 * P["brow"], 0.13)), "skin")
        nl = P["nose_len"]
        add("nose", lambda p: np.minimum(capsule(p, V(0, 0.04, 0.60), V(0, -0.27 * nl, 0.78 + 0.05 * (N - 1)), 0.065 * N),
                                         sph(p, V(0, -0.30 * nl, 0.75 + 0.05 * (N - 1)), 0.095 * N)), "nose")
        add("wings", lambda p: np.minimum(sph(p, V(-0.11 * N, -0.34 * nl, 0.62), 0.07), sph(p, V(0.11 * N, -0.34 * nl, 0.62), 0.07)), "nose")
        add("lipU", lambda p: ellip(p, V(0, -0.50, 0.60), V(0.19, 0.05 * P["lips"], 0.07)), "lips")
        add("lipL", lambda p: ellip(p, V(0, -0.60, 0.575), V(0.16, 0.055 * P["lips"], 0.07)), "lips")
        if P["ears"]:
            add("ears", lambda p: np.minimum(ellip(p, V(-0.69, -0.05, -0.06), V(0.06, 0.17, 0.11)),
                                             ellip(p, V(0.69, -0.05, -0.06), V(0.06, 0.17, 0.11))), "skin")
        if P["neck"]:
            add("neck", lambda p: capsule(p, V(0, -0.55, -0.12), V(0, -1.30, -0.12), 0.34), "skin")
            add("torso", lambda p: np.maximum(ellip(p, V(0, -1.95, -0.15), V(1.50, 0.85, 0.60)), p[..., 1] + 1.12), "cloth")
        # hair masses
        hv = P["hair_vol"]; h = P["hair"]
        if h:
            def cap(p):
                d = ellip(p, V(0, 0.27, -0.12), V(0.75 * hv, 0.86 * hv, 0.88 * hv))
                cut = (p[..., 1] - 0.40) * 0.9 + (p[..., 2] - 0.05) * -0.55          # hairline plane (front, tilted)
                side = -(p[..., 1] + 0.10) + np.maximum(0, p[..., 2] - 0.25) * 2    # keep above the ears in front
                return np.maximum(d, np.maximum(-cut - 0.02, side * 0.0 - 1) if False else np.maximum(d, -(np.maximum(cut, -side * 0 + cut))))
            def cap2(p):
                d = ellip(p, V(0, 0.27, -0.12), V(0.76 * hv, 0.88 * hv, 0.90 * hv))
                d = d - 0.022 * np.abs(np.sin(p[..., 0] * 13.0 + 0.6 * p[..., 2]))                # clumps along the flow
                front = (p[..., 1] - 0.40 + 0.035 * np.sin(p[..., 0] * 17.0)) - 0.9 * (p[..., 2] - 0.30)   # jagged hairline
                temple = (p[..., 1] + 0.05) - 1.2 * (p[..., 2] - 0.05)
                return np.maximum(d, -np.maximum(front, temple))
            add("hair", cap2, "hair")
            if h == "bun": add("bun", lambda p: sph(p, V(0, 0.55, -0.80), 0.30 * hv), "hair")
            if h == "topknot": add("knot", lambda p: sph(p, V(0, 1.10, -0.25), 0.24 * hv), "hair")
            if h == "long": add("long", lambda p: np.maximum(ellip(p, V(0, -0.55, -0.45), V(0.82 * hv, 1.25, 0.45)), p[..., 2] - 0.05), "hair")
            if h == "curly":
                for k, c in enumerate([V(-0.55, 0.55, -0.1), V(0.55, 0.55, -0.1), V(0, 0.85, -0.2), V(-0.35, 0.80, 0.2), V(0.35, 0.80, 0.2), V(0, 0.55, -0.7)]):
                    add(f"curl{k}", (lambda c: (lambda p: sph(p, c, 0.34 * hv)))(c), "hair")
        if P["hood"]:
            def hood(p):
                outer = ellip(p, V(0, 0.27, -0.14), V(0.88, 0.98, 0.95)); inner = ellip(p, V(0, 0.26, -0.11), V(0.80, 0.91, 0.88))
                shell = np.maximum(outer, -inner)
                open_ = p[..., 2] - (0.10 + 0.45 * np.clip(p[..., 1] - 0.45, 0, 1))      # face opening: hood comes forward over the brow
                drape = np.maximum(ellip(p, V(0, -0.85, -0.28), V(0.80, 0.80, 0.52)), p[..., 2] - 0.0)
                return np.maximum(np.maximum(shell, open_), -(p[..., 1] + 0.75))
            add("hood", hood, "hood")
        if P["cap"]:                                                        # beret, slumped to the right side of the head
            add("beret", lambda p: ellip(p, V(0.22, 0.80, -0.08), V(0.86, 0.30, 0.90)), "cap")
        if P["stache"]:                                                     # moustache over the upper lip
            st = 1.0 if P["stache"] is True else float(P["stache"])            # <1: thin pencil moustache
            add("stache", lambda p: ellip(p, V(0, -0.47 + 0.02 * (1 - st), 0.50), V(0.30 - 0.04 * (1 - st), 0.075 * st, 0.16)), "hair")
        if P["beard"]:
            b = P["beard"]
            def beard(p):
                d = ellip(p, V(0, -0.62, 0.22), V(0.56, 0.42 if b == "full" else 0.30, 0.48))
                keep = -(p[..., 1] + 0.30) + 0.0                                    # below the cheekbones
                return np.maximum(np.maximum(d, -keep), -(-ellip(p, V(0, -0.55, 0.62), V(0.20, 0.10, 0.12))) * -1 if False else np.maximum(d, -keep))
            add("beard", beard, "hair")

    def sdf(self, p, with_id=False):
        ds = [f(p) for _, f, _ in self.parts]; d = ds[0]
        for x in ds[1:]: d = smin(d, x, 0.07)
        if with_id: return d, np.argmin(np.stack(ds, -1), -1)
        return d


def raymarch(head, R, size, scale=1.35, steps=72, cy=0.0):
    """Orthographic render. R: 3x3 rotation (world = R @ head). Returns hit mask, depth, normals(cam), ids, head-space points."""
    s = size; u = np.linspace(-scale, scale, s, dtype=np.float32); X, Y = np.meshgrid(u, -u * 1.0)
    o = np.stack([X, Y + cy, np.full_like(X, 3.0)], -1).reshape(-1, 3); d = np.array([0, 0, -1], np.float32)
    Ri = R.T; t = np.zeros(len(o), np.float32); alive = np.ones(len(o), bool); hit = np.zeros(len(o), bool)
    for _ in range(steps):
        idx = np.nonzero(alive)[0]
        if not len(idx): break
        pw = o[idx] + t[idx, None] * d; ph = pw @ Ri.T
        dist = head.sdf(ph); t[idx] += dist * 0.9
        h = dist < 0.002; hit[idx[h]] = True; alive[idx[h]] = False; alive[idx[t[idx] > 6]] = False
    pw = o + t[:, None] * d; ph = pw @ Ri.T
    n = np.zeros_like(ph); e = 0.003; hi = np.nonzero(hit)[0]
    for k in range(3):
        dv = np.zeros(3, np.float32); dv[k] = e
        n[hi, k] = head.sdf(ph[hi] + dv) - head.sdf(ph[hi] - dv)
    n[hi] = n[hi] / (np.linalg.norm(n[hi], axis=1, keepdims=True) + 1e-9)
    ncam = n @ R.T
    ids = np.full(len(o), -1); _, ii = head.sdf(ph[hi], with_id=True); ids[hi] = ii
    ao = np.ones(len(o), np.float32); ao[hi] = np.clip(head.sdf(ph[hi] + n[hi] * 0.09) / 0.09, 0, 1)
    shp = (s, s)
    return hit.reshape(shp), t.reshape(shp), ncam.reshape(s, s, 3), ids.reshape(shp), ph.reshape(s, s, 3), ao.reshape(shp)


def rot(yaw, pitch=0.0, roll=0.0):
    cy, sy = np.cos(yaw), np.sin(yaw); cp, sp = np.cos(pitch), np.sin(pitch); cr, sr = np.cos(roll), np.sin(roll)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], np.float32)
    Rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], np.float32)
    Rz = np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]], np.float32)
    return Rz @ Rx @ Ry


EXPR = dict(neutral=dict(smile=0.0, open=0.0, brow=0.0, lid=0.0, sad=0.0, squint=0.0, mw=1.0),
            smile=dict(smile=0.9, open=0.0, brow=0.2, lid=0.12, sad=0.0, squint=0.35, mw=1.1),
            grin=dict(smile=1.0, open=0.6, brow=0.35, lid=0.2, sad=0.0, squint=0.5, mw=1.2),
            stern=dict(smile=-0.4, open=0.0, brow=-1.0, lid=0.28, sad=0.0, squint=0.15, mw=0.95),
            sad=dict(smile=-0.7, open=0.0, brow=0.0, lid=0.32, sad=1.0, squint=0.0, mw=0.9),
            surprise=dict(smile=0.0, open=0.9, brow=1.0, lid=-0.2, sad=0.0, squint=0.0, mw=0.55),
            blink=dict(smile=0.0, open=0.0, brow=0.0, lid=1.0, sad=0.0, squint=0.0, mw=1.0))


def render_face(head, yaw=0.0, pitch=0.0, size=560, light=(-0.6, 0.45, 0.65), rim=(0.9, 0.1, -0.3),
                rim_col="#FFD9A0", expr="neutral", gaze=(0.0, 0.0), seed=1, scale=1.55, warm=None, cy=-0.38):
    P = head.p; R = rot(yaw, pitch); E = dict(EXPR[expr]) if isinstance(expr, str) else expr
    key = (round(yaw, 4), round(pitch, 4), size, scale, cy)
    cache = head.__dict__.setdefault("_rc", {})
    if key not in cache: cache[key] = raymarch(head, R, size, scale, cy=cy)
    hit, depth, n, ids, ph, ao = cache[key]
    names = [nm for nm, _, _ in head.parts]; mats = np.array([m for _, _, m in head.parts])
    mat = np.where(hit, mats[np.clip(ids, 0, len(mats) - 1)], "")
    Lv = np.array(light, np.float32); Lv /= np.linalg.norm(Lv)
    ndl = (n @ Lv)
    ndl = warp(cv2.GaussianBlur(ndl.astype(np.float32), (0, 0), max(1.0, size / 180)), 2.0, 9, seed)   # smooth, then brushed terminator
    soft_feat = (mat == "lips") | (mat == "nose")
    shadow = (ndl < 0.12) | ((ao < 0.2) & ~soft_feat)
    k_ = max(3, int(size / 55)) | 1; sh8 = shadow.astype(np.uint8)
    sh8 = cv2.morphologyEx(cv2.morphologyEx(sh8, cv2.MORPH_OPEN, np.ones((k_, k_), np.uint8)), cv2.MORPH_CLOSE, np.ones((k_, k_), np.uint8)); shadow = sh8 > 0
    deep = (ao < 0.1) & ~soft_feat & (mat != "hair")
    hilite = (ndl > 0.80) & (n[..., 2] > 0.3) & ((mat == "nose") | (mat == "hair") | (mat == "cloth") | (mat == "hood") | (mat == "kilt"))
    Rv = np.array(rim, np.float32); Rv /= np.linalg.norm(Rv)
    rimm = ((1 - np.clip(n[..., 2], 0, 1)) ** 2 > 0.55) & ((n @ Rv) > 0.25)
    L = Layer(size, size); m = hit.astype(np.float32)
    def soft(b): return cv2.GaussianBlur(b.astype(np.float32), (3, 3), 0)
    palettes = {"skin": P["skin"], "nose": P["skin"], "lips": P["skin"], "hair": P["hair_col"], "cloth": P["cloth"], "hood": P["hood"] or P["cloth"], "kilt": P["kilt"] or P["cloth"],
                "cap": P["cap"] or P["cloth"], "shoe": P["shoe"] or P["hair_col"]}
    L.fill(m, P["skin"][0])                          # opaque base under every material (no seams at soft edges)
    for key, (base, sh, hi, line) in palettes.items():
        mk = soft(mat == key)
        if not mk.any(): continue
        L.fill(mk, base); L.fill(soft((mat == key) & shadow), sh); L.fill(soft((mat == key) & deep), sh, 0.6)
        L.fill(soft((mat == key) & deep), "#000000", 0.18)
        L.fill(soft((mat == key) & hilite & ~shadow), hi, 0.85)
    L.fill(soft(mat == "lips"), P["lip_tint"], 0.22)
    import pt as _pt
    for key_, cols_, ang_, ln_, wd_ in (("kilt", P["kilt"], 90, (0.05, 0.12), (1, 2)), ("cloth", P["cloth"], 80, (0.03, 0.07), (1, 2))):
        if key_ in palettes and (mat == key_).any():          # flax strands on kilts, fur strokes on capes (scale with size)
            reg = soft(mat == key_); n_ = int(reg.sum() / max(30, size * 0.5))
            _pt.strokes(L.img, reg, [cols_[1], cols_[2], cols_[0]], n_, (ln_[0] * size, ln_[1] * size), (max(1, wd_[0] * size / 400), max(1.5, wd_[1] * size / 400)),
                        ang_, 10, 0.55, seed + 31, batches=2)
    # projection helper: head-space point -> pixel, plus visibility (depth test vs ray-march)
    def snap(x, y, z0=1.4):
        zs = np.linspace(z0, -0.2, 160, dtype=np.float32); pts = np.stack([np.full_like(zs, x), np.full_like(zs, y), zs], -1)
        d = head.sdf(pts); k = int(np.argmax(d < 0)) if (d < 0).any() else len(zs) - 1
        return zs[max(0, k - 1)] + 0.004
    def proj(p3):
        p3 = (p3[0], p3[1], snap(p3[0], p3[1])); w = R @ np.asarray(p3, np.float32); px = (w[0] / scale * 0.5 + 0.5) * (size - 1); py = (-(w[1] - cy) / scale * 0.5 + 0.5) * (size - 1)
        xi, yi = int(np.clip(round(px), 0, size - 1)), int(np.clip(round(py), 0, size - 1))
        vis = bool(hit[yi, xi]) and (3.0 - w[2]) <= depth[yi, xi] + 0.035
        return np.array([px, py], np.float32), vis, w
    def proj_raw(p3):
        w = R @ np.asarray(p3, np.float32)
        return np.array([(w[0] / scale * 0.5 + 0.5) * (size - 1), (-(w[1] - cy) / scale * 0.5 + 0.5) * (size - 1)], np.float32)
    pxs = size / (2 * scale)          # pixels per head unit
    # blush, age lines, moko-free design (original characters)
    for sx in (-1, 1):
        c, vis, w = proj((0.33 * sx, -0.22, 0.48))
        if vis: L.fill(toon.ell(size, size, c[0], c[1], 0.11 * pxs * abs(np.cos(yaw + sx * 0.6)) + 2, 0.06 * pxs) * soft(mat == "skin"), "#E0705C", P["blush"])
    eye_hw = 0.14 * P["eye_size"] * pxs; eye_hh = 0.07 * P["eye_size"] * pxs
    nose_mask = soft(mat == "nose")
    feat = Layer(size, size)
    for sx in (-1, 1):
        facing = float(np.cos(yaw + 0.45 * sx) * np.cos(pitch))         # eye-surface normal . view
        pi_, vi, _ = proj((0.12 * sx, -0.015, 0)); po_, vo, _ = proj((0.38 * sx, -0.03, 0)); pc_, vc, _ = proj((0.25 * sx, -0.02, 0))
        if facing > 0.1 and (vc or vi):
            t_turn = float(np.clip((0.78 - facing) / 0.62, 0, 1))         # 0 = frontal almond, 1 = side-view wedge
            zc = snap(0.25 * sx, -0.02)
            iris_xy = proj_raw((0.25 * sx + gaze[0] * 0.045, -0.015 + gaze[1] * 0.03, zc + 0.07))
            eye_geo(feat, pi_, po_, eye_hh, E["lid"], iris_xy, t_turn, iris=P["iris"], skin=P["skin"][0], sad=E["sad"],
                    scale=eye_hh / 9.0, squint=E.get("squint", 0.0))
        # brow above the eye
        bh = 0.16 + 0.06 * max(0, E["brow"]); st = max(0, -E["brow"])
        pts3 = [(0.08 * sx, bh - 0.02 - 0.08 * st + 0.08 * E["sad"], 0.60), (0.22 * sx, bh + 0.02 - 0.02 * st + 0.02 * E["sad"], 0.60), (0.40 * sx, bh - 0.01 + 0.03 * st - 0.05 * E["sad"], 0.52)]
        bp = [proj(q) for q in pts3]
        if sum(v for _, v, _ in bp) >= 2:
            bcol = P["brow_col"] or P["hair_col"][0]
            pts = [b[0] for b in bp]
            feat.line(pts, 0.05 * pxs * (1 + 0.5 * P["age"] * 0), bcol, taper=(0.55, 1.0, 0.2) if sx < 0 else (0.55, 1.0, 0.2))
        if P["age"] > 0.4:     # crow's feet + under-eye line
            for dy in (-0.02, 0.03):
                a, va, _ = proj((0.40 * sx, -0.02 + dy, 0.48)); b, vb, _ = proj((0.47 * sx, -0.03 + dy * 1.6, 0.40))
                if va and vb: feat.line([a, b], 0.012 * pxs, P["skin"][3], a=0.7)
            a, va, _ = proj((0.17 * sx, -0.10, 0.60)); b, vb, _ = proj((0.33 * sx, -0.10, 0.56))
            if va and vb: feat.line([a, (a + b) / 2 + [0, 2], b], 0.011 * pxs, P["skin"][3], a=0.6)
    feat.img[..., 3] *= (1 - nose_mask * (abs(np.sin(yaw)) > 0.25))     # nose occludes the far eye/brow
    # nostrils + nasolabial
    for sx in (-1, 1):
        a, va, _ = proj((0.09 * sx, -0.38 * P["nose_len"], 0.66)); b, vb, _ = proj((0.03 * sx, -0.40 * P["nose_len"], 0.70))
        if va and vb: feat.line([a, b], 0.018 * pxs, P["skin"][3], taper=(0.6, 1, 0.3))
        if P["age"] > 0.3 or E["smile"] > 0.5:
            pts = [proj((0.17 * sx, -0.36, 0.58)), proj((0.24 * sx, -0.50, 0.53)), proj((0.25 * sx, -0.62, 0.48))]
            if all(v for _, v, _ in pts): feat.line([q[0] for q in pts], 0.013 * pxs, P["skin"][3], a=0.75)
    # mouth: seam line with expression; open mouth = dark shape + teeth
    sm, op = E["smile"], E["open"]; mw = 0.19 * E.get("mw", 1.0)
    seam3 = [(-mw, -0.55 + 0.05 * sm, 0.56), (-mw * 0.45, -0.555 - 0.01 * sm, 0.605), (0, -0.555 - 0.015 * sm, 0.615),
             (mw * 0.45, -0.555 - 0.01 * sm, 0.605), (mw, -0.55 + 0.05 * sm, 0.56)]
    sp = [proj(q) for q in seam3]; vis_pts = [q[0] for q in sp if q[1]]
    if op > 0.05 and len(vis_pts) >= 3:
        low3 = [(x, y - 0.11 * op * (1 - (x / mw) ** 2 * 0.8), z - 0.03) for x, y, z in seam3]
        lp = [proj(q)[0] for q in low3]; up = [q[0] for q in sp]
        poly = np.vstack([spline(up, 8, False), spline(lp[::-1], 8, False)])
        mm = toon.shape(size, size, poly, smooth=False); feat.fill(mm, "#3A120C")
        teeth = toon.shape(size, size, np.vstack([spline(up, 8, False), spline([(q[0], q[1] + 0.035 * pxs * (0.6 + op)) for q in up][::-1], 8, False)]), smooth=False)
        feat.fill(teeth * mm, "#F4EEE6"); feat.fill(toon.outline(mm, 1.5), "#2A0C06")
    if len(vis_pts) >= 2:
        feat.line(vis_pts, 0.024 * pxs, "#3E140C", taper=(0.35, 1.0, 0.35))
        if sm > 0.3:
            for q in (sp[0], sp[-1]):
                if q[1]: feat.line([q[0] + [0, 2], q[0] + [0, -0.03 * pxs * sm]], 0.012 * pxs, "#3E140C", a=0.7)
    # outlines: silhouette + internal depth/material edges, coloured
    edge_mat = np.zeros((size, size), bool)
    for a in (0, 1):
        sh_ = np.roll(mat, 1, axis=a); edge_mat |= (sh_ != mat) & hit & np.roll(hit, 1, axis=a) & ~(np.isin(sh_, ["skin", "nose", "lips"]) & np.isin(mat, ["skin", "nose", "lips"]))
    gd = np.abs(np.gradient(np.where(hit, depth, 6.0))[0]) + np.abs(np.gradient(np.where(hit, depth, 6.0))[1])
    dz = np.where(hit, depth, 6.0).astype(np.float32)
    inner = (np.abs(dz - cv2.medianBlur(dz, 5)) > 0.12) & hit & (cv2.erode(hit.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0)
    nm = (mat == "nose").astype(np.uint8); nedge = (nm > 0) & (cv2.erode(nm, np.ones((3, 3), np.uint8)) == 0)
    behind = cv2.dilate(dz, np.ones((7, 7), np.uint8)) - dz
    inner = inner | (nedge & (behind > 0.05))                      # nose line only where it overlaps the cheek
    sil = toon.outline(m, 2.4)
    lines = np.clip(sil + soft(inner) * 0.9 + soft(edge_mat) * 0.8, 0, 1)
    line_col = np.where((mat == "hair")[..., None], hexc(P["hair_col"][3]), np.where(((mat == "cloth") | (mat == "hood") | (mat == "cap"))[..., None], hexc(P["cloth"][3]),
                        np.where((mat == "kilt")[..., None], hexc((P["kilt"] or P["cloth"])[3]), hexc(P["skin"][3]))))
    L.img[..., :3] = L.img[..., :3] * (1 - lines[..., None]) + line_col * lines[..., None]
    L.img[..., 3] = np.maximum(L.img[..., 3], lines * m)
    # hair strands (flow lines) on hair
    hm = soft(mat == "hair")
    if hm.sum() > 50:
        rng = np.random.default_rng(seed); top, _, _ = proj((0, 0.95, 0.0))
        ys, xs = np.nonzero(hm > 0.5)
        for _ in range(10):
            i = rng.integers(len(xs)); p0 = np.array([xs[i], ys[i]], np.float32); d = p0 - top; d /= (np.linalg.norm(d) + 1e-6)
            p1 = p0 + d * rng.uniform(20, 50) + rng.normal(0, 6, 2); p2 = p1 + d * rng.uniform(15, 40)
            L.line([p0, p1, p2], 1.6, P["hair_col"][2], taper=(0.1, 1, 0.1), clip=hm, a=0.8)
    # rim light (crisp)
    L.fill(soft(rimm & hit & (mat != "nose") & (mat != "lips")) * m, rim_col, 0.85)
    over(L.img, feat.img)
    if warm is not None:
        L.img[..., :3] = L.img[..., :3] * (1 - 0.12) + hexc(warm) * 0.12 * L.img[..., 3:4]
    L.finish(seed + 5, 0.03)
    return L.img


def eye2d(L, cx, cy, hw, hh, lid, gaze, outer_dir=1, iris="#5B3220", skin="#C9845A", sad=0.0, scale=1.0, squint=0.0):
    """Reference-style almond eye with lash flick on the outer side (outer_dir = +1 right, -1 left)."""
    hw = max(hw, 2); pad = int(hw + 14 * scale + 8); x0, y0 = int(cx - pad), int(cy - hh * 2.4 - 6)
    pw, ph = 2 * pad, int(hh * 4.4 + 16); E = Layer(ph, pw); ex, ey = cx - x0, cy - y0; o = outer_dir
    top = [(ex - o * hw, ey + 1), (ex - o * hw * 0.45, ey - hh * 0.95), (ex + o * hw * 0.2, ey - hh * (1 - 0.25 * sad)), (ex + o * hw * 0.78, ey - hh * (0.5 - 0.2 * sad)), (ex + o * hw, ey)]
    bot = [(ex - o * hw, ey + 1), (ex - o * hw * 0.35, ey + hh * (0.62 - 0.55 * squint)), (ex + o * hw * 0.4, ey + hh * (0.6 - 0.6 * squint)), (ex + o * hw, ey - hh * 0.2 * squint)]
    T = spline(top, 8, False); B = spline(bot, 8, False)
    u = np.linspace(0, 1, len(T)); ub = np.linspace(0, 1, len(B)); Bm = np.c_[np.interp(u, ub, B[:, 0]), np.interp(u, ub, B[:, 1])].astype(np.float32)
    lw = max(1.5, 3.2 * scale)
    if lid >= 0.98:
        E.line(list(Bm) + [(ex + o * (hw + 6 * scale), ey - 2 * scale)], lw, "#1E0E08", taper=(0.35, 1, 0.45)); over(L.img, E.img, x0, y0); return
    lid = max(lid, -0.2)
    opening = toon.shape(ph, pw, np.vstack([T, B[::-1]]), smooth=False)
    E.fill(opening, "#F2E7DA")
    E.fill(toon.shape(ph, pw, np.vstack([T, (T + [0, hh * 0.5])[::-1]]), smooth=False) * opening, "#C9B4A8")
    ir = hh * 1.0; ix, iy = ex + gaze, ey + hh * 0.1
    irs = toon.ell(ph, pw, ix, iy, ir * min(1, hw / (hh * 1.6)), ir) * opening
    E.fill(irs, iris); E.fill(toon.ell(ph, pw, ix, iy - ir * 0.2, ir * 0.7 * min(1, hw / (hh * 1.6)), ir * 0.55) * irs, "#7A4A2C", 0.5)
    E.fill(toon.ell(ph, pw, ix, iy, ir * 0.46 * min(1, hw / (hh * 1.6)), ir * 0.46) * opening, "#140804")
    E.fill(toon.ell(ph, pw, ix - ir * 0.3, iy - ir * 0.38, max(1.2, ir * 0.24), max(1.2, ir * 0.24)) * opening, "#FFFFFF")
    edge = T * (1 - lid) + Bm * lid if lid > 0 else T
    E.fill(toon.shape(ph, pw, np.vstack([T + [0, -3], edge[::-1] + [0, 1]]), smooth=False) * np.clip(opening * 1.6, 0, 1), skin)
    E.line(list(edge) + [(ex + o * (hw + 7 * scale), ey - 6 * scale)], lw, "#1E0E08", taper=(0.35, 1.0, 0.55))
    E.line([(ex - o * hw * 0.5, ey - hh * 1.6), (ex + o * hw * 0.15, ey - hh * 1.8), (ex + o * hw * 0.8, ey - hh * 1.35)], max(1, 1.2 * scale), "#6A3420", taper=(0.2, 1, 0.3), a=0.7)
    E.line([(ex - o * hw * 0.1, ey + hh * 0.66), (ex + o * hw * 0.5, ey + hh * 0.58), (ex + o * hw * 0.92, ey + 1)], max(1, 1.0 * scale), "#6A3420", taper=(0.2, 1, 0.4), a=0.6)
    if sad > 0.5:   # tear bead in the inner corner
        E.fill(toon.ell(ph, pw, ex - o * hw * 0.85, ey + hh * 0.7, hh * 0.28, hh * 0.36), "#DFF4FF", 0.9)
    over(L.img, E.img, x0, y0)


def eye_geo(L, p_in, p_out, hh, lid, iris_xy, t, iris="#5B3220", skin="#C9845A", sad=0.0, scale=1.0, squint=0.0):
    """Eye built between the PROJECTED inner and outer corners, so its width, tilt and shape follow the head turn.
    t = 0: frontal almond. t = 1: side view: a wedge closed at the outer corner, open toward the nose, closed by the
    cornea bulge; the iris becomes a narrow oval at the front. Lash line + flick at the outer corner."""
    p_in, p_out = np.asarray(p_in, np.float32), np.asarray(p_out, np.float32)
    d = p_out - p_in; Wd = float(np.linalg.norm(d))
    if Wd < 1.5: return
    u = d / Wd; v = np.array([-u[1], u[0]], np.float32)
    if v[1] < 0: v = -v                                                  # v points down the screen
    s_ = np.linspace(0, 1, 24, dtype=np.float32)
    phase = 0.5 * t + s_ * (1 - 0.5 * t)
    sp_ = np.clip(np.sin(np.pi * phase), 0, 1); sh_top = sp_ ** 0.8; sh_bot = sp_ ** 0.9
    # top peak sits toward the inner corner (frontal), bottom flatter
    skew = 1 - 0.25 * (1 - t) * np.sin(np.pi * s_) * (s_ - 0.35)
    base = p_in[None, :] + s_[:, None] * d[None, :]
    top = base - v[None, :] * (hh * sh_top * skew * (1 - 0.25 * sad * s_))[:, None]
    bot = base + v[None, :] * (hh * 0.62 * sh_bot * (1 - 0.6 * squint))[:, None]
    front = []
    if t > 0.05:                                                         # cornea bulge closes the front
        a0, a1 = top[0], bot[0]; mid = (a0 + a1) / 2 - u * hh * 0.32 * t
        front = [a1 * (1 - k) ** 2 + 2 * (1 - k) * k * mid + a0 * k * k for k in np.linspace(0, 1, 8)]
    pad = int(hh * 3 + 20); x0 = int(min(p_in[0], p_out[0]) - pad); y0 = int(min(p_in[1], p_out[1]) - pad)
    pw = int(abs(d[0]) + 2 * pad); ph = int(abs(d[1]) + 2 * pad); off = np.array([x0, y0], np.float32)
    E = Layer(ph, pw); T, B = top - off, bot - off; F = [q - off for q in front]
    lw = max(1.5, 3.2 * scale); flick = (p_out - off) + u * 7 * scale - v * 6 * scale
    if lid >= 0.98:
        E.line(list(B) + [(p_out - off) + u * 5 * scale - v * 2 * scale], lw, "#1E0E08", taper=(0.35, 1, 0.45)); over(L.img, E.img, x0, y0); return
    lid = max(lid, -0.2)
    poly = np.vstack([T[::-1], np.array(F) if len(F) else np.zeros((0, 2)), B]) if len(F) else np.vstack([T, B[::-1]])
    opening = toon.shape(ph, pw, poly, smooth=False)
    E.fill(opening, "#F2E7DA")
    E.fill(toon.shape(ph, pw, np.vstack([T, (T + v * hh * 0.5)[::-1]]), smooth=False) * opening, "#C9B4A8")
    ic = np.asarray(iris_xy, np.float32) - off; ir = hh * 1.0
    rx = ir * max(0.35, 1 - 0.62 * t)                                    # iris foreshortens with the turn
    ang = float(np.degrees(np.arctan2(u[1], u[0])))
    def rell(cx, cy, a, b):
        m = np.zeros((ph * 3, pw * 3), np.uint8)
        cv2.ellipse(m, (int(cx * 3), int(cy * 3)), (max(1, int(a * 3)), max(1, int(b * 3))), ang, 0, 360, 255, -1, cv2.LINE_AA)
        return cv2.resize(m, (pw, ph), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    irs = rell(ic[0], ic[1], rx, ir) * opening
    E.fill(irs, iris); E.fill(rell(ic[0], ic[1] - ir * 0.2, rx * 0.7, ir * 0.55) * irs, "#7A4A2C", 0.5)
    E.fill(rell(ic[0], ic[1], rx * 0.46, ir * 0.46) * opening, "#140804")
    hl = ic - u * rx * 0.3 - v * ir * 0.38
    E.fill(rell(hl[0], hl[1], max(1.2, ir * 0.24), max(1.2, ir * 0.24)) * opening, "#FFFFFF")
    edge = T * (1 - lid) + B * lid if lid > 0 else T
    lid_poly = np.vstack([T - v * 3, (edge + v * 1)[::-1]])
    E.fill(toon.shape(ph, pw, lid_poly, smooth=False) * np.clip(opening * 1.6, 0, 1), skin)
    E.line(list(edge) + [flick], lw, "#1E0E08", taper=(0.35 + 0.4 * t, 1.0, 0.55))
    if t > 0.05 and lid < 0.9: E.line(F, max(1, 1.0 * scale), "#6A3420", taper=(0.3, 1, 0.3), a=0.5)
    E.line(list(T[4:] - v * hh * 0.75), max(1, 1.2 * scale), "#6A3420", taper=(0.2, 1, 0.3), a=0.65)         # crease
    E.line(list(B[8:] + v * 1.0), max(1, 1.0 * scale), "#6A3420", taper=(0.2, 1, 0.4), a=0.55)                # lower lid
    if sad > 0.5:
        q = (T[0] + B[0]) / 2 + v * hh * 0.7; E.fill(toon.ell(ph, pw, q[0], q[1], hh * 0.28, hh * 0.36), "#DFF4FF", 0.9)
    over(L.img, E.img, x0, y0)
