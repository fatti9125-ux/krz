#!/usr/bin/env python3
"""Per-frame metrics for a video: exact hash, global/region diffs, luma, hue stats.

Usage: python3 -I frame_metrics.py VIDEO OUT_DIR [--thumb 214x120]
Writes OUT_DIR/<stem>_metrics.csv (one row per decoded frame, display order)
and OUT_DIR/<stem>_thumbs.npy (uint8 [N,h,w,3]) for contact sheets/filmstrips.
"""
import hashlib, json, subprocess, sys, csv, pathlib
import numpy as np

def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                          "-show_entries", "stream=width,height:frame=pts_time",
                          "-of", "json", path], capture_output=True, text=True, check=True)
    j = json.loads(out.stdout)
    w, h = j["streams"][0]["width"], j["streams"][0]["height"]
    pts = [float(f["pts_time"]) for f in j["frames"]]
    return w, h, pts

def main():
    video, outdir = sys.argv[1], pathlib.Path(sys.argv[2])
    tw, th = 214, 120
    if "--thumb" in sys.argv:
        tw, th = map(int, sys.argv[sys.argv.index("--thumb") + 1].split("x"))
    outdir.mkdir(parents=True, exist_ok=True)
    w, h, pts = probe(video)
    stem = pathlib.Path(video).stem
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-map", "0:v:0", "-an",
                             "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                            stdout=subprocess.PIPE)
    size = w * h * 3
    prev = None; prevg = None; thumbs = []; rows = []
    gy, gx = 3, 3
    i = 0
    while True:
        buf = proc.stdout.read(size)
        if len(buf) < size:
            break
        f = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        g = (0.299 * f[..., 0] + 0.587 * f[..., 1] + 0.114 * f[..., 2]).astype(np.float32)
        md5 = hashlib.md5(buf).hexdigest()[:12]
        if prevg is None:
            d = 0.0; regs = [0.0] * (gy * gx); maxpix = 0; changed = 0.0; hist_d = 0.0
        else:
            ad = np.abs(g - prevg)
            d = float(ad.mean()); maxpix = int(ad.max()); changed = float((ad > 12).mean())
            regs = [float(ad[r * h // gy:(r + 1) * h // gy, c * w // gx:(c + 1) * w // gx].mean())
                    for r in range(gy) for c in range(gx)]
            h1 = np.histogram(g, 32, (0, 255))[0]; h0 = np.histogram(prevg, 32, (0, 255))[0]
            hist_d = float(np.abs(h1 - h0).sum() / (2 * g.size))
        rgb = f.reshape(-1, 3).mean(0)
        rows.append(dict(frame=i, pts=f"{pts[i]:.6f}" if i < len(pts) else "", md5=md5,
                         same_as_prev=int(prev is not None and md5 == prev),
                         mad=round(d, 3), maxpix=maxpix, changed_frac=round(changed, 4),
                         hist_diff=round(hist_d, 4), luma=round(float(g.mean()), 2),
                         r=round(float(rgb[0]), 1), g=round(float(rgb[1]), 1), b=round(float(rgb[2]), 1),
                         **{f"reg{k}": round(v, 2) for k, v in enumerate(regs)}))
        # thumbnail by area-average
        t = f[: (h // th) * th, : (w // tw) * tw].reshape(th, h // th, tw, w // tw, 3).mean((1, 3))
        thumbs.append(t.astype(np.uint8))
        prev, prevg = md5, g; i += 1
    proc.wait()
    with open(outdir / f"{stem}_metrics.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    np.save(outdir / f"{stem}_thumbs.npy", np.stack(thumbs))
    print(stem, "frames", i, "pts", len(pts))

if __name__ == "__main__":
    main()
