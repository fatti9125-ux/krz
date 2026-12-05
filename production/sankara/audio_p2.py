"""Sankara part 2 audio (301.2-612.0 s of the VO): the user's English VO (unchanged, trimmed to the cut) + a chapter-following music bed + ambience, ducked under VO.
Stems + mix. Usage: python3 audio_p2.py VO.mp3 OUT_DIR"""
import os, sys, wave, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import audio as A
SR = A.SR; T0 = 301.2; DUR = float(os.environ.get("KRZ_END", 612.0)) - T0

DMIN = [(38, 50, 53, 57), (34, 50, 53, 58), (36, 48, 52, 55), (33, 48, 52, 57)]
WARM = [(43, 55, 59, 62), (40, 55, 59, 64), (45, 57, 60, 64), (41, 53, 57, 60)]
TENSE = [(38, 50, 53, 57), (39, 51, 54, 58)]
SOLEMN = [(38, 50, 53, 57), (41, 53, 57, 60), (36, 52, 55, 60), (33, 52, 57, 60)]
HOPE = [(43, 55, 59, 62), (38, 54, 57, 62), (40, 55, 59, 64), (45, 57, 61, 64)]
# section starts in film time (absolute VO seconds - T0), one mood per unit of shots_p2
_S = [(301.2, HOPE, 2.8, True, 0.9), (312.3, WARM, 2.4, True, 1.0), (315.0, DMIN, 3.0, False, 0.7), (319.6, TENSE, 2.4, False, 0.7),
      (327.15, TENSE, 1.8, False, 0.6), (340.65, TENSE, 1.6, False, 0.8), (349.45, HOPE, 2.8, True, 1.0), (357.3, SOLEMN, 3.4, False, 0.9),
      (363.85, WARM, 3.0, False, 0.8), (371.65, HOPE, 2.8, True, 1.0), (384.85, WARM, 2.2, True, 1.0), (415.55, WARM, 2.6, True, 0.9),
      (436.0, SOLEMN, 3.2, False, 0.9), (441.0, HOPE, 2.4, True, 1.0), (461.3, WARM, 2.6, True, 1.0), (480.55, HOPE, 2.4, True, 1.0),
      (488.45, SOLEMN, 3.2, False, 0.8), (502.0, WARM, 2.6, True, 0.9), (507.7, HOPE, 2.0, True, 1.0), (518.8, TENSE, 2.4, False, 0.7),
      (528.3, HOPE, 2.2, True, 1.0), (545.65, DMIN, 3.4, False, 0.7), (554.5, TENSE, 2.2, False, 0.6), (565.9, TENSE, 1.9, False, 0.7),
      (588.8, SOLEMN, 3.6, False, 0.8), (600.6, DMIN, 3.4, False, 0.6)]
SECS = [(a - T0, ch, cl, arp, br) for a, ch, cl, arp, br in _S]
DRUMS = [(332.6 - T0, 349.0 - T0, 0.75), (565.9 - T0, 588.0 - T0, 1.1), (606.2 - T0, 611.0 - T0, 1.4)]


def box(x, k):
    """Moving average, same length/centering as np.convolve(x, ones(k)/k, 'same'), in O(n)."""
    x = np.asarray(x, np.float64); c = np.concatenate([[0.0], np.cumsum(x)]); n = len(x)
    lo = np.clip(np.arange(n) - k // 2, 0, n); hi = np.clip(np.arange(n) - k // 2 + k, 0, n)
    return ((c[hi] - c[lo]) / k).astype(np.float32)


def main():
    vo_path, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True); N = int(DUR * SR)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0), "-t", str(DUR + 0.5), "-i", vo_path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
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
    # dry Sahel wind outdoors; low room tone indoors ("surf" stem reused as a brown-noise room/street rumble)
    # wind outdoors (painted exteriors), quiet room tone indoors / on maps; breakpoints in film time
    ex = [(301.2, 314.8, 0.6), (327.15, 329.3, 0.5), (349.45, 363.85, 0.8), (371.65, 391.0, 0.8), (408.6, 436.0, 0.8), (436.0, 448.6, 0.7),
          (461.3, 480.55, 0.9), (488.45, 502.0, 0.6), (507.7, 518.8, 0.7), (528.3, 541.0, 0.8), (545.65, 565.9, 0.7), (580.0, 588.8, 0.6), (600.6, 612.0, 0.7)]
    gw = np.zeros(N, np.float32)
    for a, b, v in ex:
        i0, i1 = int((a - T0) * SR), int((b - T0) * SR); gw[i0:i1] = v
    gw = box(gw, int(0.4 * SR)).astype(np.float32)
    gs = (0.25 + 0.35 * (1 - gw)).astype(np.float32)
    for c in (0, 1): amb[:, c] += np.roll(wind, 2000 * c) * gw * A.db(-19) + np.roll(surf, 2400 * c) * gs * A.db(-19)
    env = np.abs(vo[:, 0]); k = int(0.25 * SR); env = box(env, k); act = (env > 0.01).astype(np.float32)
    g = box(np.where(act > 0, A.db(-9), 1.0).astype(np.float32), int(0.3 * SR))
    mus *= g[:, None] * A.db(-4); amb *= (0.55 + 0.45 * g)[:, None]
    fade = np.interp(tt, [0, 0.4, DUR - 1.2, DUR], [0, 1, 1, 0])[:, None]
    stems = {"vo": vo, "music": mus * fade, "ambience": amb * fade}
    mix = sum(stems.values()); s = A.db(-1) / np.abs(mix).max()
    for name, xx in list(stems.items()) + [("mix", mix)]:
        w = wave.open(os.path.join(out, f"{name}.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(xx * s, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    r = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
    print("mix rms", r(mix * s), {k_: r(v_ * s) for k_, v_ in stems.items()})


if __name__ == "__main__":
    main()
