"""Moriori — complete story renderer (1080p master in 20 s chunks, resumable), then 4K upscale.
Usage: python3 render_full.py OUT_DIR [--stills t1,t2,... OUT.png] [--chunks a:b]"""
import os, sys, time, subprocess, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render_m, kit, pt, shots, shots2
from kit import W, H, hexc, ease

END = 609.5
G = render_m.G; X = {}


def build():
    t0 = time.time(); render_m.build()
    SEQ, T = shots2.build_seq(); X["T"] = T
    C = shots2.cue
    # reprises of part-1 scenes (same characters), inserted in time order
    rep = [("AM_field", 387.9, ("field", lambda t: G["field"].frame(t, 387.9 - 1.0))), ("AN_young", 394.5, ("young", lambda t: G["young"].frame(t - 394.5 + 38.2))),
           ("AP_bowed", 408.3, ("bowed", lambda t: G["bowed"].frame(t, 408.3 - 1.0))), ("BB_ancestors", 585.4, ("elder", lambda t: G["elder"].frame(t - 585.4 + 51.5))),
           ("BC_end", 590.4, ("family", lambda t: G["family"].frame(min(t - 590.4 + 124.5, 124.5 + 14.0))))]
    seq = [(n, t, (lambda o: (lambda t: o.frame(t)))(obj), tr) for (n, t, obj, tr) in SEQ] + [(n, t, fn, "bleed") for (n, t, (_, fn)) in rep]
    seq.sort(key=lambda s: s[1]); X["seq"] = seq
    X["tabs"] = dict(awa=kit.tab("TE AWAPĀTIKI", "#E8862F", "#9E4A1C", 60, 71), end1=kit.title_layer(["PEACE IS", "NOT WEAKNESS"], [0.8, 1.0], "#F07A2A", 150, 20, 91))
    X["cue"] = dict(law=C("कानून", 171.05) - 0.6, musket=C("Musket", 280.9) - 0.3, end=C("कमजोरी", 600.3) - 1.2)
    print(f"built all in {time.time() - t0:.0f}s; {len(seq)} new scenes", flush=True)


def scene_at(t):
    if t < 127.6: return "part1", render_m.scene(t)[1]
    seq = X["seq"]; i = max(k for k, s in enumerate(seq) if s[1] <= t)
    name, st, fn, tr = seq[i]; f = np.asarray(fn(t), np.float32)[..., :3]
    if tr == "bleed" and t < st + 0.6:
        prev = np.asarray(render_m.scene(t)[1] if i == 0 else seq[i - 1][2](t), np.float32)[..., :3]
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
        tl = pt.reveal_letters(X["tabs"]["end1"][0], X["tabs"]["end1"][1], (t - c["end"]) * 24, 1.7, 3); kit.put(f, tl, 960 - tl.shape[1] / 2, 300)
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
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); build()
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; ims = []
        for t in ts:
            im = render_frame(int(round(t * 24))).copy(); cv2.putText(im, f"{t:.1f}s {scene_at(t)[0]}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[-1], cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)]), cv2.COLOR_RGB2BGR)); return
    N = int(END * 24); CH = 480; chunks = list(range(0, N, CH))
    if "--chunks" in sys.argv: a, b = map(int, sys.argv[sys.argv.index("--chunks") + 1].split(":")); chunks = chunks[a:b]
    import multiprocessing as mp
    with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
        for c0 in chunks:
            c1 = min(N, c0 + CH); fn = os.path.join(out, f"chunk_{c0:06d}.mp4")
            if os.path.exists(fn) and nframes(fn) == c1 - c0: continue
            t0 = time.time(); tmp = fn + ".part.mp4"
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                                   "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for im in pool.imap(render_frame, range(c0, c1), chunksize=4): ff.stdin.write(im.tobytes())
            ff.stdin.close(); ff.wait(); os.replace(tmp, fn); print(f"chunk {c0}-{c1} {time.time() - t0:.0f}s", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
