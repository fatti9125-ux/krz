"""Moriori v5 — complete story with one new composition per beat (shots3), 1080p master in 20 s chunks (resumable).
Usage: python3 render_v5.py OUT_DIR [--prepaint] [--stills t1,t2,... OUT.png] [--chunks a:b]"""
import os, sys, time, subprocess, gc
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render_m, kit, pt, shots3, stage
from kit import W, H

END = 609.5; P1 = 127.6
G = render_m.G; X = {}


def _free_pipe():
    import paintchar, props
    paintchar._P = None; props._T2I = None; gc.collect()


def build_index():
    X["seq"] = list(shots3.SEQ); X["objs"] = {}
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G.setdefault("vig", (1 - 0.2 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None])
    G.setdefault("tex", pt.paper(H, W, 77, "#FFFFFF")); G.setdefault("bleed", kit.noise(H, W, 160, 5, 4) * 0.8 + np.linspace(0, 0.2, W, dtype=np.float32)[None, :])


def idx_at(t):
    return max(k for k, s in enumerate(X["seq"]) if s[1] <= t) if t >= X["seq"][0][1] else -1


def ensure(t0, t1):
    need = set(); a, b = idx_at(max(t0 - 1.2, 0)), idx_at(t1)
    for k in range(max(a, 0), b + 1): need.add(k)
    for k in list(X["objs"]):
        if k not in need: del X["objs"][k]
    gc.collect()
    for k in sorted(need):
        if k not in X["objs"]:
            t_ = time.time(); X["objs"][k] = X["seq"][k][2](); print(f"  built {X['seq'][k][0]} {time.time() - t_:.0f}s", flush=True)
    if t0 < P1 + 1.2 and "part1" not in G:
        render_m.build(); G["part1"] = True
    if t0 < 60 and t1 > 55 and "accept" not in G: G["accept"] = shots3.p1_accept(56.3, G["T"]["nine"])
    if "occ" not in G: G["occ"] = shots3.P("dark silhouette of a large rock and tree trunk, black", 1200, 901, 0.7)   # wipe occluder: paint before forking
    _free_pipe()


def part1(t):
    T = G["T"]
    if T["bowed"] <= t < T["nine"]:
        f = G["accept"].frame(t)
        if t < T["bowed"] + 0.6: f = kit.bleed(np.asarray(G["elder"].frame(t), np.float32)[..., :3], f, (t - T["bowed"]) / 0.6, G["bleed"])
        return f
    return np.asarray(render_m.scene(t)[1], np.float32)[..., :3]


def scene_at(t):
    if t < P1: return "part1", part1(t)
    i = idx_at(t); name, st, fac, tin = X["seq"][i]; f = np.asarray(X["objs"][i].frame(t), np.float32)[..., :3]
    kind, dur = tin[0], tin[1]
    if kind != "cut" and t < st + dur:
        prev = part1(t) if i == 0 else np.asarray(X["objs"][i - 1].frame(t), np.float32)[..., :3]
        extra = None
        if kind == "wipe":
            if "occ" not in G: G["occ"] = shots3.P("dark silhouette of a large rock and tree trunk, black", 1200, 901, 0.7)
            extra = shots3.silh(G["occ"], "#120C0C")
        f = stage.transition(kind, prev, f, (t - st) / dur, extra)
    return name, f


def render_frame(i):
    t = i / 24.0; name, f = scene_at(t); f = np.array(f, np.float32)
    f = f * G["vig"] * (0.97 + 0.03 * G["tex"]); pt.grain(f, i, 0.018)
    if t > END - 1.0: f *= max(0.0, (END - t) / 1.0)
    if t < 0.25: f *= t / 0.25
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def nframes(p):
    try: return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or 0)
    except Exception: return 0


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); build_index()
    if "--prepaint" in sys.argv:
        only = sys.argv[sys.argv.index("--prepaint") + 1].split(",") if len(sys.argv) > sys.argv.index("--prepaint") + 1 and not sys.argv[sys.argv.index("--prepaint") + 1].startswith("-") else None
        G["T"] = dict(nine=59.3)
        jobs = [("P1_accept", lambda: shots3.p1_accept())] + [(s[0], s[2]) for s in X["seq"]]
        for nm, fac in jobs:
            if only and not any(nm.startswith(o) for o in only): continue
            t_ = time.time()
            try: o = fac(); del o
            except Exception as e: print(f"prepaint {nm} FAILED {e!r}", flush=True); continue
            gc.collect(); print(f"prepaint {nm} {time.time() - t_:.0f}s", flush=True)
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
