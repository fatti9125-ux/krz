"""Moriori — complete story renderer (1080p master in 20 s chunks, resumable), then 4K upscale.
Usage: python3 render_full.py OUT_DIR [--stills t1,t2,... OUT.png] [--chunks a:b]"""
import os, sys, time, subprocess, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render_m, kit, pt, shots, shots2
from kit import W, H, hexc, ease

END = 609.5
G = render_m.G; X = {}


def _free_pipe():
    import gc, paintchar
    paintchar._P = None; gc.collect()


def build_index():
    SEQ, T = shots2.build_seq(); X["T"] = T; C = shots2.cue
    rep = [("AM_field", 387.9, lambda: shots.Field(False), lambda o, t: o.frame(t, 387.9 - 1.0)),
           ("AN_young", 394.5, lambda: shots.YoungMen(), lambda o, t: o.frame(t - 394.5 + 38.2)),
           ("AP_bowed", 408.3, lambda: shots.Field(True), lambda o, t: o.frame(t, 408.3 - 1.0)),
           ("BB_ancestors", 585.4, lambda: shots.Elder(), lambda o, t: o.frame(t - 585.4 + 51.5)),
           ("BC_end", 590.4, lambda: shots.Family(), lambda o, t: o.frame(min(t - 590.4 + 124.5, 124.5 + 14.0)))]
    seq = [(n, t, fac, (lambda o, t: o.frame(t)), tr) for (n, t, fac, tr) in SEQ] + [(n, t, fac, fr, "bleed") for (n, t, fac, fr) in rep]
    seq.sort(key=lambda s: s[1]); X["seq"] = seq; X["objs"] = {}
    X["tabs"] = dict(awa=kit.tab("TE AWAPĀTIKI", "#E8862F", "#9E4A1C", 60, 71), end1=kit.title_layer(["PEACE IS NOT WEAKNESS"], [1.0], "#F07A2A", 96, 14, 91))
    X["cue"] = dict(law=C("कानून", 171.05) - 0.6, musket=C("Musket", 280.9) - 0.3, end=C("कमजोरी", 600.3) - 1.2)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G.setdefault("vig", (1 - 0.2 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None])
    G.setdefault("tex", pt.paper(H, W, 77, "#FFFFFF")); G.setdefault("bleed", kit.noise(H, W, 160, 5, 4) * 0.8 + np.linspace(0, 0.2, W, dtype=np.float32)[None, :])


def idx_at(t):
    return max(k for k, s in enumerate(X["seq"]) if s[1] <= t) if t >= X["seq"][0][1] else -1


def ensure(t0, t1):
    """Build exactly the scenes needed for [t0, t1] (incl. the previous one for the bleed); drop the rest."""
    need = set(); a, b = idx_at(max(t0 - 0.7, 0)), idx_at(t1)
    for k in range(max(a, 0), b + 1): need.add(k)
    if a >= 0 and a - 1 >= 0 and X["seq"][a][1] > t0 - 0.7: need.add(a - 1)
    for k in list(X["objs"]):
        if k not in need: del X["objs"][k]
    import gc; gc.collect()
    for k in sorted(need):
        if k not in X["objs"]:
            t_ = time.time(); X["objs"][k] = X["seq"][k][2](); print(f"  built {X['seq'][k][0]} {time.time() - t_:.0f}s", flush=True)
    if t0 < 127.6 + 0.7 and "part1" not in G: render_m.build(); G["part1"] = True
    _free_pipe()


def fr(k, t):
    return np.asarray(X["seq"][k][3](X["objs"][k], t), np.float32)[..., :3]


def scene_at(t):
    if t < 127.6: return "part1", render_m.scene(t)[1]
    i = idx_at(t); name, st, fac, frm, tr = X["seq"][i]; f = fr(i, t)
    if tr == "bleed" and t < st + 0.6:
        prev = np.asarray(render_m.scene(t)[1], np.float32)[..., :3] if i == 0 else fr(i - 1, t)
        f = kit.bleed(prev, f, (t - st) / 0.6, G["bleed"])
    return name, f


