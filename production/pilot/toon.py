"""Cel-paint toolkit matching the reference character style (studied in reference_analysis/evidence + charstudy):
flat base fill, one hard-edged cel shadow (brush-roughened edge), small hard highlights, thin coloured
outline (darker version of the fill), tapered feature lines, crisp rim light, subtle brush grain."""
import numpy as np, cv2
import pt
from pt import hexc, noise, blur, warp

SS = 3  # supersampling for crisp vector edges


def spline(pts, n=14, closed=True):
    P = np.asarray(pts, np.float32); N = len(P); out = []
    for i in (range(N) if closed else range(N - 1)):
        p0, p1, p2, p3 = (P[(i - 1) % N], P[i], P[(i + 1) % N], P[(i + 2) % N]) if closed else \
                         (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, N - 1)])
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    if not closed: out.append(P[-1])
    return np.array(out, np.float32)


def shape(h, w, pts, smooth=True):
    P = spline(pts) if smooth else np.asarray(pts, np.float32)
    m = np.zeros((h * SS, w * SS), np.uint8); cv2.fillPoly(m, [np.round(P * SS).astype(np.int32)], 255, cv2.LINE_AA)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


def ell(h, w, cx, cy, rx, ry, ang=0):
    m = np.zeros((h * SS, w * SS), np.uint8)
    cv2.ellipse(m, (int(cx * SS), int(cy * SS)), (max(1, int(rx * SS)), max(1, int(ry * SS))), ang, 0, 360, 255, -1, cv2.LINE_AA)
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


def stroke(h, w, pts, width, taper=(0.25, 1.0, 0.25), smooth=True):
    """Tapered brush line through pts; taper = widths at start/middle/end (fraction of width)."""
    P = spline(pts, 12, closed=False) if (smooth and len(pts) > 2) else np.asarray(pts, np.float32)
    n = len(P); m = np.zeros((h * SS, w * SS), np.float32)
    for i in range(n - 1):
        t = i / max(1, n - 2)
        k = np.interp(t, [0, 0.5, 1], taper) * width
        cv2.line(m, tuple(np.int32(P[i] * SS)), tuple(np.int32(P[i + 1] * SS)), 1.0, max(1, int(round(k * SS))), cv2.LINE_AA)
    return np.clip(cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA), 0, 1)


def shifted(m, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]]); return cv2.warpAffine(m, M, (m.shape[1], m.shape[0]))


def cel_shadow(mask, light, depth, seed, rough=2.5):
    """Hard shadow on the side away from the light: the part of the shape not covered by itself shifted toward the light."""
    lx, ly = light; s = np.clip(mask - shifted(mask, lx * depth, ly * depth), 0, 1)
    s = warp(s, rough, 10, seed)                     # brushed terminator
    return np.clip((s - 0.5) * 6 + 0.5, 0, 1) * mask


def outline(mask, width=2.0, outer_boost=1.0):
    k = max(1, int(round(width)))
    er = cv2.erode((mask > 0.5).astype(np.uint8), np.ones((2 * k + 1, 2 * k + 1), np.uint8)).astype(np.float32)
    return np.clip(mask - blur(er, 3), 0, 1) * outer_boost


def grain(rgb, mask, seed, amt=0.035):
    h, w = mask.shape; n = noise(h, w, 5, seed, 2) - 0.5; s = noise(h, w, 22, seed + 1, 2) - 0.5
    return rgb * (1 + (amt * n + amt * 0.7 * s)[..., None] * mask[..., None])


class Layer:
    """RGBA canvas with paint helpers."""
    def __init__(self, h, w):
        self.h, self.w = h, w; self.img = np.zeros((h, w, 4), np.float32)

    def fill(self, m, col, a=1.0):
        c = hexc(col) if isinstance(col, str) else np.asarray(col, np.float32); m = np.clip(m, 0, 1)[..., None] * a
        self.img[..., :3] = self.img[..., :3] * (1 - m) + c * m
        self.img[..., 3:] = self.img[..., 3:] * (1 - m) + m
        return self

    def tint(self, m, col, a=1.0):
        """Paint only where something already exists (clipping mask)."""
        return self.fill(np.clip(m, 0, 1) * self.img[..., 3], col, a)

    def part(self, m, base, shade, light, depth, seed, line=None, lw=2.0, hi=None, hi_depth=None, extra_shadow=None, rough=2.5):
        """Flat base + hard cel shadow + optional hard highlight + coloured outline."""
        self.fill(m, base)
        sh = cel_shadow(m, light, depth, seed, rough)
        if extra_shadow is not None: sh = np.maximum(sh, extra_shadow * m)
        self.fill(sh, shade)
        if hi:
            hd = hi_depth or depth * 0.5
            hm = cel_shadow(m, (-light[0], -light[1]), hd, seed + 9, rough * 0.6)
            self.fill(hm * (1 - sh), hi, 0.85)
        if line: self.fill(outline(m, lw), line)
        return m

    def line(self, pts, width, col, taper=(0.25, 1.0, 0.25), a=1.0, clip=None):
        m = stroke(self.h, self.w, pts, width, taper)
        if clip is not None: m = m * clip
        return self.fill(m, col, a)

    def rim(self, light, width, col, a=0.9, seed=1):
        sil = np.clip(self.img[..., 3], 0, 1); lx, ly = light
        r = np.clip(sil - shifted(sil, -lx * width, -ly * width), 0, 1)
        r = np.clip((warp(r, 1.0, 8, seed) - 0.35) * 3, 0, 1) * sil
        return self.fill(r, col, a)

    def finish(self, seed=3, amt=0.035):
        self.img[..., :3] = np.clip(grain(self.img[..., :3], self.img[..., 3], seed, amt), 0, 1); return self.img
