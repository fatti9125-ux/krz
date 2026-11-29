"""Painted sets for the v5 shots (procedural, same watercolour/gouache language as v1): coasts, fields, interiors,
ink fields, globe, desk, parchment maps. All return RGBA world canvases (h, w)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import kit, pt, shots
from kit import W, H, hexc, noise, blur, wash, strokes, poly_mask, ellipse_mask, warp, over
from toon import Layer, shape, ell


def coast(w, h, stops, seed, sea=None, lands=(), sun=None, moon=None, stars=0, clouds=8, cloud_col="#E8E2DC", under="#8C8AA6", band=(0.04, 0.45)):
    img = kit.sky(h, w, stops, seed, clouds=clouds, cloud_col=cloud_col, under=under, band=band)
    rng = np.random.default_rng(seed)
    for _ in range(stars):
        x, y = rng.uniform(0, w), rng.uniform(0, 0.55 * h); cv2.circle(img, (int(x), int(y)), int(rng.uniform(1, 2.6)), (1, 0.97, 0.88, 1), -1, cv2.LINE_AA)
    if sun: img = over(img, wash(blur(ellipse_mask(h, w, sun[0], sun[1], sun[2], sun[2]), 9), sun[3], 1, edge=0, gran=0))
    if moon: img = over(img, wash(ellipse_mask(h, w, moon[0], moon[1], moon[2], moon[2]) * (1 - ellipse_mask(h, w, moon[0] + moon[2] * 0.35, moon[1] - moon[2] * 0.2, moon[2], moon[2])), "#FFF3D2", 1, edge=0))
    if sea: img = kit.sea(img, sea[0], sea[1], seed + 1, n=int(1800 * w / 2400))
    for k, L_ in enumerate(lands):
        img, _ = kit.land(img, L_[0], L_[1], L_[2], L_[3], seed + 2 + k, grass=L_[4] if len(L_) > 4 else None, n=int(1400 * w / 2400))
    return img


def hills(w, y0, amp, seed, n=7):
    """Rolling ridge polygon from y0 with amplitude, closed to the bottom (for kit.land)."""
    rng = np.random.default_rng(seed); xs = np.linspace(-60, w + 60, n * 4)
    ph = rng.uniform(0, 6, 3); ys = y0 - amp * (0.5 * np.sin(xs / w * np.pi * 2 * 1.3 + ph[0]) + 0.3 * np.sin(xs / w * np.pi * 2 * 3.1 + ph[1]) + 0.2 * np.sin(xs / w * np.pi * 2 * 6.7 + ph[2]))
    return [(float(x), float(y)) for x, y in zip(xs, ys)] + [(w + 60, 3000), (-60, 3000)]


def paper(w, h, seed=7):
    return kit.paper_bg(w, h, seed)


def ink(w, h, seed, stops=((0, "#1A0A1E"), (0.45, "#4A1230"), (0.7, "#B03A24"), (1, "#2A0C10")), blobs=("#8A1C3E", "#6A1440", "#E8742A")):
    img = np.dstack([pt.gradient_v(h, w, list(stops)), np.ones((h, w), np.float32)])
    for k, c in enumerate(blobs):
        x, y = w * (0.25 + 0.3 * k), h * (0.3 + 0.2 * (k % 2))
        img = over(img, wash(warp(blur(ellipse_mask(h, w, x, y, w * 0.3, h * 0.22), 61), 40, 120, seed + k), c, seed + 10 + k, var=0.25, edge=0.5, alpha=0.5))
    strokes(img, np.ones((h, w), np.float32), [stops[0][1], stops[1][1], blobs[0]], int(1200 * w / 2200), (60, 200), (6, 16), -10, 25, 0.3, seed + 20)
    return img


def planks(h, w, cols, seed, vertical=True, n=None, gap="#1A0E08"):
    L = Layer(h, w); L.fill(np.ones((h, w), np.float32), cols[0]); img = L.img
    n = n or (w // 110 if vertical else h // 90)
    rng = np.random.default_rng(seed)
    for k in range(n + 1):
        if vertical:
            x = k * w / n + rng.uniform(-8, 8); m = poly_mask(h, w, [(x, 0), (x + w / n - 6, 0), (x + w / n - 6, h), (x, h)])
        else:
            y = k * h / n + rng.uniform(-6, 6); m = poly_mask(h, w, [(0, y), (w, y), (w, y + h / n - 5), (0, y + h / n - 5)])
        img = over(img, wash(warp(m, 3, 40, seed + k), cols[k % len(cols)], seed + 30 + k, var=0.18, edge=0.35))
    strokes(img, np.ones((h, w), np.float32), list(cols), int(w * h / 1500), (60, 240) if vertical else (120, 360), (2, 5), 90 if vertical else 0, 4, 0.35, seed + 99)
    return img


def whare(w, h, seed, glow=None, dark=0.0):
    """Inside a meeting house at night: plank walls, carved posts (zig-zag/spiral), rafters, earth floor, fire glow."""
    img = planks(h, w, ["#4A2E1E", "#5A3826", "#3E2618"], seed, True)
    floor = poly_mask(h, w, [(0, h * 0.74), (w, h * 0.74), (w, h), (0, h)]); img = over(img, wash(floor, "#3A2A1C", seed + 1, var=0.2, edge=0.3, color2="#24180E"))
    L = Layer(h, w)
    for k in range(int(w / 520) + 2):                      # carved posts (poupou)
        x = 160 + k * 520; L.part(shape(h, w, [(x - 70, h * 0.06), (x + 70, h * 0.06), (x + 70, h * 0.76), (x - 70, h * 0.76)], smooth=False), "#7A3A22", "#4A2012", (-0.6, -0.4), 8, seed + k, line="#1A0A04", lw=3, hi="#A05432")
        for j in range(9):
            y = h * 0.1 + j * h * 0.072; L.line([(x - 50, y), (x, y + 30), (x + 50, y)], 6, "#E8D8B0" if j % 2 else "#1A0A04", taper=(1, 1, 1))
        th = np.linspace(0, 4.2 * np.pi, 60); r = 4 + 30 * th / th[-1]                 # koru spiral, not a face
        L.line([(x + float(rr * np.cos(a)), h * 0.16 + float(rr * np.sin(a))) for a, rr in zip(th, r)], 6, "#E8D8B0", taper=(1, 1, 1))
    for k in range(int(w / 300) + 2):                      # rafters (heke) with kowhaiwhai scroll pattern
        x = k * 300; L.line([(x, 0), (x + 240, h * 0.08)], 26, "#6A3A20", taper=(1, 1, 1)); L.line([(x + 40, 6), (x + 200, h * 0.06)], 4, "#E8D8C0", taper=(1, 1, 1))
    img = over(img, L.finish(seed + 7))
    if glow is not None:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); g = np.exp(-((xx - glow[0]) ** 2 + ((yy - glow[1]) * 1.4) ** 2) / (2 * glow[2] ** 2))
        img[..., :3] = np.clip(img[..., :3] * (0.35 + 0.65 * g[..., None]) + g[..., None] * hexc("#FF9A40") * 0.35, 0, 1)
    if dark: img[..., :3] *= 1 - dark
    return img


def hold(w, h, seed):
    """Ship hold: curved ribs, deck beams, plank floor, a shaft of light from a hatch."""
    img = planks(h, w, ["#3A2A1E", "#4A3424", "#2E2016"], seed, False, n=14)
    L = Layer(h, w)
    for k in range(int(w / 260) + 2):
        x = 80 + k * 260; L.line([(x, h), (x - 60, h * 0.5), (x + 10, 0)], 44, "#5A3E28", taper=(1, 1, 1)); L.line([(x + 14, h), (x - 46, h * 0.5), (x + 22, 0)], 8, "#2A1C10", taper=(1, 1, 1))
    for y in (h * 0.08, h * 0.2):
        L.fill(shape(h, w, [(0, y), (w, y), (w, y + 40), (0, y + 40)], smooth=False), "#2A1C12")
    img = over(img, L.finish(seed + 3))
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); shaft = np.clip(1 - np.abs((xx - w * 0.6) - (yy * 0.35)) / 160, 0, 1) * np.clip(1 - yy / h, 0.2, 1)
    vign = np.clip(1 - np.hypot((xx - w * 0.55) / (w * 0.6), (yy - h * 0.55) / (h * 0.8)), 0, 1)
    img[..., :3] = np.clip(img[..., :3] * (0.35 + 0.65 * vign[..., None]) + shaft[..., None] * hexc("#FFE6B0") * 0.28, 0, 1)
    return img


def room(w, h, seed, wall="#C8B48A", wall2="#A8946A", floor="#6A4A2E", panel="#7A5636", windows=(), dark=0.0):
    """European interior (court, classroom, parliament): wall wash, dado panelling, floorboards, tall windows with light."""
    img = np.dstack([pt.gradient_v(h, w, [(0, wall2), (0.6, wall), (1, wall)]), np.ones((h, w), np.float32)])
    strokes(img, np.ones((h, w), np.float32), [wall, wall2, "#E8DCC0"], int(w * h / 2500), (80, 220), (6, 14), 90, 10, 0.18, seed)
    L = Layer(h, w)
    for (x, y, ww, hh) in windows:
        L.part(shape(h, w, [(x, y + ww / 2), (x + ww / 2, y), (x + ww, y + ww / 2), (x + ww, y + hh), (x, y + hh)]), "#E8F0F2", "#B8C8D0", (-0.6, -0.5), 10, seed + int(x), line="#3A2A1A", lw=4)
        L.line([(x + ww / 2, y), (x + ww / 2, y + hh)], 6, "#3A2A1A", taper=(1, 1, 1)); L.line([(x, y + hh * 0.55), (x + ww, y + hh * 0.55)], 6, "#3A2A1A", taper=(1, 1, 1))
    L.part(shape(h, w, [(0, h * 0.6), (w, h * 0.6), (w, h * 0.76), (0, h * 0.76)], smooth=False), panel, "#4A3220", (-0.6, -0.5), 6, seed + 3, line="#2A1A0E", lw=3)
    for k in range(int(w / 200) + 1): L.line([(k * 200, h * 0.61), (k * 200, h * 0.75)], 4, "#3A2414", taper=(1, 1, 1))
    img = over(img, L.finish(seed + 4))
    fl = planks(int(h * 0.26), w, [floor, "#5A3E26", "#7A5A3A"], seed + 5, False, n=6); over(img, fl, 0, int(h * 0.76))
    if windows:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); g = np.zeros((h, w), np.float32)
        for (x, y, ww, hh) in windows: g += np.exp(-((xx - x - ww / 2) ** 2) / (2 * (ww * 1.2) ** 2)) * np.clip((yy - y) / hh, 0, 1)
        img[..., :3] = np.clip(img[..., :3] + g[..., None] * 0.08, 0, 1)
    if dark: img[..., :3] *= 1 - dark
    return img


def globe(w, h, seed, cy=None, r=None):
    """Curved world: pale sky, big ocean disc with painted continents and clouds."""
    img = np.dstack([pt.gradient_v(h, w, [(0, "#F4E8D0"), (1, "#E8D2B0")]), np.ones((h, w), np.float32)])
    cy = cy or h * 1.55; r = r or h * 1.15
    disc = ellipse_mask(h, w, w / 2, cy, r * 1.25, r); img = over(img, wash(disc, "#3E8EC0", seed, var=0.15, edge=0.4, color2="#1E5A90"))
    strokes(img, disc, ["#5AA8D0", "#2A6EA0", "#8ACCE0"], int(w * h / 1600), (40, 140), (3, 7), 0, 8, 0.25, seed + 1)
    rng = np.random.default_rng(seed)
    for k in range(6):
        x = rng.uniform(0.1, 0.9) * w; y = cy - r * rng.uniform(0.6, 0.97); m = warp(ellipse_mask(h, w, x, y, rng.uniform(120, 260), rng.uniform(40, 90)), 30, 60, seed + k) * disc
        img = over(img, wash(m, ["#9AAE5A", "#C8B86A", "#7E9A4A"][k % 3], seed + 10 + k, var=0.2, edge=0.4))
    rim = np.clip(disc - blur(disc, 41), 0, 1); img[..., :3] = np.clip(img[..., :3] + rim[..., None] * 0.3, 0, 1)
    return img


def desk(w, h, seed):
    img = planks(h, w, ["#6A4228", "#5A3820", "#7A4E30"], seed, False, n=7)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); v = np.clip(1.15 - np.hypot((xx - w / 2) / (w * 0.6), (yy - h / 2) / (h * 0.65)), 0.35, 1)
    img[..., :3] *= v[..., None]; return img


def parchment(w, h, seed, col="#E8D8B0"):
    m = warp(poly_mask(h, w, [(20, 30), (w - 30, 10), (w - 10, h - 40), (30, h - 20)]), 8, 60, seed)
    img = wash(m, col, seed, var=0.12, edge=0.55, color2="#D4BC88"); e = np.clip(m - blur(m, 25), 0, 1)
    img[..., :3] *= (1 - 0.35 * e)[..., None]; return img


def nz_map(w, h, seed, lon0=176.0, lat0=-40.9, ppd=67.5, sea="#7FB8CC", land="#C8B06A", chatham=True, paper_col="#E8D8B0"):
    """Old-chart style map (parchment, sepia ink coast, hatching) — a desk prop, unlike the part-1 watercolour map."""
    img = parchment(w, h, seed, paper_col)
    xy = lambda lo, la: (w / 2 + (lo - lon0) * ppd * np.cos(np.radians(41)), h / 2 - (la - lat0) * ppd)
    P = lambda pts: [xy(lo, la) for lo, la in pts]
    nz = np.maximum(poly_mask(h, w, P(shots.NZ_N)), poly_mask(h, w, P(shots.NZ_S))); nz = warp(nz, 2, 30, seed + 1)
    seam = blur(nz, 31) - nz; seam = np.clip(seam * 3, 0, 1) * (img[..., 3] > 0)
    img[..., :3] = img[..., :3] * (1 - 0.25 * seam[..., None]) + hexc(sea) * 0.25 * seam[..., None]
    img = over(img, wash(nz, land, seed + 2, var=0.15, edge=0.5, alpha=0.85))
    ln = np.clip(nz - cv2.erode(nz, np.ones((5, 5), np.uint8)), 0, 1); img[..., :3] = img[..., :3] * (1 - ln[..., None]) + hexc("#4A2E14") * ln[..., None]
    if chatham:
        ch = warp(np.maximum(poly_mask(h, w, P(shots.CHAT)), poly_mask(h, w, P(shots.PITT))), 1, 8, seed + 3); img = over(img, wash(ch, land, seed + 4, edge=0.4))
        ln = np.clip(ch - cv2.erode(ch, np.ones((5, 5), np.uint8)), 0, 1); img[..., :3] = img[..., :3] * (1 - ln[..., None]) + hexc("#4A2E14") * ln[..., None]
    return img, xy


def grass_strip(w, h, seed, cols=("#4F6A2E", "#6E8A3C", "#8FA850", "#334A22")):
    return kit.grass_fg(h, w, 1, seed, cols=cols)
