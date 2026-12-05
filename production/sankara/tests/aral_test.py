"""Aral-style map test on the Sankara VO, 222.8-249.0 s (26.2 s), built from refs_study/aral/style_bible.md.

Grammar (bible §5-6): hard cuts between representations; satellite-photo map with a slow push + small rotation; pins that
pop -> pulse -> leader -> fade-in label (billboarded, fixed screen size); dashed route that grows behind a non-rotating
cutout vehicle; screen-locked cream year stamp; white sans labels with soft shadow; footnotes; photo plate with
natural-proportion human cutouts (light keyline, contact shadow).

  P0 222.8-225.2  photo: Sahel border country, "1974"
  M1 225.2-232.7  map: Upper Volta / Mali, border draws, Agacher pin (alarm pulse), truck returns to Ouagadougou
  M2 232.7-236.5  map: pull back, plane Ouagadougou -> Morocco, "Paratrooper training"
  P1 236.5-249.0  photo: training ground, Sankara + Compaore cutouts, title, name label

Usage: python3 aral_test.py OUT.mp4 [--stills t1,t2,.. OUT.png] [--prepaint]
"""
import os, sys, time, subprocess, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(HERE)
for p in (SK, os.path.join(SK, "geo"), os.path.join(SK, "..", "moriori"), os.path.join(SK, "..", "pilot")): sys.path.insert(0, p)
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import geo
from kit import W, H

T0, T1 = 222.8, 249.0
_W = None


def C(word, near):
    global _W
    if _W is None:
        import json; _W = [w for s in json.load(open(os.path.join(SK, "transcript_en_full.json"))) for w in s["words"]]
    c = [w["s"] for w in _W if word.lower() in w["w"].lower() and abs(w["s"] - near) < 4]
    return min(c, key=lambda s: abs(s - near)) if c else near


def ease(x): x = float(np.clip(x, 0, 1)); return x * x * (3 - 2 * x)


def hexf(h): h = h.lstrip("#"); return np.array([int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)], np.float32)


CREAM = hexf("#F8EDC8"); WHITE = hexf("#FFFFFF"); GOLD = hexf("#E0B771"); AMBER = hexf("#E8A84A"); CYAN = hexf("#B7E8E1")
ROUTE = hexf("#FDE5BB"); CRIMSON = hexf("#C8282A"); PALEGOLD = hexf("#E6CE96")
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FONT_R = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
FONT_D = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"


