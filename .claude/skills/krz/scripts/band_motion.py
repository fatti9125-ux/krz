#!/usr/bin/env python3
"""Per-frame translation (dx,dy px/frame, native scale) of horizontal bands via phase correlation.
Separates camera pan from layer parallax: compare top (sky/far), mid, bottom (near) band velocities.
Usage: python3 -I band_motion.py VIDEO OUT.csv
Columns: frame, dx_all, dy_all, conf_all, dx_top, dx_mid, dx_bot, dy_top, dy_mid, dy_bot, conf_top, conf_mid, conf_bot
Positive dx = image content moved right (camera panned left). conf = peak strength (low = unreliable/fade).
"""
import subprocess, sys, json, csv
import numpy as np

def pc(a, b):
    A = np.fft.fft2(a); B = np.fft.fft2(b); R = A * np.conj(B); R /= np.abs(R) + 1e-6
    r = np.fft.ifft2(R).real; k = np.unravel_index(np.argmax(r), r.shape)
    dy, dx = [(v if v <= s // 2 else v - s) for v, s in zip(k, r.shape)]
    # subpixel parabola
    def sub(m1, c, p1):
        den = m1 - 2 * c + p1; return 0.0 if den == 0 else 0.5 * (m1 - p1) / den
    h, w = r.shape; c = r[k]
    sx = sub(r[k[0], (k[1] - 1) % w], c, r[k[0], (k[1] + 1) % w])
    sy = sub(r[(k[0] - 1) % h, k[1]], c, r[(k[0] + 1) % h, k[1]])
    return dx + sx, dy + sy, float(c)

def main():
    v, out = sys.argv[1], sys.argv[2]
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                   "stream=width,height", "-of", "json", v], capture_output=True, text=True).stdout)
    W, H = j["streams"][0]["width"], j["streams"][0]["height"]; w, h = W // 2, H // 2
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={w}:{h}", "-f", "rawvideo",
                          "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
    win = np.outer(np.hanning(h // 3), np.hanning(w)); winall = np.outer(np.hanning(h), np.hanning(w))
    prev = None; rows = []; i = 0
    while True:
        b = p.stdout.read(w * h)
        if len(b) < w * h: break
        g = np.frombuffer(b, np.uint8).reshape(h, w).astype(np.float32)
        if prev is None:
            rows.append([i] + [0] * 12)
        else:
            a = pc(g * winall, prev * winall); res = [i, a[0] * 2, a[1] * 2, a[2]]; bands = []
            for k in range(3):
                s = slice(k * (h // 3), (k + 1) * (h // 3))
                bands.append(pc(g[s] * win, prev[s] * win))
            res += [x[0] * 2 for x in bands] + [x[1] * 2 for x in bands] + [x[2] for x in bands]
            rows.append([round(x, 3) if isinstance(x, float) else x for x in res])
        prev = g; i += 1
    with open(out, "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["frame", "dx_all", "dy_all", "conf_all", "dx_top", "dx_mid", "dx_bot",
                                         "dy_top", "dy_mid", "dy_bot", "conf_top", "conf_mid", "conf_bot"])
        wr.writerows(rows)
    print(out, i)

if __name__ == "__main__":
    main()
