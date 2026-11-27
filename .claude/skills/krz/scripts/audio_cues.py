#!/usr/bin/env python3
"""Audio envelope + onset candidates on the video frame grid (cannot identify sounds; mark them unverified).
Usage: python3 -I audio_cues.py VIDEO OUT_PREFIX [--fps 24]
Writes OUT_PREFIX_env.csv (frame, rms_dbfs, low_db(<250Hz), mid_db(250-4k), high_db(>4k), flux)
and OUT_PREFIX_onsets.csv (frame, time_s, flux_z, rms_dbfs, band_rise) — peaks of spectral flux.
"""
import subprocess, sys, csv
import numpy as np

def main():
    v, pre = sys.argv[1], sys.argv[2]
    fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 24.0
    sr = 44100
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-map", "0:a:0", "-ac", "1", "-ar", str(sr),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop = int(round(sr / fps)); n = len(x) // hop; win = 2048
    freqs = np.fft.rfftfreq(win, 1 / sr); prev = None; rows = []
    lo, mid, hi = freqs < 250, (freqs >= 250) & (freqs < 4000), freqs >= 4000
    db = lambda e: 10 * np.log10(e + 1e-12)
    for i in range(n):
        seg = x[i * hop:i * hop + hop]
        c = i * hop + hop // 2; s = x[max(0, c - win // 2):c + win // 2]
        if len(s) < win: s = np.pad(s, (0, win - len(s)))
        S = np.abs(np.fft.rfft(s * np.hanning(win)))
        flux = 0.0 if prev is None else float(np.maximum(np.log1p(S) - np.log1p(prev), 0).sum())
        prev = S
        rows.append([i, round(db(np.mean(seg ** 2)), 2), round(db((S[lo] ** 2).sum()), 2),
                     round(db((S[mid] ** 2).sum()), 2), round(db((S[hi] ** 2).sum()), 2), round(flux, 2)])
    with open(pre + "_env.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["frame", "rms_dbfs", "low_db", "mid_db", "high_db", "flux"]); w.writerows(rows)
    fl = np.array([r[5] for r in rows]); z = (fl - np.median(fl)) / (np.median(np.abs(fl - np.median(fl))) * 1.4826 + 1e-6)
    ons = []
    for i in range(2, n - 2):
        if z[i] > 4 and z[i] == z[max(0, i - 6):i + 7].max():
            rise = max(("low", rows[i][2] - rows[i - 2][2]), ("mid", rows[i][3] - rows[i - 2][3]),
                       ("high", rows[i][4] - rows[i - 2][4]), key=lambda t: t[1])
            ons.append([i, round(i / fps, 3), round(float(z[i]), 1), rows[i][1], f"{rise[0]}+{rise[1]:.1f}dB"])
    with open(pre + "_onsets.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["frame", "time_s", "flux_z", "rms_dbfs", "band_rise"]); w.writerows(ons)
    print(pre, n, "frames", len(ons), "onsets")

if __name__ == "__main__":
    main()