# ------------------------------------------------------------------ type (bible §2: sizes are cap heights at 1080p)
def text_rgba(s, cap_px, col, font=FONT_B, track=0.0, squash=1.0, shadow=True):
    size = int(round(cap_px / 0.727))                     # Inter cap height ~0.727 em
    f = ImageFont.truetype(font, size); pad = int(size * 0.6)
    widths = [f.getlength(ch) for ch in s]; tw = int(sum(widths) + track * size * max(0, len(s) - 1)) + 2 * pad
    im = Image.new("L", (tw, int(size * 1.4) + 2 * pad), 0); d = ImageDraw.Draw(im); x = pad
    for ch, w_ in zip(s, widths): d.text((x, pad), ch, font=f, fill=255); x += w_ + track * size
    a = np.asarray(im, np.float32) / 255
    if squash != 1.0: a = cv2.resize(a, (int(a.shape[1] * squash), a.shape[0]), interpolation=cv2.INTER_AREA)
    ys, xs = np.nonzero(a > 0.02); a = a[max(0, ys.min() - pad // 2):ys.max() + pad // 2, max(0, xs.min() - pad // 2):xs.max() + pad // 2]
    rgba = np.dstack([np.ones(a.shape + (3,), np.float32) * col, a])
    if shadow:                                            # soft dark shadow, offset down-right, no outline
        sh = cv2.GaussianBlur(a, (0, 0), max(1.5, cap_px * 0.08)) * 0.75; o = max(2, int(cap_px * 0.06))
        big = np.zeros((a.shape[0] + o + 6, a.shape[1] + o + 6, 4), np.float32)
        big[o:o + a.shape[0], o:o + a.shape[1], 3] = sh
        over(big, rgba, 0, 0); rgba = big
    return rgba


def over(dst, src, x, y, op=1.0):
    x, y = int(round(x)), int(round(y)); Hh, Ww = dst.shape[:2]; h, w = src.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(Ww, x + w), min(Hh, y + h)
    if x1 <= x0 or y1 <= y0: return dst
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; a = s[..., 3:4] * op; d = dst[y0:y1, x0:x1]
    if dst.shape[2] == 4:
        da = d[..., 3:4]; oa = a + da * (1 - a); d[..., :3] = (s[..., :3] * a + d[..., :3] * da * (1 - a)) / np.maximum(oa, 1e-6); d[..., 3:4] = oa
    else: d[...] = s[..., :3] * a + d * (1 - a)
    return dst


# ------------------------------------------------------------------ photo-real generation (cached), keyline cutouts
CACHE = os.environ.get("KRZ_PAINT_CACHE", os.path.expanduser("~/.cache/krz_paint"))
PHOTO = "documentary photograph, natural light, realistic, high detail, 35mm film, 1970s"
NEG = "painting, illustration, cartoon, drawing, text, letters, watermark, frame, border, logo"


def gen(prompt, w, h, seed, steps=4):
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, "ar_" + hashlib.md5(repr(("ar1", prompt, w, h, seed, steps)).encode()).hexdigest()[:16] + ".png")
    if not os.path.exists(fn):
        import torch, props
        out = props.t2i()(prompt + ", " + PHOTO, negative_prompt=NEG, width=w, height=h, num_inference_steps=steps, guidance_scale=1.5,
                          generator=torch.manual_seed(7000 + seed)).images[0]
        out.save(fn)
    return cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB).astype(np.float32) / 255


def grabcut_matte(im, iters=6):
    """SDXL studio backdrops are vignetted gradients, so a flat colour key fails. Fit a smooth (quadratic) background surface
    robustly to the pale pixels, key on the distance from it, then refine the edge with GrabCut."""
    h, w = im.shape[:2]; sm = cv2.resize(im, (w // 4, h // 4), interpolation=cv2.INTER_AREA); hs, ws = sm.shape[:2]
    yy, xx = np.mgrid[0:hs, 0:ws].astype(np.float32); yy /= hs; xx /= ws
    X = np.stack([np.ones_like(xx), xx, yy, xx * xx, yy * yy, xx * yy], -1).reshape(-1, 6); Y = sm.reshape(-1, 3)
    hsv = cv2.cvtColor((sm * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).reshape(-1, 3) / 255.0
    use = (hsv[:, 2] > 0.55) & (hsv[:, 1] < 0.45)
    for _ in range(3):
        coef, *_ = np.linalg.lstsq(X[use], Y[use], rcond=None); res = np.linalg.norm(Y - X @ coef, axis=1); use = use & (res < 0.08)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); yy /= h; xx /= w
    bgf = np.stack([np.ones_like(xx), xx, yy, xx * xx, yy * yy, xx * yy], -1) @ coef
    d = np.linalg.norm(im - bgf, axis=2); d = cv2.GaussianBlur(d, (0, 0), 1.2)
    m = np.full((h, w), cv2.GC_PR_BGD, np.uint8); m[d > 0.16] = cv2.GC_PR_FGD; m[d > 0.3] = cv2.GC_FGD; m[d < 0.06] = cv2.GC_BGD
    m[:4] = cv2.GC_BGD; m[:, :4] = cv2.GC_BGD; m[:, -4:] = cv2.GC_BGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut((np.clip(im, 0, 1) * 255).astype(np.uint8), m, None, bg, fg, iters, cv2.GC_INIT_WITH_MASK)
    a = ((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD)).astype(np.uint8)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a)
    if n > 1: a = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    cnts, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); a2 = np.zeros_like(a); cv2.drawContours(a2, cnts, -1, 1, -1)
    if h > w:                                                # standing figure: drop the studio floor beside the boots
        ys = np.nonzero(a2.any(1))[0]; yb = ys.max(); band = int(0.08 * (yb - ys.min()))
        ref = a2[yb - 2 * band:yb - band].max(0).astype(np.uint8)
        ref = cv2.dilate(ref[None, :], np.ones((1, 41), np.uint8))[0]
        a2[yb - band:] *= ref[None, :]
    return cv2.GaussianBlur(a2.astype(np.float32), (0, 0), 0.9)


