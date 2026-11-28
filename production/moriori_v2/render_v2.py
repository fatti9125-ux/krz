"""Moriori part 1 — v2 (painted plates, forward-moving forming scenes, no paper).
Usage: python3 render_v2.py PLATES_DIR OUT.mp4 [--frames a:b] | --stills t1,t2,.. OUT.png"""
import os, sys, time, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import anim
from anim import W, H, hexc, noise, ease, ease_io
import kit, pt, shots
from shots import cue

DUR = 129.0
G = {}
# (plate id, start s, camera (x0, x1, y0, y1, z0, z1), parallax, form seconds)
SHOTS = [
 ("p01_island", 0.0, (0.30, 0.62, 0.52, 0.48, 1.00, 1.06), (16, 3), 0.0),
 ("p02_coast", 5.6, (0.40, 0.58, 0.50, 0.50, 1.02, 1.10), (14, 4), 1.2),
 ("p03_crowd", cue("मैदान", 8.8) - 0.6, (0.25, 0.70, 0.52, 0.50, 1.00, 1.07), (18, 4), 1.2),
 ("p04_faces", cue("कबीले", 12.3) - 0.2, (0.42, 0.60, 0.50, 0.48, 1.02, 1.12), (16, 4), 1.0),
 ("p05_ship", cue("कुछ", 17.4) - 0.2, (0.45, 0.58, 0.48, 0.50, 1.00, 1.10), (14, 4), 1.2),
 ("p06_ashore", cue("सैकड़ों", 20.6) - 0.3, (0.38, 0.62, 0.50, 0.52, 1.02, 1.10), (16, 4), 1.0),
 ("p07_kindness", cue("खाना", 24.0) - 1.0, (0.55, 0.42, 0.50, 0.50, 1.02, 1.12), (16, 4), 1.0),
 ("p08_raid", 27.25, (0.20, 0.62, 0.52, 0.50, 1.00, 1.06), (18, 4), 1.4),
 ("p09_flee", 31.0, (0.40, 0.60, 0.50, 0.50, 1.02, 1.12), (16, 4), 0.9),
 ("p10_young", 34.66, (0.45, 0.55, 0.50, 0.46, 1.02, 1.14), (14, 4), 0.9),
 ("p11_stand", 39.5, (0.50, 0.50, 0.55, 0.45, 1.00, 1.12), (12, 6), 0.9),
 ("p12_elder_rise", 43.65, (0.45, 0.55, 0.55, 0.45, 1.00, 1.10), (14, 4), 1.0),
 ("p13_elder_close", cue("नहीं", 47.2) - 0.45, (0.50, 0.50, 0.50, 0.46, 1.00, 1.08), (8, 3), 0.9),
 ("p14_ancestors", cue("पुर्खों", 50.0) - 0.2, (0.42, 0.58, 0.50, 0.48, 1.00, 1.10), (14, 4), 1.4),
 ("p15_bowed", 56.4, (0.30, 0.66, 0.50, 0.50, 1.00, 1.06), (18, 4), 1.1),
 ("p16_empty", 59.24, (0.45, 0.55, 0.50, 0.50, 1.00, 1.10), (14, 4), 1.1),
 ("p17_title", 65.28, (0.18, 0.62, 0.50, 0.48, 1.00, 1.05), (20, 4), 1.2),
 ("p18_storm", cue("लेकिन", 75.8) - 0.3, (0.45, 0.58, 0.50, 0.50, 1.00, 1.10), (14, 4), 1.3),
 ("p19_scale", cue("क्यों", 79.8) - 0.6, (0.50, 0.50, 0.52, 0.48, 1.00, 1.12), (12, 4), 1.0),
 ("p20_night", 84.9, (0.40, 0.60, 0.50, 0.48, 1.00, 1.10), (16, 4), 1.1),
 ("MAP", 92.4, None, None, 1.0),
 ("p22_voyage", 107.0, (0.20, 0.62, 0.52, 0.50, 1.00, 1.06), (18, 4), 0.9),
 ("p23_rough", cue("आसान", 114.1) - 0.8, (0.45, 0.58, 0.50, 0.50, 1.00, 1.10), (16, 5), 1.0),
 ("p24_bleak", cue("यहाँ", 115.3) + 0.3, (0.25, 0.65, 0.50, 0.50, 1.00, 1.06), (18, 4), 1.0),
 ("p25_food", cue("मचलियों", 121.2) - 0.4, (0.42, 0.58, 0.50, 0.50, 1.00, 1.10), (16, 4), 0.9),
 ("p26_family", 124.5, (0.45, 0.55, 0.52, 0.48, 1.00, 1.08), (14, 4), 1.1),
]
FX = {"p01_island": ["mist"], "p02_coast": ["mist"], "p03_crowd": ["mist_l"], "p08_raid": ["embers"], "p09_flee": ["embers"], "p10_young": ["embers"],
      "p14_ancestors": ["mist", "ghost"], "p18_storm": ["eyes_who"], "p20_night": ["eyes_twist"], "p23_rough": ["rain"], "p24_bleak": ["rain"]}


