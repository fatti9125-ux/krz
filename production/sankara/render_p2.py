"""Sankara part 2 (5:01-10:12): 1080p master in 20 s chunks (resumable), house hybrid style (shots_p2).
Usage: python3 render_p2.py OUT_DIR [--prepaint [S01,S02]] [--stills t1,t2,... OUT.png] [--chunks a:b]"""
import os, sys, time, subprocess, gc
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "moriori")); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import kit, pt, stage, shots3, shots_p2 as shots_sk
from kit import W, H

T0 = shots_sk.T_START; END = shots_sk.END; G = {}; X = {}


def _free_pipe():
    import paintchar, props
    paintchar._P = None; props._T2I = None; gc.collect()


def occ():
    if "occ" not in G: G["occ"] = shots3.silh(shots3.P("dark silhouette of a thick baobab tree trunk, black", 1200, 9901, 0.7), "#140C08")
    return G["occ"]


def build_index():
    X["seq"] = list(shots_sk.SEQ); X["objs"] = {}
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["vig"] = (1 - 0.2 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None]
    G["tex"] = pt.paper(H, W, 77, "#FFFFFF")


def idx_at(t): return max([0] + [k for k, s in enumerate(X["seq"]) if s[1] <= t])


def ensure(t0, t1):
    need = set(range(idx_at(max(t0 - 1.2, T0)), idx_at(min(t1, END)) + 1))
    for k in list(X["objs"]):
        if k not in need: del X["objs"][k]
    gc.collect()
    for k in sorted(need):
        if k not in X["objs"]:
            t_ = time.time(); X["objs"][k] = X["seq"][k][2](); print(f"  built {X['seq'][k][0]} {time.time() - t_:.0f}s", flush=True)
            if hasattr(X["objs"][k], "span"): X["objs"][k].span = (X["seq"][k][1], X["seq"][k + 1][1] if k + 1 < len(X["seq"]) else END)
    occ(); _free_pipe()


def scene_at(t):
    i = idx_at(t); name, st, fac, tin = X["seq"][i]; f = np.asarray(X["objs"][i].frame(t), np.float32)[..., :3]
    kind, dur = tin[0], tin[1]
    if kind != "cut" and i > 0 and t < st + dur:
        prev = np.asarray(X["objs"][i - 1].frame(t), np.float32)[..., :3]
        f = stage.transition(kind, prev, f, (t - st) / dur, occ() if kind == "wipe" else None)
    return name, f


def render_frame(i):
    t = T0 + i / 24.0; name, f = scene_at(t); f = np.array(f, np.float32)
    f = f * G["vig"] * (0.97 + 0.03 * G["tex"]); pt.grain(f, i, 0.018)
    if t > END - 1.0: f *= max(0.0, (END - t) / 1.0)
    if t < T0 + 0.4: f *= (t - T0) / 0.4
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def nframes(p):
    try: return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip() or 0)
    except Exception: return 0


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); build_index()
    if "--prepaint" in sys.argv:
        k = sys.argv.index("--prepaint"); only = sys.argv[k + 1].split(",") if len(sys.argv) > k + 1 and not sys.argv[k + 1].startswith("-") else None
        occ()
        for nm, _, fac, _ in X["seq"]:
            if only and not any(nm.startswith(o) for o in only): continue
            t_ = time.time()
            try: o = fac(); del o; _free_pipe()
            except Exception as e:
                import traceback; traceback.print_exc(); print(f"prepaint {nm} FAILED {e!r}", flush=True); continue
            gc.collect(); print(f"prepaint {nm} {time.time() - t_:.0f}s", flush=True)
        return
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; ims = []
        for t in ts:
            ensure(t, t)
            im = render_frame(int(round((t - T0) * 24))).copy(); cv2.putText(im, f"{t:.1f}s {scene_at(t)[0]}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (int(os.environ.get("SW", 640)), int(os.environ.get("SW", 640)) * 9 // 16), interpolation=cv2.INTER_AREA))
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[-1], cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)]), cv2.COLOR_RGB2BGR)); return
    N = int((END - T0) * 24); CH = 480; chunks = list(range(0, N, CH))
    if "--chunks" in sys.argv: a, b = map(int, sys.argv[sys.argv.index("--chunks") + 1].split(":")); chunks = chunks[a:b]
    import multiprocessing as mp
    for c0 in chunks:
        c1 = min(N, c0 + CH); fn = os.path.join(out, f"chunk_{c0:06d}.mp4")
        if os.path.exists(fn) and nframes(fn) == c1 - c0: continue
        ensure(T0 + c0 / 24.0, T0 + c1 / 24.0)
        t0 = time.time(); tmp = fn + ".part.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
        with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
            for im in pool.imap(render_frame, range(c0, c1), chunksize=4): ff.stdin.write(im.tobytes())
        ff.stdin.close(); ff.wait(); os.replace(tmp, fn); print(f"chunk {c0}-{c1} {time.time() - t0:.0f}s", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
