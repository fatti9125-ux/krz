"""Characters v2, redrawn after the reference character study (clips 13, 14, 16-20, 24 at native size):
cel-shaded flat colour, coloured outlines, almond eyes with a heavy lash line + flick, big dark iris + catchlight,
angular brows, graphic nose/mouth, hair as masses with strand lines, crisp rim light, light brush grain."""
import numpy as np, cv2
import pt, toon
from toon import Layer, shape, ell, stroke, spline
from pt import hexc, over, blur

SKIN = dict(base="#CB8455", shade="#94482F", hi="#EDAA74", line="#5A2716")
SKIN_YOUNG = dict(base="#B8744A", shade="#7E3C27", hi="#DE9A68", line="#4A2012")


# ------------------------------------------------------------------ eye (shared rig)
def eye(L, cx, cy, hw, hh, lid, gaze, skin_col, scale=1.0, iris_col="#5B3220", flick=True, far=False):
    """Draw one almond eye into Layer L. lid: 0 open .. 1 closed. gaze: iris x offset (px)."""
    h, w = L.h, L.w; x0, y0 = int(cx - hw - 30), int(cy - hh - 40); pw, ph = int(2 * hw + 60), int(2 * hh + 70)
    E = Layer(ph, pw); c = (cx - x0, cy - y0); ex, ey = c
    top = [(ex - hw, ey + 2), (ex - hw * 0.45, ey - hh * 0.92), (ex + hw * 0.2, ey - hh), (ex + hw * 0.75, ey - hh * 0.55), (ex + hw, ey - 1)]
    bot = [(ex + hw, ey - 1), (ex + hw * 0.4, ey + hh * 0.62), (ex - hw * 0.35, ey + hh * 0.6), (ex - hw, ey + 2)]
    T = spline(top, 10, closed=False); B = spline(bot, 10, closed=False)
    Bi = B[::-1]; u = np.linspace(0, 1, len(T)); ub = np.linspace(0, 1, len(Bi))
    Bm = np.c_[np.interp(u, ub, Bi[:, 0]), np.interp(u, ub, Bi[:, 1])].astype(np.float32)   # bottom curve resampled inner->outer
    opening = shape(ph, pw, np.vstack([T, B]), smooth=False)
    if lid >= 0.98:   # fully shut: lash arc only
        E.line(list(Bm) + [(ex + hw + 6 * scale, ey - 2 * scale)], (6.5 if not far else 4.5) * scale, "#1E0E08", taper=(0.35, 1.0, 0.45))
        over(L.img, E.img, x0, y0); return
    E.fill(opening, "#F2E7DA")
    # upper-lid cast shadow on the eyeball (hard)
    band = np.vstack([T, (T + [0, hh * 0.55])[::-1]]); E.fill(shape(ph, pw, band, smooth=False) * opening, "#C9B4A8")
    ir = hh * 1.02; ix, iy = ex + gaze - hw * 0.05, ey + hh * 0.08
    irs = ell(ph, pw, ix, iy, ir, ir) * opening
    E.fill(irs, iris_col); E.fill(ell(ph, pw, ix, iy - ir * 0.15, ir * 0.78, ir * 0.62) * irs, "#7A4A2C", 0.55)
    E.fill(toon.outline(ell(ph, pw, ix, iy, ir, ir), 1.6) * opening, "#241008")
    E.fill(ell(ph, pw, ix, iy, ir * 0.48, ir * 0.48) * opening, "#140804")
    E.fill(ell(ph, pw, ix - ir * 0.34, iy - ir * 0.38, ir * 0.24, ir * 0.24) * opening, "#FFFFFF")
    E.fill(ell(ph, pw, ix + ir * 0.35, iy + ir * 0.35, ir * 0.1, ir * 0.1) * opening, "#FFFFFF", 0.7)
    # lid: skin covers from the top curve down to the lid edge
    edge = T * (1 - lid) + Bm * lid
    cover = shape(ph, pw, np.vstack([T + [0, -3], edge[::-1] + [0, 1.5]]), smooth=False)
    if lid >= 0.98: cover = np.ones_like(cover)
    E.fill(np.clip(cover, 0, 1) * np.clip(opening * 1.6, 0, 1), skin_col)
    # lash line along the lid edge with the outer flick
    lw = (6.5 if not far else 4.5) * scale
    pts = list(edge)
    if flick and lid < 0.95: pts = pts + [(ex + hw + 9 * scale, ey - 7 * scale)]
    E.line(pts, lw, "#1E0E08", taper=(0.35, 1.0, 0.55))
    if lid < 0.9:
        E.line([(ex - hw * 0.55, ey - hh * 1.55), (ex + hw * 0.1, ey - hh * 1.75), (ex + hw * 0.8, ey - hh * 1.35)], 2.0 * scale, "#6A3420", taper=(0.2, 1, 0.3), a=0.8)  # crease
        E.line([(ex - hw * 0.1, ey + hh * 0.66), (ex + hw * 0.45, ey + hh * 0.58), (ex + hw * 0.92, ey + 2)], 1.8 * scale, "#6A3420", taper=(0.2, 1, 0.4), a=0.7)  # lower lid
    over(L.img, E.img, x0, y0)