class FullMap(shots.Map):
    """Map with the painted ocean full bleed (no paper)."""
    def __init__(self):
        super().__init__()
        h, w = self.h, self.w
        full = np.ones((h, w), np.float32)
        sea = kit.wash(full, "#4E9EC0", 43, var=0.15, edge=0.0, color2="#2A6E9E"); kit.strokes(sea, full, ["#78C0D4", "#3A88B4", "#A0D8E0", "#2A6A98"], 5000, (40, 160), (4, 9), 0, 6, 0.25, 44, batches=10)
        self._paper = sea; self.sea = np.zeros_like(sea)      # sea already full; no bloom-from-paper


def build(plates_dir):
    t0 = time.time(); cache = os.path.join(plates_dir, "cache"); os.makedirs(cache, exist_ok=True)
    G["plates"] = {}
    for i, (pid, st, cam, par, fd) in enumerate(SHOTS):
        if pid == "MAP": G["map"] = FullMap(); continue
        G["plates"][pid] = anim.Plate(os.path.join(plates_dir, pid + ".png"), cache, seed=i)
    G["field"] = noise(H, W, 70, 9, 3)
    G["mist"] = [kit.mist(H + 200, W + 400, 5 + k, "#E6EAEC", 0.5 - 0.15 * k) for k in range(2)]
    G["tab1835"] = kit.tab("DECEMBER 1835", "#E04A9C", "#7A3B9E", 60, 5)
    G["title"], G["letters"] = kit.title_layer(["MORIORI"], [1.0], "#F07A2A", 210, 30, 71)
    m, _ = pt.text_mask("9 / 10", pt.F_MARKER, 170, pad=30); G["nine"] = pt.paint_text(m, "#F2E6D0", 4, drips=8)
    G["tabMor"] = kit.tab("MORIORI", "#E8862F", "#9E4A1C", 70, 71)
    rng = np.random.default_rng(3); G["embers"] = rng.random((120, 4)); G["rain"] = rng.random((600, 3))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["vig"] = (1 - 0.22 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None]
    print(f"built in {time.time() - t0:.0f}s", flush=True)


def shot_index(t):
    k = 0
    for i, s in enumerate(SHOTS):
        if t >= s[1]: k = i
    return k


def render_shot(i, t):
    pid, st, cam, par, fd = SHOTS[i]; u = t - st
    if pid == "MAP":
        f = G["map"].frame(max(t, st)); o = np.clip(G["field"] * 0.6 + 0.2, 0, 1); return f, o
    nxt = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else DUR
    c = anim.cam_lin(cam[0], cam[1], cam[2], cam[3], cam[4], cam[5], dur=max(2.0, nxt - st), par=par)
    f, o = G["plates"][pid].frame(u, c)
    for fx in FX.get(pid, []):
        f = effect(fx, f, t, u)
    return f, o


