"""Moriori part 1 — master timeline + renderer.
Usage: python3 render_m.py OUT.mp4 [--frames a:b] | --stills t1,t2,... OUT.png"""
import os, sys, time, subprocess
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit, shots, pt
from kit import W, H
from shots import cue

DUR = 129.0
G = {}


def build():
    t0 = time.time()
    G.update(island=shots.Island(), field=shots.Field(False), paper=shots.PaperMontage(), threat=shots.Threat(), young=shots.YoungMen(),
             elder=shots.Elder(), bowed=shots.Field(True), nine=shots.NineOfTen(), title=shots.Title(), scale=shots.Scale(), twist=shots.Twist(),
             map=shots.Map(), voyage=shots.Voyage(), hard=shots.HardLand(), food=shots.Food(), family=shots.Family())
    G["bleed"] = kit.noise(H, W, 160, 5, 4) * 0.8 + np.linspace(0, 0.2, W, dtype=np.float32)[None, :]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    G["vig"] = (1 - 0.2 * np.clip((np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) - 0.55) / 0.9, 0, 1) ** 1.6)[..., None]
    G["tex"] = pt.paper(H, W, 77, "#FFFFFF")
    T = dict(field_in=7.9, paper=cue("कुछ", 17.4) - 0.2, threat=27.25, young=34.66, elder=43.65, bowed=56.3,
             nine=cue("कुछ", 59.6) - 0.35, title=65.28, scale=cue("क्यों", 79.8) - 0.6, twist=84.9, map_in=92.4,
             voy_in=107.0, hard=cue("यहाँ", 115.3), food=cue("मचलियों", 121.2) - 0.35, family=124.5)
    G["T"] = T
    print(f"built in {time.time() - t0:.0f}s", T, flush=True)


def scene(t):
    T = G["T"]
    if t < T["field_in"]: return "A_island", G["island"].frame(t)
    if t < T["field_in"] + 0.7:
        p = (t - T["field_in"]) / 0.7; return "A>B", kit.bleed(G["island"].frame(t), G["field"].frame(t, T["field_in"]), p, G["bleed"])
    if t < T["paper"]: return "B_field", G["field"].frame(t, T["field_in"])
    if t < T["threat"]: return "C_paper", G["paper"].frame(t)
    if t < T["young"]:
        under = G["paper"].frame(t) if t < T["threat"] + 1.5 else None
        return "D_threat", G["threat"].frame(t, under if under is not None else 0)
    if t < T["elder"]: return "E_young", G["young"].frame(t)
    if t < T["bowed"]: return "F_elder", G["elder"].frame(t)
    if t < T["bowed"] + 0.6:
        p = (t - T["bowed"]) / 0.6; return "F>G", kit.bleed(G["elder"].frame(t), G["bowed"].frame(t, T["bowed"] - 4), p, G["bleed"])
    if t < T["nine"]: return "G_bowed", G["bowed"].frame(t, T["bowed"] - 4)
    if t < T["title"]: return "H_nine", G["nine"].frame(t)
    if t < T["scale"]: return "I_title", G["title"].frame(t)
    if t < T["twist"]: return "J_scale", G["scale"].frame(t)
    if t < T["map_in"]: return "K_twist", G["twist"].frame(t)
    if t < T["map_in"] + 1.0:
        p = (t - T["map_in"]) / 1.0; return "K>L", kit.bleed(G["twist"].frame(t), G["map"].frame(t), p, G["bleed"])
    if t < T["voy_in"]: return "L_map", G["map"].frame(t)
    if t < T["voy_in"] + 0.7:
        p = (t - T["voy_in"]) / 0.7; return "L>M", kit.bleed(G["map"].frame(t), G["voyage"].frame(t), p, G["bleed"])
    if t < T["hard"]: return "M_voyage", G["voyage"].frame(t)
    if t < T["food"]: return "N_hard", G["hard"].frame(t)
    if t < T["family"]: return "O_food", G["food"].frame(t)
    return "P_family", G["family"].frame(t)


def render_frame(i):
    t = i / 24.0; name, f = scene(t)
    f = np.asarray(f, np.float32)[..., :3] * G["vig"] * (0.97 + 0.03 * G["tex"])
    pt.grain(f, i, 0.018)
    if t > DUR - 0.7: f *= max(0.0, (DUR - t) / 0.7)
    if t < 0.25: f *= t / 0.25
    return (np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    build()
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]; out = sys.argv[-1]; ims = []
        for t in ts:
            im = render_frame(int(round(t * 24))).copy(); cv2.putText(im, f"{t:.1f}s {scene(t)[0]}", (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 255, 0), 3)
            ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 3: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(out, cv2.cvtColor(np.vstack([np.hstack(ims[k:k + 3]) for k in range(0, len(ims), 3)]), cv2.COLOR_RGB2BGR)); return
    out = sys.argv[1]; n = int(DUR * 24); a, b = 0, n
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
