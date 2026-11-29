"""Full-story audio: user's Hindi VO (unchanged) + chapter-following music bed + ambience, ducked under VO. Stems + mix.
Usage: python3 audio_full.py VO.mp3 OUT_DIR"""
import os, sys, wave, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import audio as A
SR = A.SR; DUR = 609.5

# (start, chords, chord length s, arpeggio, brightness) — moods follow the chapters
DMIN = [(38, 50, 53, 57), (34, 50, 53, 58), (36, 48, 52, 55), (33, 48, 52, 57)]
WARM = [(43, 55, 59, 62), (40, 55, 59, 64), (45, 57, 60, 64), (41, 53, 57, 60)]
TENSE = [(38, 50, 53, 57), (39, 51, 54, 58)]
SOLEMN = [(38, 50, 53, 57), (41, 53, 57, 60), (36, 52, 55, 60), (33, 52, 57, 60)]
HOPE = [(43, 55, 59, 62), (38, 54, 57, 62), (40, 55, 59, 64), (45, 57, 61, 64)]
SECS = [(0.0, DMIN, 4.0, False, 1.0), (17.2, WARM, 2.5, True, 1.0), (27.25, TENSE, 1.85, False, 0.6), (43.65, SOLEMN, 3.2, False, 0.8),
        (59.24, TENSE, 3.0, False, 0.7), (65.28, SOLEMN, 3.4, True, 1.0), (84.9, DMIN, 3.0, False, 0.8), (93.4, WARM, 3.4, True, 1.0),
        (115.3, DMIN, 3.0, False, 0.8), (127.6, TENSE, 2.2, False, 0.6), (142.2, SOLEMN, 3.4, False, 0.9), (172.2, WARM, 2.6, True, 1.0),
        (207.6, DMIN, 3.2, False, 0.8), (213.2, WARM, 3.0, True, 0.9), (233.8, TENSE, 2.4, False, 0.6), (246.7, DMIN, 3.4, False, 0.7),
        (276.5, TENSE, 1.9, False, 0.6), (312.4, DMIN, 3.0, False, 0.7), (350.1, WARM, 3.0, False, 0.9), (371.5, TENSE, 2.4, False, 0.6),
        (387.9, SOLEMN, 3.2, False, 0.8), (416.8, DMIN, 3.6, False, 0.6), (477.4, DMIN, 3.6, False, 0.7), (501.2, HOPE, 3.2, True, 1.0),
        (565.4, SOLEMN, 3.4, False, 0.9), (590.4, HOPE, 3.4, True, 1.0)]
DRUMS = [(127.8, 142.0, 1.0), (276.6, 298.0, 0.92), (371.6, 387.8, 1.2), (416.9, 428.9, 1.1)]


def main():
    vo_path, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); N = int(DUR * SR)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vo_path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).copy()
    vo = np.zeros((N, 2), np.float32); A.place(vo, v[:N], 0.0); vo *= A.db(-1) / (np.abs(vo).max() + 1e-9)
    mus = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32)
    bounds = [s[0] for s in SECS] + [DUR]
    for i, (t0, ch, cl, arp, br) in enumerate(SECS):
        t = t0; k = 0
        while t < bounds[i + 1]:
            c = ch[k % len(ch)]; A.place(mus, A.pad(c, min(cl + 1.6, bounds[i + 1] - t + 1.6), i * 10 + k, br), t, 0.85)
            if arp:
                pat = [c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 24, c[3] + 12, c[1] + 24]
                for j, m in enumerate(pat):
                    tt = t + j * cl / len(pat)
                    if tt < bounds[i + 1]: A.place(mus, A.pluck(m) * 0.5, tt, 0.3)
            t += cl; k += 1
    for a, b, step in DRUMS:
        for tt in np.arange(a, b, step):
            n = int(0.9 * SR); x = np.arange(n) / SR; A.place(mus, (np.sin(2 * np.pi * (52 - 20 * x) * x) * np.exp(-x * 4.5)).astype(np.float32), tt, 0.45)
    mus = A.reverb(mus, 2.6, 0.32)
    tt = np.arange(N, dtype=np.float32) / SR
    wind = A.band(A.noise(N, 13, "pink"), 300, 2200) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 2.3 + 1) ** 2)
    surf = A.lp(A.noise(N, 11, "brown"), 900) * (0.55 + 0.45 * np.sin(2 * np.pi * tt / 6.5) ** 2)
    gw = np.interp(tt, [0, 17, 17.3, 43.6, 44, 59, 59.3, 115.2, 115.5, 121, 121.2, 276.5, 277, 298, 298.3, 335.3, 335.8, 350, 350.3, DUR], [0.8, 0.8, 0, 0, 0.6, 0.6, 0, 0, 1.2, 1.2, 0, 0, 1, 1, 0, 0, 1.2, 1.2, 0, 0])
    gs = np.interp(tt, [0, 8, 8.6, 84.9, 85.2, 92.4, 93, 107, 107.5, 121, 121.2, 207.6, 208, 233.8, 234, 320.3, 320.6, 371.5, 371.8, 514.6, 515, 537.5, 537.8, 590.4, 591, DUR],
                   [0.8, 0.8, 0.3, 0.3, 0.8, 0.8, 0, 0, 1, 1, 0, 0, 0.8, 0.8, 0, 0, 0.8, 0.8, 0, 0, 0.7, 0.7, 0, 0, 0.8, 0.8])
    for c in (0, 1): amb[:, c] += np.roll(wind, 2000 * c) * gw * A.db(-19) + np.roll(surf, 2400 * c) * gs * A.db(-19)
    env = np.abs(vo[:, 0]); k = int(0.25 * SR); env = np.convolve(env, np.ones(k) / k, "same"); act = (env > 0.01).astype(np.float32)
    g = np.convolve(np.where(act > 0, A.db(-9), 1.0).astype(np.float32), np.ones(int(0.3 * SR)) / int(0.3 * SR), "same")
    mus *= g[:, None] * A.db(-4); amb *= (0.55 + 0.45 * g)[:, None]
    fade = np.interp(tt, [0, 0.05, DUR - 1.5, DUR], [0, 1, 1, 0])[:, None]
    stems = {"vo": vo, "music": mus * fade, "ambience": amb * fade}
    mix = sum(stems.values()); s = A.db(-1) / np.abs(mix).max()
    for name, xx in list(stems.items()) + [("mix", mix)]:
        w = wave.open(os.path.join(out, f"{name}.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(xx * s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    r = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
    print("mix rms", r(mix * s), {k_: r(v_ * s) for k_, v_ in stems.items()})


if __name__ == "__main__":
    main()