def effect(fx, f, t, u):
    if fx in ("mist", "mist_l"):
        a = 1.0 if fx == "mist" else 0.6
        for k, m in enumerate(G["mist"]):
            mv = anim.cv2.warpAffine(m, np.float32([[1, 0, -((u * 24 * (1.2 + 0.8 * k)) % 380)], [0, 1, -60 * k]]), (W, H))
            f = f * (1 - mv[..., 3:4] * a) + mv[..., :3] * mv[..., 3:4] * a
    if fx == "embers":
        for x0, y0, v, ph in G["embers"]:
            y = (y0 * H - t * 24 * (1 + 2 * v)) % H; x = x0 * W + 30 * np.sin(t + ph * 6)
            cv2.circle(f, (int(x), int(y)), 2 + int(2 * v), (1, 0.7 + 0.2 * v, 0.3), -1, cv2.LINE_AA)
    if fx == "rain":
        for x0, y0, v in G["rain"]:
            y = (y0 * H + t * 24 * (32 + 20 * v)) % H; x = (x0 * W + t * 24 * 12) % W
            cv2.line(f, (int(x), int(y)), (int(x - 10), int(y - 36)), (0.85, 0.88, 0.92), 1, cv2.LINE_AA)
    if fx == "ghost":
        f = f * 0.94 + 0.06 * np.array([0.95, 0.92, 0.85], np.float32)
    if fx == "eyes_who" and t > cue("कौन", 78.5) - 0.3:
        op = np.clip((t - cue("कौन", 78.5) + 0.3) * 2, 0, 1)
        f = kit.eyes(np.dstack([f, np.ones((H, W), np.float32)]), [(820, 220), (1180, 220)], op, glow=op)[..., :3]
    if fx == "eyes_twist" and t > cue("मोड", 89.2) - 0.2:
        op = np.clip((t - cue("मोड", 89.2) + 0.2) * 2, 0, 1) * (1 - kit.blink(t, cue("मोड", 89.2) + 1.6, 2, 5, 2))
        f = kit.eyes(np.dstack([f, np.ones((H, W), np.float32)]), [(780, 230), (1140, 230)], op, glow=0.8 * op, iris="#7AA8E0")[..., :3]
    return f


def overlays(f, t):
    if 1.0 <= t < 5.6 + 1.2:
        kit.put(f, pt.unfold(G["tab1835"], min(1, (t - cue("1835", 1) - 0.08) * 4) if t > cue("1835", 1) + 0.08 else 0.0), 150, 110)
    t_n = cue("नौ", 62.25)
    if t_n - 0.3 < t < 65.4:                                   # 9 / 10: a plum wash darkens most of the frame, one figure stays lit
        p = np.clip((t - t_n + 0.3) / 0.8, 0, 1)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); spot = np.exp(-((xx - 1150) / 260) ** 2 - ((yy - 640) / 380) ** 2)
        a = (0.72 * p * (1 - spot))[..., None]; f[:] = f * (1 - a) + hexc("#2A1030") * a
        kit.put(f, G["nine"], 180, 130, np.clip((t - t_n - 0.6) * 2.5, 0, 1))
    tt = cue("मोरियोरी", 66.0) + 0.05
    if tt < t < cue("लेकिन", 75.8) + 1.4:
        tl = pt.reveal_letters(G["title"], G["letters"], (t - tt) * 24, 1.7, 3)
        fade = 1 - np.clip((t - cue("लेकिन", 75.8) - 0.3) / 1.0, 0, 1)
        kit.put(f, tl, 960 - tl.shape[1] / 2 - (t - tt) * 9, 90 - (t - tt) * 2, fade)
    tm = cue("मोरियोरी", 126.6)
    if t > tm: kit.put(f, pt.unfold(G["tabMor"], min(1, (t - tm) * 4)), 1100, 200)
    return f


def frame_at(t):
    i = shot_index(t); f, o = render_shot(i, t)
    pid, st, cam, par, fd = SHOTS[i]
    if fd > 0 and t < st + fd and i > 0:                        # previous scene keeps moving while the new one forms in
        prev, _ = render_shot(i - 1, t)
        f = anim.form(prev, f, o, (t - st) / fd, G["field"])
    return overlays(f, t)


def render_frame(i):
    t = i / 24.0; f = frame_at(t) * G["vig"]
    pt.grain(f, i, 0.016)
    if t > DUR - 0.7: f *= max(0.0, (DUR - t) / 0.7)
    if t < 0.3: f *= t / 0.3
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    pd = sys.argv[1]; build(pd)
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; out = sys.argv[-1]; ims = []
        for t in ts:
            im = render_frame(int(round(t * 24))).copy(); cv2.putText(im, f"{t:.1f}s {SHOTS[shot_index(t)][0]}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(out, cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 3]) for k in range(0, len(ims), 3)]), cv2.COLOR_RGB2BGR)); return
    out = sys.argv[2]; n = int(DUR * 24); a, b = 0, n
    if "--frames" in sys.argv: a, b = map(int, sys.argv[sys.argv.index("--frames") + 1].split(":"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    import multiprocessing as mp
    t0 = time.time()
    with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
        for k, im in enumerate(pool.imap(render_frame, range(a, b), chunksize=4)):
            ff.stdin.write(im.tobytes())
            if k % 240 == 0: print(f"frame {a + k}/{b} {time.time() - t0:.0f}s", flush=True)
    ff.stdin.close(); ff.wait(); print("done", out, f"{time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
