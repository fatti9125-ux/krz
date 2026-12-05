"""Audio for the krz pilot: separate stems (vo, music, ambience, sfx) + mix, all on the cues.json timeline.
Music and SFX are synthesized placeholders; VO is a scratch TTS. Usage: python3 audio.py VO_DIR OUT_DIR"""
import sys, os, json, wave
import numpy as np
from scipy import signal
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cues as cuesmod

SR = 48000


def db(x): return 10 ** (x / 20)


def note_hz(n):  # MIDI -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def env_ar(n, a, r):
    e = np.ones(n, np.float32); na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) ** 1.5 if na else 1
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e


def pad(notes, dur, seed, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros((n, 2), np.float32); rng = np.random.default_rng(seed)
    for m in notes:
        f0 = note_hz(m)
        for ch, det in ((0, -0.0018), (1, 0.0018)):
            for k in range(1, 9):
                amp = (1 / k ** 1.6) * (bright if k > 3 else 1)
                out[:, ch] += amp * np.sin(2 * np.pi * f0 * k * (1 + det) * t + rng.uniform(0, 6.28)).astype(np.float32)
    out *= env_ar(n, 1.4, 1.6)[:, None] * (1 + 0.08 * np.sin(2 * np.pi * 0.18 * t))[:, None]
    return out / (len(notes) * 2.2)


def pluck(m, dur=2.2, seed=0):
    n = int(dur * SR); t = np.arange(n) / SR; f0 = note_hz(m)
    x = sum(np.sin(2 * np.pi * f0 * k * t) * np.exp(-t * (2.2 + k * 1.3)) / k ** 1.2 for k in range(1, 7))
    x *= np.minimum(1, t / 0.004)
    return x.astype(np.float32) * 0.5


def noise(n, seed, color="pink"):
    w = np.random.default_rng(seed).normal(0, 1, n).astype(np.float32)
    if color == "brown": w = np.cumsum(w); w = signal.sosfilt(signal.butter(2, 20, "hp", fs=SR, output="sos"), w)
    elif color == "pink":
        b, a = [0.049922035, -0.095993537, 0.050612699, -0.004408786], [1, -2.494956002, 2.017265875, -0.522189400]
        w = signal.lfilter(b, a, w)
    return (w / (np.abs(w).max() + 1e-9)).astype(np.float32)


def band(x, lo, hi, order=2):
    return signal.sosfilt(signal.butter(order, [lo, hi], "bp", fs=SR, output="sos"), x).astype(np.float32)


def lp(x, f, order=2):
    return signal.sosfilt(signal.butter(order, f, "lp", fs=SR, output="sos"), x).astype(np.float32)


def reverb(x, secs=2.4, wet=0.28, seed=3):
    n = int(secs * SR); t = np.arange(n) / SR; rng = np.random.default_rng(seed)
    out = np.zeros_like(x)
    for ch in range(2):
        ir = rng.normal(0, 1, n).astype(np.float32) * np.exp(-t * 3.2); ir = lp(ir, 6000); ir /= np.sqrt((ir ** 2).sum())
        out[:, ch] = signal.fftconvolve(x[:, ch], ir)[:len(x)]
    return x * (1 - wet) + out * wet


def place(buf, clip, t0, gain=1.0):
    i = int(t0 * SR);
    if clip.ndim == 1: clip = np.repeat(clip[:, None], 2, 1)
    if i >= len(buf): return
    if i < 0: clip, i = clip[-i:], 0
    j = min(len(buf), i + len(clip)); buf[i:j] += clip[:j - i] * gain


def main():
    vo_dir, out_dir = sys.argv[1], sys.argv[2]; os.makedirs(out_dir, exist_ok=True)
    C = cuesmod.build(vo_dir); ev = C["events"]; D = C["duration_s"]; N = int(D * SR)
    vo = np.zeros((N, 2), np.float32); mus = np.zeros((N, 2), np.float32); amb = np.zeros((N, 2), np.float32); sfx = np.zeros((N, 2), np.float32)
    # ---- VO (scratch TTS), upsampled 16k -> 48k, high-passed, centred
    vo_active = np.zeros(N, np.float32)
    for l in C["vo"]:
        w = wave.open(os.path.join(vo_dir, l["id"] + ".wav")); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        x = signal.resample_poly(x, SR // 16000 * 1, 1) if w.getframerate() == 16000 else x
        x = signal.sosfilt(signal.butter(2, 90, "hp", fs=SR, output="sos"), x).astype(np.float32); x *= db(-4) / (np.abs(x).max() + 1e-9)
        place(vo, x, l["in_s"]); vo_active[int(l["in_s"] * SR):int(l["out_s"] * SR)] = 1
    # ---- music: chord sections follow the story (D major home, minor storm, resolve)
    sections = [(0.0, [(50, 57, 62, 66), (45, 57, 61, 64), (47, 54, 59, 62), (43, 55, 59, 62)], 3.9, True),
                (15.6, [(43, 55, 59, 62), (50, 57, 62, 66), (40, 55, 59, 64), (45, 57, 61, 64)], 3.8, True),
                (30.7, [(38, 50, 53, 57), (34, 50, 53, 58)], 2.6, False),
                (35.8, [(47, 54, 59, 62), (43, 55, 59, 62), (50, 57, 62, 66), (45, 57, 61, 64)], 2.25, False),
                (44.7, [(50, 57, 62, 66), (43, 55, 59, 67), (50, 57, 62, 69)], 3.2, True)]
    bounds = [s[0] for s in sections] + [D]
    for si, (t0, chords, clen, arps) in enumerate(sections):
        t = t0; k = 0
        while t < bounds[si + 1]:
            dur = min(clen + 1.6, bounds[si + 1] - t + 1.6); ch = chords[k % len(chords)]
            place(mus, pad(ch, dur, si * 10 + k, bright=0.6 if si == 2 else 1.0), t, 0.9)
            if arps:
                pat = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 24, ch[3] + 12, ch[1] + 24]
                for j, m in enumerate(pat):
                    tt = t + j * clen / len(pat)
                    if tt < bounds[si + 1]: place(mus, pluck(m) * 0.55, tt, 0.33)
            t += clen; k += 1
    # storm drums: low swells
    for tt in np.arange(ev["storm_erupt"][0], ev["cut_portrait"], 1.05):
        n = int(0.9 * SR); x = np.arange(n) / SR
        kick = (np.sin(2 * np.pi * (52 - 20 * x) * x) * np.exp(-x * 4.5)).astype(np.float32)
        place(mus, kick, tt, 0.55)
    mus = reverb(mus, 2.6, 0.32)
    # ---- ambience: surf on the coast and finale, wind in the storm
    surf = lp(noise(N, 11, "brown"), 900) + 0.35 * band(noise(N, 12, "pink"), 1500, 6000)
    tt = np.arange(N) / SR; swell = 0.55 + 0.45 * np.sin(2 * np.pi * tt / 6.5) ** 2
    gate = np.interp(tt, [0, 0.5, ev["wipe_end"] - 0.6, ev["wipe_end"], ev["dissolve"][0], ev["dissolve"][1], D - 0.6, D], [0, 1, 1, 0, 0, 0.7, 0.7, 0])
    amb[:, 0] += surf * swell * gate * db(-17); amb[:, 1] += np.roll(surf, 2400) * swell * gate * db(-17)
    wind = band(noise(N, 13, "pink"), 300, 2200) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 2.3 + 1) ** 2)
    g2 = np.interp(tt, [ev["storm_erupt"][0], ev["storm_erupt"][1], ev["cut_portrait"] - 0.3, ev["cut_portrait"]], [0, 1, 1, 0])
    amb[:, 0] += wind * g2 * db(-15); amb[:, 1] += np.roll(wind, 3000) * g2 * db(-15)
    # ---- SFX placeholders (unverified conventions; keep subtle and editable)
    def whoosh(d, lo=200, hi=3000, seed=20):
        n = int(d * SR); x = noise(n, seed, "pink"); e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return (band(x, lo, hi) * e).astype(np.float32)
    def flick(seed):
        n = int(0.09 * SR); return (band(noise(n, seed, "white"), 2500, 9000) * np.exp(-np.arange(n) / SR * 40)).astype(np.float32)
    def chime(m=86):
        n = int(2.5 * SR); x = np.arange(n) / SR
        return (sum(np.sin(2 * np.pi * note_hz(m) * h * x) * np.exp(-x * (1.6 + h)) / h for h in (1, 2.01, 3.03)) * 0.4).astype(np.float32)
    place(sfx, whoosh(ev["wipe_end"] - ev["wipe_start"]), ev["wipe_start"], db(-14))
    for i, k in enumerate(("map_sea_bloom", "tower_bloom", "ship_bloom")):
        place(sfx, whoosh(1.2, 400, 5000, 30 + i), ev[k][0], db(-26))
    for i, k in enumerate(("tab_1846", "flag_lantern_isle", "ribbon_whaling_road", "ribbon_elder_maren")):
        place(sfx, flick(40 + i), ev[k], db(-20))
    place(sfx, chime(86), ev["lantern_ignite"], db(-22)); place(sfx, chime(81), ev["heron_blink_1"] - 0.3, db(-30))
    n = int(2.8 * SR); x = np.arange(n) / SR
    thunder = lp(noise(n, 50, "brown"), 300) * np.exp(-x * 1.2) * np.minimum(1, x / 0.05)
    place(sfx, thunder, ev["storm_erupt"][1] + 2 / 24, db(-9))
    n = int((ev["dissolve"][1] - ev["dissolve"][0]) * SR); x = np.arange(n) / SR; rng = np.random.default_rng(60); sh = np.zeros(n, np.float32)
    for _ in range(140):
        i = rng.integers(0, n - 4000); f = rng.uniform(2500, 6000); L = 4000
        sh[i:i + L] += np.sin(2 * np.pi * f * np.arange(L) / SR) * np.exp(-np.arange(L) / SR * 60) * 0.3
    place(sfx, sh * np.sin(np.linspace(0, np.pi, n)), ev["dissolve"][0], db(-24))
    sfx = reverb(sfx, 1.6, 0.25, 9)
    # ---- duck the bed under VO (-8 dB, 150 ms attack / 400 ms release)
    g = np.where(vo_active > 0, db(-8), 1.0).astype(np.float32)
    k1 = int(0.15 * SR); k2 = int(0.4 * SR)
    g = np.minimum(np.convolve(g, np.ones(k1) / k1, "same"), np.convolve(g, np.ones(k2) / k2, "same"))
    mus *= g[:, None] * db(-3); amb *= (0.6 + 0.4 * g)[:, None]
    fade = np.interp(np.arange(N) / SR, [0, 0.05, D - 1.2, D], [0, 1, 1, 0])[:, None]
    stems = {"vo": vo, "music": mus * fade, "ambience": amb * fade, "sfx": sfx * fade}
    mix = sum(stems.values()); peak = np.abs(mix).max(); mix *= db(-1) / peak
    for name, x in list(stems.items()) + [("mix", mix)]:
        x = x * (db(-1) / peak if name != "mix" else 1)
        w = wave.open(os.path.join(out_dir, f"{name}.wav"), "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    print("mix peak dBFS", round(20 * np.log10(np.abs(mix).max()), 2), "rms", round(rms(mix), 1),
          {k: round(rms(v * db(-1) / peak), 1) for k, v in stems.items()})


if __name__ == "__main__":
    main()