def overlays(name, f, t):
    T = X["T"]; c = X["cue"]
    if name == "T_law" and t > c["law"]:
        tl = pt.reveal_letters(T["law_title"][0], T["law_title"][1], (t - c["law"]) * 24, 1.7, 3); kit.put(f, tl, 960 - tl.shape[1] / 2, 90)
    if name == "AD_musket" and t > c["musket"]:
        tl = pt.reveal_letters(T["musket_title"][0], T["musket_title"][1], (t - c["musket"]) * 24, 1.7, 3); kit.put(f, tl, 960 - tl.shape[1] / 2, 110)
    if name == "V_duel" and T["blood_t"] < t < T["blood_t"] + 2.5:
        a = np.clip((t - T["blood_t"]) * 4, 0, 1) * (1 - np.clip((t - T["blood_t"] - 1.6) * 1.2, 0, 1))
        L = kit.Layer(H, W); L.line([(1010, 470), (1040, 500), (1030, 540)], 6, "#B8202A", taper=(1, 1, 0.3)); kit.put(f, L.img, 0, 0, a)
    if name == "AA_shot" and t > T["tama_tab"][1]:
        kit.put(f, pt.unfold(T["tama_tab"][0], min(1, (t - T["tama_tab"][1]) * 4)), 1150, 260)
    if name == "AB_sick" and t > T["sick_fade"]:
        a = np.clip((t - T["sick_fade"]) / 2.5, 0, 0.55); f[:] = f * (1 - a) + np.array([0.62, 0.64, 0.66], np.float32) * a
    if name == "AM_field":
        tt = 388.3
        if t > tt: kit.put(f, pt.unfold(X["tabs"]["awa"], min(1, (t - tt) * 4)), 140, 110)
    if name == "BC_end" and t > c["end"]:
        tl = pt.reveal_letters(X["tabs"]["end1"][0], X["tabs"]["end1"][1], (t - c["end"]) * 24, 1.7, 3); kit.put(f, tl, 960 - tl.shape[1] / 2, 18)
    if name == "AZ_maui" and t > T["sig_t0"]:                  # pen writes a signature on the act
        p = float(np.clip((t - T["sig_t0"]) / 3.0, 0, 1)); xs = np.linspace(820, 820 + 560 * p, max(2, int(80 * p)))
        ys = 1000 + 18 * np.sin((xs - 820) / 22) * np.cos((xs - 820) / 57)
        L = kit.Layer(H, W); L.line(list(zip(xs, ys)), 4, "#1A1A3A", taper=(0.6, 1, 0.6)); kit.put(f, L.img, 0, 0)
        px, py = xs[-1], ys[-1]; P = kit.Layer(H, W); P.line([(px, py), (px + 90, py - 230)], 12, "#2A2A3A", taper=(0.3, 1, 1)); P.line([(px + 80, py - 205), (px + 98, py - 250)], 14, "#C8A040", taper=(1, 1, 1))
        kit.put(f, P.img, 0, 0)
    return f


def render_frame(i):
    t = i / 24.0; name, f = scene_at(t); f = overlays(name, np.array(f, np.float32), t)
    f = f * G["vig"] * (0.97 + 0.03 * G["tex"]); pt.grain(f, i, 0.018)
    if t > END - 1.0: f *= max(0.0, (END - t) / 1.0)
    if t < 0.25: f *= t / 0.25
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def nframes(p):
    try: return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or 0)
    except Exception: return 0


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); build_index()
    if "--prepaint" in sys.argv:                                # paint every cast member, one scene at a time (low memory)
        for k, s in enumerate(X["seq"]):
            t_ = time.time(); o = s[2](); del o; import gc; gc.collect(); print(f"prepaint {s[0]} {time.time() - t_:.0f}s", flush=True)
        return
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; ims = []
        for t in ts:
            ensure(t, t)
            im = render_frame(int(round(t * 24))).copy(); cv2.putText(im, f"{t:.1f}s {scene_at(t)[0]}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[-1], cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)]), cv2.COLOR_RGB2BGR)); return
    N = int(END * 24); CH = 480; chunks = list(range(0, N, CH))
    if "--chunks" in sys.argv: a, b = map(int, sys.argv[sys.argv.index("--chunks") + 1].split(":")); chunks = chunks[a:b]
    import multiprocessing as mp
    if True:
        for c0 in chunks:
            c1 = min(N, c0 + CH); fn = os.path.join(out, f"chunk_{c0:06d}.mp4")
            if os.path.exists(fn) and nframes(fn) == c1 - c0: continue
            ensure(c0 / 24.0, c1 / 24.0)
            t0 = time.time(); tmp = fn + ".part.mp4"
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                                   "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
                for im in pool.imap(render_frame, range(c0, c1), chunksize=4): ff.stdin.write(im.tobytes())
            ff.stdin.close(); ff.wait(); os.replace(tmp, fn); print(f"chunk {c0}-{c1} {time.time() - t0:.0f}s", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