def deinsignia(im):
    """Paint out national markings (saturated red/blue patches) so no real air force is implied."""
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    m = ((hsv[..., 1] > 90) & (hsv[..., 2] > 50)).astype(np.uint8) * 255; m = cv2.dilate(m, np.ones((7, 7), np.uint8))
    return cv2.inpaint((np.clip(im, 0, 1) * 255).astype(np.uint8), m, 7, cv2.INPAINT_TELEA).astype(np.float32) / 255


def cutout(prompt, height, seed, keyline=3, w=640, h=896, clean=0, full=", full figure", fix=None):
    """Photo-real object/person on a plain studio ground -> RGBA with a light cream keyline (bible §4, §9)."""
    im = gen(prompt + full + ", isolated on a plain light grey studio background", w, h, seed)
    if fix: im = fix(im)
    a = grabcut_matte(im)
    if clean: a = cv2.GaussianBlur(cv2.morphologyEx((a > 0.5).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (clean, clean))).astype(np.float32), (0, 0), 0.9)
    ys, xs = np.nonzero(a > 0.05); im, a = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1], a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = height / im.shape[0]; im = cv2.resize(im, (int(im.shape[1] * s), int(height)), interpolation=cv2.INTER_AREA); a = cv2.resize(a, (im.shape[1], im.shape[0]))
    p = keyline + 4; A = np.pad(a, p); I = np.pad(im, ((p, p), (p, p), (0, 0)))
    ring = cv2.dilate((A > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * keyline + 1, 2 * keyline + 1))).astype(np.float32)
    ring = cv2.GaussianBlur(ring, (0, 0), 0.7)
    out = np.dstack([np.ones(I.shape, np.float32) * hexf("#F4EEDC"), ring * 0.92]); over(out, np.dstack([I, A]), 0, 0); return out


