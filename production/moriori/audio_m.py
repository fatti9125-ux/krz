"""Audio for Moriori part 1: user's Hindi VO (unchanged timing) + synthesized music bed + ambience + light SFX, stems + mix.
Usage: python3 audio_m.py VO.mp3 OUT_DIR"""
import os, sys, wave, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import audio as A                       # pilot synth helpers: pad, pluck, noise, band, lp, reverb, place, db
from shots import cue
SR = A.SR; DUR = 129.0; VO_END = 127.6


def main():
    vo_path, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); N = int(DUR * SR)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vo_path, "-t", str(VO_END), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float32).copy(); v[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
    vo = np.zeros((N, 2), np.float32); A.place(vo, v, 0.0); vo *= A.db(-1) / (np.abs(vo).max() + 1e-9)
    mus = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32); sfx = np.zeros((N, 2), np.float32)
    # music sections (MIDI chords): somber D minor -> warm -> tense -> solemn -> title -> exploratory -> resolve
    secs = [(0.0, [(38, 50, 53, 57), (34, 50, 53, 58), (36, 48, 52, 55), (33, 48, 52, 57)], 4.0, False, 1.0),
            (17.2, [(43, 55, 59, 62), (40, 55, 59, 64), (45, 57, 60, 64), (41, 53, 57, 60)], 2.5, True, 1.0),
            (27.25, [(38, 50, 53, 57), (39, 51, 54, 58)], 1.85, False, 0.6),
            (43.65, [(38, 50, 53, 57), (41, 53, 57, 60), (36, 52, 55, 60), (33, 52, 57, 60)], 3.2, False, 0.8),
            (59.24, [(34, 46, 50, 53), (33, 45, 49, 52)], 3.0, False, 0.7),
            (65.28, [(38, 50, 57, 62), (34, 50, 58, 62), (41, 53, 57, 65), (36, 52, 55, 64)], 3.4, True, 1.0),
            (84.9, [(38, 50, 53, 57), (36, 48, 52, 55)], 3.0, False, 0.8),
            (93.4, [(43, 55, 59, 62), (45, 57, 61, 64), (47, 54, 59, 62), (43, 55, 59, 66)], 3.4, True, 1.0),
            (115.3, [(40, 52, 55, 59), (36, 52, 55, 60)], 3.0, False, 0.8),
            (124.5, [(43, 55, 59, 62), (38, 54, 57, 62)], 3.0, True, 1.0)]
    bounds = [s[0] for s in secs] + [DUR]
    for i, (t0, ch, cl, arp, br) in enumerate(secs):
        t = t0; k = 0
        while t < bounds[i + 1]:
            c = ch[k % len(ch)]; A.place(mus, A.pad(c, min(cl + 1.6, bounds[i + 1] - t + 1.6), i * 10 + k, br), t, 0.85)
            if arp:
                pat = [c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 24, c[3] + 12, c[1] + 24]
                for j, m in enumerate(pat):
                    tt = t + j * cl / len(pat)
                    if tt < bounds[i + 1]: A.place(mus, A.pluck(m) * 0.5, tt, 0.3)
            t += cl; k += 1
    for tt in np.arange(27.4, 34.6, 0.92):                     # tension drums
        n = int(0.9 * SR); x = np.arange(n) / SR; A.place(mus, (np.sin(2 * np.pi * (52 - 20 * x) * x) * np.exp(-x * 4.5)).astype(np.float32), tt, 0.5)
    for tt in np.arange(34.7, 43.5, 1.84):
        n = int(0.9 * SR); x = np.arange(n) / SR; A.place(mus, (np.sin(2 * np.pi * (48 - 18 * x) * x) * np.exp(-x * 4)).astype(np.float32), tt, 0.35)
    mus = A.reverb(mus, 2.6, 0.32)
    # ambience: wind + surf by scene
    tt = np.arange(N) / SR
    wind = A.band(A.noise(N, 13, "pink"), 300, 2200) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 2.3 + 1) ** 2)
    surf = A.lp(A.noise(N, 11, "brown"), 900) * (0.55 + 0.45 * np.sin(2 * np.pi * tt / 6.5) ** 2)
    gw = np.interp(tt, [0, 0.5, 17.0, 17.3, 43.6, 44.0, 59.0, 59.3, 115.2, 115.5, 120.8, 121.0], [0.6, 0.8, 0.8, 0, 0, 0.6, 0.6, 0, 0, 1.2, 1.2, 0])
    gs = np.interp(tt, [0, 0.5, 8, 8.6, 84.9, 85.2, 92.4, 93.0, 107.0, 107.5, 121.0, 121.2, 124.5, 125, DUR], [0.8, 1, 1, 0.3, 0.3, 0.8, 0.8, 0, 0, 1, 1, 0, 0, 0.8, 0.8])
    for c in (0, 1):
        amb[:, c] += np.roll(wind, 2000 * c) * gw * A.db(-19) + np.roll(surf, 2400 * c) * gs * A.db(-19)
    fire = A.band(A.noise(N, 17, "pink"), 800, 5000) * (np.random.default_rng(3).random(N) > 0.9996).astype(np.float32).cumsum() % 2
    gf = np.interp(tt, [27.3, 28.0, 34.5, 34.66, 34.7, 43.5, 43.65], [0, 1, 1, 0.6, 0.6, 0.6, 0])
    for c in (0, 1): amb[:, c] += A.lp(A.noise(N, 19 + c, "brown"), 400) * gf * A.db(-20)
    # light SFX placeholders (unverified conventions; subtle, editable)
    def flick(seed):
        n = int(0.09 * SR); return (A.band(A.noise(n, seed, "white"), 2500, 9000) * np.exp(-np.arange(n) / SR * 40)).astype(np.float32)
    def whoosh(d, lo=300, hi=4000, seed=20):
        n = int(d * SR); return (A.band(A.noise(n, seed, "pink"), lo, hi) * np.sin(np.linspace(0, np.pi, n)) ** 2).astype(np.float32)
    for i, t in enumerate([cue("1835", 1) + 0.08, cue("800", 94.7) + 0.2, cue("Chatham", 100.9), cue("रेको", 106.7), cue("मोरियोरी", 126.6)]):
        A.place(sfx, flick(40 + i), t, A.db(-22))
    for i, t in enumerate([7.9, 27.25, 56.3, 92.4, 107.0]): A.place(sfx, whoosh(1.0, seed=50 + i), t, A.db(-24))
    n = int(2.8 * SR); x = np.arange(n) / SR; A.place(sfx, A.lp(A.noise(n, 60, "brown"), 300) * np.exp(-x * 1.2) * np.minimum(1, x / 0.05), cue("मार", 33.8), A.db(-12))
    sfx = A.reverb(sfx, 1.6, 0.25, 9)
    # duck the bed under the VO (VO is near-continuous: -9 dB while speaking)
    env = np.abs(vo[:, 0]); k = int(0.25 * SR); env = np.convolve(env, np.ones(k) / k, "same"); act = (env > 0.01).astype(np.float32)
    g = np.convolve(np.where(act > 0, A.db(-9), 1.0).astype(np.float32), np.ones(int(0.3 * SR)) / int(0.3 * SR), "same")
    mus *= g[:, None] * A.db(-4); amb *= (0.55 + 0.45 * g)[:, None]
    fade = np.interp(tt, [0, 0.05, DUR - 1.2, DUR], [0, 1, 1, 0])[:, None]
    stems = {"vo": vo, "music": mus * fade, "ambience": amb * fade, "sfx": sfx * fade}
    mix = sum(stems.values()); pk = np.abs(mix).max(); s = A.db(-1) / pk
    for name, xx in list(stems.items()) + [("mix", mix)]:
        w = wave.open(os.path.join(out, f"{name}.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(xx * s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    r = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
    print("mix rms", r(mix * s), {k_: r(v_ * s) for k_, v_ in stems.items()})


if __name__ == "__main__":
    main()
