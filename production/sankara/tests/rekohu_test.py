"""Rekohu-style test passage on the Sankara VO, 141.6-167.6 s (26 s), built from refs_study/rekohu/style_bible.md.

One continuous painted world, no cuts (bible 1.1, 1.3): village church -> parents (name tab, mother's hand on the boy's
shoulder) -> "priest" thought blooms -> pose swap, eyeline right -> pan finds the soldier dream -> foreground trunk wipe ->
granary with a notched log ladder -> the ladder GROWS out of the village (bible 1.4) carrying bowl / book / plane ->
camera tilts up through a cloud occluder into a painted ocean -> Madagascar blooms, pin tab "ANTSIRABE".

Usage:  python3 rekohu_test.py OUT.mp4 [--stills t1,t2,.. OUT.png] [--prepaint]
"""
import os, sys, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.dirname(HERE)
for p in (SK, os.path.join(SK, "..", "moriori"), os.path.join(SK, "..", "pilot"), os.path.join(SK, "geo")): sys.path.insert(0, p)
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator
import kit, pt, stage, shots_sk as K
from kit import W, H, hexc, wash, blur, ellipse_mask, warp, poly_mask, over, noise
from stage import Sprite as S, FX, Tab, Shot

T0, T1 = 141.6, 167.6
C = K.C
WW, HH = 5400, 3700           # world canvas (mid plane, scale 1)
YG = 3420                     # feet line of the village
SEA_H = 1700                  # top band = ocean seen from above ("abroad")


# ------------------------------------------------------------------ camera: one eased path, C1-continuous (bible 2.2-2.4)
def make_cam():
    # (t, cx, cy, zoom); repeated end values give ease-in / ease-out, PCHIP keeps it monotone (no overshoot) and smooth
    k = [(T0, 1050, 2930, 1.04), (T0 + 0.8, 1070, 2930, 1.04),          # drift on the parents (0.6-4 %W/s)
         (146.0, 1250, 2900, 1.02), (148.4, 1330, 2890, 1.0),            # drift up-right toward the priest bloom
         (149.6, 1600, 2900, 1.0), (151.4, 2450, 2930, 1.0),             # travel pan ~22 %W/s, eyeline-led
         (152.4, 2600, 2930, 1.0), (155.4, 2760, 2930, 1.0),             # near-hold drift on the dream
         (156.6, 3150, 2930, 1.0), (158.4, 4150, 2930, 1.0),             # transfer pan past the trunk (~30 %W/s)
         (159.2, 4300, 2920, 1.0), (160.4, 4380, 2780, 1.0),             # settle on the granary, tilt starts with the ladder
         (163.2, 4420, 1850, 1.0), (165.2, 4430, 1000, 1.0),             # tilt up through the cloud bank (~30 %H/s)
         (166.4, 4415, 800, 1.0), (T1, 4400, 760, 1.0)]                  # ease out over Madagascar, hold
    ts = np.array([a[0] for a in k]); vs = np.array([a[1:] for a in k], np.float64)
    f = PchipInterpolator(ts, vs, axis=0)
    return lambda t: tuple(float(v) for v in f(np.clip(t, T0, T1)))


# ------------------------------------------------------------------ painted world
def world():
    # village band: Sahel day sky -> warm haze at the right (the "poor colony" side), ground at YG
    vh = HH - SEA_H + 300
    left = K.sahel(WW, vh, 3101, stops=[(0, "#3E78B0"), (0.42, "#6E9CC8"), (0.62, "#A8C4D8"), (0.80, "#E8DCC0"), (1, "#F0DCA8")], y=YG - SEA_H + 300 - 40, clouds=6)
    right = K.sahel(WW, vh, 3101, stops=[(0, "#5A86B0"), (0.42, "#94A8B8"), (0.62, "#D2C4A8"), (0.80, "#ECD2A0"), (1, "#F2D49A")], y=YG - SEA_H + 300 - 40, clouds=6,
                    col=("#C89A58", "#9A6A38", "#E4B878"))
    m = np.clip((np.arange(WW, dtype=np.float32) - 2900) / 1400, 0, 1)[None, :, None]   # local wash advancing with the pan (bible 7.1)
    village = left * (1 - m) + right * m
    # ocean band: watercolour sea seen from above, Mozambique coast at the left edge (bible 5.1b)
    sea = np.dstack([pt.gradient_v(SEA_H + 300, WW, [(0, "#3C7EA6"), (1, "#7AB6CE")]), np.ones((SEA_H + 300, WW), np.float32)])
    pt.strokes(sea, np.ones(sea.shape[:2], np.float32), ["#4A8EB4", "#6AA8C6", "#3A76A0"], 3800, (60, 160), (4, 9), 0, 12, 0.25, 3102)
    xy = madagascar_xy()
    import geo                                                   # real coastlines: Natural Earth 1:10m (Madagascar itself blooms in later)
    land = np.zeros(sea.shape[:2], np.float32)
    for r in geo.all_rings((20, -40, 60, 10)):
        if len(r) < 30 or np.ptp(r[:, 0]) > 40 or (abs(r[:, 0].mean() - 46.7) < 3 and abs(r[:, 1].mean() + 19) < 5): continue
        land = np.maximum(land, poly_mask(land.shape[0], land.shape[1], [xy(*p) for p in r[::3]]))
    land = warp(land, 2, 30, 3103); sea = over(sea, wash(land, "#C8A468", 3103, var=0.15, edge=0.5, alpha=0.9))
    ln = np.clip(land - cv2.erode(land, np.ones((4, 4), np.uint8)), 0, 1); sea[..., :3] = sea[..., :3] * (1 - ln[..., None]) + hexc("#4A2E14") * ln[..., None]
    img = np.zeros((HH, WW, 4), np.float32)
    img[:SEA_H + 300] = sea
    village[:600, :, 3] *= np.linspace(0, 1, 600, dtype=np.float32)[:, None]      # soft seam, hidden by the cloud bank
    img[SEA_H - 300:] = over(img[SEA_H - 300:].copy(), village)
    return img[..., :3].copy(), xy


