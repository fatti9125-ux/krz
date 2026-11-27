"""Master timeline + renderer for the krz pilot.
Usage: python3 render.py VO_DIR OUT.mp4 [--frames a:b] [--stills t1,t2,...] [--sheet sheet.png]
Scenes: P01 coast -> flax wipe -> P02 map -> P03 montage -> storm -> P04 portrait -> particle dissolve -> P05 finale."""
import sys, os, json, subprocess, time
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pt, cues as cuesmod
from pt import W, H
import scene_coast, scenes2

G = {}


def build(vo_dir):
    C = cuesmod.build(vo_dir); ev = C["events"]
    t0 = time.time()
    coast = scene_coast.Coast(); coast.TAB_AT = ev["tab_1846"]
    wipe = scenes2.FlaxWipe(); sw = wipe.switch_time(ev["wipe_start"], ev["wipe_end"])
    G.update(C=C, ev=ev, coast=coast, wipe=wipe, switch=sw, paper=scenes2.PaperSheet(ev), storm=scenes2.Storm(),
             portrait=scenes2.Portrait(), finale=scenes2.Finale(), dissolve=scenes2.Dissolve())
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["vig"] = (1 - 0.22 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None]
    G["paper_tex"] = pt.paper(H, W, 77, "#FFFFFF")
    print(f"built scenes in {time.time() - t0:.0f}s; wipe switch at {sw:.3f}s", flush=True)
    return C


def scene_of(t):
    ev = G["ev"]
    if t < G["switch"]: return "P01_coast"
    if t < ev["cut_portrait"]: return "P02_P03_paper"
    if t < ev["dissolve"][0]: return "P04_portrait"
    if t < ev["dissolve"][1]: return "P04_P05_dissolve"
    return "P05_finale"


def render_frame(i):
    t = i / 24.0; ev = G["ev"]; sc = scene_of(t)
    if sc == "P01_coast": f = G["coast"].frame(t)
    elif sc == "P02_P03_paper":
        f = G["paper"].frame(t); G["storm"].frame(f, t, ev)
    elif sc == "P04_portrait": f = G["portrait"].frame(t, ev)
    else:
        fin = G["finale"].frame(t, ev, ev["dissolve"][0])
        f = fin if sc == "P05_finale" else G["dissolve"].frame(G["portrait"].frame(t, ev), fin, t, *ev["dissolve"])
    if ev["wipe_start"] <= t <= ev["wipe_end"]: G["wipe"].frame(f, t, ev["wipe_start"], ev["wipe_end"])
    f = f * G["vig"] * (0.97 + 0.03 * G["paper_tex"])               # painted-paper tooth + soft vignette
    pt.grain(f, i, 0.018)
    a, b = ev["fade_out"]
    if t > a: f *= max(0.0, 1 - (t - a) / (b - a))
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    vo_dir, out = sys.argv[1], sys.argv[2]
    C = build(vo_dir); n = C["frames"]
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
        ims = []
        for t in ts:
            im = render_frame(int(round(t * 24))); cv2.putText(im, f"{t:.2f}s {scene_of(t)}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        rows = [np.hstack(ims[k:k + 3]) for k in range(0, len(ims), 3)]
        cv2.imwrite(out, cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR)); return
    a, b = 0, n
    if "--frames" in sys.argv: a, b = map(int, sys.argv[sys.argv.index("--frames") + 1].split(":"))
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    import multiprocessing as mp
    t0 = time.time()
    with mp.get_context("fork").Pool(int(os.environ.get("KRZ_WORKERS", "4"))) as pool:
        for k, im in enumerate(pool.imap(render_frame, range(a, b), chunksize=4)):
            ff.stdin.write(im.tobytes())
            if k % 120 == 0: print(f"frame {a + k}/{b} {time.time() - t0:.0f}s", flush=True)
    ff.stdin.close(); ff.wait(); print("done", out, f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
