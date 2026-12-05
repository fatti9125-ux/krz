"""Shared helpers for Sankara part 2 (house hybrid style): painted continuous worlds (Rekohu grammar, video 1) and satellite map
units (Aral grammar, video 2). See .claude/skills/krz/SKILL.md "House style" and references/map_animation.md."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (HERE, os.path.join(HERE, "tests"), os.path.join(HERE, "geo"), os.path.join(HERE, "..", "moriori"), os.path.join(HERE, "..", "pilot")):
    if p not in sys.path: sys.path.insert(0, p)
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator
import kit, pt, stage, sets, cast, acting, geo
import shots_sk as K
import aral_test as AR
from kit import W, H, hexc, wash, blur, ellipse_mask, warp, poly_mask, over, noise
from stage import Sprite as S, FX, Tab, Title, Shot, to_screen

C = K.C; CH = K.CH; A = K.A
import props

PROP_STYLE = ("storybook 2D animation prop, hand-painted gouache illustration, thin dark brown outlines, cel shading, "
              "rich warm colours, isolated on a plain flat grey background")
PROP_NEG = ("photo, 3d render, realistic, text, letters, watermark, frame, border, people, person, scenery, landscape, "
            "shadow on ground, cropped, cut off, close-up")


_SAM = None


def sam_cut(im):
    """Object matte from SAM (transformers-native, facebook/sam-vit-base) prompted with the bbox of the colour key."""
    global _SAM
    import torch
    from PIL import Image
    if _SAM is None:
        from transformers import SamModel, SamProcessor
        _SAM = (SamProcessor.from_pretrained("facebook/sam-vit-base"), SamModel.from_pretrained("facebook/sam-vit-base").eval())
    proc, model = _SAM
    H_, W_ = im.shape[:2]
    a0 = props.cut(im) > 0.5; f = a0.mean()
    if 0.04 < f < 0.85:
        ys, xs = np.nonzero(a0); box = [xs.min(), ys.min(), xs.max(), ys.max()]
    else:
        box = [W_ * 0.03, H_ * 0.03, W_ * 0.97, H_ * 0.97]
    inp = proc(Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)), input_boxes=[[[float(b) for b in box]]], return_tensors="pt")
    with torch.no_grad(): out = model(**inp, multimask_output=True)
    ms = proc.image_processor.post_process_masks(out.pred_masks, inp["original_sizes"], inp["reshaped_input_sizes"])[0][0].numpy()
    best = None
    for m, s in zip(ms, out.iou_scores[0, 0].numpy()):
        touch = max(m[:3].mean(), m[-3:].mean(), m[:, :3].mean(), m[:, -3:].mean())
        v = s - 0.6 * max(0, touch - 0.3) - (0.5 if m.mean() < 0.03 else 0)
        if best is None or v > best[0]: best = (v, m)
    fg = best[1].astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))   # close notches (thin poles cut out)
    n, lb, st, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        big = st[1:, cv2.CC_STAT_AREA]; fg = np.isin(lb, 1 + np.nonzero(big > big.max() * 0.08)[0]).astype(np.uint8)
    filled = fg.copy(); cnts, _ = cv2.findContours(fg, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); cv2.drawContours(filled, cnts, -1, 1, -1)
    filled = cv2.erode(filled, np.ones((3, 3), np.uint8))
    return cv2.GaussianBlur(filled.astype(np.float32), (0, 0), 0.9)


def _cut_score(a, k=0, ell=None):
    """0 = good isolated object; large = fills the frame / touches the border / almost empty / a paper card.
    Cards come from the placeholder: a rectangle on try 0, an oval (ell) on try 1 for non-buildings."""
    m = a > 0.5; f = m.mean()
    touch = max(m[:4].mean(), m[-4:].mean(), m[:, :4].mean(), m[:, -4:].mean())
    sc = max(0, f - 0.80) * 4 + max(0, 0.06 - f) * 10 + max(0, touch - 0.12) * 2
    if m.any() and k == 0:
        ys, xs = np.nonzero(m); bb = (ys.max() - ys.min() + 1) * (xs.max() - xs.min() + 1)
        if m.sum() / bb > 0.92 and bb > 0.35 * m.size: sc += 1.0
    if m.any() and k == 1 and ell is not None:
        iou = (m & ell).sum() / max(1, (m | ell).sum())
        if iou > 0.85: sc += 1.0
    return sc


def prop_whole(prompt, h, seed=0, aspect=1.0):
    """Painted prop that is always whole and cleanly cut (third user review).
    Try 0: img2img over a grey canvas with a soft placeholder of the object's proportions (keeps margins).
    Tries 1-2: text-to-image 'isolated on plain white, die-cut sticker' (when try 0 painted a card or a full scene).
    Matte: SAM box prompt; each try is scored and the best kept."""
    import hashlib
    base = 768; Wc = int(round(base * min(1.75, max(0.6, aspect)) / 64) * 64); Hc = base
    if aspect < 1: Wc, Hc = int(round(base * max(0.6, aspect) / 64) * 64), base
    key = hashlib.md5(repr(("pw5", prompt, seed, Wc, Hc)).encode()).hexdigest()[:16]
    fn = os.path.join(props.CACHE, "pw_" + key + "_c2.png")            # _c2: matte version (raws are shared across versions)
    if not os.path.exists(fn):
        import torch
        from PIL import Image
        best = None
        for k in range(3):
            raw = os.path.join(props.CACHE, "pwraw_%s_%d.jpg" % (key, k))
            if os.path.exists(raw):
                im = cv2.cvtColor(cv2.imread(raw), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
            else:
                if k == 0:
                    rng = np.random.default_rng(seed)
                    can = np.ones((Hc, Wc, 3), np.float32) * 0.55
                    m = np.zeros((Hc, Wc), np.float32); mx, my = int(Wc * 0.15), int(Hc * 0.15)
                    cv2.rectangle(m, (mx, my), (Wc - mx, Hc - my), 1.0, -1); m = cv2.GaussianBlur(m, (0, 0), 18)
                    tone = np.array([0.62, 0.52, 0.42], np.float32) + rng.normal(0, 0.03, (Hc, Wc, 1)).astype(np.float32)
                    can = can * (1 - m[..., None]) + tone * m[..., None]
                    out = cast.paintchar.pipe()(prompt + ", " + PROP_STYLE, image=Image.fromarray((np.clip(can, 0, 1) * 255).astype(np.uint8)),
                                                negative_prompt=PROP_NEG, strength=0.82, num_inference_steps=6, guidance_scale=1.6,
                                                generator=torch.manual_seed(6000 + seed)).images[0]
                elif k == 1:
                    # silhouette placeholder on near-white: a house shape for buildings, a rounded blob otherwise; low strength keeps it
                    rng = np.random.default_rng(seed + 1)
                    can = np.ones((Hc, Wc, 3), np.float32) * 0.94
                    m = np.zeros((Hc, Wc), np.uint8)
                    if any(w in prompt.lower() for w in ("building", "clinic", "school", "palace", "house", "hut", "detention", "ministry")):
                        x0, x1, yb, yw, yr = int(Wc * 0.12), int(Wc * 0.88), int(Hc * 0.84), int(Hc * 0.42), int(Hc * 0.22)
                        cv2.rectangle(m, (x0, yw), (x1, yb), 1, -1)
                        cv2.fillPoly(m, [np.array([(x0 - 20, yw), (x1 + 20, yw), (x1 - 60, yr), (x0 + 60, yr)], np.int32)], 2)
                    else:
                        cv2.ellipse(m, (Wc // 2, Hc // 2), (int(Wc * 0.36), int(Hc * 0.33)), 0, 0, 360, 1, -1)
                    tone = np.where(m[..., None] == 2, np.array([0.55, 0.30, 0.22], np.float32), np.array([0.78, 0.66, 0.52], np.float32))
                    tone = tone + rng.normal(0, 0.03, (Hc, Wc, 1)).astype(np.float32)
                    mm = cv2.GaussianBlur((m > 0).astype(np.float32), (0, 0), 4)[..., None]
                    can = can * (1 - mm) + tone * mm
                    pr = (prompt + ", isolated on a plain white background, whole object, hand-painted gouache, thin dark brown outlines, "
                          "cel shading, warm colours")
                    out = cast.paintchar.pipe()(pr, image=Image.fromarray((np.clip(can, 0, 1) * 255).astype(np.uint8)),
                                                negative_prompt=PROP_NEG + ", sky, landscape, scenery, trees, ground, frame, border, paper",
                                                strength=0.66, num_inference_steps=9, guidance_scale=2.0,
                                                generator=torch.manual_seed(6300 + seed)).images[0]
                else:
                    pr = ("die-cut sticker illustration of " + prompt + ", isolated on a plain white background, whole object, "
                          "hand-painted gouache, thin dark brown outlines, cel shading, warm colours")
                    out = props.t2i()(pr, negative_prompt=PROP_NEG + ", sky, landscape, scenery, trees, ground, frame, border, paper",
                                      width=Wc, height=Hc, num_inference_steps=4, guidance_scale=1.5,
                                      generator=torch.manual_seed(6500 + seed + 101 * k)).images[0]
                im = np.asarray(out, np.float32) / 255
                cv2.imwrite(raw, cv2.cvtColor((im * 255).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
            ell = None
            if k == 1 and not any(w in prompt.lower() for w in ("building", "clinic", "school", "palace", "house", "hut", "detention", "ministry")):
                ell = np.zeros((Hc, Wc), np.uint8); cv2.ellipse(ell, (Wc // 2, Hc // 2), (int(Wc * 0.36), int(Hc * 0.33)), 0, 0, 360, 1, -1); ell = ell.astype(bool)
                if ell.shape != im.shape[:2]: ell = None
            a = sam_cut(im); sc = _cut_score(a, k, ell)
            if best is None or sc < best[0]: best = (sc, im, a)
            if sc < 0.02: break
        _, im, a = best; ow = 2
        ring = np.clip(a - cv2.erode(a, np.ones((2 * ow + 1, 2 * ow + 1), np.uint8)), 0, 1)
        im = im * (1 - ring[..., None] * 0.8) + np.array([0.23, 0.12, 0.07], np.float32) * ring[..., None] * 0.8
        ys, xs = np.nonzero(a > 0.05)
        rgba = np.dstack([im, a])[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if len(xs) else np.dstack([im, a])
        cv2.imwrite(fn, cv2.cvtColor((np.clip(rgba, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    rgba = cv2.cvtColor(cv2.imread(fn, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    sc = h / rgba.shape[0]
    return cv2.resize(rgba, (max(1, int(rgba.shape[1] * sc)), int(h)), interpolation=cv2.INTER_AREA)


def ISO(prompt, h, seed=0, aspect=1.0, ell=None):
    """Whole painted prop (part 2 fix): see prop_whole. Falls back to the old vignette look only if the cut fails."""
    im = prop_whole(prompt, h, seed, aspect)
    fill = (im[..., 3] > 0.5).mean()
    if fill < 0.05: return K.ISO(prompt, h, seed, aspect)
    a = im[..., 3]; hh, ww = a.shape; fade = np.ones_like(a); m = max(6, int(min(hh, ww) * 0.07)); ramp = np.linspace(0, 1, m, dtype=np.float32)
    if (a[:3] > 0.5).mean() > 0.3: fade[:m] *= ramp[:, None]
    if (a[:, :3] > 0.5).mean() > 0.3: fade[:, :m] *= ramp[None, :]
    if (a[:, -3:] > 0.5).mean() > 0.3: fade[:, -m:] *= ramp[None, ::-1]
    out = im.copy(); out[..., 3] = a * fade; return out


def _teal_key(im):
    border = np.concatenate([im[:6].reshape(-1, 3), im[-6:].reshape(-1, 3), im[:, :6].reshape(-1, 3), im[:, -6:].reshape(-1, 3)])
    bg = np.median(border, 0)
    lab = cv2.cvtColor(np.clip(im, 0, 1).astype(np.float32), cv2.COLOR_RGB2LAB); bl = cv2.cvtColor(bg[None, None].astype(np.float32), cv2.COLOR_RGB2LAB)[0, 0]
    d = np.sqrt(((lab[..., 1:] - bl[1:]) ** 2).sum(-1) + 0.25 * (lab[..., 0] - bl[0]) ** 2)
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    bh = cv2.cvtColor((bg[None, None] * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)[0, 0, 0]
    teal = (np.abs(hsv[..., 0].astype(np.int16) - int(bh)) < 10) & (hsv[..., 1] > 60) & (hsv[..., 2] > 30)
    bgish = ((d < 13) | teal).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(bgish)
    edge = set(np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]]))) - {0}
    big = set(np.nonzero(st[:, cv2.CC_STAT_AREA] > 120)[0]) - {0}
    fg = (~np.isin(lb, list(edge | big))).astype(np.uint8)
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        keep = 1 + np.nonzero(st[1:, cv2.CC_STAT_AREA] > st[1:, cv2.CC_STAT_AREA].max() * 0.06)[0]; fg = np.isin(lb, keep).astype(np.uint8)
    fg = cv2.erode(fg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    return cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 0.8)
HH, GL, YG, CY = 1500, 1140, 1290, 880          # world height, ground line, feet line, default camera centre y

# ------------------------------------------------------------------ tabs (Rekohu swallowtails): people/dates magenta, places orange
COL = dict(person=("#B8367E", "#7A1E52"), date=("#B8367E", "#7A1E52"), geo=("#E8862F", "#9E4A1C"), dark=("#8A2A1E", "#5A1A12"),
           good=("#4A7A3A", "#2A4A22"), gloss=("#C8882A", "#7A4A12"))
_TS = [9000]


def T(text, kind, t, x, y, size=46, sub=None, hold=4.8, world=True, p=1.0):
    _TS[0] += 1
    if world: y = max(y, 450)                        # keep tabs inside the frame for camera cy ~880, zoom <= 1.12
    return Tab(kit.tab(text, *COL[kind], size, _TS[0], sub=sub), t, x, y, t_out=None if hold is None else t + hold, world=world, p=p)


# ------------------------------------------------------------------ painted world = horizontal strip of painted segments
def seg_sahel(stops, seed, col=K.DIRT, clouds=5, sun=None):
    return lambda w: K.sahel(w, HH, seed, stops=stops, y=GL, col=col, clouds=clouds, sun=sun)[..., :3]


def seg_night(seed, stops=None, col=("#3A3040", "#221A28", "#4A3E50"), moon=None, stars=140):
    st = stops or [(0, "#0A0C1E"), (0.55, "#1C2244"), (0.8, "#3A3456"), (1, "#4A3A58")]
    def f(w):
        return sets.coast(w, HH, st, seed, lands=K.ground(w, HH, GL, col, seed), moon=moon, stars=stars, clouds=2,
                          cloud_col="#3A3E5A", under="#14142A")[..., :3]
    return f


def seg_room(seed, **kw):
    return lambda w: K.room(w, HH, seed, **kw)[..., :3]


def with_wall(fn, x0, x1, y0, col, seed, col2=None):
    """Add a painted plaster wall (x0..x1, from y0 down to the ground line) to a segment painter."""
    def f(w):
        img = fn(w).copy(); m = np.zeros((HH, w), np.float32); m[y0:GL + 30, x0:x1] = 1; m = warp(blur(m, 2), 6, 60, seed)
        rgba = np.dstack([img, np.ones(img.shape[:2], np.float32)])
        rgba = over(rgba, wash(m, col, seed, var=0.12, edge=0.5))
        pt.strokes(rgba, m, [col, col2 or col, "#E8D8B8"], int((x1 - x0) * (GL - y0) / 2200), (30, 90), (8, 18), 0, 90, 0.16, seed + 1)
        return rgba[..., :3]
    return f


def world(segs, seam=560, seed=1):
    parts = [(w, fn(w)) for w, fn in segs]
    total = sum(w for w, _ in parts) - seam * (len(parts) - 1)
    img = np.zeros((HH, total, 3), np.float32); x = 0
    for i, (w, p) in enumerate(parts):
        if i == 0: img[:, :w] = p
        else:
            nz = noise(HH, seam, 90, seed + i, 3)
            r = np.clip(np.linspace(-0.25, 1.25, seam, dtype=np.float32)[None, :] + (nz - 0.5) * 0.9, 0, 1)[..., None]
            img[:, x:x + seam] = img[:, x:x + seam] * (1 - r) + p[:, :seam] * r
            img[:, x + seam:x + w] = p[:, seam:]
        x += w - seam
    return img


def pcam(keys):
    """Always-moving eased camera: PCHIP through (t, cx, cy, zoom) keys (monotone, no overshoot)."""
    ts = np.array([k[0] for k in keys]); vs = np.array([k[1:] for k in keys], np.float64)
    assert np.all(np.diff(ts) > 0), keys
    f = PchipInterpolator(ts, vs, axis=0)
    return lambda t: tuple(float(v) for v in f(np.clip(t, ts[0], ts[-1])))


def px(cx, p, sx=0.0):
    """World x for a parallax-p layer to sit at screen offset sx from centre when the camera is at cx."""
    return W / 2 + (cx - W / 2) * p + sx


def py(cy, p, sy):
    return H / 2 + (cy - H / 2) * p + (sy - H / 2)


def fg_crowd(cx, xs, seed, p=1.35, s=3.2, sy=H + 470, cy=CY, col="#170F0C"):
    """Dark cropped foreground observers (depth tier 1)."""
    out = []
    for k, dx in enumerate(xs):
        im = kit.silhouette_person(s=s * (0.92 + 0.12 * ((k * 7) % 3) / 2), col=col, seed=seed + k)
        out.append(S(im, px(cx, p, dx), py(cy, p, sy), p=p, flip=bool(k % 2)))
    return out


def mid_crowd(ims, xs, y, s=0.55, p=0.95, haze=0.28, haze_col="#C8B8A0", seed=0):
    """Mid-ground crowd of small painted figures (proper hands, raised fists) instead of armless ghost silhouettes.
    Figures are pushed back with a light haze so the lead characters stay the focus."""
    hc = np.array(hexc(haze_col), np.float32); out = []
    for k, x in enumerate(xs):
        im = ims[(k + seed) % len(ims)].copy(); im[..., :3] = im[..., :3] * (1 - haze) + hc * haze
        out.append(A(im, x, y + (k % 2) * 12, amp=2.0, period=1.3 + 0.17 * (k % 3), phase=k * 0.7, s=s * (0.94 + 0.06 * ((k * 5) % 3)),
                     p=p, flip=bool((k + seed) % 2), bob=(5, 1.2 + 0.1 * (k % 4))))
    return out


class WFX(FX):
    """Screen FX anchored to a world point (smoke/steam, glow)."""
    def __init__(self, kind, wx, wy, t0=None, t1=None, seed=0, p=1.0, **kw):
        super().__init__(kind, t0, t1, seed, at=(0, 0), **kw); self.wx, self.wy, self.p = wx, wy, p

    def draw(self, f, t, cam):
        x, y, _ = to_screen(self.wx, self.wy, cam, self.p); self.kw["at"] = (x, y)
        if self.kind == "glow":
            c = hexc(self.kw.get("col", "#FFB060")); rad = self.kw.get("r", 400)
            if self.t0 is not None and t < self.t0 or self.t1 is not None and t > self.t1: return f
            yy, xx = np.ogrid[0:H, 0:W]; g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * rad ** 2)).astype(np.float32)[..., None]
            pul = self.kw.get("amt", 0.3) * (1 + 0.12 * np.sin(t * 5) + 0.08 * np.sin(t * 11.3))
            f[..., :3] = np.clip(f[..., :3] + g * c * pul, 0, 1); return f
        return super().draw(f, t, cam)


def eyes_post(pts, t_on, iris="#D8281E", hw=20, hh=9, seed=3):
    """Watcher eyes in the dark at world points (symbolic threat). Blink with the reference 6 f human blink."""
    bl = acting.blinks(t_on, t_on + 30, seed, every=(1.8, 3.0))
    def post(f, t, cam):
        if t < t_on: return f
        a = float(np.clip((t - t_on) / 0.4, 0, 1)); op = 1 - max([kit.blink(t, b, 3, 1, 2) for b in bl] + [0.0])
        for (wx, wy, pp) in pts:
            x, y, z = to_screen(wx, wy, cam, pp)
            if -100 < x < W + 100:
                sub = f[max(0, int(y) - 80):int(y) + 80, max(0, int(x) - 120):int(x) + 120]
                if sub.size == 0: continue
                tmp = sub.copy(); kit.eyes(tmp, [(x - max(0, int(x) - 120), y - max(0, int(y) - 80))], op * a, glow=0.7 * a, hw=hw * z, hh=hh * z, iris=iris)
                # feather to zero at the patch edge so the glow never shows a box
                yy, xx = np.mgrid[0:sub.shape[0], 0:sub.shape[1]].astype(np.float32)
                ex, ey = x - max(0, int(x) - 120), y - max(0, int(y) - 80)
                win = np.clip(1 - np.hypot((xx - ex) / 118, (yy - ey) / 78), 0, 1) ** 0.7
                sub[...] = sub + (tmp - sub) * (a * win)[..., None]
        return f
    return post


def chain_posts(*fns):
    def post(f, t, cam):
        for fn in fns: f = fn(f, t, cam)
        return f
    return post


def grade(keys):
    """keys: [(t, hex, amount)] colour wash over the whole frame (local mood change)."""
    return FX("grade", keys=keys)


# ------------------------------------------------------------------ small painted objects
def c4(h, a=1.0): return tuple(float(v) for v in hexc(h)) + (float(a),)


def keyline(rgba, k=3, col="#F4EEDC"):
    """Aral icon keyline: a light ring behind the cut-out."""
    p = k + 3; a = np.pad(rgba[..., 3], p); I = np.pad(rgba[..., :3], ((p, p), (p, p), (0, 0)))
    ring = cv2.dilate((a > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))).astype(np.float32)
    out = np.dstack([np.ones(I.shape, np.float32) * hexc(col), cv2.GaussianBlur(ring, (0, 0), 0.7) * 0.95]); over(out, np.dstack([I, a])); return out


def halves(img, seed=0):
    """Split a sheet along a ragged vertical tear -> (left, right)."""
    h, w = img.shape[:2]; rng = np.random.default_rng(seed); xs = w / 2 + np.cumsum(rng.normal(0, 4, h)); xs = np.clip(xs, w * 0.3, w * 0.7)
    m = (np.arange(w)[None, :] < xs[:, None]).astype(np.float32)
    L = img.copy(); R = img.copy(); L[..., 3] *= m; R[..., 3] *= 1 - m; return L, R


def cords(w, h, seed, n=5, col="#7A5232"):
    """Ropes stretched across a figure (symbol of the rules that trap women)."""
    img = np.zeros((h, w, 4), np.float32); rng = np.random.default_rng(seed)
    for k in range(n):
        y0, y1 = rng.uniform(0.1, 0.9) * h, rng.uniform(0.1, 0.9) * h; sag = rng.uniform(10, 40)
        pts = [(x, y0 + (y1 - y0) * x / w + sag * np.sin(np.pi * x / w)) for x in np.linspace(0, w, 60)]
        cv2.polylines(img, [np.int32(pts)], False, (0.18, 0.1, 0.05, 1), 15, cv2.LINE_AA)
        cv2.polylines(img, [np.int32(pts)], False, c4(col), 10, cv2.LINE_AA)
        for x, y in pts[::3]: cv2.line(img, (int(x - 4), int(y - 4)), (int(x + 4), int(y + 4)), (0.9, 0.72, 0.5, 1), 2, cv2.LINE_AA)
    return img


def flag_uv(w=180, h=120):
    f = np.zeros((h, w, 4), np.float32)
    for k, c in enumerate(("#151515", "#F4F2EC", "#C8202A")): f[k * h // 3:(k + 1) * h // 3] = (*hexc(c), 1.0)
    return f


def flag_bf(w=180, h=120):
    f = np.zeros((h, w, 4), np.float32); f[:h // 2] = (*hexc("#D0202A"), 1); f[h // 2:] = (*hexc("#1E8A3A"), 1)
    r, ri = h * 0.26, h * 0.105; pts = [(w / 2 + (r if k % 2 == 0 else ri) * np.sin(k * np.pi / 5), h / 2 - (r if k % 2 == 0 else ri) * np.cos(k * np.pi / 5)) for k in range(10)]
    cv2.fillPoly(f, [np.int32(pts)], c4("#F2C81E"), cv2.LINE_AA); return f


def banner(text, w=900, h=210, col="#B8282A", seed=5):
    """Cloth banner on two poles with painted lettering."""
    img = np.zeros((h + 260, w + 40, 4), np.float32)
    cloth = np.zeros((h, w, 4), np.float32); cloth[...] = (*hexc(col), 1)
    t = K.ink_text(text, "#F6EEDA", int(h * 0.42), seed); over(cloth, t, (w - t.shape[1]) // 2, (h - t.shape[0]) // 2)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cloth = cv2.remap(cloth, xx, yy + 8 * np.sin(xx / w * np.pi * 2), cv2.INTER_LINEAR)
    over(img, cloth, 20, 10); img[:, 6:20] = (*hexc("#5A3A22"), 1); img[:, w + 20:w + 34] = (*hexc("#5A3A22"), 1); return img


def cloth_strip(w=620, h=86):
    s = np.zeros((h, w, 4), np.float32); cols = ["#1E2A5A", "#E8E0D0", "#C8302C", "#E8E0D0", "#1E2A5A", "#D8A030"]
    for k in range(0, w, 18): s[:, k:k + 18] = (*hexc(cols[(k // 18) % len(cols)]), 1)
    s[:6] = s[-6:] = (*hexc("#E8E0D0"), 1); return s


def dune(w, h, seed):
    m = np.zeros((h, w), np.float32); rng = np.random.default_rng(seed); xs = np.linspace(0, w, 9)
    top = [(x, h * (0.35 + 0.3 * rng.random()) - (h * 0.25 if 0 < i < 8 else 0)) for i, x in enumerate(xs)]
    m = poly_mask(h, w, top + [(w, h), (0, h)]); m = warp(m, 8, 80, seed)
    img = wash(m, "#E2B272", seed, var=0.15, edge=0.5)
    pt.strokes(img, m, ["#F0C888", "#C8945A", "#E8BC80"], int(w * h / 900), (40, 120), (3, 7), 0, 8, 0.4, seed + 1)
    fade = np.clip(np.linspace(-0.2, 1.4, w, dtype=np.float32), 0, 1)[None, :]; img[..., 3] *= fade; return img


def tee_print(img, portrait, cy=0.36, size=0.15, alpha=1.0, cx=0.5):
    """Paste a small round print of a portrait on a t-shirt chest (screen-printed look: posterised, slightly faded)."""
    h, w = img.shape[:2]; d = int(h * size); a = portrait[..., 3]; ys, xs = np.nonzero(a > 0.5)
    face = portrait[ys.min():ys.min() + int((ys.max() - ys.min()) * 0.62), xs.min():xs.max()]
    sq = cv2.resize(face, (d, int(d * face.shape[0] / max(1, face.shape[1])))); sq = sq[:d]
    q = np.round(sq[..., :3] * 4) / 4 * 0.9 + 0.05; m = ellipse_mask(sq.shape[0], sq.shape[1], sq.shape[1] / 2, sq.shape[0] / 2, sq.shape[1] * 0.46, sq.shape[0] * 0.46)
    pr = np.dstack([q, m * alpha]); out = img.copy()
    bx = int(w * cx - d / 2); by = int(h * cy - sq.shape[0] / 2)
    sub = out[max(0, by):by + sq.shape[0], max(0, bx):bx + d]
    pr = pr[:sub.shape[0], :sub.shape[1]]; aa = pr[..., 3:4] * (sub[..., 3:4] > 0.5)
    sub[..., :3] = sub[..., :3] * (1 - aa) + pr[..., :3] * aa; return out


_MURAL = {}


def portrait():
    """Painted head-and-shoulders of Sankara (re-uses part 1's cached S41 close-up painting)."""
    if "p" not in _MURAL: _MURAL["p"] = acting.Closeup("sankara", 1000, yaw=-0.45, expr="stern", seed=411, t0=0, t1=1, amp=0.0).img
    return _MURAL["p"]


def mural(h, alpha=0.92, fade=0.0):
    p = portrait(); s = h / p.shape[0]; im = cv2.resize(p, (int(p.shape[1] * s), h), interpolation=cv2.INTER_AREA)
    rgb = im[..., :3]; L = rgb.mean(2, keepdims=True); rgb = rgb * (1 - fade) + (L * 0.7 + 0.25) * fade
    tex = noise(im.shape[0], im.shape[1], 30, 11, 3)[..., None]; rgb = rgb * (0.86 + 0.18 * tex)
    a = im[..., 3] * alpha * (0.85 + 0.15 * tex[..., 0]); return np.dstack([np.clip(rgb, 0, 1), a])


# ------------------------------------------------------------------ map units (Aral grammar)
MAPS = {   # key: (w, h, lon0, lat0, ppd, seed, border bbox)
    "eurafr": (3400, 2200, -1.0, 30.0, 36, 31, (-30, -5, 35, 62)),
    "bf": (2800, 1900, -1.4, 12.0, 170, 41, (-9, 6, 5, 18)),
    "atl": (2700, 1600, -38.0, 24.0, 22, 51, (-100, -10, 25, 60)),
    "afr": (2400, 2000, 16.0, 3.0, 17, 61, (-26, -40, 60, 40)),
}
_MC = {}


def mapbase(key):
    if key not in _MC:
        w, h, lon0, lat0, ppd, seed, bb = MAPS[key]
        img, pj = AR.map_canvas(w, h, lon0, lat0, ppd, seed)
        ov = np.zeros((h, w), np.float32)
        for r in geo.all_rings(bb):
            if len(r) < 4: continue
            pts = np.stack(pj(r[:, 0], r[:, 1]), 1)
            if np.ptp(r[:, 0]) > 90: continue
            cv2.polylines(ov, [np.int32(pts * 4)], True, 1.0, 2 if ppd < 60 else 3, cv2.LINE_AA, shift=2)
        ov = cv2.GaussianBlur(ov, (0, 0), 0.6)[..., None] * 0.55
        img = img * (1 - ov) + hexc("#F4ECD8") * ov
        _MC[key] = (img.astype(np.float32), pj)
    return _MC[key]


_LOW = set()                 # ids of country-label images: secondary text, may be nudged or faded
_TXT_EXTRA = []              # per-frame text images that are not tx()-cached (unfolded tabs)
MAP_DECL = os.environ.get("KRZ_DECLUTTER", "1") == "1"
SAFE_M = 22


class MapUnit:
    """Map text de-clutter (user review: "text must not be over other elements ... no other element must appear over text").
    Every text image is deferred and composited last, so icons, routes and figures never cover text. Everything else that
    the unit draws (diff against the bare map) is an obstacle: country labels are nudged once per unit to the clearest
    offset (within 130 x 50 px of their geography) and fade where they would still touch an obstacle, a primary label or
    the frame edge. Primary labels (pins, stamps, titles, tabs) keep their authored place; any residual clash is printed
    as MAPCLASH by audit() so it can be fixed by hand."""
    def __init__(self, ms, draw, name=""):
        self.ms, self.draw, self.name = ms, draw, name; self.span = (ms.t0, ms.t1); self._plan = None

    def _capture(self, t):
        f = self.ms.base(t).copy(); b0 = f.copy(); items = []; seen = {}
        real = AR.over; _TXT_EXTRA.clear()
        def ov(dst, src, x, y, op=1.0):
            if dst is f and (id(src) in _TXT_IDS or any(src is e for e in _TXT_EXTRA)):
                k = seen.get(id(src), 0); seen[id(src)] = k + 1
                if op > 0.003: items.append(dict(img=src, x=float(x), y=float(y), op=float(op), key=(id(src), k), low=id(src) in _LOW))
                return dst
            return real(dst, src, x, y, op)
        AR.over = ov
        try: self.draw(f, t)
        finally: AR.over = real
        d = (np.abs(f - b0).max(2) > 0.07).astype(np.uint8)[::2, ::2]
        n, lb, st, _ = cv2.connectedComponentsWithStats(d)       # broad tints (a country fill) are not obstacles
        if n > 1:
            big = 1 + np.nonzero(st[1:, cv2.CC_STAT_AREA] > 0.06 * d.size)[0]
            if len(big): d[np.isin(lb, big)] = 0
        obs = cv2.dilate(d, np.ones((5, 5), np.uint8))[::2, ::2].astype(np.float32)
        return f, items, obs

    @staticmethod
    def _box(it, dx=0, dy=0):
        im = it["img"]; a = im[..., 3] > 0.25
        if "bb" not in it:
            ys, xs = np.nonzero(a); it["bb"] = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) if len(xs) else (0, 0, 1, 1)
        bx0, by0, bx1, by1 = it["bb"]; x, y = it["x"] + dx, it["y"] + dy
        return x + bx0, y + by0, x + bx1, y + by1

    @staticmethod
    def _ovl(ii, b):
        X0, Y0 = int(np.clip(b[0] / 4, 0, ii.shape[1] - 1)), int(np.clip(b[1] / 4, 0, ii.shape[0] - 1))
        X1, Y1 = int(np.clip(b[2] / 4, 0, ii.shape[1] - 1)), int(np.clip(b[3] / 4, 0, ii.shape[0] - 1))
        if X1 <= X0 or Y1 <= Y0: return 0.0
        return float(ii[Y1, X1] - ii[Y0, X1] - ii[Y1, X0] + ii[Y0, X0]) * 16 / max(1.0, (b[2] - b[0]) * (b[3] - b[1]))

    @staticmethod
    def _out(b):
        area = max(1.0, (b[2] - b[0]) * (b[3] - b[1]))
        iw = max(0, min(b[2], W - SAFE_M) - max(b[0], SAFE_M)); ih = max(0, min(b[3], H - SAFE_M) - max(b[1], SAFE_M))
        return 1 - iw * ih / area

    def _make_plan(self):
        a, b = self.span; ts = np.linspace(a + 0.2, b - 0.1, int(np.clip((b - a) / 0.5, 4, 28)))
        S = []
        for t in ts:
            _, items, obs = self._capture(float(t))
            S.append((items, np.pad(obs, ((1, 0), (1, 0))).cumsum(0).cumsum(1)))
        plan = {}
        DX, DY = np.arange(-130, 131, 13), np.arange(-50, 51, 10)
        lows = {it["key"] for items, _ in S for it in items if it["low"]}
        for key in sorted(lows):
            best = None
            for dy in DY:
                for dx in DX:
                    c = np.hypot(dx, dy) / 700.0; n = 0
                    for items, ii in S:
                        for it in items:
                            if it["key"] != key: continue
                            bb = self._box(it, dx, dy); w_ = it["op"]; n += 1
                            c += w_ * (4 * self._ovl(ii, bb) + 8 * self._out(bb))
                            for o in items:
                                if o is not it and (not o["low"] or o["key"] in plan):
                                    p = plan.get(o["key"], (0, 0)); ob = self._box(o, *p); ob = (ob[0] - 8, ob[1] - 8, ob[2] + 8, ob[3] + 8)
                                    ar = max(1.0, (bb[2] - bb[0]) * (bb[3] - bb[1]))
                                    c += w_ * 6 * max(0, min(bb[2], ob[2]) - max(bb[0], ob[0])) * max(0, min(bb[3], ob[3]) - max(bb[1], ob[1])) / ar
                    if best is None or c < best[0]: best = (c, float(dx), float(dy))
            plan[key] = best[1:]
        return plan

    def audit(self, step=0.25):
        """Print primary-label clashes (obstacle under text, text on text, clipped by the frame)."""
        a, b = self.span; out = []; names = {id(v): k[0] for k, v in _TX.items()}
        for t in np.arange(a + 0.3, b - 0.05, step):
            _, items, obs = self._capture(float(t)); ii = np.pad(obs, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
            for it in items:
                if it["low"] or it["op"] < 0.5: continue
                bb = self._box(it); o = self._ovl(ii, bb); e = self._out(bb)
                tt = [names.get(q["key"][0], "?") for q in items if q is not it and not q["low"] and q["op"] > 0.3 and
                      max(0, min(bb[2], self._box(q)[2]) - max(bb[0], self._box(q)[0])) * max(0, min(bb[3], self._box(q)[3]) - max(bb[1], self._box(q)[1])) > 40]
                if o > 0.06 or e > 0.01 or tt:
                    out.append((round(float(t), 2), names.get(it["key"][0], "tab"), round(o, 2), round(e, 2), tt))
        return out

    def frame(self, t):
        if not MAP_DECL:
            f = self.ms.base(t).copy(); self.draw(f, t); return np.clip(f, 0, 1)
        if self._plan is None: self._plan = self._make_plan()
        f, items, obs = self._capture(t); ii = np.pad(obs, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
        hi = [(lambda b: (b[0] - 8, b[1] - 8, b[2] + 8, b[3] + 8))(self._box(it)) for it in items if not it["low"]]
        for it in items:                                   # secondary first, primary last (on top of everything)
            if not it["low"]: continue
            dx, dy = self._plan.get(it["key"], (0.0, 0.0)); bb = self._box(it, dx, dy)
            ar = max(1.0, (bb[2] - bb[0]) * (bb[3] - bb[1]))
            clash = self._ovl(ii, bb) + max([0.0] + [max(0, min(bb[2], o[2]) - max(bb[0], o[0])) * max(0, min(bb[3], o[3]) - max(bb[1], o[1])) / ar for o in hi])
            a = it["op"] * float(np.clip(1 - (clash - 0.02) / 0.08, 0, 1)) * float(np.clip(1 - (self._out(bb) - 0.0) / 0.06, 0, 1))
            if a > 0.003: AR.over(f, it["img"], it["x"] + dx, it["y"] + dy, a)
        for it in items:
            if not it["low"]: AR.over(f, it["img"], it["x"], it["y"], it["op"])
        return np.clip(f, 0, 1)


_TX = {}
_TXT_IDS = set()


def tx(s, cap, col=None, font=None, track=0.0, squash=1.0):
    k = (s, cap, None if col is None else tuple(np.round(col, 3)), font, track, squash)
    if k not in _TX: _TX[k] = AR.text_rgba(s, cap, AR.WHITE if col is None else col, font or AR.FONT_B, track, squash); _TXT_IDS.add(id(_TX[k]))
    return _TX[k]


def country_label(f, ms, t, name, ll, t_on=None):
    lab = tx(name, 21, track=0.5); _LOW.add(id(lab)); x, y = ms.scr(*ll, t); AR.over(f, lab, x - lab.shape[1] / 2, y - lab.shape[0] / 2, 1.0 if t_on is None else AR.fade(t, t_on))


def stamp(f, t, s, t_on, t_off=None, cap=62):
    a = AR.fade(t, t_on, 0.21)
    if t_off is not None: a *= 1 - AR.fade(t, t_off, 10 / 24)
    if a > 0: AR.over(f, tx(s, cap, AR.CREAM, AR.FONT_D, squash=0.86), 0.06 * W, 0.80 * H, a)


def foot(f, t, s, t_on):
    AR.over(f, tx(s, 12, font=AR.FONT_R), 0.03 * W, 0.94 * H, AR.fade(t, t_on))


def icon_at(f, ic, x, y, a=1.0, anchor="center"):
    if anchor == "center": AR.over(f, ic, x - ic.shape[1] / 2, y - ic.shape[0] / 2, a)
    else: AR.over(f, ic, x - ic.shape[1] / 2, y - ic.shape[0], a)


def map_tab(f, rib, t, t_on, x, y):
    if t < t_on: return
    r = pt.unfold(rib, min(1.0, (t - t_on) * 4)); _TXT_EXTRA.append(r); AR.over(f, r, x, y)


def ring_border(f, ms, t, ring, t0, dur=0.8, col=None, lw=4):
    q = float(np.clip((t - t0) / dur, 0, 1))
    if q <= 0: return
    n = max(2, int(len(ring) * q)); pts = [ms.scr(*p, t) for p in ring[:n]]
    AR.dashes(f, pts, hexc("#5A3A14"), 16, 10, lw + 3); AR.dashes(f, pts, AR.AMBER if col is None else col, 16, 10, lw)


def bf_ring():
    return max(geo.country(854), key=len)


def inside(ring, n, seed, margin=0.15):
    rng = np.random.default_rng(seed); out = []; poly = np.float32(ring)
    x0, y0 = ring.min(0); x1, y1 = ring.max(0)
    while len(out) < n:
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if cv2.pointPolygonTest(poly, p, True) > margin: out.append(p)
    return out


_RIV = {}


def rivers(bbox):
    if "r" not in _RIV: _RIV["r"] = [np.array(r) for r in json.load(open(os.path.join(HERE, "geo", "rivers_wafrica.json")))]
    x0, y0, x1, y1 = bbox
    return [r for r in _RIV["r"] if r[:, 0].max() > x0 and r[:, 0].min() < x1 and r[:, 1].max() > y0 and r[:, 1].min() < y1]


def chain_links(f, pts, col, every=22, size=(11, 6)):
    acc = 0.0; k = 0
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = float(np.hypot(x1 - x0, y1 - y0)); ang = np.degrees(np.arctan2(y1 - y0, x1 - x0)); s = (every - acc) % every
        while s < L:
            x, y = x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L
            cv2.ellipse(f, (int(x), int(y)), size if k % 2 == 0 else (size[0], 2), ang, 0, 360, (0.1, 0.05, 0.04), 6, cv2.LINE_AA)
            cv2.ellipse(f, (int(x), int(y)), size if k % 2 == 0 else (size[0], 2), ang, 0, 360, tuple(float(v) for v in col), 3, cv2.LINE_AA)
            s += every; k += 1
        acc = (acc + L) % every


def medallion(d=66):
    p = portrait(); a = p[..., 3]; ys, xs = np.nonzero(a > 0.5); face = p[ys.min():ys.min() + int((ys.max() - ys.min()) * 0.6), xs.min():xs.max()]
    s = cv2.resize(face, (d, d)); m = ellipse_mask(d, d, d / 2, d / 2, d / 2 - 1, d / 2 - 1)
    return keyline(np.dstack([s[..., :3], m]), 3)