# ------------------------------------------------------------------ Elder Maren (close-up, 3/4 facing left)
class ElderMaren:
    Wc, Hc = 1200, 1080
    LIGHT = (-1.0, -0.25)      # lantern: left and slightly low/front

    def __init__(self, seed=500):
        h, w = self.Hc, self.Wc; Lg = self.LIGHT; L = Layer(h, w); s = seed
        # hood + cloak silhouette (behind)
        hood = shape(h, w, [(418, 330), (446, 246), (530, 196), (650, 182), (770, 204), (846, 268), (894, 380), (912, 520), (940, 680),
                            (1010, 820), (1110, 960), (1180, 1090), (220, 1090), (250, 960), (330, 870), (430, 820), (520, 800), (600, 770),
                            (690, 700), (740, 600), (760, 470), (752, 360), (720, 290), (650, 246), (560, 236), (480, 262)])
        L.part(hood, "#2E6068", "#163640", Lg, 90, s, line="#0D1F25", lw=3, hi="#4C8A8E", hi_depth=14)
        # inner hood shadow behind the head (occlusion, hard)
        L.fill(shape(h, w, [(452, 300), (500, 250), (600, 236), (700, 262), (750, 340), (760, 470), (744, 600), (700, 690), (640, 760),
                            (560, 790), (500, 760), (520, 600), (560, 420)]) * hood, "#0F252C")
        # neck
        neck = shape(h, w, [(506, 660), (628, 636), (648, 720), (630, 780), (560, 812), (512, 786), (500, 720)])
        L.part(neck, SKIN["base"], SKIN["shade"], Lg, 70, s + 1, line=SKIN["line"], lw=2,
               extra_shadow=shape(h, w, [(480, 650), (660, 620), (660, 700), (560, 712), (480, 690)]))
        # shirt collar + cloak front drape
        collar = shape(h, w, [(486, 780), (520, 772), (566, 838), (612, 772), (668, 760), (640, 820), (566, 900), (500, 830)])
        L.part(collar, "#EADCC0", "#B29C80", Lg, 26, s + 2, line="#6E5A46", lw=2)
        drape = shape(h, w, [(230, 1090), (262, 960), (340, 876), (452, 828), (512, 860), (566, 930), (640, 860), (700, 800), (800, 830),
                             (900, 920), (980, 1090)])
        L.part(drape, "#2A5A63", "#14323B", Lg, 120, s + 3, line="#0D1F25", lw=3, hi="#4C8A8E", hi_depth=16)
        for pts in ([(450, 870), (420, 960), (400, 1080)], [(690, 840), (740, 950), (770, 1080)], [(560, 960), (566, 1080)]):
            L.line(pts, 3, "#0F262D", taper=(0.2, 1, 0.6))
        # pendant on a cord: small brass lantern
        L.line([(520, 790), (548, 860), (566, 900)], 2.5, "#3A2414", taper=(1, 1, 1)); L.line([(640, 780), (590, 860), (570, 900)], 2.5, "#3A2414", taper=(1, 1, 1))
        pend = shape(h, w, [(552, 902), (582, 902), (588, 940), (566, 954), (546, 940)])
        L.part(pend, "#D8A23E", "#8E5E1C", Lg, 10, s + 4, line="#4A2C0C", lw=2)
        L.fill(ell(h, w, 567, 926, 7, 9), "#FFE38A")
        # face
        face = shape(h, w, [(500, 268), (462, 300), (446, 350), (440, 392), (447, 420), (440, 448), (418, 498), (394, 532), (397, 546),
                            (420, 556), (427, 572), (419, 588), (425, 600), (421, 612), (433, 632), (437, 660), (452, 690), (500, 712),
                            (570, 700), (640, 650), (684, 586), (700, 520), (704, 440), (692, 360), (660, 300), (600, 268)])
        sh_extra = np.maximum.reduce([
            shape(h, w, [(536, 416), (592, 410), (616, 418), (600, 428), (558, 426)]),                              # eye-socket shadow under the brow
            shape(h, w, [(458, 452), (468, 520), (450, 556), (430, 558), (446, 520), (446, 470)]),                   # nose side plane
            shape(h, w, [(424, 560), (452, 558), (462, 568), (440, 574), (426, 570)]),                                # under-nose
            shape(h, w, [(432, 620), (468, 618), (460, 630), (438, 630)]),                                             # under lower lip
            shape(h, w, [(596, 520), (640, 470), (700, 470), (704, 560), (660, 640), (600, 690), (580, 640)]),        # cheek turning away
        ])
        L.part(face, SKIN["base"], SKIN["shade"], Lg, 36, s + 5, line=SKIN["line"], lw=2.2, hi=SKIN["hi"], hi_depth=12, extra_shadow=sh_extra)
        L.fill(ell(h, w, 488, 540, 40, 24) * face, "#E0745E", 0.22)                                                  # cheek warmth
        # ear (near side), partly under hair
        ear = shape(h, w, [(652, 470), (690, 458), (708, 494), (700, 552), (676, 580), (656, 560)])
        L.part(ear, SKIN["base"], SKIN["shade"], Lg, 18, s + 6, line=SKIN["line"], lw=2)
        L.line([(680, 482), (694, 506), (686, 540), (672, 552)], 2.2, SKIN["line"], taper=(0.3, 1, 0.3))
        # features: nostril, mouth, age lines
        L.line([(410, 548), (424, 553), (436, 548)], 2.6, SKIN["line"])
        L.line([(447, 498), (452, 520), (444, 542)], 2.0, SKIN["line"], a=0.6)
        L.line([(421, 600), (440, 597), (466, 600), (484, 608)], 3.2, "#4A1E12", taper=(0.6, 1, 0.3))
        L.fill(shape(h, w, [(426, 604), (452, 603), (470, 609), (448, 615), (428, 612)]) * face, "#A85A48", 0.4)
        for pts, wd in (([(452, 566), (448, 590), (458, 616), (470, 632)], 2.2), ([(604, 440), (620, 432)], 1.8), ([(606, 456), (624, 460)], 1.8),
                        ([(538, 480), (566, 486), (594, 480)], 1.8), ([(490, 346), (536, 340), (574, 344)], 1.6),
                        ([(560, 600), (590, 630)], 1.6), ([(436, 652), (452, 668)], 1.6)):
            L.line(pts, wd, SKIN["line"], a=0.75)
        # hair: silver mass swept back to a bun, strand lines, hard highlight band
        hair = shape(h, w, [(450, 330), (462, 262), (536, 222), (630, 220), (702, 252), (742, 312), (748, 392), (726, 452), (706, 470),
                            (698, 420), (686, 370), (650, 322), (590, 300), (520, 296), (470, 318)])
        bun = ell(h, w, 760, 304, 58, 52)
        L.part(bun, "#B7B2BC", "#7C7488", Lg, 26, s + 7, line="#3E3648", lw=2.4)
        L.part(hair, "#C2BDC6", "#827A8E", Lg, 40, s + 8, line="#3E3648", lw=2.4, hi="#EEEBF0", hi_depth=9)
        for k, (sx, sy) in enumerate([(476, 318), (500, 300), (540, 296), (590, 300), (480, 280), (560, 250), (640, 244)]):
            L.line([(sx, sy), (sx + 60 + k * 6, sy - 30 - k * 2), (690 - k * 4, 262 + k * 6), (736, 292 + k * 4)], 1.8, "#7A7286", taper=(0.15, 1, 0.2), clip=hair, a=0.75)
        for k in range(4):
            L.line([(744 + k * 10, 270 + k * 8), (790, 300 + k * 6), (800, 330 + k * 4)], 1.4, "#6E667A", clip=bun, a=0.7)
        L.line([(470, 300), (458, 340), (462, 380)], 1.6, "#E6E2EA", a=0.9)                                          # loose strand
        # brows: thick, angular, grey with a darker underside
        for pts, wd in (([(532, 404), (560, 392), (596, 392), (616, 404)], 13), ([(446, 412), (470, 402), (488, 400)], 9)):
            L.line([(x, y + 4) for x, y in pts], wd, "#5A3424", taper=(0.5, 1, 0.2), a=0.5)
            L.line(pts, wd, "#CFC9D2", taper=(0.6, 1, 0.25)); L.line(pts, wd * 0.3, "#F4F2F6", taper=(0.2, 1, 0.1), a=0.8)
        # rim lights: warm lantern rim on the front edge, cool moon rim on the back edge
        L.rim((-1, 0), 4, "#FFC27A", 0.9, s + 9)
        L.rim((1, -0.2), 3, "#9CC0EE", 0.7, s + 10)
        self.base = L.finish(s + 11)
        self.eyes = [dict(cx=566, cy=452, hw=36, hh=17, k=1.0, far=False, sc=1.0), dict(cx=468, cy=450, hw=19, hh=15, k=0.6, far=True, sc=0.75)]
        for e in self.eyes:   # lid colour = painted skin just above the eye (matches shadow/rim/grain there)
            y = e["cy"] - e["hh"] - 4; e["lid"] = np.median(self.base[y - 3:y + 3, e["cx"] - e["hw"] // 3:e["cx"] + e["hw"] // 3, :3].reshape(-1, 3), 0)
        self.hand = self._hand(seed + 20)

    def _hand(self, s):
        """Lantern held up at bottom-left: separate layer so it can sway."""
        h, w = 520, 440; L = Layer(h, w); Lg = self.LIGHT
        L.line([(210, 40), (210, 110)], 5, "#3A2414", taper=(1, 1, 1))
        ring = np.clip(ell(h, w, 210, 46, 34, 26) - ell(h, w, 210, 46, 26, 19), 0, 1); L.fill(ring, "#2C1A0E")
        top = shape(h, w, [(150, 130), (270, 130), (290, 160), (130, 160)]); L.part(top, "#C08A34", "#6E4614", Lg, 12, s, line="#2C1A0E", lw=2)
        cap = shape(h, w, [(170, 110), (250, 110), (270, 132), (150, 132)]); L.part(cap, "#3A2A1E", "#1C120A", Lg, 8, s + 1, line="#120A04", lw=2)
        glass = shape(h, w, [(148, 160), (272, 160), (264, 330), (156, 330)], smooth=False)
        L.fill(glass, "#FFD27A")
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); core = np.exp(-np.hypot(xx - 210, (yy - 250) * 0.8) / 45)
        L.img[..., :3] = np.clip(L.img[..., :3] + (core * glass)[..., None] * hexc("#FFF6D8") * 0.9, 0, 1)
        L.fill(ell(h, w, 210, 262, 12, 26) * glass, "#FFFFFF", 0.9)
        for x in (150, 210, 270):
            L.line([(x, 160), (x - (x - 210) * 0.06, 330)], 6, "#2C1A0E", taper=(1, 1, 1))
        base = shape(h, w, [(140, 330), (280, 330), (290, 362), (130, 362)]); L.part(base, "#C08A34", "#6E4614", Lg, 12, s + 2, line="#2C1A0E", lw=2)
        sleeve = shape(h, w, [(238, 8), (300, -10), (440, 330), (440, 520), (330, 520), (300, 330), (262, 70)])
        L.part(sleeve, "#2A5A63", "#14323B", (-1, 0.3), 40, s + 5, line="#0D1F25", lw=3, hi="#4C8A8E", hi_depth=10)
        cuff = shape(h, w, [(236, 30), (290, 6), (312, 56), (262, 84)]); L.part(cuff, "#EADCC0", "#B29C80", (-1, 0.3), 10, s + 7, line="#6E5A46", lw=2)
        # fist gripping the ring from above
        fist = shape(h, w, [(160, 14), (230, 0), (270, 22), (272, 60), (244, 80), (180, 78), (156, 50)])
        L.part(fist, SKIN["base"], SKIN["shade"], (-1, 0.3), 16, s + 3, line=SKIN["line"], lw=2.2, hi=SKIN["hi"], hi_depth=6)
        for k in range(3): L.line([(196 + k * 22, 36), (204 + k * 22, 74)], 2.2, SKIN["line"])
        thumb = shape(h, w, [(160, 28), (210, 22), (230, 40), (200, 52), (164, 48)]); L.part(thumb, SKIN["base"], SKIN["shade"], (-1, 0.3), 8, s + 4, line=SKIN["line"], lw=2)
        return L.finish(s + 6)

    def eye_layer(self, lid, gaze):
        L = Layer(self.Hc, self.Wc)
        for e in self.eyes:
            eye(L, e["cx"], e["cy"], e["hw"], e["hh"], lid, gaze * e["k"], e["lid"], e["sc"], far=e["far"])
        return L.img

    def render(self, lid=0.0, gaze=-6.0):
        img = self.base.copy(); return over(img, self.eye_layer(lid, gaze))


# ------------------------------------------------------------------ cliff witnesses (back views, sun from the right)
def mother_back(seed=200):
    h, w = 600, 420; ox = 250; L = Layer(h, w); Lg = (1.0, -0.35); S = SKIN
    skirt = shape(h, w, [(ox - 52, 270), (ox + 52, 270), (ox + 74, 410), (ox + 96, 586), (ox + 30, 598), (ox - 30, 598), (ox - 98, 588), (ox - 76, 410)])
    L.part(skirt, "#2F6B72", "#173C44", Lg, 34, seed, line="#0E2328", lw=2.5, hi="#4E9396", hi_depth=8)
    for x in (-40, -12, 18, 46): L.line([(ox + x, 300), (ox + int(x * 1.3), 450), (ox + int(x * 1.6), 590)], 2.2, "#173C44", taper=(0.1, 1, 0.6))
    rarm = shape(h, w, [(ox + 56, 146), (ox + 78, 160), (ox + 88, 250), (ox + 96, 300), (ox + 76, 306), (ox + 62, 256)])
    L.part(rarm, "#A84B33", "#6A2A1C", Lg, 10, seed + 1, line="#3E160C", lw=2)
    rh = ell(h, w, ox + 88, 314, 11, 13); L.part(rh, S["base"], S["shade"], Lg, 5, seed + 2, line=S["line"], lw=2)
    torso = shape(h, w, [(ox - 62, 140), (ox, 132), (ox + 64, 140), (ox + 52, 220), (ox + 48, 286), (ox - 46, 286), (ox - 52, 220)])
    L.part(torso, "#A84B33", "#6A2A1C", Lg, 26, seed + 3, line="#3E160C", lw=2.4)
    upper = shape(h, w, [(ox - 62, 142), (ox - 44, 178), (ox - 104, 182), (ox - 150, 166), (ox - 152, 142), (ox - 104, 136)])
    L.part(upper, "#A84B33", "#6A2A1C", (0.3, 1), 10, seed + 4, line="#3E160C", lw=2.2)
    fore = shape(h, w, [(ox - 152, 140), (ox - 140, 168), (ox - 176, 150), (ox - 206, 122), (ox - 214, 104), (ox - 196, 106)])
    L.part(fore, "#A84B33", "#6A2A1C", (0.3, 1), 8, seed + 5, line="#3E160C", lw=2.2)
    hand = shape(h, w, [(ox - 206, 104), (ox - 222, 96), (ox - 246, 84), (ox - 244, 78), (ox - 222, 84), (ox - 212, 94), (ox - 198, 116)])
    L.part(hand, S["base"], S["shade"], (0.3, 1), 5, seed + 6, line=S["line"], lw=2)
    shawl = shape(h, w, [(ox - 76, 130), (ox - 20, 116), (ox + 24, 116), (ox + 78, 132), (ox + 66, 200), (ox + 36, 264), (ox + 6, 318), (ox - 28, 262), (ox - 62, 196)])
    L.part(shawl, "#E2A23E", "#A86A1E", Lg, 20, seed + 7, line="#5A3408", lw=2.4, hi="#F6CC72", hi_depth=6)
    for k in range(3): L.line([(ox - 50 + k * 8, 160 + k * 30), (ox + 50 - k * 8, 160 + k * 30)], 3, "#B4402E", taper=(1, 1, 1), clip=shawl)
    for k in range(16):
        x = ox - 58 + k * 7.6; y = float(np.interp(k, [0, 8, 15], [196, 316, 196])); L.line([(x, y), (x - 1, y + 14)], 2.4, "#E2A23E", taper=(1, 1, 0.5))
    neck = shape(h, w, [(ox - 14, 96), (ox + 14, 96), (ox + 16, 130), (ox - 16, 130)]); L.part(neck, S["base"], S["shade"], Lg, 8, seed + 8, line=S["line"], lw=2)
    head = ell(h, w, ox, 70, 38, 46); L.part(head, "#3A2620", "#1E120E", Lg, 16, seed + 9, line="#120806", lw=2.4, hi="#6A4A3C", hi_depth=6)
    bun = ell(h, w, ox + 4, 26, 27, 21); L.part(bun, "#3A2620", "#1E120E", Lg, 10, seed + 10, line="#120806", lw=2.2, hi="#6A4A3C", hi_depth=5)
    for k in range(5): L.line([(ox - 26 + k * 12, 40), (ox - 22 + k * 11, 70), (ox - 26 + k * 13, 104)], 1.5, "#6A4A3C", clip=head, a=0.8)
    L.rim((1, -0.2), 4, "#FFE0A8", 0.85, seed + 11)
    return L.finish(seed + 12)


def child_back(seed=260):
    h, w = 400, 260; ox = 130; L = Layer(h, w); Lg = (1.0, -0.35); S = SKIN_YOUNG
    for sx in (-1, 1):
        leg = shape(h, w, [(ox + sx * 4, 262), (ox + sx * 28, 262), (ox + sx * 26, 384), (ox + sx * 6, 386)])
        L.part(leg, "#5B4434", "#36261A", Lg, 6, seed + sx, line="#20140C", lw=2)
        L.part(ell(h, w, ox + sx * 16, 388, 13, 6), S["base"], S["shade"], Lg, 3, seed + 3 + sx, line=S["line"], lw=1.6)
    arm = shape(h, w, [(ox - 34, 124), (ox - 20, 134), (ox - 64, 196), (ox - 80, 190)]); L.part(arm, "#D9A040", "#9A6420", (0.3, 1), 6, seed + 5, line="#5A3408", lw=2)
    L.part(ell(h, w, ox - 76, 198, 10, 10), S["base"], S["shade"], Lg, 4, seed + 6, line=S["line"], lw=1.8)
    rarm = shape(h, w, [(ox + 32, 124), (ox + 46, 132), (ox + 52, 220), (ox + 38, 222)]); L.part(rarm, "#D9A040", "#9A6420", Lg, 6, seed + 7, line="#5A3408", lw=2)
    tunic = shape(h, w, [(ox - 38, 114), (ox + 38, 114), (ox + 50, 280), (ox - 50, 280)])
    L.part(tunic, "#E3AE48", "#A06A22", Lg, 18, seed + 8, line="#5A3408", lw=2.2, hi="#F6D07A", hi_depth=5)
    belt = shape(h, w, [(ox - 46, 218), (ox + 46, 218), (ox + 47, 232), (ox - 47, 232)], smooth=False); L.fill(belt * L.img[..., 3], "#6A3A22")
    head = ell(h, w, ox - 6, 70, 34, 39, -14); L.part(head, "#2E1E16", "#160C08", Lg, 12, seed + 9, line="#0C0604", lw=2.2, hi="#5A3E30", hi_depth=5)
    for k in range(6): L.line([(ox - 34 + k * 11, 44), (ox - 30 + k * 11, 66), (ox - 34 + k * 12, 100)], 1.4, "#5A3E30", clip=head, a=0.8)
    L.rim((1, -0.2), 3, "#FFE0A8", 0.85, seed + 10)
    return L.finish(seed + 11)


class ElderMaren3Q(ElderMaren):
    """Elder Maren re-posed as a true 3/4 view (facing left toward her lantern), built on the 3D face builder so both eyes,
    the nose overlap and the jaw stay geometrically consistent. Same interface: render(lid, gaze) -> 1200x1080 RGBA, .hand."""
    def __init__(self, seed=500):
        import faces
        self.faces = faces
        self.head = faces.Head(hair="bun", age=0.75, lips=0.85, nose=1.08, hair_col=("#C2BDC6", "#827A8E", "#EEEBF0", "#3E3648"),
                               hood=("#2E6068", "#163640", "#4C8A8E", "#0D1F25"), cloth=("#2A5A63", "#14323B", "#4C8A8E", "#0D1F25"),
                               skin=(SKIN["base"], SKIN["shade"], SKIN["hi"], SKIN["line"]))
        self.kw = dict(yaw=-0.5, size=1080, scale=1.85, cy=-0.30, light=(-0.75, -0.2, 0.6), rim=(0.9, 0.2, -0.3),
                       rim_col="#9CC0EE", warm="#FF9A40", seed=seed)
        self.hand = self._hand(seed + 20)
        self.render(0.0, -7.0)                       # builds the ray-march cache before worker processes fork

    def render(self, lid=0.0, gaze=-7.0):
        ex = dict(self.faces.EXPR["neutral"]); ex["lid"] = float(lid)
        g = float(np.interp(gaze, [-7, 8], [-0.7, 1.0]))             # -7: toward the lantern (left), +8: to camera
        im = self.faces.render_face(self.head, expr=ex, gaze=(g, 0.0), **self.kw)
        out = np.zeros((self.Hc, self.Wc, 4), np.float32); out[:, 60:60 + 1080] = im
        return out