def contact_shadow(w, h=40):
    m = np.zeros((h, w), np.float32); cv2.ellipse(m, (w // 2, h // 2), (w // 2 - 4, h // 2 - 6), 0, 0, 360, 1, -1); m = cv2.GaussianBlur(m, (0, 0), 8) * 0.55
    return np.dstack([np.zeros((h, w, 3), np.float32) + 0.08, m])


# ------------------------------------------------------------------ map base: Blue Marble colour x shaded-relief detail
def map_canvas(w, h, lon0, lat0, ppd, seed):
    pj = geo.Proj(w, h, lon0, lat0, ppd)
    col = geo.raster("bmng", pj); rel = geo.raster("shadedrelief", pj)
    L = rel.mean(2, keepdims=True); hp = L - cv2.GaussianBlur(L, (0, 0), 6)[..., None]
    img = np.clip(col * (1 + 1.6 * hp) + 0.04 * (L - 0.5), 0, 1)
    img = img ** 0.92                                        # moderate, natural contrast (bible §1)
    img = detail_pass(img, seed)
    return img.astype(np.float32), pj


def detail_pass(img, seed, strength=0.35):
    """Blue Marble is ~15 px/deg, so at map zoom it is soft. A low-strength SDXL img2img pass invents fine satellite-like
    texture; only its HIGH-PASS detail is added back, so real geography, colours and borders stay from NASA/Natural Earth."""
    h, w = img.shape[:2]; fn = os.path.join(CACHE, "ar_det_" + hashlib.md5(repr(("det1", h, w, seed, strength, float(img.mean()))).encode()).hexdigest()[:16] + ".png")
    if not os.path.exists(fn):
        import torch, paintchar
        sw = 1536; sh = int(round(sw * h / w / 8) * 8); small = cv2.resize(img, (sw, sh), interpolation=cv2.INTER_AREA)
        out = paintchar.pipe()("satellite photograph of the Sahel from orbit, arid laterite plains, dry riverbeds, wadis, sparse bush, dunes, "
                               "fine terrain detail, NASA Landsat true colour", image=Image.fromarray((np.clip(small, 0, 1) * 255).astype(np.uint8)),
                               negative_prompt="text, labels, roads, clouds, painting, map lines", strength=strength, num_inference_steps=4,
                               guidance_scale=0.0, generator=torch.manual_seed(9000 + seed)).images[0]
        out.save(fn)
    det = cv2.cvtColor(cv2.imread(fn), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    det = cv2.resize(det, (w, h), interpolation=cv2.INTER_CUBIC)
    L = det.mean(2, keepdims=True); hp = L - cv2.GaussianBlur(L, (0, 0), 5)[..., None]
    return np.clip(img * (1 + 1.3 * hp), 0, 1)


class MapShot:
    """Camera: world point (cx, cy) at screen centre, zoom s, rotation deg; eased between two keys (bible §5 slow push)."""
    def __init__(self, img, pj, t0, t1, k0, k1, ease_io=True):
        self.img, self.pj, self.t0, self.t1, self.k0, self.k1, self.e = img, pj, t0, t1, k0, k1, ease_io

    def cam(self, t):
        q = (t - self.t0) / (self.t1 - self.t0); q = ease(q) if self.e else float(np.clip(q, 0, 1))
        return tuple(a + (b - a) * q for a, b in zip(self.k0, self.k1))

    def M(self, t):
        cx, cy, s, r = self.cam(t); c, sn = np.cos(np.deg2rad(r)) * s, np.sin(np.deg2rad(r)) * s
        return np.array([[c, -sn, W / 2 - c * cx + sn * cy], [sn, c, H / 2 - sn * cx - c * cy]], np.float32)

    def base(self, t):
        return cv2.warpAffine(self.img, self.M(t), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def scr(self, lon, lat, t):
        x, y = self.pj(lon, lat); M = self.M(t); return M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2]


def pin(f, ms, t, t_on, lon, lat, label, dx, dy, dot=GOLD, lead=AMBER, pulse=GOLD, alarm=False, sub=None):
    """Bible §6 micro-sequence: dot pops (1-2 f) -> pulse ring 0.5 s -> leader draws (3 f) -> label fades in (4 f)."""
    if t < t_on: return
    x, y = ms.scr(lon, lat, t); u = t - t_on
    if u < 0.55:
        r = 10 + 46 * u / 0.55; pc = CRIMSON if alarm else pulse
        cv2.circle(f, (int(x), int(y)), int(r), tuple(float(v) for v in pc * 1.0), 3, cv2.LINE_AA)
    cv2.circle(f, (int(x), int(y)), 9, (0.1, 0.08, 0.06), -1, cv2.LINE_AA)
    cv2.circle(f, (int(x), int(y)), 7, tuple(float(v) for v in ((CRIMSON if alarm and u < 0.55 else dot))), -1, cv2.LINE_AA)
    ql = np.clip((u - 0.3) / 0.125, 0, 1)                   # leader: diagonal then short horizontal tail (billboard offset)
    if ql > 0:
        ex, ey = x + dx * ql, y + dy * ql
        cv2.line(f, (int(x), int(y)), (int(ex), int(ey)), tuple(float(v) for v in lead), 3, cv2.LINE_AA)
        if ql >= 1: cv2.line(f, (int(ex), int(ey)), (int(ex + np.sign(dx) * 60), int(ey)), tuple(float(v) for v in lead), 3, cv2.LINE_AA)
    qa = np.clip((u - 0.42) / 0.17, 0, 1)
    if qa > 0:
        lx = x + dx; lab = label
        ax = lx - lab.shape[1] if dx < 0 else lx
        over(f, lab, ax, y + dy - lab.shape[0] - 2, qa)
        if sub is not None: over(f, sub, (lx - sub.shape[1]) if dx < 0 else ax, y + dy + 6, qa)   # sub aligned to the leader side


def dashes(f, pts, col, dash=18, gap=12, lw=5):
    """Dash pattern in SCREEN px (bible §3: constant on screen at any zoom)."""
    acc = 0.0; per = dash + gap
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        L = float(np.hypot(x1 - x0, y1 - y0))
        if L < 1e-3: continue
        s = 0.0
        while s < L:
            ph = (acc + s) % per
            if ph < dash:
                e = min(L, s + (dash - ph)); a, b = s / L, e / L
                cv2.line(f, (int(x0 + (x1 - x0) * a), int(y0 + (y1 - y0) * a)), (int(x0 + (x1 - x0) * b), int(y0 + (y1 - y0) * b)), tuple(float(v) for v in col), lw, cv2.LINE_AA)
                s = e
            else: s += per - ph
        acc += L


def route_partial(ms, t, ll, q):
    """Screen polyline of a lon/lat route from its start to fraction q (the head stays at the vehicle)."""
    n = len(ll); k = q * (n - 1); i = int(np.floor(k)); pts = [ms.scr(*ll[j], t) for j in range(min(n, i + 1))]
    if i < n - 1:
        a, b = ll[i], ll[i + 1]; fr = k - i; pts.append(ms.scr(a[0] + (b[0] - a[0]) * fr, a[1] + (b[1] - a[1]) * fr, t))
    return pts


def arc_ll(a, b, n=40, bend=0.15):
    pts = []
    for q in np.linspace(0, 1, n):
        x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; nx, ny = -(b[1] - a[1]), (b[0] - a[0])
        pts.append((x + nx * bend * np.sin(np.pi * q), y + ny * bend * np.sin(np.pi * q)))
    return pts


# ------------------------------------------------------------------ places (Natural Earth borders; city coords from Wikipedia)
OUAGA = (-1.5197, 12.3714)
AGACHER = (-0.45, 14.85)        # schematic: northern Mali-Burkina border strip around the Beli river (position approximate, footnoted)
RABAT = (-6.8498, 34.0209)      # used only as the arrival point of the schematic route; on-screen label names the country, not a city


def shared_border(a_iso, b_iso):
    from scipy.spatial import cKDTree
    A = max(geo.country(a_iso), key=len); B = np.concatenate(geo.country(b_iso))
    d, _ = cKDTree(B).query(A); on = d < 0.02
    k = int(np.argmin(on)) if not on.all() else 0          # roll so the shared run is contiguous
    A, on = np.roll(A, -k, 0), np.roll(on, -k)
    return A[on]


def build():
    G = {}
    # ---- P0: Sahel border photo
    G["p0"] = gen("wide landscape of the dry Sahel in northern Upper Volta, flat red laterite plain, scattered acacia trees, dusty sky, "
                  "a distant army truck raising a dust trail", 1344, 768, 1)
    # ---- M1 map
    img, pj = map_canvas(2900, 1900, -1.6, 13.4, 150, 2)
    G["m1"] = MapShot(img, pj, 225.2, 232.7, (*pj(-1.6, 13.4), 1.0, 0.0), (*pj(-1.0, 13.6), 1.24, 4.0))
    G["border"] = shared_border(854, 466)
    G["agacher_route"] = arc_ll(AGACHER, OUAGA, 30, 0.12)
    # ---- M2 map
    img2, pj2 = map_canvas(2600, 1800, -4.2, 23.0, 40, 3)
    G["m2"] = MapShot(img2, pj2, 232.7, 236.5, (*pj2(-4.0, 22.5), 1.0, 0.0), (*pj2(-5.0, 25.5), 1.08, -3.0))
    G["plane_route"] = arc_ll(OUAGA, RABAT, 40, -0.12)
    # ---- icons (photo cutouts, light keyline, fixed screen size: bible §4)
    G["truck"] = cutout("military Land Rover jeep 1970s, olive drab, side view facing left", 170, 4, keyline=2, w=896, h=640, clean=17)
    G["plane"] = cutout("unmarked grey 1970s military transport propeller airplane, twin engines, no insignia, no markings, side view facing right, flying",
                        150, 42, keyline=2, w=1024, h=576, full="", fix=deinsignia)
    # ---- P1 photo plate + people
    G["p1"] = gen("eye-level photograph standing on a flat dusty military parade ground in Morocco, 1970s, low whitewashed barracks in the middle distance, "
                  "a parachute jump tower, dry brown hills on the horizon, a few parachutes descending far away in a clear sky, late afternoon light, "
                  "horizon in the middle of the frame, empty flat foreground", 1344, 768, 9)
    G["sank"] = cutout("full length studio photograph of a very slim young West African army officer, long narrow face, high cheekbones, thin pencil moustache, "
                       "red beret, khaki 1970s paratrooper fatigues, black boots, standing on the floor, feet visible, three-quarter view, calm smile", 600, 31, w=576, h=1024, full="")
    G["comp"] = cutout("full length studio photograph of a heavyset young West African man in his mid twenties, plump round face, chubby cheeks, broad nose, clean shaven, "
                       "bareheaded, no hat, short black hair, khaki 1970s army fatigues, black boots, standing on the floor, feet visible, three-quarter view, reserved watchful expression",
                       590, 23, w=576, h=1024, full="")
    # ---- type
    G["y1974"] = text_rgba("1974", 66, CREAM, FONT_D, squash=0.86)
    G["mali"] = text_rgba("MALI", 21, WHITE, track=0.5); G["uv"] = text_rgba("UPPER VOLTA", 21, WHITE, track=0.5)
    G["niger"] = text_rgba("NIGER", 21, WHITE, track=0.5); G["ghana"] = text_rgba("GHANA", 21, WHITE, track=0.5)
    G["agacher"] = text_rgba("Agacher Strip", 34, WHITE); G["agacher_s"] = text_rgba("Disputed border zone", 24, WHITE, FONT_R)
    G["ouaga"] = text_rgba("Ouagadougou", 30, WHITE); G["ouaga_s"] = text_rgba("Returns a minor national hero", 24, WHITE, FONT_R)
    G["ouaga2"] = text_rgba("Ouagadougou", 25, WHITE)
    G["morocco"] = text_rgba("MOROCCO", 21, WHITE, track=0.5); G["algeria"] = text_rgba("ALGERIA", 21, WHITE, track=0.5)
    G["mali2"] = text_rgba("MALI", 21, WHITE, track=0.5)
    G["para"] = text_rgba("Paratrooper training", 28, WHITE, FONT_R)
    G["fn1"] = text_rgba("Borders: Natural Earth 1:10m · Agacher position schematic · Imagery: NASA Blue Marble", 12, WHITE, FONT_R)
    G["fn2"] = text_rgba("Schematic route", 12, WHITE, FONT_R)
    G["fn3"] = text_rgba("Illustrative reconstruction", 12, WHITE, FONT_R)
    G["title"] = text_rgba("Morocco", 74, WHITE); G["title_s"] = text_rgba("Military training abroad", 28, WHITE, FONT_R)
    G["blaise"] = text_rgba("Blaise Compaoré", 45, WHITE); G["blaise_s"] = text_rgba("Quieter, more careful, more calculating", 25, PALEGOLD, FONT_R)
    G["thomas"] = text_rgba("Thomas Sankara", 34, WHITE)
    return G


# ------------------------------------------------------------------ frame
def photo_plate(img, t, t0, t1, push):
    q = ease((t - t0) / (t1 - t0)) if push[1] else (t - t0) / (t1 - t0)
    s = 1 + (push[0] - 1) * float(np.clip(q, 0, 1)); base = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
    M = np.array([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]], np.float32)
    return cv2.warpAffine(base, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), s


def fade(t, t_on, d=0.17): return float(np.clip((t - t_on) / d, 0, 1))


def frame(G, t):
    if t < 225.2:                                                       # P0
        f, _ = photo_plate(G["p0"], t, T0, 225.2, (1.058, True))
        over(f, G["y1974"], 0.06 * W, 0.80 * H, fade(t, C("1974", 223.56) - 0.05, 0.21))
        return f
    if t < 232.7:                                                       # M1
        ms = G["m1"]; f = ms.base(t).copy()
        for lab, ll, tt in ((G["mali"], (-3.0, 15.7), 225.5), (G["uv"], (-3.2, 11.4), 225.8), (G["niger"], (2.6, 14.6), 226.0), (G["ghana"], (-1.4, 9.9), 226.1)):
            x, y = ms.scr(*ll, t); over(f, lab, x - lab.shape[1] / 2, y, fade(t, tt))
        tb = C("border", 226.34) - 0.1; qb = float(np.clip((t - tb) / 0.8, 0, 1))       # border grows ~0.8 s (bible §3)
        if qb > 0:
            B = G["border"]; n = max(2, int(len(B) * qb)); pts = [ms.scr(*p, t) for p in B[:n]]
            dashes(f, pts, hexf("#6A4A1A"), 16, 10, 7); dashes(f, pts, AMBER, 16, 10, 4)
        pin(f, ms, t, C("war", 226.8), *AGACHER, G["agacher"], 120, -70, alarm=True, sub=G["agacher_s"])
        over(f, G["fn1"], 0.03 * W, 0.94 * H, fade(t, 225.55))
        tv0, tv1 = C("comes", 229.24) - 0.1, C("hero", 231.4) - 0.1                    # truck returns, route grows behind it
        if t >= tv0 - 0.3:
            q = ease((t - tv0) / (tv1 - tv0)); pts = route_partial(ms, t, G["agacher_route"], q)
            if len(pts) > 1: dashes(f, pts, ROUTE, 18, 12, 5)
            hx, hy = pts[-1]; tr = G["truck"]; over(f, tr, hx - tr.shape[1] * 0.92, hy - tr.shape[0] * 0.85, fade(t, tv0 - 0.3, 0.2))
        pin(f, ms, t, tv1, *OUAGA, G["ouaga"], 140, 70, sub=G["ouaga_s"])
        return f
    if t < 236.5:                                                       # M2
        ms = G["m2"]; f = ms.base(t).copy()
        for lab, ll in ((G["mali2"], (-2.5, 18.5)), (G["algeria"], (2.0, 27.5)), (G["morocco"], (-6.3, 31.2))):
            x, y = ms.scr(*ll, t); over(f, lab, x - lab.shape[1] / 2, y, fade(t, 232.75 if lab is not G["morocco"] else C("Morocco", 235.52) - 0.1))
        x, y = ms.scr(*OUAGA, t); cv2.circle(f, (int(x), int(y)), 9, (0.1, 0.08, 0.06), -1, cv2.LINE_AA); cv2.circle(f, (int(x), int(y)), 7, tuple(float(v) for v in GOLD), -1, cv2.LINE_AA)
        over(f, G["ouaga2"], x - G["ouaga2"].shape[1] / 2, y + 48)
        tv0, tv1 = 233.1, C("Morocco", 235.52) + 0.1
        q = ease((t - tv0) / (tv1 - tv0)); pts = route_partial(ms, t, G["plane_route"], q)
        if len(pts) > 1: dashes(f, pts, ROUTE, 18, 12, 5)
        hx, hy = pts[-1]; pl = G["plane"]; over(f, pl, hx - pl.shape[1] * 0.5, hy - pl.shape[0] * 0.6, fade(t, 232.75, 0.2))
        x, y = ms.scr(-6.0, 29.6, t); over(f, G["para"], x - G["para"].shape[1] / 2, y + 8, fade(t, C("training", 234.86) - 0.1))
        over(f, G["fn2"], 0.03 * W, 0.94 * H, fade(t, 232.95))
        return f
    # P1 photo + human cutouts (bible §8-9): fade in 8 f, legs fixed, small head/arm motion via neck warp
    f, s = photo_plate(G["p1"], t, 236.5, T1, (1.077, False))
    yb = 0.93 * H
    for key, xr, t_on, keys in (("sank", 0.42, C("meets", 236.82) - 0.2, [(236.5, 0), (238.0, 0), (238.4, 3), (246.3, 3), (246.8, -2)]),
                                ("comp", 0.62, C("another", 237.06) + 0.1, [(236.5, 0), (243.7, 0), (244.1, -3), (246.6, -3), (247.0, 2)])):
        a = fade(t, t_on, 8 / 24)
        if a <= 0: continue
        im = G[key]
        if "pu_" + key not in G: G["pu_" + key] = __import__("acting").Puppet(im, neck=0.17, amp=0.8, period=6.0, keys=keys, breathe=0.008)
        pu = G["pu_" + key]
        im2 = pu(im.copy(), t); hh, ww = im2.shape[:2]; sc = s
        r = cv2.resize(im2, (int(ww * sc), int(hh * sc)), interpolation=cv2.INTER_AREA)
        cx = W / 2 + (xr * W - W / 2) * s; by = H / 2 + (yb - H / 2) * s
        sh = contact_shadow(int(r.shape[1] * 0.9)); over(f, sh, cx - sh.shape[1] / 2, by - sh.shape[0] / 2 - 4, a)
        over(f, r, cx - r.shape[1] / 2, by - r.shape[0], a)
    over(f, G["title"], 0.08 * W, 0.40 * H, fade(t, 237.6)); over(f, G["title_s"], 0.08 * W + 4, 0.40 * H + G["title"].shape[0] + 6, fade(t, 238.9))
    tb = C("Blaise", 244.46) - 0.1
    if t >= tb:                                                         # name label near his head, billboard
        hx = W / 2 + (0.62 * W - W / 2) * s; hy = H / 2 + (yb - 585 - H / 2) * s
        lx = min(hx + 200, W - 50 - max(G["blaise"].shape[1], G["blaise_s"].shape[1]))
        over(f, G["blaise"], lx, hy + 20, fade(t, tb)); over(f, G["blaise_s"], lx + 2, hy + 26 + G["blaise"].shape[0], fade(t, tb + 0.6))
    over(f, G["fn3"], 0.83 * W, 0.94 * H, fade(t, 236.8))
    return f


# ------------------------------------------------------------------ render
GG = {}


def render_frame(i):
    t = T0 + i / 24.0; f = frame(GG, t)
    if t < T0 + 0.25: f = f * ((t - T0) / 0.25)
    if t > T1 - 0.5: f = f * max(0.0, (T1 - t) / 0.5)
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    out = sys.argv[1]; t_ = time.time(); GG.update(build()); print(f"built {time.time() - t_:.0f}s", flush=True)
    try:
        import paintchar, props; paintchar._P = None; props._T2I = None
    except Exception: pass
    import gc; gc.collect()
    if "--prepaint" in sys.argv: return
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; ims = []
        for t in ts:
            im = render_frame(int(round((t - T0) * 24))).copy(); cv2.putText(im, f"{t:.2f}s", (20, 60), 0, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (int(os.environ.get("SW", 640)), int(os.environ.get("SW", 640)) * 9 // 16), interpolation=cv2.INTER_AREA))
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[-1], cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)]), cv2.COLOR_RGB2BGR)); return
    N = int(round((T1 - T0) * 24)); tmp = out + ".v.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    import multiprocessing as mp
    with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
        for k, im in enumerate(pool.imap(render_frame, range(N), chunksize=4)):
            ff.stdin.write(im.tobytes())
            if k % 96 == 0: print(f"  frame {k}/{N}", flush=True)
    ff.stdin.close(); ff.wait()
    mix = os.path.join(SK, "..", "output", "sankara_audio", "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-ss", f"{T0}", "-t", f"{T1 - T0}", "-i", mix, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    os.remove(tmp); print("done", out, flush=True)


if __name__ == "__main__":
    main()