def madagascar_xy():
    # 50 px/deg (equirectangular, fine at this latitude span), Antsirabe (47.03 E, 19.87 S) lands at world (4750, 640)
    return lambda lo, la: (4750 + (lo - 47.03) * 50, 640 - (la + 19.87) * 50)


def clouds(w, h, seed):
    """Cloud bank used as a foreground occluder between the village sky and the sea (bible 1.2b)."""
    m = np.zeros((h, w), np.float32); rng = np.random.default_rng(seed)
    for _ in range(60):
        x, y, r = rng.uniform(0, w), rng.uniform(0.25 * h, 0.75 * h), rng.uniform(140, 380)
        m = np.maximum(m, ellipse_mask(h, w, x, y, r * 1.6, r * 0.7))
    m = warp(blur(m, 9), 40, 140, seed) * np.clip(1.6 - np.abs(np.linspace(-1, 1, h))[:, None] * 1.9, 0, 1)
    c = wash(np.clip(m, 0, 1), "#F6F0E4", seed, var=0.06, edge=0.2, gran=0.0)
    c = over(c, wash(np.clip(m - np.roll(m, -40, 0), 0, 1) * 0.6, "#C8BCB4", seed + 1, var=0.1, edge=0.0, alpha=0.5)); return c


def notched_ladder(h, seed):
    """Sahel notched-log ladder (a forked trunk with cut steps), drawn tall; the bottom 560 px is the granary ladder."""
    w = 220; img = np.zeros((h, w, 4), np.float32); ys = np.arange(h, dtype=np.float32)
    lean = (h - ys) * 0.0                                     # straight: the camera follows it vertically
    half = 34 + 14 * (ys / h)                                 # tapers toward the top
    pts = [(w / 2 - half[int(y)] + lean[int(y)], y) for y in range(0, h, 40)] + [(w / 2 + half[int(y)] + lean[int(y)], y) for y in range(h - 1, -1, -40)]
    m = poly_mask(h, w, pts); img = over(img, wash(m, "#8A5A32", seed, var=0.2, edge=0.4))
    pt.strokes(img, m, ["#6A4224", "#A06A3A", "#7A4E2A"], int(h / 6), (40, 120), (3, 6), 90, 6, 0.5, seed + 1)
    for y in range(90, h - 40, 150):                          # notches: dark cut + light step face
        hw = int(half[y]) + 4
        cv2.fillPoly(img, [np.array([[w // 2 - hw, y], [w // 2 + hw, y], [w // 2 + hw, y + 34]], np.int32)], (0.24, 0.14, 0.08, 1), cv2.LINE_AA)
        cv2.line(img, (w // 2 - hw, y), (w // 2 + hw, y), (0.85, 0.66, 0.42, 1), 5, cv2.LINE_AA)
    ln = np.clip(m - cv2.erode(m, np.ones((5, 5), np.uint8)), 0, 1); img[..., :3] = img[..., :3] * (1 - ln[..., None]) + hexc("#3A2414") * ln[..., None]
    return img


def grow_up_fx(t0, t1, keep):
    """Reveal a tall sprite from its foot upward (the ladder growing out of the granary ladder), dry-brush edge."""
    nz = {}
    def fx(rgba, t):
        h = rgba.shape[0]; q = float(np.clip((t - t0) / (t1 - t0), 0, 1)); q = q * q * (3 - 2 * q)
        if "n" not in nz or nz["n"].shape[0] != rgba.shape[1]: nz["n"] = noise(1, rgba.shape[1], 30, 7, 2)[0]
        top = h - (keep + (h - keep) * q)                     # rows above `top` hidden
        yy = np.arange(h, dtype=np.float32)[:, None]
        o = rgba.copy(); o[..., 3] *= np.clip((yy - top + 30 * nz["n"][None, :]) / 25, 0, 1); return o
    return fx


def fade_out_fx(t0, dur=0.8, seed=5):
    """Ink drains out of a vignette (thought dissolving), ragged."""
    nz = {}
    def fx(rgba, t):
        if t < t0: return rgba
        k = rgba.shape[:2]
        if k not in nz: nz[k] = noise(k[0], k[1], max(8, k[1] // 8), seed, 3)
        q = (t - t0) / dur; o = rgba.copy(); o[..., 3] *= np.clip((nz[k] - q * 1.3) / 0.15 + 1, 0, 1); return o
    return fx


# ------------------------------------------------------------------ the passage
def build():
    bg, xy = world()
    church = K.ISO("small mud-brick village church with a wooden cross on top, West Africa, front view", 600, 3201, 1.3)
    granary = K.ISO("West African clay granary with a conical straw roof on stilts", 560, 3202, 1.6)
    huts = K.ISO("cluster of small round mud huts with straw roofs, West African village", 420, 3203, 2.6)
    trunk = K.silh(K.P("dark silhouette of a thick baobab tree trunk, black", 1500, 3204, 0.7), "#1A100A")
    cassock = K.vignette_card(K.CH("thomas_priest", 400, view="front", arms=["down", "chest"], seed=3205), 440, 480, 3206)
    bowl = K.ISO("clay bowl full of steaming millet porridge", 210, 3207, 1.2)
    book = K.ISO("open school book with a pencil", 210, 3208, 1.3)
    plane = K.ISO("small propeller airplane 1960s, side view", 230, 3209, 2.0)

    fa = K.CH("father", 800, view="3qr", arms=["down", "chest"], seed=3210)
    mo = K.CH("mother", 760, view="3q", arms="down", seed=3211)
    kid = K.CH("thomas_child", 500, view="3q", arms="down", seed=3212, expr="neutral")
    kid_r = K.CH("thomas_child", 500, view="3qr", arms=["down", "chest"], seed=3213, expr="smile")   # pose swap: turns away, toward the dream
    dream = K.tint(K.CH("sankara_cadet", 980, view="front", arms=["down", "chest"], seed=3214), "#FFE6B8", 0.45)
    flag = K.flag_bwr(320, 210)

    # timings from the VO words
    t_par, t_cath, t_hope, t_priest = C("parents", 142.1), C("Catholics", 143.6), C("hope", 145.0), C("priest", 147.0)
    t_ideas, t_soldier = C("Thomas", 148.46), C("soldier", 151.74)
    t_lad, t_feed, t_edu, t_abr = C("ladders", 159.1), C("feeds", 161.42), C("educates", 162.52), C("sends", 163.66)
    t_chg = C("changes", 166.1)

    LX = 4520                                                    # ladder foot x
    lad = notched_ladder(1590, 3215)                             # top hides in the clouds
    import geo
    ant = xy(47.03, -19.87); mad = [xy(*p) for p in max(geo.country(450), key=len)[::2]]
    ml = np.zeros((1000, 700, 4), np.float32); x0, y0 = ant[0] - 350, ant[1] - 500
    ml = K.paint_poly(ml, [(x - x0, y - y0) for x, y in mad], "#D8B070", 3216, alpha=0.95, lw=4)
    # dashed route from the ladder top to Antsirabe, drawn on as the plane flies
    a = (LX + 60, YG - 1590 + 60); b = ant
    route_pts = [(a[0] + (b[0] - a[0]) * q + 220 * np.sin(np.pi * q), a[1] + (b[1] - a[1]) * q) for q in np.linspace(0, 1, 50)]
    rx0, ry0 = int(min(p[0] for p in route_pts)) - 40, int(min(p[1] for p in route_pts)) - 40      # small layer, not the whole world
    rx1, ry1 = int(max(p[0] for p in route_pts)) + 40, int(max(p[1] for p in route_pts)) + 40
    rpl = [(x - rx0, y - ry0) for x, y in route_pts]
    rl_s = K.route(np.zeros((ry1 - ry0, rx1 - rx0, 4), np.float32), rpl, "#7A1E1E", dash=28, lw=7)
    t_fly0, t_fly1 = t_abr + 0.5, t_chg - 0.1
    fly = [(t_fly0 + (t_fly1 - t_fly0) * q, x, y) for q, (x, y) in zip(np.linspace(0, 1, 11), route_pts[::5][:10] + [route_pts[-1]])]

    sp = [
        S(huts, 3900, YG - 60, p=0.92), S(huts, 5100, YG - 40, p=0.92, flip=True),
        S(church, 1700, YG - 30, p=0.94),
        S(granary, 4300, YG + 10),
        S(lad, LX, YG + 20, fx=grow_up_fx(t_lad - 0.2, t_lad + 2.6, 560)),       # metaphor grows out of the on-screen ladder (bible 1.4)
        K.A(fa, 700, YG + 40, amp=1.0, keys=[(T0, 0), (t_hope, 0), (t_hope + 0.5, -4)]),   # eyeline lifts toward the hoped-for future
        K.A(mo, 1180, YG + 40, amp=1.0, phase=1.0, keys=[(T0, 0), (t_hope + 0.2, 0), (t_hope + 0.7, -3)]),
        S(kid, 1035, YG + 30, p=0.999, swaps=[(t_ideas + 0.25, kid_r)]),     # just behind the mother: her hand rests on his shoulder               # single-frame pose swap (bible 6.2)
        S(cassock, 1520, 2640, anchor="center", t_in=t_priest - 0.9, intro="bloom", dur=1.1, fx=fade_out_fx(t_ideas + 0.4), seed=31),
        S(dream, 2720, YG + 30, t_in=t_soldier - 0.9, intro="bloom", dur=1.2, alpha=0.8, seed=32),
        S(flag, 3000, YG - 520, t_in=t_soldier - 0.3, intro="bloom", dur=0.8, sway=1.5, pivot=(0.0, 1.0), seed=33),
        S(bowl, LX + 40, 2692, t_in=t_feed - 0.1, intro="drop", dur=0.22, shadow=0.3),   # props land in ~5 f (bible 3.2)
        S(book, LX - 40, 2092, t_in=t_edu - 0.1, intro="drop", dur=0.22, shadow=0.3),
        S(plane, a[0], a[1], anchor="center", t_in=t_abr - 0.1, intro="pop", dur=0.25, path=[(t_abr, a[0], a[1])] + fly,
          rot=[(t_fly0, 0), (t_fly0 + 0.6, -20), (t_fly1, -8)], scale=[(t_fly0, 1.0), (t_fly1, 0.55)]),
        S(rl_s, (rx0 + rx1) / 2, (ry0 + ry1) / 2, anchor="center", fx=K.reveal_mask_fx(rpl, t_fly0, t_fly1)),
        S(ml, ant[0], ant[1], anchor="center", t_in=t_chg - 1.2, intro="bloom", dur=1.2, seed=34),          # Madagascar paints in
        S(clouds(WW + 2800, 1300, 3217), WW / 2 + 1300, 2000, anchor="center", p=1.25),                             # cloud occluder, faster than the plate
        S(trunk, 5250, 5100, p=1.6),                                                                   # foreground trunk wipe (bible 1.2b)
    ]
    labs = [
        Tab(kit.tab("JOSEPH & MARGUERITE SANKARA", "#B8367E", "#7A1E52", 50, 3220, sub="HIS PARENTS · DEVOUT CATHOLICS"), t_par + 0.1, 1000, YG - 200, t_out=t_priest + 0.3, world=True),
        Tab(kit.tab("UPPER VOLTA ARMY", "#E8862F", "#9E4A1C", 44, 3221), t_soldier + 0.3, 3000, YG - 330, t_out=t_soldier + 4.3, world=True),
        Tab(kit.tab("MADAGASCAR", "#B8367E", "#7A1E52", 52, 3222, sub="ANTSIRABE MILITARY ACADEMY · 1970"), t_chg + 0.1, ant[0] - 40, ant[1] + 120, world=True),
    ]
    fx = [FX("dust", seed=19, n=50, col="#F6EAD0", t0=155.6, t1=159.5)]
    return Shot(T0, T1, bg, make_cam(), sp, fx=fx, labels=labs, name="rekohu_test")


# ------------------------------------------------------------------ render
G = {}


def render_frame(i):
    t = T0 + i / 24.0; f = np.asarray(G["shot"].frame(t), np.float32)
    f = f * G["vig"]; pt.grain(f, i, 0.016)
    if t < T0 + 0.3: f *= (t - T0) / 0.3
    if t > T1 - 0.5: f *= max(0.0, (T1 - t) / 0.5)
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    out = sys.argv[1]; t_ = time.time(); G["shot"] = build(); print(f"built {time.time() - t_:.0f}s", flush=True)
    import render_sk; render_sk._free_pipe()
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["vig"] = (1 - 0.2 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None]
    if "--prepaint" in sys.argv: return
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; ims = []
        for t in ts:
            im = render_frame(int(round((t - T0) * 24))).copy(); cv2.putText(im, f"{t:.2f}s", (20, 60), 0, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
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
