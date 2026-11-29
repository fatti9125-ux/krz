"""Moriori v5 — every VO beat is its own composition (no reprises). 127.6 s -> end.
Each @shot builds a stage.Shot (or a legacy scene object with frame(t)). SEQ = [(name, t0, factory, tin)].
Cast/props are painted by SDXL (paintchar.paint_hq / props.prop) and cached; sets are procedural (sets.py)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import numpy as np, cv2
import kit, pt, paintchar, props, faces, sets, stage, shots, shots2
from kit import W, H, hexc, wash, blur, ellipse_mask, warp, poly_mask, over, ease, ease_io
from stage import Sprite as S, FX, Tab, Title, Text, Shot
from toon import Layer, shape, ell

C = shots2.cue
SEQ = []


def shot(name, t0, tin=("bleed", 0.7)):
    def deco(fn): SEQ.append((name, t0, fn, tin)); return fn
    return deco


# ------------------------------------------------------------------ cast & props
MOR = "muscular Polynesian Moriori man, black topknot, short beard, sealskin cape, green flax kilt"
MOR_W = "Polynesian Moriori woman, long black hair, flax cloak, green flax skirt"
MOR_K = "small Polynesian Moriori child, curly black hair, small flax skirt"
ELDER = "old Polynesian Moriori elder, long white hair and white beard, fur cape, flax kilt"
NUN = "old Polynesian chief, grey topknot and grey beard, feather cloak, flax kilt"
WAR = "Polynesian warrior with topknot, holding a wooden club, flax kilt"
MAORI = "Maori warrior 1830s, tattooed face, topknot with feathers, flax cloak, carrying a musket"
MAORI_CHIEF = "Maori chief 1830s, full facial tattoo, feather cloak, holding a carved staff"
SICK = "exhausted thin Maori traveller wrapped in a woven blanket, tired sick face"
SAILOR = "British sailor 1791, blue jacket, white trousers, round black hat"
OFFICER = "British naval officer 1791, blue coat with gold buttons, white breeches, bicorne hat"
TRADER = "European trader 1820s, brown coat, white shirt, wide hat"
SEALER = "European seal hunter 1810s, wool cap, striped shirt, canvas trousers, holding a wooden club"


def F(h, seed, **kw): return paintchar.paint_hq(int(h), seed=seed, **kw)
def P(prompt, h, seed=0, aspect=1.0): return props.prop(prompt, int(h), seed=seed, aspect=aspect)


def ISO(prompt, h, seed=0, aspect=1.0, ell=(0.6, 0.62)):
    """Prop that must be a cut-out object: ask for isolation; if the cut still fills its box, feather it into a ragged painted vignette."""
    im = P(prompt + ", isolated on a plain light grey background, no sky, no landscape, no scenery", h, seed, aspect)
    a = im[..., 3].copy()
    hsv = cv2.cvtColor((np.clip(im[..., :3], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    pale = ((hsv[..., 1] < 40) & (hsv[..., 2] > 200)).astype(np.uint8)          # leftover light-grey backdrop touching the border
    n, lab = cv2.connectedComponents(pale); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    if edge:
        kill = np.isin(lab, list(edge)).astype(np.float32); a = a * (1 - cv2.GaussianBlur(kill, (0, 0), 1.5)); im = im.copy(); im[..., 3] = a
    hh, ww = a.shape                                                           # soften edges where the painting was cropped by its canvas
    bm = warp(ellipse_mask(hh, ww, ww / 2, hh * 0.56, ww * ell[0], hh * ell[1]), min(hh, ww) * 0.05, 50, seed + 9).astype(np.float32)
    bm[:4] = 0; bm[-4:] = 0; bm[:, :4] = 0; bm[:, -4:] = 0; im = im.copy(); a = a * cv2.GaussianBlur(bm, (0, 0), min(hh, ww) * 0.025); im[..., 3] = a
    if (a > 0.5).mean() > 0.8:
        hh, ww = a.shape; m = warp(ellipse_mask(hh, ww, ww / 2, hh / 2, ww * 0.47, hh * 0.46), min(hh, ww) * 0.05, 60, seed + 5)
        im = im.copy(); im[..., 3] = a * cv2.GaussianBlur(m.astype(np.float32), (0, 0), min(hh, ww) * 0.02)
    return im


def tint(img, col, amt):
    o = img.copy(); o[..., :3] = o[..., :3] * (1 - amt) + hexc(col) * amt; return o


def silh(img, col="#120A14"):
    o = img.copy(); o[..., :3] = hexc(col); return o


def blob(h, w, col, seed, rx=None, ry=None, edge=0.5):
    m = warp(ellipse_mask(h, w, w / 2, h / 2, (rx or w * 0.44), (ry or h * 0.42)), min(h, w) * 0.05, 60, seed)
    return wash(m, col, seed, var=0.18, edge=edge)


def club(h=160, seed=0): return P("single carved wooden Polynesian war club, patu", h, seed, 0.7)


SKY_DAY = [(0, "#7FB2D8"), (0.5, "#CFE2E6"), (1, "#E8EEE8")]
SKY_DUSK = [(0, "#3A3A6A"), (0.45, "#B86A6A"), (0.62, "#F0A070"), (1, "#F6C890")]
SKY_NIGHT = [(0, "#0A1028"), (0.5, "#1E2A50"), (1, "#3A3A5A")]
SKY_GREY = [(0, "#7A8A98"), (0.55, "#C4C8C4"), (1, "#D4D4CC")]
SEA_DAY = ("#7AB6C2", "#3E86A0", "#1E5A7A")
SEA_GREY = ("#8AA0A2", "#5A7A84", "#34525E")
SEA_NIGHT = ("#3A4A6A", "#22304E", "#121A30")


# ================================================================== chapter: wars, Nunuku, peace (127.6 - 213.2)
@shot("S01_isle_war", 127.6, ("smoke", 0.9))
def s01():
    t0, t1 = 127.6, 136.0; w, h = W + 900, H
    bg = sets.paper(w, h, 101)
    sea = blob(300, 2400, "#6AA8C0", 102, edge=0.6); bg = over(bg, sea, 0, 420)
    sand = blob(360, 2200, "#E0C890", 106, edge=0.6); bg = over(bg, sand, 300, 700)
    can1 = P("Polynesian voyaging canoe with a crab-claw sail, side view", 300, 3, 1.4)
    can2 = P("Polynesian voyaging canoe with a crab-claw sail, side view", 260, 4, 1.4)
    left = [S(F(420 - k * 14, 1010 + k, view="3q", arms=["down", "raise"], who=WAR), 760 + k * 110, 900 + k * 6, t_in=131.0 + k * 0.35, intro="sketch", dur=1.2, seed=k) for k in range(3)]
    right = [S(F(420 - k * 14, 1020 + k, view="3qr", arms=["raise", "down"], who=WAR), 1640 - k * 110, 900 + k * 6, t_in=131.6 + k * 0.35, intro="sketch", dur=1.2, seed=5 + k) for k in range(3)]
    red = S(blob(360, 520, "#C0302A", 105, edge=0.7), 1200, 860, t_in=C("खूनी", 133.6), intro="bloom", dur=1.2, alpha=0.75, seed=9)
    sp = [S(can1, -200, 640, path=[(t0, -200, 640), (131.5, 520, 650)], sway=1.5), S(can2, -500, 690, path=[(t0 + 0.4, -500, 690), (132.0, 300, 700)], sway=1.5, seed=2), red] + left + right
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2 + 700, H / 2, 1.06)], sp, name="isle_war")


@shot("S02_dark_times", 136.0, ("smoke", 0.8))
def s02():
    t0, t1 = 136.0, 142.2; w, h = W + 300, H + 700
    bg = sets.coast(w, h, [(0, "#0E0A1E"), (0.45, "#2A1A3A"), (0.7, "#5A2A3A"), (1, "#3A2030")], 201, sea=(h - 520, SEA_NIGHT), stars=60, clouds=5, cloud_col="#4A3A5A", under="#1A1020",
                    lands=[([(-60, h - 300), (700, h - 360), (1500, h - 330), (w + 60, h - 300), (w + 60, h + 60), (-60, h + 60)], "#3A2E2A", "#1E1610", "#5A4A3E")])
    clubs = [S(club(150, k), 520 + k * 360, h - 110 + 30 * (k % 2), rot=[(t0, -70 + 40 * k)], anchor="center", p=1.15) for k in range(3)]
    fire = S(P("small campfire of glowing embers and stones", 160, 7, 1.2), 1250, h - 250)
    eyes = lambda f, t, cam: kit.eyes(f, [(820, 300), (1180, 300)], min(1, max(0, (t - C("खाया", 140.0)) * 1.5)), glow=0.8, hw=110, hh=46) if t > C("खाया", 140.0) else f
    fx = [FX("rain", seed=2, n=260, col="#8A8AA8"), FX("smoke", at=(1250 - 150 + 0, 760), col="#1A1018", size=90, rise=700, speed=0.25, puffs=20, drift=60, seed=3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 120, h - H / 2 - 120, 1.0), (t1, W / 2 + 160, h - H / 2 - 160, 1.06)], clubs + [fire], fx=fx, post=eyes, name="dark_times")


@shot("S03_nunuku_rock", 142.2)
def s03():
    t0, t1 = 142.2, 149.4; w, h = W + 400, H + 600
    bg = sets.coast(w, h, [(0, "#4A4A7A"), (0.4, "#D88A6A"), (0.55, "#F6C080"), (1, "#FBE0A8")], 301, sea=(h - 560, ("#E8B080", "#8A7A90", "#4A5A7A")), sun=(500, h - 600, 70, "#FFE8B0"),
                    lands=[([(1100, h + 60), (1180, h - 520), (1320, h - 610), (1560, h - 600), (1740, h - 480), (1900, h - 380), (w + 60, h - 340), (w + 60, h + 60)], "#5A4A4A", "#2E2228", "#8A6A5A")])
    nun = F(560, 3001, view="3qr", arms=["down", "staff"], white=True, beard="full", who=NUN + ", holding a tall carved wooden staff")
    sp = [S(nun, 1430, h - 600, sway=0.6, breathe=0.01)]
    tab = Tab(kit.tab("NUNUKU-WHENUA", "#E8862F", "#9E4A1C", 64, 21), C("नुनुकू", 148.1) - 0.2, 1560, h - 1000, world=True)
    return Shot(t0, t1, bg, [(t0, W / 2 + 300, h - H / 2, 1.0), (145.5, W / 2 + 380, h - H / 2 - 260, 1.08), (t1, W / 2 + 440, h - H / 2 - 360, 1.18)], sp,
                fx=[FX("birds", y=200, count=6, seed=4, speed=3)], labels=[tab], name="nunuku_rock")


@shot("S04_nunuku_eyes", 149.4, ("iris", 0.6))
def s04():
    nun = dict(head=dict(hair="topknot", beard="full", age=0.75, jaw=1.15, nose=1.1, brow=1.3, skin=kit.SKIN, hair_col=("#7A7470", "#4A4440", "#A8A29E", "#1E1A18"), cloth=kit.SEAL, blush=0.1),
               yaw=-0.35, x=760, y=40, prompt="wise Polynesian chief with grey topknot and grey beard, feather in hair, fur cape, sorrowful determined face", size=1040)
    sil = [kit.silhouette_person(1.5 + 0.2 * (k % 2), "#2A0A14", ["club", "club", None][k % 3], k, stride=0.5) for k in range(5)]
    def fighters(f, t):
        a = 0.55
        for k, s in enumerate(sil):
            x = 60 + k * 140 + 25 * np.sin(t * 3 + k); f = kit.put(f, s, x, 1080 - s.shape[0] - 40 + 10 * np.sin(t * 5 + k), a)
        return f
    return shots2.Portrait(149.4, [nun], [(0, "#1A0A14"), (0.45, "#6A1A24"), (1, "#C8502E")], 401, blinks=(151.8, C("बस", 155.2) - 0.1), strokes_cols=("#3A0A1A", "#6A1A2A", "#8A3A2A"), extra=fighters)


@shot("S05_decree", 155.7)
def s05():
    t0, t1 = 155.7, 163.4; w, h = W + 500, H + 80
    bg = sets.coast(w, h, SKY_GREY, 501, sea=(560, SEA_GREY), lands=[([(-60, 760), (w + 60, 740), (w + 60, h + 60), (-60, h + 60)], "#D8C49A", "#A8946A", "#F0DCB0")])
    nun = F(470, 3002, view="front", arms=["down", "up"], white=True, beard="full", who=NUN + ", arms raised commanding")
    L = [S(F(380 - k * 18, 1050 + k, view="3q", arms=["down", "raise"], who=WAR), 330 + k * 170, 930 - k * 8, path=[(t0, 330 + k * 170, 930 - k * 8), (160.5, 250 + k * 170, 930 - k * 8)], seed=k) for k in range(3)]
    R = [S(F(380 - k * 18, 1060 + k, view="3qr", arms=["raise", "down"], who=WAR), 2050 - k * 170, 930 - k * 8, path=[(t0, 2050 - k * 170, 930 - k * 8), (160.5, 2130 - k * 170, 930 - k * 8)], seed=4 + k) for k in range(3)]
    drops = [S(club(120, 10 + k), x, 960, t_in=C("हमेशा", 159.2) + 0.15 * k, intro="drop", dur=0.6, rot=[(t0, 80 - 30 * k)], anchor="center", p=1.1) for k, x in enumerate((560, 820, 1600, 1860))]
    return Shot(t0, t1, bg, [(t0, W / 2 + 250, H / 2 + 40, 1.0), (t1, W / 2 + 250, H / 2 + 20, 1.12)], L + R + [S(nun, 1200, 900, breathe=0.012)] + drops,
                fx=[FX("dust", seed=5, n=80, col="#F2E6C8")], name="decree")


@shot("S06_law", 163.4, ("flash", 0.4))
def s06():
    t0, t1 = 163.4, 172.2; w, h = W + 300, H + 100
    bg = sets.coast(w, h, [(0, "#14141E"), (0.5, "#3A3A4E"), (1, "#5A5A62")], 601, clouds=10, cloud_col="#4A4A5A", under="#1A1A24",
                    lands=[(sets.hills(w, 800, 60, 3), "#3A4A2E", "#1E2A16", "#5A6A3E")])
    tree = tint(ISO("single huge ancient kopi tree with a human figure carved into the bark, whole tree with roots", 1300, 12, 0.8, ell=(0.5, 0.56)), "#2A2E44", 0.25)
    title = Title(["NUNUKU'S", "LAW"], "#F2E2B8", C("कानून", 170.3) - 0.6, 1160, 470, size=120, scales=[0.8, 1.2], seed=71)
    fx = [FX("rain", seed=6, n=380, col="#9AA0B0"), FX("lightning", times=[163.6, C("अंतरियां", 166.4), 167.9], x=1500, y1=500)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 60, H / 2 + 50, 1.0), (t1, W / 2 + 150, H / 2 + 30, 1.1)], [S(tree, 1160, 1180, p=1.0)], fx=fx, labels=[title], name="law")


@shot("S07_strong", 172.2)
def s07():
    t0, t1 = 172.2, 177.9; w, h = W + 1000, H + 60
    bg = sets.coast(w, h, SKY_DAY, 701, sea=(520, SEA_DAY), sun=(1700, 160, 60, "#FFF6D8"),
                    lands=[([(-60, 720), (900, 700), (2000, 730), (w + 60, 710), (w + 60, h + 60), (-60, h + 60)], "#E2CC98", "#B09868", "#F6E2B4"),
                           ([(1900, 620), (2300, 480), (2700, 470), (w + 60, 520), (w + 60, 760), (1900, 760)], "#5A7A3A", "#34501E", "#8AAA5A")])
    raft = P("Polynesian raft made of bundled flax stalks, side view", 170, 21, 2.2)
    men = [F(430, 7001, view="side", arms=["up", "up"], who=MOR + ", carrying a raft overhead, walking", stride=0.5),
           F(420, 7002, view="side", arms=["up", "up"], who=MOR + ", carrying a raft overhead, walking", stride=0.5)]
    path = lambda dx: [(t0, 300 + dx, 900), (t1, 1500 + dx, 900)]
    sp = [S(men[0], 300, 900, path=path(0), bob=(8, 1.6)), S(men[1], 560, 905, path=path(260), bob=(8, 1.6), seed=1),
          S(raft, 430, 520, path=[(t0, 430, 520), (t1, 1630, 520)], bob=(6, 1.6), seed=3),
          S(F(400, 7003, view="3qr", arms=["reach", "reach"], who=MOR + ", hauling a fishing rope"), 2300, 880, sway=1.2)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.0), (t1, W / 2 + 1000, H / 2, 1.0)], sp, fx=[FX("birds", y=160, count=5, seed=7)], name="strong")


@shot("S08_quarrel", 177.9, ("sketch", 1.0))
def s08():
    t0, t1 = 177.9, 183.4; w, h = W + 200, H
    bg = sets.coast(w, h, [(0, "#9AC0D8"), (0.6, "#E0E8E0"), (1, "#E8ECE4")], 801, lands=[(sets.hills(w, 640, 40, 8), "#7A9A4A", "#4A6A2A", "#A8C070")])
    hut = P("traditional Polynesian thatched hut, side view", 420, 31, 1.3)
    a = F(700, 8001, view="3q", arms=["down", "point"], who=MOR + ", angry, pointing")
    b = F(690, 8002, view="3qr", arms=["fist", "down"], who=MOR + ", angry, clenched fist", beard="short")
    el = F(640, 8003, view="front", arms=["down", "staff"], white=True, beard="full", who=ELDER + ", holding a wooden staff, calm")
    sp = [S(hut, 400, 700, p=0.6), S(hut, 1700, 690, p=0.6, flip=True), S(a, 600, 1110, breathe=0.015), S(b, 1460, 1110, breathe=0.015, seed=2),
          S(el, 1040, 1140, t_in=181.3, intro="rise", dur=0.6)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.06), (t1, W / 2 + 100, H / 2 + 30, 1.12)], sp, name="quarrel")


@shot("S09_duel", 183.4)
def s09():
    t0, t1 = 183.4, 192.4; w, h = W + 400, H + 100
    bg = sets.coast(w, h, [(0, "#8AB0C8"), (0.5, "#D8E2DC"), (1, "#E8ECE4")], 901, sea=(470, SEA_DAY),
                    lands=[([(-60, 560), (w + 60, 540), (w + 60, h + 60), (-60, h + 60)], "#8AAA5A", "#5A7A36", "#B0C878")])
    watchers = [S(F(260, 9100 + k, pose="seat", view=["3q", "front", "3qr"][k % 3], who=[MOR, MOR_W, ELDER][k % 3], white=(k % 3 == 2), beard="full" if k % 3 == 2 else None),
                  220 + k * 240, 640, p=0.85) for k in range(9)]
    fa = F(520, 9001, view="3q", arms=["reach", "reach"], who=MOR + ", fighting with a long wooden staff")
    fb = F(520, 9002, view="3qr", arms=["reach", "reach"], who=MOR + ", fighting with a long wooden staff", beard="short")
    staff = P("single long plain wooden fighting staff, horizontal", 50, 41, 8.0)
    tb = C("खून", 189.7)
    st = lambda k: [(t0, 20 * (-1) ** k), (184.6, -25 * (-1) ** k), (185.4, 30 * (-1) ** k), (186.3, -20 * (-1) ** k), (187.4, 35 * (-1) ** k), (188.4, -30 * (-1) ** k), (tb, 10 * (-1) ** k), (tb + 0.8, 80 * (-1) ** k)]
    drop = S(blob(26, 20, "#C0201E", 42), 1110, 610, t_in=tb, intro="pop", dur=0.2, p=1.0)
    sp = watchers + [S(fa, 880, 1000, path=[(t0, 860, 1000), (186, 900, 1000), (188, 870, 1000)], breathe=0.02), S(fb, 1380, 1000, path=[(t0, 1400, 1000), (186, 1360, 1000), (188, 1390, 1000)], breathe=0.02, seed=3),
                     S(staff, 1000, 720, rot=st(0), anchor="center"), S(staff, 1270, 700, rot=st(1), anchor="center"), drop]
    return Shot(t0, t1, bg, [(t0, W / 2 + 180, H / 2 + 60, 1.12), (tb, W / 2 + 200, H / 2 + 40, 1.22), (t1, W / 2 + 200, H / 2 + 20, 1.08)], sp, name="duel")


@shot("S10_empires", 192.4, ("iris", 0.8))
def s10():
    t0, t1 = 192.4, 207.6; w, h = W + 400, H + 200
    bg = sets.globe(w, h, 1001, cy=h * 1.45, r=h * 1.1)
    cannon = P("single old bronze cannon on wooden carriage, side view", 200, 51, 1.6)
    army = [kit.silhouette_person(0.9, "#2A1A2A", "club", k, stride=0.4) for k in range(6)]
    sp = [S(cannon, 380, 560, rot=[(t0, -14)], p=1.0), S(cannon, 1940, 560, rot=[(t0, 14)], flip=True, seed=1)]
    tz = C("कोने", 202.0)
    sp += [S(a, 620 + k * 110, 520 + abs(k - 2.5) * 12, rot=[(t0, (k - 2.5) * 4)], p=1.0, t_out=tz - 1.2, dur_out=0.6) for k, a in enumerate(army)]
    sp += [S(a, 1500 + k * 90, 520 + abs(k - 2.5) * 12, flip=True, p=1.0, t_out=tz - 1.2, dur_out=0.6) for k, a in enumerate(army)]
    isle = P("tiny green island with a small campfire and a few people sitting in a circle, top view", 140, 52, 1.6)
    sp += [S(isle, 1180, 640, t_in=C("कोने", 202.0) - 1.2, intro="pop", dur=0.6)]
    fx = [FX("smoke", at=(560, 470), col="#E8E0D8", size=40, rise=160, drift=160, speed=0.8, puffs=10, seed=8, t1=201.5),
          FX("smoke", at=(1760, 470), col="#E8E0D8", size=40, rise=160, drift=-160, speed=0.8, puffs=10, seed=9, t1=201.5)]
    tz = C("कोने", 202.0)
    cam = [(t0, W / 2 + 200, H / 2 + 80, 1.0), (tz - 1.0, W / 2 + 220, H / 2 + 120, 1.05), (tz + 1.6, 1180, 600, 3.2), (t1, 1180, 590, 3.5)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, name="empires")


@shot("S12_centuries", 207.6)
def s12():
    t0, t1 = 207.6, 213.2; w, h = W + 300, H + 80
    bg = sets.coast(w, h, [(0, "#6A9AC8"), (0.6, "#D0DCD8"), (1, "#E0E4D8")], 1201, sea=(600, SEA_DAY), clouds=4,
                    lands=[(sets.hills(w, 760, 50, 12), "#6A8A3A", "#3A5A20", "#9AB060")])
    tree = P("single big twisted kopi tree with a carved human figure on its trunk, dendroglyph, side view", 820, 61, 0.9)
    tl = C("लेकिन", 211.6)
    dk = lambda t: (0.5 - 0.5 * np.cos((t - t0) * 1.6 * 2 * np.pi)) if t < tl else 0.2
    def arcs(f, t, cam):
        ph = (t - t0) * 1.6
        for k in range(3):                                   # sun / moon arcs racing across: centuries passing
            q = (ph - k + 0.25) % 1.0; x = -150 + q * (W + 300); y = 520 - 360 * np.sin(np.pi * q)
            if t < tl: cv2.circle(f, (int(x), int(y)), 46, (1.0, 0.92, 0.62) if dk(t) < 0.5 else (0.96, 0.96, 0.9), -1, cv2.LINE_AA)
        return f
    def shade(f, t, cam):
        d = dk(t); f[..., :3] = f[..., :3] * (1 - 0.55 * d) + hexc("#1A2040") * 0.55 * d
        if t > tl:
            q = np.clip((t - tl) / 1.2, 0, 1); f[..., :3] = f[..., :3] * (1 - 0.5 * q) + hexc("#2A2A3A") * 0.5 * q
        return f
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 200, H / 2 + 40, 1.05)], [S(tree, 1300, 1080)],
                fx=[FX("rain", t0=tl + 0.4, seed=12, n=300)], pre=arcs, post=shade, name="centuries")


# ================================================================== chapter: first contact, sealers, disease (213.2 - 276.5)
def ship(h, seed=0, kind="navy"):
    pr = {"navy": "single 18th century British naval brig with full white sails, side view",
          "brig": "single two-masted merchant brig with furled sails at anchor, side view",
          "whaler": "single old whaling ship with patched sails, side view"}[kind]
    return P(pr, h, seed, 1.25)


@shot("S13_sail", 213.2, ("bleed", 0.8))
def s13():
    t0, t1 = 213.2, 220.1; w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#9AB4C8"), (0.55, "#DCE2DE"), (1, "#E4E6E0")], 1301, sea=(560, SEA_GREY), clouds=6)
    sh = ship(300, 1)
    raft = P("Polynesian raft made of bundled flax stalks, seen from behind", 200, 22, 2.0)
    f1 = F(560, 13001, pose="seat", view="back", who=MOR + ", sitting in a raft, seen from behind")
    f2 = F(520, 13002, pose="kneel", view="back", arms=["down", "point"], who=MOR + ", kneeling, pointing at the horizon, seen from behind")
    sp = [S(sh, 1250, 600, scale=[(t0, 0.35), (t1, 0.75)], path=[(t0, 1300, 590), (t1, 1180, 600)], p=0.7, sway=0.8),
          S(raft, 640, 1140, p=1.3, sway=1.0, seed=1), S(f1, 420, 1090, p=1.3, sway=0.8), S(f2, 820, 1100, p=1.3, sway=0.8, t_in=215.4, intro="fade", seed=2)]
    fx = [FX("mist", amount=0.75, speed=40, seed=5, col="#E6E8E8")]
    tab = Tab(kit.tab("NOVEMBER 1791", "#E04A9C", "#7A3B9E", 58, 5), C("1791", 214.0) + 0.1, 120, 90)
    return Shot(t0, t1, bg, [(t0, W / 2 + 120, H / 2 + 30, 1.0), (t1, W / 2 + 140, H / 2 + 30, 1.1)], sp, fx=fx, labels=[tab], name="sail")


@shot("S14_chatham", 220.1, ("wipe", 0.8))
def s14():
    t0, t1 = 220.1, 223.6; w, h = W + 900, H + 100
    bg = sets.coast(w, h, [(0, "#5A9AD0"), (0.6, "#D6E6EA"), (1, "#E8F0EE")], 1401, sea=(720, SEA_DAY), clouds=9)
    sh = ship(820, 2)
    tab = Tab(kit.tab("HMS CHATHAM", "#E8862F", "#9E4A1C", 60, 6), C("HMS", 222.1) - 0.3, 1100, 120)
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2 + 40, 1.0), (t1, W / 2 + 500, H / 2 + 20, 1.02)], [S(sh, 300, 860, path=[(t0, 300, 860), (t1, 1500, 860)], sway=1.2)],
                fx=[FX("birds", y=120, count=4, seed=14)], labels=[tab], name="chatham")


@shot("S14b_wonder", 223.6, ("bleed", 0.5))
def s14b():
    kid = dict(head=dict(hair="curly", age=0.0, jaw=0.85, nose=0.9, eye_size=1.2, skin=kit.SKIN, cloth=kit.FLAX, blush=0.25), yaw=0.35, x=180, y=220, size=860,
               expr="surprise", prompt="small Polynesian child with curly black hair, wide amazed eyes, open mouth, flax cloak")
    mum = dict(head=dict(hair="long", age=0.2, skin=kit.SKIN, cloth=kit.FLAX, blush=0.2), yaw=0.45, x=880, y=80, size=1000,
               expr="surprise", prompt="Polynesian woman with long black hair, astonished face, flax cloak", t_in=223.9)
    return shots2.Portrait(223.6, [kid, mum], [(0, "#7AB0D0"), (0.6, "#E0ECE8"), (1, "#C8D8C0")], 1402, blinks=(225.1,), strokes_cols=("#9AC0D8", "#C8DCE0", "#8AB0B8"))


@shot("S15_claim", 226.0)
def s15():
    t0, t1 = 226.0, 233.8; w, h = W + 500, H + 60
    bg = sets.coast(w, h, [(0, "#8AB0C8"), (0.55, "#D8E2DC"), (1, "#D8E2DC")], 1501, sea=(540, SEA_DAY),
                    lands=[([(-60, 700), (w + 60, 690), (w + 60, h + 60), (-60, h + 60)], "#E2CC98", "#B09868", "#F6E2B4")])
    boat = P("single wooden rowing boat pulled up on a beach, side view", 220, 71, 2.2)
    off = F(470, 15001, view="3qr", arms=["down", "carry"], who=OFFICER + ", reading a paper proclamation")
    sl = [F(430, 15002 + k, view="3q", arms="down", who=SAILOR + ", holding an oar") for k in range(2)]
    flag = shots2.flag_union(150, 240); tf = C("दावा", 229.6) - 0.6
    pole = np.zeros((700, 14, 4), np.float32); pole[..., :3] = hexc("#4A3020"); pole[..., 3] = 1
    sp = [S(boat, 520, 780), S(sl[0], 760, 830), S(sl[1], 930, 840, seed=1), S(off, 1260, 860, breathe=0.01),
          S(pole, 1460, 860), S(flag, 1540, 860, anchor="center", path=[(t0, 1540, 860 - 40), (tf, 1540, 820), (tf + 1.4, 1540, 250)], sway=3, t_in=tf - 0.2),
          S(F(760, 15010, view="back", who=MOR + ", seen from behind"), 1900, 1240, p=1.35), S(F(720, 15011, view="back", who=MOR_W + ", seen from behind"), 2160, 1250, p=1.35)]
    tab = Tab(kit.tab("CHATHAM ISLANDS", "#E8862F", "#9E4A1C", 54, 7), C("चैथम", 232.4) - 0.3, 760, 110)
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 40, 1.04), (t1, W / 2 + 500, H / 2 + 30, 1.1)], sp, labels=[tab], name="claim")


@shot("S16_net", 233.8, ("sketch", 1.1))
def s16():
    t0, t1 = 233.8, 241.2; w, h = W + 400, H
    bg = sets.paper(w, h, 1601); bg = over(bg, blob(300, 1700, "#9ACAD0", 1602, edge=0.7), 200, 640)
    net = P("single fishing net with wooden floats stretched between two hands, horizontal", 260, 81, 2.4)
    sail = F(560, 16001, view="3qr", arms=["reach", "reach"], who=SAILOR + ", pulling a fishing net")
    tama = F(560, 16002, view="3q", arms=["reach", "reach"], who=MOR + ", pulling a fishing net")
    gun = F(540, 16003, view="3qr", arms=["reach", "reach"], who=SAILOR + ", aiming a musket")
    ts = C("गोली", 237.6)
    tug = lambda x0: [(t0, x0, 900), (235.0, x0 - 30, 900), (235.8, x0 + 25, 900), (236.6, x0 - 35, 900), (ts, x0, 900)]
    sp = [S(tama, 620, 900, path=tug(620), t_out=ts + 0.8, outro="smoke", dur_out=1.6),
          S(net, 1000, 740, anchor="center", path=[(t0, 1000, 740), (235.0, 970, 740), (235.8, 1025, 740), (236.6, 965, 740), (ts, 1000, 740), (ts + 1.0, 1000, 900)], rot=[(ts, 0), (ts + 1.0, 12)]),
          S(sail, 1380, 900, path=tug(1380)), S(gun, 1800, 910, t_in=236.4, intro="sketch", dur=0.8)]
    fx = [FX("flash", times=[ts]), FX("smoke", at=(1560, 560), col="#D8D4CC", size=50, rise=200, drift=-220, speed=0.5, puffs=12, seed=16, t0=ts)]
    tab = Tab(kit.tab("TAMAKARORO", "#E8862F", "#9E4A1C", 60, 9), C("तामा", 239.5) - 0.2, 300, 150)
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2, 1.0), (t1, W / 2 + 250, H / 2, 1.06)], sp, fx=fx, labels=[tab], name="net")


@shot("S17_aftermath", 241.2, ("smoke", 0.9))
def s17():
    t0, t1 = 241.2, 246.7; w, h = W + 300, H + 60
    bg = sets.coast(w, h, SKY_DUSK, 1701, sea=(560, ("#E0A080", "#7A6A8A", "#3A4A6A")), sun=(1500, 520, 60, "#FFD8A0"),
                    lands=[([(-60, 760), (w + 60, 740), (w + 60, h + 60), (-60, h + 60)], "#B89A7A", "#7A5E48", "#D8B898")])
    net = P("single fishing net lying crumpled on wet sand", 160, 82, 2.0)
    woman = F(330, 17001, pose="kneel", view="3qr", arms=["face", "face"], who=MOR_W + ", kneeling, grieving, hands covering face")
    sh = ship(150, 3)
    sp = [S(sh, 1300, 560, p=0.6, path=[(t0, 1300, 560), (t1, 1650, 560)], scale=[(t0, 1.0), (t1, 0.7)]), S(net, 980, 900), S(woman, 520, 880, breathe=0.02)]
    def waves(f, t, cam):                                  # a wash of foam runs up the sand and back
        q = 0.5 - 0.5 * np.cos((t - t0) * 2 * np.pi / 3.2); y = int(820 + 90 * q)
        m = np.zeros((H, W), np.float32); xs = np.arange(W); ys = (y + 14 * np.sin(xs / 90 + t)).astype(np.int32)
        for x in range(0, W, 3): m[ys[x]:min(H, ys[x] + 8), x:x + 3] = 1
        m = blur(m, 5)[..., None] * 0.7; f[..., :3] = f[..., :3] * (1 - m) + m * 0.96; return f
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.06), (t1, W / 2 + 160, H / 2 + 40, 1.0)], sp, post=waves, name="aftermath")


@shot("S18_sealers", 246.7, ("bleed", 0.7))
def s18():
    t0, t1 = 246.7, 252.4; w, h = W + 900, H + 60
    bg = sets.coast(w, h, [(0, "#8AA8C0"), (0.55, "#DCE0DA"), (1, "#E0E0D8")], 1801, sea=(520, SEA_GREY),
                    lands=[([(-60, 760), (600, 700), (1200, 740), (1900, 700), (w + 60, 760), (w + 60, h + 60), (-60, h + 60)], "#6A6A66", "#3A3A38", "#9A9A90")])
    seal = P("single brown fur seal lying on a rock, side view", 170, 91, 1.6)
    wh = ship(360, 4, "whaler"); barrels = P("stack of old wooden barrels, side view", 230, 92, 1.4)
    sp = [S(wh, 2200, 560, p=0.6, sway=1.0), S(barrels, 380, 780)]
    sp += [S(seal, 900 + k * 260, 770 + 10 * k, path=[(t0, 900 + k * 260, 770 + 10 * k), (249.5, 900 + k * 260, 770 + 10 * k), (251.5 + 0.2 * k, 1150 + k * 300, 640)], flip=k % 2 == 1, seed=k,
                t_out=251.0 + 0.2 * k, dur_out=0.8) for k in range(3)]
    sp += [S(F(450, 18001 + k, view="3qr", who=SEALER, stride=0.5), 300 + k * 200, 880, path=[(t0, 100 + k * 200, 880), (t1, 1000 + k * 200, 880)], bob=(6, 1.5), seed=k) for k in range(2)]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2 + 40, 1.0), (t1, W / 2 + 900, H / 2 + 40, 1.04)], sp, fx=[FX("birds", y=150, count=8, seed=18, col="#F0F0F0")], name="sealers")


@shot("S19_sickmist", 252.4, ("bleed", 0.7))
def s19():
    t0, t1 = 252.4, 258.0; w, h = W + 400, H + 60
    bg = sets.coast(w, h, [(0, "#6A6A8A"), (0.5, "#B8A8A0"), (1, "#C8BCA8")], 1901, lands=[(sets.hills(w, 700, 40, 19), "#6A7A4A", "#3A4A28", "#8A9A60")])
    hut = P("traditional Polynesian thatched hut, side view", 380, 31, 1.3)
    crate = P("single wooden crate with a folded wool blanket on top", 200, 93, 1.2)
    sp = [S(hut, 900 + k * 420, 760 - 10 * k, p=0.85 + 0.05 * k, flip=k % 2 == 1) for k in range(3)] + [S(crate, 360, 940)]
    fx = [FX("smoke", at=(380, 760), col="#7A9A6A", size=70, rise=120, drift=900, speed=0.22, puffs=24, seed=19),
          FX("grade", keys=[(t0, "#3A4A30", 0.0), (t1, "#3A4A30", 0.3)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 60, H / 2 + 40, 1.04), (t1, W / 2 + 400, H / 2 + 40, 1.04)], sp, front_fx=fx, name="sickmist")


@shot("S20_fever", 258.0, ("smoke", 0.8))
def s20():
    t0, t1 = 258.0, 263.0; w, h = W + 200, H
    bg = sets.whare(w, h, 2001, glow=(1100, 900, 520))
    sick = P("sick old Polynesian man lying on a woven mat under a flax blanket, side view", 260, 101, 2.4)
    mum = F(520, 20001, pose="kneel", view="3qr", arms=["carry", "carry"], who=MOR_W + ", kneeling, holding a small child, worried")
    fire = P("small campfire of glowing embers and stones", 150, 7, 1.2)
    fx = [FX("glow", at=(1150, 860), col="#FF9040", r=380, amt=0.35), FX("embers", n=60, seed=20, col="#FFB060"),
          FX("grade", keys=[(t0, "#0A0608", 0.0), (t1, "#0A0608", 0.4)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.1), (t1, W / 2 + 100, H / 2 + 20, 1.2)], [S(sick, 700, 990), S(fire, 1150, 980), S(mum, 1500, 1000, breathe=0.02)], front_fx=fx, name="fever")


@shot("S21_rumour", 263.0, ("bleed", 0.7))
def s21():
    t0, t1 = 263.0, 268.0; w, h = W + 300, H
    bg = sets.coast(w, h, [(0, "#C88A5A"), (0.5, "#E8C090"), (1, "#E8D0A8")], 2101, sea=(640, ("#D0A080", "#8A7A80", "#5A5A6A")),
                    lands=[([(-60, 780), (w + 60, 770), (w + 60, h + 60), (-60, h + 60)], "#A88A6A", "#6A5038", "#C8A888")])
    sailor = F(560, 21001, view="3qr", arms=["down", "point"], who=SAILOR + ", telling a story, pointing")
    m1 = F(580, 21002, view="3q", arms="down", who=MAORI); m2 = F(560, 21003, view="3q", arms=["hip", "hip"], who=MAORI_CHIEF)
    cloud = sets.paper(760, 420, 2102); cm = warp(ellipse_mask(420, 760, 380, 210, 360, 190), 18, 60, 2103); cloud[..., 3] *= cm
    items = [(P("small green island with forests, top view", 160, 102, 1.6), 380, 220), (P("single silver fish", 70, 103, 2.0), 170, 260), (P("single brown fur seal lying down", 80, 91, 1.6), 600, 260)]
    for im, x, y in items: over(cloud, im, int(x - im.shape[1] / 2), int(y - im.shape[0] / 2))
    sp = [S(sailor, 1500, 1020, breathe=0.012), S(m1, 620, 1030), S(m2, 900, 1040, seed=2),
          S(cloud, 1180, 430, anchor="center", t_in=C("पूरब", 263.4), intro="bloom", dur=1.0, seed=21)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2, 1.05), (t1, W / 2 + 150, H / 2 - 20, 1.1)], sp, name="rumour")


@shot("S22_ears", 268.0, ("iris", 0.6))
def s22():
    war = dict(head=dict(hair="topknot", beard=None, age=0.3, jaw=1.2, nose=1.1, brow=1.35, skin=kit.SKIN, moko=True, feather="#E8862F", cloth=kit.FLAX, blush=0.05),
               yaw=0.5, x=500, y=60, size=1040, expr="stern", prompt="Maori warrior 1830s with full facial moko tattoo, topknot with feather, narrowed eyes, listening intently")
    def glow(f, t):
        a = np.clip((t - 271.5) / 2.0, 0, 1)
        if a > 0:
            yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; g = np.clip((yy - 0.55) / 0.45, 0, 1) * a * 0.5
            f = f * (1 - g[..., None]) + hexc("#C83A1A") * g[..., None]
        return f
    return shots2.Portrait(268.0, [war], [(0, "#1A1418"), (0.6, "#4A2A2A"), (1, "#6A3A2A")], 2201, blinks=(270.2, 274.0), strokes_cols=("#2A1A1A", "#4A2A2A", "#5A3020"), extra=glow)


# ================================================================== chapter: the Musket Wars (276.5 - 320.3)
@shot("S23_muskettitle", 276.5, ("smoke", 0.9))
def s23():
    t0, t1 = 276.5, 284.0; w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#0A0610"), (0.45, "#3A1424"), (0.7, "#A83A1A"), (1, "#3A1A10")], 2301, clouds=6, cloud_col="#3A1A2A", under="#120810",
                    lands=[(sets.hills(w, 800, 30, 23), "#1A0E0C", "#0A0606", "#2A1A14")])
    pal = P("wooden palisade fence of a Maori pa fortress with carved posts, side view", 380, 111, 3.0)
    title = Title(["THE MUSKET", "WARS"], "#E8742A", C("Musket", 281.6) - 0.7, 1100, 360, size=130, scales=[0.85, 1.3], seed=72)
    fx = [FX("glow", at=(960, 760), col="#FF7020", r=520, amt=0.5), FX("smoke", at=(900, 700), col="#1A0E12", size=110, rise=600, drift=200, speed=0.2, puffs=22, seed=23), FX("embers", n=140, seed=23)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 60, 1.0), (t1, W / 2 + 200, H / 2 + 30, 1.06)], [S(silh(pal, "#140A0A"), 1100, 860)], fx=fx, labels=[title], name="muskettitle")


@shot("S24_trade", 284.0, ("bleed", 0.7))
def s24():
    t0, t1 = 284.0, 288.6; w, h = W + 300, H + 60
    bg = sets.coast(w, h, SKY_DAY, 2401, sea=(560, SEA_DAY), lands=[([(-60, 740), (w + 60, 730), (w + 60, h + 60), (-60, h + 60)], "#E2CC98", "#B09868", "#F6E2B4")])
    tr = F(620, 24001, view="3qr", arms=["down", "reach"], who=TRADER + ", offering a musket")
    ch = F(640, 24002, view="3q", arms=["reach", "down"], who=MAORI_CHIEF + ", reaching out")
    mus = P("single old flintlock musket, side view", 90, 112, 5.0)
    flax = P("bundles of dressed flax fibre tied with cord", 180, 113, 1.4); pig = P("single black pig standing, side view", 150, 114, 1.5)
    sh = ship(260, 5, "brig")
    sp = [S(sh, 1600, 600, p=0.6, sway=1), S(flax, 500, 1000), S(pig, 300, 990, path=[(t0, 300, 990), (t1, 360, 990)], bob=(4, 2)),
          S(ch, 780, 1060), S(tr, 1400, 1060), S(mus, 1180, 720, anchor="center", path=[(t0, 1240, 720), (285.2, 1240, 720), (286.8, 960, 730)], rot=[(t0, 8), (286.8, -6)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 120, H / 2 + 20, 1.08), (t1, W / 2 + 120, H / 2 + 20, 1.14)], sp, name="trade")


@shot("S25_spread", 288.6, ("bleed", 0.6))
def s25():
    t0, t1 = 288.6, 292.0; w, h = W + 200, H + 200
    bg = sets.desk(w, h, 2501); mp, xy = sets.nz_map(1400, 1000, 2502, ppd=62, chatham=False); bg = over(bg, mp, 360, 140)
    nz = np.maximum(poly_mask(1000, 1400, [xy(lo, la) for lo, la in shots.NZ_N]), poly_mask(1000, 1400, [xy(lo, la) for lo, la in shots.NZ_S]))
    red = np.zeros((1000, 1400, 4), np.float32); red[..., :3] = hexc("#B8302A"); red[..., 3] = nz * 0.6
    yy = np.arange(1000, dtype=np.float32)[:, None]
    def spread(img, t):
        q = np.clip((t - t0) / (t1 - t0 - 0.3), 0, 1); img[..., 3] *= np.clip((q * 1100 - yy) / 120, 0, 1); return img
    mus = P("single old flintlock musket, side view", 60, 112, 5.0)
    sp = [S(red, 1060, 1140, fx=spread), *[S(mus, 360 + x, 140 + y, t_in=t0 + 0.4 * k, intro="drop", dur=0.4, rot=[(t0, 30 - 20 * k)], anchor="center")
                                            for k, (x, y) in enumerate([xy(174.0, -35.6), xy(175.5, -37.5), xy(176.8, -38.8), xy(174.8, -40.6)])]]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 100, 1.0), (t1, W / 2 + 100, H / 2 + 120, 1.08)], sp, name="spread")


@shot("S26_refugees", 292.0, ("bleed", 0.7))
def s26():
    t0, t1 = 292.0, 297.9; w, h = W + 600, H + 60
    bg = sets.coast(w, h, SKY_DUSK, 2601, sun=(400, 600, 50, "#FFD8A0"), lands=[(sets.hills(w, 680, 50, 26), "#4A3A3A", "#2A1E20", "#6A5050"),
                                                                            (sets.hills(w, 860, 30, 27), "#2E2626", "#161012", "#4A3A3A")])
    walkers = [F(420 - 30 * (k % 3), 26001 + k, view="side", arms=["carry", "carry"] if k % 2 else "down", who=["tired Maori woman refugee carrying a bundle", "tired Maori man refugee with a musket", MOR_K][k % 3], stride=0.5) for k in range(6)]
    sp = [S(silh(im, "#1A1012"), 300 + k * 230, 880, path=[(t0, 300 + k * 230, 880), (t1, 900 + k * 230, 880)], bob=(5, 1.4), seed=k) for k, im in enumerate(walkers)]
    fx = [FX("glow", at=(1650, 640), col="#FF6A20", r=260, amt=0.45), FX("smoke", at=(1650, 600), col="#2A1A1A", size=60, rise=400, drift=120, speed=0.25, puffs=14, seed=26)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 300, H / 2 + 40, 1.0), (t1, W / 2 + 600, H / 2 + 40, 1.0)], sp, fx=fx, name="refugees")


@shot("S27_tribes", 297.9, ("bleed", 0.7))
def s27():
    t0, t1 = 297.9, 304.5; w, h = W + 700, H + 500
    bg = sets.desk(w, h, 2701); mp, xy = sets.nz_map(1900, 1400, 2702, lon0=174.5, lat0=-39.6, ppd=150, chatham=False); bg = over(bg, mp, 250, 40)
    X = lambda lo, la: (xy(lo, la)[0] + 250, xy(lo, la)[1] + 40)
    cone = np.zeros((220, 260, 4), np.float32); L = Layer(220, 260); L.part(shape(220, 260, [(10, 210), (130, 20), (250, 210)]), "#6A7A5A", "#3A4A2E", (-0.6, -0.5), 8, 3, line="#2A2414", lw=3)
    L.fill(shape(220, 260, [(95, 75), (130, 20), (165, 75), (140, 65), (120, 80)]), "#F4F0E8"); cone = L.finish(4)
    tx, ty = X(174.06, -39.3); tx += 90
    c1 = F(300, 27001, view="front", arms=["down", "staff"], who=MAORI_CHIEF + ", standing figurine"); c2 = F(300, 27002, view="front", arms=["hip", "hip"], who=MAORI + ", standing figurine")
    sp = [S(cone, tx, ty + 60), S(c1, tx - 220, ty + 260, t_in=C("गाती", 299.5) - 0.2, intro="drop", dur=0.5, shadow=0.5), S(c2, tx + 200, ty + 270, t_in=C("गाती", 300.7) - 0.2, intro="drop", dur=0.5, shadow=0.5)]
    labs = [Tab(kit.tab("NGĀTI MUTUNGA", "#E8862F", "#9E4A1C", 44, 41), C("गाती", 299.5), tx - 520, ty - 140, world=True),
            Tab(kit.tab("NGĀTI TAMA", "#E04A9C", "#7A3B9E", 44, 42), C("गाती", 300.7), tx + 260, ty - 40, world=True),
            Tab(kit.tab("TARANAKI", "#F2C230", "#B8861E", 46, 43), C("तराना", 302.9), tx, ty + 330, world=True)]
    return Shot(t0, t1, bg, [(t0, tx, ty + 80, 0.9), (t1, tx, ty + 60, 1.05)], sp, labels=labs, name="tribes")


@shot("S28_wellington", 304.5, ("bleed", 0.7))
def s28():
    t0, t1 = 304.5, 312.4; w, h = W + 500, H + 60
    bg = sets.coast(w, h, [(0, "#8AA0B8"), (0.55, "#D0D4D0"), (1, "#D8D8D0")], 2801, sea=(560, SEA_GREY),
                    lands=[(sets.hills(w, 520, 80, 28), "#5A6A4A", "#34402A", "#7A8A60"), ([(-60, 760), (w + 60, 740), (w + 60, h + 60), (-60, h + 60)], "#8A7A5A", "#5A4A34", "#AA9A76")])
    pile = P("pile of old muskets, blankets and iron axes on the ground", 200, 121, 1.8)
    a = [F(560, 28001, view="3q", arms=["down", "point"], who=MAORI + ", angry, pointing"), F(540, 28002, view="3q", arms="down", who=MAORI)]
    b = [F(570, 28003, view="3qr", arms=["fist", "down"], who=MAORI_CHIEF + ", angry"), F(530, 28004, view="3qr", arms="down", who=MAORI)]
    sp = [S(pile, 1240, 960), S(a[0], 820, 1010, breathe=0.015), S(a[1], 560, 990), S(b[0], 1660, 1010, breathe=0.015, seed=3), S(b[1], 1920, 990)]
    tab = Tab(kit.tab("WELLINGTON", "#F4ECD8", "#B8A880", 52, 44), C("वेलिंग्टन", 306.7) - 0.2, 140, 110)
    fx = [FX("grade", keys=[(t0, "#6A2A1A", 0.0), (t1, "#6A2A1A", 0.18)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 250, H / 2 + 40, 1.0), (t1, W / 2 + 250, H / 2 + 60, 1.12)], sp, front_fx=fx, labels=[tab], name="wellington")


@shot("S29_plan", 312.4, ("smoke", 0.8))
def s29():
    t0, t1 = 312.4, 320.3; w, h = W + 300, H
    bg = sets.whare(w, h, 2901, glow=(1150, 820, 480))
    ch = F(600, 29002, view="3qr", arms=["down", "point"], who=MAORI_CHIEF + ", pointing down at a drawing on the ground")
    sit = [F(330, 29010 + k, pose="seat", view=["3q", "3qr", "back"][k % 3], who=MAORI) for k in range(4)]
    isle = np.zeros((260, 520, 4), np.float32); Li = Layer(260, 520); Li.line([(40, 150), (120, 70), (260, 50), (400, 90), (480, 160), (380, 220), (220, 210), (90, 200), (40, 150)], 6, "#F2DCA8", taper=(1, 1, 1)); isle = Li.img
    fish = P("simple chalk line drawing of a fish", 70, 122, 2.0)
    sp = [S(sit[0], 420, 980), S(sit[1], 1880, 980, seed=1), S(isle, 1150, 1000, t_in=C("द्वीप", 315.6) - 0.6, intro="wipe", dur=1.6, p=1.0),
          S(fish, 1060, 930, t_in=317.6, intro="pop", dur=0.4), S(fish, 1260, 940, t_in=318.1, intro="pop", dur=0.4, flip=True), S(ch, 1560, 1020, breathe=0.015)]
    fx = [FX("glow", at=(1150, 820), col="#FF9040", r=420, amt=0.35), FX("embers", n=50, seed=29)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 20, 1.0), (t1, W / 2 + 200, H / 2 + 80, 1.12)], sp, front_fx=fx, name="plan")


# ================================================================== chapter: the Rodney (320.3 - 350.1)
@shot("S30_rodney", 320.3, ("bleed", 0.8))
def s30():
    t0, t1 = 320.3, 327.5; w, h = W + 700, H + 60
    bg = sets.coast(w, h, [(0, "#7A8A9A"), (0.55, "#C8CCC8"), (1, "#C8CCC4")], 3001, sea=(600, SEA_GREY), clouds=7,
                    lands=[([(1900, 610), (2200, 470), (2500, 440), (w + 60, 500), (w + 60, 640), (1900, 640)], "#4A5A44", "#2A3428", "#6A7A5A")])
    rod = ship(560, 6, "brig"); waka = P("Maori war canoe full of paddling warriors, side view", 170, 131, 3.0)
    sp = [S(rod, 1500, 860, sway=0.8, p=0.9)]
    sp += [S(waka, -300 - k * 400, 960 + 40 * k, path=[(t0, -300 - k * 420, 960 + 40 * k), (325.5, 900 - k * 300, 940 + 40 * k)], p=1.0 + 0.1 * k, bob=(4, 0.8), seed=k) for k in range(3)]
    sp += [S(F(170, 30010 + k, view="3qr", arms=["up", "up"], who=SAILOR + ", hands raised in surrender"), 1420 + k * 70, 620, t_in=C("कब्जा", 326.0) - 0.3, intro="rise", dur=0.4, p=0.9) for k in range(2)]
    labs = [Tab(kit.tab("NOVEMBER 1835", "#E04A9C", "#7A3B9E", 58, 11), C("1835", 321.2), 120, 90), Tab(kit.tab("RODNEY", "#E8862F", "#9E4A1C", 56, 12), C("रौडनी", 324.0) - 0.2, 1500, 300, world=True, p=0.9)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 300, H / 2 + 40, 1.0), (t1, W / 2 + 600, H / 2 + 40, 1.08)], sp, labels=labs, name="rodney")


@shot("S31_cutaway", 327.5, ("sketch", 1.0))
def s31():
    t0, t1 = 327.5, 335.2; w, h = W + 200, H
    bg = sets.paper(w, h, 3101)
    cut = P("cross-section cutaway diagram of a wooden sailing ship hull showing the decks and cargo hold, side view", 640, 132, 1.9)
    tc = C("470", 333.2); rng = np.random.default_rng(31); pts = [(rng.uniform(-0.36, 0.36), rng.uniform(-0.05, 0.22)) for _ in range(470)]
    def heads(f, t, cam):
        n = int(470 * np.clip((t - 329.0) / max(0.5, tc - 329.0), 0, 1)); x0, y0, z = stage.to_screen(1100, 560, cam, 1.0)
        for k in range(n):
            dx, dy = pts[k]; cv2.circle(f, (int(x0 + dx * 1150 * z), int(y0 + dy * 640 * z)), int(5 * z), (0.25, 0.15, 0.1), -1, cv2.LINE_AA)
        return f
    cnt = Text(lambda t: f"{int(470 * np.clip((t - 329.0) / max(0.5, tc - 329.0), 0, 1))}" if t > 329.0 else "", "#B8302A", 1640, 880, size=120, t=329.0)
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.0), (t1, W / 2 + 100, H / 2, 1.06)], [S(cut, 1100, 900)], post=heads, labels=[cnt], name="cutaway")


@shot("S32_hold", 335.2, ("smoke", 0.8))
def s32():
    t0, t1 = 335.2, 342.3; w, h = W + 400, H
    bg = sets.hold(w, h, 3201)
    ppl = [F(380, 32001, pose="seat", view="3q", arms=["carry", "carry"], who=MOR_W.replace("Moriori", "Maori") + ", holding a baby, frightened"),
           F(260, 32002, pose="seat", view="3qr", who="small Maori child, frightened, wrapped in a blanket"),
           F(420, 32003, pose="seat", view="3q", arms="knees", who=MAORI + ", sitting, exhausted"),
           F(400, 32004, pose="seat", view="front", who=SICK)]
    mus = P("several old muskets and axes leaning against a wooden wall", 360, 133, 0.9); bar = P("single empty wooden water barrel lying on its side", 160, 134, 1.4)
    sp = [S(mus, 300, 900), S(ppl[2], 620, 960), S(ppl[0], 980, 970, breathe=0.02), S(ppl[1], 1260, 980, breathe=0.02, seed=2), S(ppl[3], 1580, 960, breathe=0.02, seed=3), S(bar, 1900, 990)]
    fx = [FX("lantern", at=(1100, 40), len=200, r=560, dark=0.3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2, 1.04), (t1, W / 2 + 350, H / 2 + 10, 1.1)], sp, front_fx=fx, name="hold")


@shot("S33_storm", 342.3, ("wave", 0.7))
def s33():
    t0, t1 = 342.3, 350.1; w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#0E1420"), (0.5, "#2A3448"), (1, "#3A4458")], 3301, sea=(560, ("#3A4A5A", "#22303E", "#101820")), clouds=12, cloud_col="#3A4252", under="#10141C")
    rod = ship(420, 6, "brig")
    tb = C("वापस", 347.4)
    sp = [S(rod, 900, 760, rot=[(t0 + k * 0.7, 7 * (-1) ** k) for k in range(12)], path=[(t0, 700, 760), (tb, 1300, 760)], t_out=tb, dur_out=0.6),
          S(rod, 1500, 760, rot=[(t0 + k * 0.7, -6 * (-1) ** k) for k in range(12)], path=[(tb, 1500, 760), (t1, 900, 760)], flip=True, t_in=tb + 0.2, intro="fade", seed=4)]
    cnt = Text(lambda t: "+430" if t > tb + 0.6 else "", "#F2E2B8", 1600, 260, size=130, t=tb + 0.6)
    fx = [FX("rain", seed=33, n=420, col="#8A96A8", ang=22), FX("lightning", times=[343.2, 346.0], x=1400, y1=520)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 150, H / 2 + 40, 1.05)], sp, fx=fx, labels=[cnt], name="storm")


# ================================================================== chapter: arrival, kindness, betrayal (350.1 - 387.9)
@shot("S34_landing", 350.1, ("bleed", 0.8))
def s34():
    t0, t1 = 350.1, 358.4; w, h = W + 500, H + 80
    bg = sets.coast(w, h, SKY_GREY, 3401, sea=(520, SEA_GREY), lands=[([(-60, 700), (w + 60, 690), (w + 60, h + 60), (-60, h + 60)], "#C8B48A", "#98845E", "#E0CCA0")])
    rod = ship(260, 6, "brig")
    sick = [F(380 - 20 * (k % 2), 34001 + k, view=["3q", "front", "3qr"][k % 3], who=SICK, stride=0.3) for k in range(4)]
    lying = P("exhausted Maori man lying on the sand wrapped in a blanket", 140, 141, 2.6)
    sp = [S(rod, 1600, 540, p=0.6, sway=0.8), S(lying, 980, 820)]
    sp += [S(im, 700 + k * 260, 800 + 6 * k, path=[(t0, 760 + k * 260, 760), (t1, 640 + k * 260, 810)], bob=(3, 0.8), seed=k) for k, im in enumerate(sick)]
    sp += [S(F(820, 34010, view="back", who=MOR + ", watching, seen from behind"), 260, 1260, p=1.35), S(F(760, 34011, view="back", who=MOR_W + ", seen from behind"), 2200, 1280, p=1.35)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 250, H / 2 + 40, 1.0), (t1, W / 2 + 250, H / 2 + 40, 1.12)], sp, name="landing")


@shot("S35_choice", 358.4, ("bleed", 0.6))
def s35():
    t0, t1 = 358.4, 366.1; w, h = W + 200, H
    bg = sets.coast(w, h, [(0, "#8A9AB0"), (0.55, "#D8D8D0"), (1, "#D8D4C8")], 3501, sea=(620, SEA_GREY))
    tl = C("लेकिन", 362.8)
    young = F(860, 35001, view="3qr", arms=["down", "fist"], who=MOR + ", young, angry, gripping a wooden club")
    calm = F(860, 35001, view="3qr", arms=["down", "down"], who=MOR + ", young, calm, lowered head")
    el = F(880, 35002, view="3q", arms=["down", "reach"], white=True, beard="full", who=ELDER + ", hand on the young man's arm, shaking head")
    sp = [S(young, 1250, 1180, swaps=[(tl + 1.0, calm)], breathe=0.02), S(el, 700, 1200, t_in=tl - 0.8, intro="rise", dur=0.6, breathe=0.015)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 60, 1.12), (t1, W / 2 + 100, H / 2 + 40, 1.04)], sp, name="choice")


@shot("S36_care", 366.1, ("sketch", 0.9))
def s36():
    t0, t1 = 366.1, 371.5; w, h = W + 900, H
    bg = sets.paper(w, h, 3601)
    v1 = blob(560, 760, "#E8C890", 3602); over(v1, P("Polynesian woman kneeling, feeding soup to a sick man lying on a mat", 420, 142, 1.5), 90, 90)
    v2 = blob(560, 640, "#B8D8C0", 3603); over(v2, F(420, 36001, view="3q", arms=["carry", "carry"], who=MOR + ", carrying a sick child in his arms"), 200, 80)
    v3 = blob(560, 760, "#E8B8A0", 3604); over(v3, P("woven flax basket full of fish next to a cooking fire", 300, 143, 1.6), 200, 160)
    sp = [S(v1, 560, 560, anchor="center", t_in=t0 + 0.1, intro="bloom", dur=1.0, seed=1), S(v2, 1300, 520, anchor="center", t_in=C("देखभाल", 367.8), intro="bloom", dur=1.0, seed=2),
          S(v3, 2060, 560, anchor="center", t_in=C("सहारा", 370.0) - 0.4, intro="bloom", dur=1.0, seed=3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 60, H / 2, 1.0), (t1, W / 2 + 880, H / 2, 1.02)], sp, name="care")


@shot("S37_claiming", 371.5, ("bleed", 0.7))
def s37():
    t0, t1 = 371.5, 379.5; w, h = W + 800, H + 60
    bg = sets.coast(w, h, [(0, "#7A9AB8"), (0.55, "#D0D8D0"), (1, "#D8DCD0")], 3701, lands=[(sets.hills(w, 640, 40, 37), "#7A8A4A", "#4A5A2A", "#9AAA6A")])
    stake = P("single wooden boundary stake post with flax tied to it", 200, 151, 0.4)
    ch = F(560, 37001, view="side", arms=["down", "point"], who=MAORI_CHIEF + ", walking, pointing across the land", stride=0.5)
    wk = F(520, 37002, view="side", who=MAORI + ", walking", stride=0.5)
    sp = [S(ch, 300, 940, path=[(t0, 300, 940), (t1, 1900, 940)], bob=(6, 1.4)), S(wk, 80, 930, path=[(t0, 60, 930), (t1, 1650, 930)], bob=(6, 1.4), seed=2)]
    sp += [S(stake, 500 + k * 280, 930, t_in=t0 + 0.6 + k * 0.9, intro="drop", dur=0.35) for k in range(7)]
    sp += [S(F(300, 37010 + k, view="back", who=[MOR, MOR_W][k % 2]), 2000 + k * 140, 760, p=0.85, t_in=376.0, intro="fade") for k in range(3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 800, H / 2 + 40, 1.04)], sp, name="claiming")


@shot("S38_enslaved", 379.5, ("smoke", 0.8))
def s38():
    t0, t1 = 379.5, 387.9; w, h = W + 200, H + 300
    bg = sets.coast(w, h, [(0, "#3A2A4A"), (0.5, "#A8706A"), (1, "#C89080")], 3801, lands=[([(-60, 760), (w + 60, 760), (w + 60, h + 60), (-60, h + 60)], "#6A5040", "#3A2A20", "#8A6A54")])
    kneel = [F(420 - 10 * k, 38001 + k, pose="kneel", view="3q", arms="down", bow=0.4, who=MOR + ", kneeling, head bowed") for k in range(4)]
    shadow = np.zeros((900, 360, 4), np.float32); shadow[..., 3] = cv2.GaussianBlur(cv2.resize(F(900, 38010, view="side", who=MAORI)[..., 3], (360, 900)), (0, 0), 6) * 0.65
    shadow = cv2.warpAffine(shadow, np.float32([[1, 0.9, 0], [0, 0.35, 0]]), (1200, 320))
    sp = [S(im, 500 + k * 330, 900, breathe=0.015, seed=k) for k, im in enumerate(kneel)]
    sp += [S(shadow, 1000, 1000, path=[(t0, 1800, 1000), (383.0, 1100, 1000)])]
    fx = [FX("grade", keys=[(t0, "#2A1A2A", 0.0), (383.5, "#2A1A2A", 0.0), (t1, "#2A1A2A", 0.45)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 300, 1.06), (384.5, W / 2 + 100, H / 2 + 300, 1.06), (t1, W / 2 + 100, H / 2, 1.0)], sp, front_fx=fx, name="enslaved")


# ================================================================== chapter: Te Awapātiki (387.9 - 416.8)
@shot("S39_awapatiki", 387.9, ("bleed", 0.9))
def s39():
    t0, t1 = 387.9, 394.5; w, h = W + 400, H + 100
    bg = sets.coast(w, h, [(0, "#2A2A5A"), (0.4, "#8A5A7A"), (0.6, "#E0906A"), (1, "#F0B080")], 3901, sea=(380, ("#C08A7A", "#6A5A7A", "#3A3A5A")),
                    lands=[([(-60, 430), (w + 60, 420), (w + 60, h + 60), (-60, h + 60)], "#5A5A3A", "#34341E", "#7A7A50")])
    crowd = kit.crowd_seated(w, h, 7, 391, 520, 860, s0=0.12, s1=0.42, rim="#F0B080", variants=10)
    tor = [S(P("single flaming torch on a wooden pole", 150, 161, 0.3), 260 + k * 380, 560 + 70 * (k % 2), sway=2, seed=k) for k in range(6)]
    hill = np.zeros((h, w, 4), np.float32); cv2.fillPoly(hill, [np.int32([(-60, h + 60), (-60, 900), (500, 860), (1100, 940), (1600, 1000), (w + 60, 1010), (w + 60, h + 60)])], (0.1, 0.07, 0.09, 1), cv2.LINE_AA)
    tor += [S(hill, w / 2, h, p=1.25), S(silh(F(560, 39001, view="back", white=True, beard="full", who=ELDER + ", seen from behind, holding a staff", arms=["down", "staff"]), "#140C10"), 520, 930, p=1.25),
            S(silh(F(520, 39002, view="back", who=MOR + ", seen from behind"), "#140C10"), 760, 920, p=1.25)]
    fx = [FX("embers", n=80, seed=39, col="#FFB060")]
    tab = Tab(kit.tab("TE AWAPĀTIKI", "#E8862F", "#9E4A1C", 60, 31), C("आवापाती", 388.4) - 0.2, 120, 90)
    return Shot(t0, t1, [(bg, 1.0), (crowd, 1.0)], [(t0, W / 2 + 200, H / 2 + 50, 1.0), (t1, W / 2 + 200, H / 2 + 90, 1.08)], tor, fx=fx, labels=[tab], name="awapatiki")


@shot("S40_youth", 394.5, ("bleed", 0.6))
def s40():
    t0, t1 = 394.5, 400.5; w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#3A3A6A"), (0.5, "#C07A6A"), (1, "#E8A880")], 4001, lands=[([(-60, 640), (w + 60, 630), (w + 60, h + 60), (-60, h + 60)], "#5A5A3A", "#34341E", "#7A7A50")])
    seat = [S(F(330, 40010 + k, pose="seat", view=["3q", "back", "3qr"][k % 3], who=[MOR, ELDER][k % 2], white=k % 2 == 1, beard="full" if k % 2 else None), 160 + k * 300, 1000 + 30 * (k % 2), p=1.1) for k in range(7)]
    rise = [S(F(560, 40001 + k, view=["3q", "front", "3qr"][k], arms=["down", "raise"], who=MOR + ", young, angry, fist raised"), 600 + k * 420, 960, t_in=395.2 + k * 0.9, intro="rise", dur=0.5, breathe=0.02, seed=k)
            for k in range(3)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 40, 1.04), (t1, W / 2 + 150, H / 2 + 40, 1.12)], rise + seat, name="youth")


@shot("S41_chiefs", 400.5, ("iris", 0.7))
def s41():
    t0, t1 = 400.5, 408.3; w, h = W + 200, H + 200
    bg = sets.coast(w, h, [(0, "#4A5A8A"), (0.5, "#C8A0A0"), (1, "#F0C8A0")], 4101, clouds=7,
                    lands=[([(-60, 1100), (w + 60, 1080), (w + 60, h + 60), (-60, h + 60)], "#4A4A30", "#2A2A1A", "#6A6A44")])
    tor = F(820, 41001, view="3q", arms=["down", "staff"], beard="full", who="Moriori chief, dark grey topknot and beard, fur cape, holding a carved staff, resolute")
    tap = F(800, 41002, view="3qr", arms=["staff", "up"], beard="short", who="Moriori chief, black topknot, short beard, straw cape, holding a carved staff, one hand raised")
    nun = tint(F(900, 3001, view="3qr", arms=["down", "staff"], white=True, beard="full", who=NUN + ", holding a tall carved wooden staff"), "#F0E0C0", 0.35)
    sp = [S(nun, 1150, 820, alpha=0.32, t_in=C("नुनुकु", 404.0), intro="fade", dur=1.5, p=0.6), S(tor, 700, 1200, breathe=0.012), S(tap, 1400, 1200, t_in=C("तापाता", 401.1), intro="rise", dur=0.5, breathe=0.012, seed=2)]
    labs = [Tab(kit.tab("TŌREA", "#E8862F", "#9E4A1C", 60, 31), C("तोरिया", 400.5), 220, 140), Tab(kit.tab("TAPATA", "#E04A9C", "#7A3B9E", 60, 32), C("तापाता", 401.1) + 0.1, 1450, 140)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 200, 1.0), (t1, W / 2 + 100, H / 2 + 160, 1.06)], sp, labels=labs, name="chiefs")


@shot("S42_laiddown", 408.3, ("bleed", 0.7))
def s42():
    t0, t1 = 408.3, 416.8; w, h = W + 200, H + 200
    bg = sets.grass_strip(w, h, 4201); g = np.dstack([np.ones((h, w, 3), np.float32) * hexc("#5A7A34"), np.ones((h, w), np.float32)])
    kit.strokes(g, np.ones((h, w), np.float32), ["#4A6A2A", "#7A9A44", "#3A5420", "#8AAA54"], 3000, (20, 60), (3, 6), -80, 30, 0.6, 4202)
    sp = [S(club(170, 20 + k), 1060 + 330 * np.cos(2 * np.pi * k / 8), 640 + 240 * np.sin(2 * np.pi * k / 8), rot=[(t0, 90 + 45 * k)], anchor="center", t_in=t0 + 0.4 + 0.5 * k, intro="drop", dur=0.4, shadow=0.5)
          for k in range(8)]
    td = C("अत्याचारों", 415.0) - 2.0
    def dark(f, t, cam):
        q = np.clip((t - td) / 2.0, 0, 1)
        if q > 0:
            yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32); r = np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 2
            m = cv2.resize(np.clip((r - (1.3 - 1.4 * q)) / 0.2, 0, 1), (W, H))[..., None]; f[..., :3] = f[..., :3] * (1 - m) + hexc("#140A0E") * m
        return f
    return Shot(t0, t1, g, [(t0, W / 2 + 100, H / 2 + 100, 1.15), (t1, W / 2 + 100, H / 2 + 100, 1.0)], sp, post=dark, name="laiddown")


# ================================================================== chapter: atrocity, the count (416.8 - 457.3)
@shot("S43_ash", 416.8, ("smoke", 0.8))
def s43():
    t0, t1 = 416.8, 423.4; w, h = W + 300, H
    bg = sets.paper(w, h, 4301); bg = over(bg, blob(700, 2000, "#B8A8A8", 4302, edge=0.8), 100, 260)
    row = [silh(F(460 - 20 * (k % 2), 43001 + k, view=["front", "3q", "3qr"][k % 3], who=[MOR, MOR_W, MOR_K, ELDER][k % 4], white=k % 4 == 3), "#3A3036") for k in range(7)]
    sp = [S(im, 300 + k * 250, 900, t_out=417.6 + 0.55 * k, outro="smoke", dur_out=1.4, seed=k) for k, im in enumerate(row)]
    mask = P("carved wooden face mask with its mouth bound shut by flax rope", 420, 171, 0.9)
    sp += [S(mask, 1100, 760, anchor="center", t_in=C("जबान", 421.6) - 0.6, intro="bloom", dur=0.8, seed=9)]
    fx = [FX("dust", n=160, seed=43, col="#5A4A50")]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.0), (t1, W / 2 + 150, H / 2, 1.06)], sp, fx=fx, name="ash")


@shot("S44_hands", 423.4, ("bleed", 0.6))
def s44():
    t0, t1 = 423.4, 429.0; w, h = W, H
    bg = np.dstack([pt.gradient_v(h, w, [(0, "#3A2A2A"), (1, "#7A5A4A")]), np.ones((h, w), np.float32)])
    big = P("adult brown hand reaching to the right, open fingers, side view", 380, 181, 1.6); small = P("small child's brown hand reaching to the left, side view", 260, 182, 1.5)
    tp = C("तोर", 424.3)
    def crack(f, t, cam):
        q = np.clip((t - tp) / 3.0, 0, 1)
        if q > 0:
            rng = np.random.default_rng(44); ys = np.linspace(0, H, 24); xs = W / 2 + np.cumsum(rng.uniform(-30, 30, 24)) * 0.6
            wid = 4 + 60 * ease(q); pts = [(x - wid / 2 * (0.6 + 0.4 * np.sin(k)), y) for k, (x, y) in enumerate(zip(xs, ys))] + [(x + wid / 2, y) for x, y in zip(xs[::-1], ys[::-1])]
            cv2.fillPoly(f, [np.int32(pts)], (0.06, 0.03, 0.03), cv2.LINE_AA)
        return f
    sp = [S(big, 760, 560, anchor="center", path=[(t0, 860, 560), (tp, 860, 560), (t1, 420, 600)]), S(small, 1150, 560, anchor="center", path=[(t0, 1060, 560), (tp, 1060, 560), (t1, 1520, 520)])]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2, H / 2, 1.05)], sp, pre=crack, name="hands")


@shot("S45_record", 429.0, ("bleed", 0.7))
def s45():
    t0, t1 = 429.0, 437.0; w, h = W + 200, H
    bg = sets.whare(w, h, 4501, glow=(900, 700, 420), dark=0.15)
    el = F(600, 45001, pose="seat", view="3qr", white=True, beard="full", arms=["down", "reach"], who=ELDER + ", sitting, dictating names, sad")
    pap = sets.parchment(560, 720, 4502)
    def write(img, t):
        n = int(np.clip((t - 430.0) / 6.0, 0, 1) * 16)
        for k in range(n):
            y = 80 + k * 38; x1 = 80 + (420 - 60 * (k % 3)) * min(1, (t - 430.0 - k * 6.0 / 16) * 3)
            for x in range(80, int(x1), 26): cv2.line(img, (x, y), (x + 18, y + (2 if (x // 26) % 2 else -2)), (0.2, 0.12, 0.08, 1), 2, cv2.LINE_AA)
        return img
    candle = P("single lit candle in a simple holder", 160, 191, 0.5)
    sp = [S(el, 620, 1000, breathe=0.015), S(pap, 1300, 1040, fx=write), S(candle, 1660, 920)]
    fx = [FX("glow", at=(1660, 720), col="#FFB060", r=300, amt=0.4)]
    tab = Tab(kit.tab("1835 – 1862", "#F4ECD8", "#B8A880", 52, 45), C("1835", 434.0) - 0.2, 1400, 110)
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.04), (t1, W / 2 + 160, H / 2 + 20, 1.1)], sp, front_fx=fx, labels=[tab], name="record")


@shot("S46_count", 437.0, ("dissolve", 0.6))
def s46():
    return shots2.Grid(437.0, 531, total=2500, lit_from=[(C("1561", 437.0), 1561, "1,561 / 2,500", "#B8302A")])


@shot("S47_101", 448.5, ("bleed", 0.9))
def s47():
    t0, t1 = 448.5, 457.3; w, h = W + 400, H + 400
    bg = sets.coast(w, h, [(0, "#9AA8C0"), (0.55, "#E8D8C8"), (1, "#E8DCC8")], 4701, sea=(560, ("#A8B8C0", "#7A94A0", "#5A7480")), sun=(1500, 520, 50, "#FFF0C8"),
                    lands=[([(-60, 760), (w + 60, 740), (w + 60, h + 60), (-60, h + 60)], "#D8C8A8", "#A8987A", "#F0E0C0")])
    rng = np.random.default_rng(47); pp = [(rng.normal(0, 70), rng.normal(0, 18)) for _ in range(101)]
    def people(f, t, cam):
        x0, y0, z = stage.to_screen(1300, 880, cam, 1.0)
        for (dx, dy) in sorted(pp, key=lambda a: a[1]):
            x, y = x0 + dx * z, y0 + dy * z; hh = 26 * z
            cv2.line(f, (int(x), int(y)), (int(x), int(y - hh)), (0.18, 0.12, 0.1), max(1, int(4 * z)), cv2.LINE_AA); cv2.circle(f, (int(x), int(y - hh - 4 * z)), max(1, int(4 * z)), (0.18, 0.12, 0.1), -1, cv2.LINE_AA)
        return f
    tab = Tab(kit.tab("1862 · 101", "#E04A9C", "#7A3B9E", 60, 47), C("101", 451.0) - 0.2, 120, 90)
    return Shot(t0, t1, bg, [(t0, 1300, 820, 3.0), (452.0, 1300, 780, 2.2), (t1, W / 2 + 250, H / 2 + 200, 1.0)], [], post=people, fx=[FX("birds", y=200, count=3, seed=47, speed=2)], labels=[tab], name="101")


# ================================================================== chapter: the land court (457.3 - 477.4)
@shot("S48_court", 457.3, ("bleed", 0.8))
def s48():
    t0, t1 = 457.3, 465.5; w, h = W + 300, H + 100
    bg = sets.room(w, h, 4801, wall="#8A7458", wall2="#5A4A38", windows=[(300, 120, 200, 420), (1700, 120, 200, 420)])
    bench = ISO("single tall dark wooden judge's bench desk, front view", 520, 203, 2.0)
    judge = F(520, 48001, view="front", arms=["down", "staff"], who="British colonial judge 1870, black robe, white curled wig, stern")
    gavel = P("single wooden judge's gavel", 120, 202, 1.4)
    el = F(380, 48002, view="back", white=True, beard="full", who=ELDER + ", standing small, seen from behind")
    tg = C("नियम", 462.4)
    doc = sets.parchment(300, 380, 4803); m, _ = pt.text_mask("1840", pt.F_MARKER, 90, pad=6); tp = pt.paint_text(m, "#B8302A", 3); over(doc, tp, 150 - tp.shape[1] // 2, 140)
    sp = [S(judge, 1150, 880, breathe=0.01), S(bench, 1150, 1000), S(gavel, 1420, 560, anchor="center", rot=[(t0, -20), (tg - 0.3, -40), (tg, 10), (tg + 0.3, -20)]),
          S(el, 1150, 1180, p=1.2), S(doc, 600, 700, anchor="center", t_in=C("1840", 464.0) - 0.4, intro="drop", dur=0.4, rot=[(t0, -8)], shadow=0.5)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 80, 1.0), (t1, W / 2 + 150, H / 2 + 60, 1.1)], sp, fx=[FX("flash", times=[tg])], name="court")


@shot("S49_97", 465.5, ("bleed", 0.7))
def s49():
    return shots2.ChathamMap(465.5, 465.6, C("97", 469.2) - 1.5, C("97", 469.2) + 0.6)


@shot("S50_soil", 472.4, ("bleed", 0.7))
def s50():
    t0, t1 = 472.4, 477.4; w, h = W + 200, H
    bg = sets.coast(w, h, SKY_DUSK, 5001, sun=(500, 620, 60, "#FFD8A0"), lands=[(sets.hills(w, 760, 30, 50), "#5A4A3A", "#2E2420", "#7A6450")])
    fence = P("old wooden fence posts with wire, side view", 260, 211, 3.0)
    hands = P("two cupped brown hands holding dark soil, front view", 420, 212, 1.3)
    sp = [S(silh(fence, "#2A1E1A"), 1100, 800, p=0.7), S(hands, 960, 1000, breathe=0.01)]
    fx = [FX("soil", at=(960, 760), col="#3A2416", wind=160, seed=50)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.06), (t1, W / 2 + 100, H / 2 - 20, 1.12)], sp, front_fx=fx, name="soil")


# ================================================================== chapter: forgotten (477.4 - 501.2)
TOM = dict(head=dict(hair="long", hair_vol=0.6, beard=None, age=0.6, jaw=1.35, nose=1.1, brow=1.2, cheek=1.3, skin=kit.SKIN, hair_col=("#3A3A3A", "#1A1A1A", "#6A6A6A", "#0A0A0A"),
                     cloth=("#4A4A5A", "#2A2A3A", "#6A6A7A", "#10101A"), blush=0.1),
           yaw=-0.3, x=640, y=60, size=1000, prompt="large heavy-set Polynesian man around 1920, dark suit and white shirt, short grey hair, gentle face")


@shot("S51_tommy", 477.4, ("bleed", 0.8))
def s51():
    def sepia(f, t):
        q = np.clip((t - 483.5) / 2.5, 0, 1)
        if q > 0:
            g = f.mean(2, keepdims=True); sp_ = np.clip(g * hexc("#E8C898") * 1.15, 0, 1); f = f * (1 - q * 0.8) + sp_ * q * 0.8
            yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32); v = cv2.resize(np.clip(1.2 - np.hypot((xx - W / 2) / W, (yy - H / 2) / H) * 1.8, 0.3, 1), (W, H))[..., None]
            f = f * (1 - q * (1 - v))
        return f
    return shots2.Portrait(477.4, [TOM], [(0, "#6A5A4A"), (0.6, "#B8A890"), (1, "#8A7A60")], 551, strokes_cols=("#8A7A60", "#B8A890", "#6A5A4A"),
                           tabs=[(("TOMMY SOLOMON", "#E8862F", "#9E4A1C", 58, 41, "TAME HOROMONA REHE · d. 1933"), C("1933", 482.7) - 1.4, 110, 760)], blinks=(480.5,), extra=sepia)


@shot("S52_class", 486.1, ("bleed", 0.8))
def s52():
    t0, t1 = 486.1, 494.0; w, h = W + 300, H + 60
    bg = sets.room(w, h, 5201, wall="#C8B890", wall2="#A89870", windows=[(1820, 120, 220, 460)])
    board = np.zeros((420, 820, 4), np.float32); Lb = Layer(420, 820); Lb.part(shape(420, 820, [(0, 0), (820, 0), (820, 420), (0, 420)], smooth=False), "#2E3A30", "#1E2620", (-0.6, -0.5), 6, 3, line="#5A3A1E", lw=14); board = Lb.finish(4)
    m, _ = pt.text_mask("THE MORIORI", pt.F_MARKER, 62, pad=4); over(board, pt.paint_text(m, "#F2F2E8", 5), 90, 80)
    tx = C("मिठ", 492.2) - 1.0
    def chalk(img, t):
        if t > tx:
            m2, _ = pt.text_mask("— EXTINCT", pt.F_MARKER, 70, pad=4); p2 = pt.paint_text(m2, "#F2F2E8", 6)
            q = np.clip((t - tx) / 0.8, 0, 1); p2[..., 3] *= np.clip((q * 1.2 - np.linspace(0, 1, p2.shape[1]))[None, :] / 0.2, 0, 1); over(img, p2, 120, 210)
        return img
    teacher = F(600, 52001, view="3qr", arms=["down", "point"], who="1930s New Zealand school teacher woman, long grey dress, hair in a bun, pointing")
    kids = [F(330, 52010 + k, pose="seat", view="back", who="1930s schoolchild in a grey uniform, seen from behind, sitting at a desk") for k in range(4)]
    desk = P("old wooden school desk, back view", 200, 221, 1.6)
    sp = [S(board, 900, 720, fx=chalk), S(teacher, 1480, 990, breathe=0.01)]
    for k in range(4): sp += [S(kids[k], 420 + k * 380, 1150, p=1.2), S(desk, 420 + k * 380, 1170, p=1.2)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 60, 1.0), (t1, W / 2 + 120, H / 2 + 40, 1.1)], sp, name="class")


@shot("S53_book", 494.0, ("bleed", 0.7))
def s53():
    t0, t1 = 494.0, 501.2; w, h = W, H
    bg = sets.desk(w, h, 5301)
    book = P("single old closed leather-bound book lying flat, top view", 520, 231, 1.4)
    ts = C("सच", 497.4)
    def sprout(f, t, cam):
        q = np.clip((t - ts) / 2.4, 0, 1)
        if q > 0:
            x0, y0 = 980, 560; top = y0 - 260 * ease(q)
            cv2.line(f, (x0, y0), (int(x0 + 10 * np.sin(q * 3)), int(top)), (0.25, 0.5, 0.18), 8, cv2.LINE_AA)
            for k, side in enumerate((-1, 1)):
                if q > 0.4 + 0.2 * k:
                    s_ = np.clip((q - 0.4 - 0.2 * k) / 0.3, 0, 1); c = (int(x0 + side * 40 * s_), int(top + 40 + k * 40))
                    cv2.ellipse(f, c, (int(46 * s_), int(20 * s_)), -25 * side, 0, 360, (0.38, 0.68, 0.24), -1, cv2.LINE_AA)
        return f
    sp = [S(book, 960, 800, scale=[(t0, 1.15), (t0 + 0.5, 1.0)], rot=[(t0, 6), (t0 + 0.5, 0)])]
    fx = [FX("dust", n=90, seed=53, col="#E8D8B8", t0=t0, t1=t0 + 3), FX("glow", at=(980, 420), col="#FFF0B0", r=260, amt=0.3, t0=ts)]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2 + 20, H / 2 - 60, 1.15)], sp, fx=fx[:1], post=lambda f, t, c: fx[1].draw(sprout(f, t, c), t, c), name="book")


# ================================================================== chapter: survival, the marae, the names (501.2 - 537.5)
@shot("S54_roots", 501.2, ("iris", 0.8))
def s54():
    t0, t1 = 501.2, 506.6; w, h = W, H
    bg = np.dstack([pt.gradient_v(h, w, [(0, "#9AC0D8"), (0.32, "#D8E4D8"), (0.34, "#5A3E2A"), (1, "#2A1A10")]), np.ones((h, w), np.float32)])
    kit.strokes(bg, (np.arange(h)[:, None] > 0.34 * h) * np.ones((h, w), np.float32), ["#4A3020", "#6A4A2E", "#3A2414"], 1600, (30, 120), (4, 10), 0, 40, 0.4, 5401)
    tree = P("single young green tree with spreading branches, side view", 380, 241, 0.9)
    rng = np.random.default_rng(54); roots = []
    def grow(x, y, a, d, n):
        if n == 0: return
        x2, y2 = x + np.cos(a) * d, y + np.sin(a) * d; roots.append((x, y, x2, y2, 4 - n))
        for k in range(2): grow(x2, y2, a + rng.uniform(-0.7, 0.7), d * 0.8, n - 1)
    grow(960, 370, np.pi / 2, 130, 6)
    def lines(f, t, cam):
        q = np.clip((t - t0) / (t1 - t0 - 0.5), 0, 1)
        for (x1, y1, x2, y2, lv) in roots[:int(len(roots) * q)]:
            cv2.line(f, (int(x1), int(y1)), (int(x2), int(y2)), (1.0, 0.82, 0.4), max(1, 6 - lv), cv2.LINE_AA)
        for (x1, y1, x2, y2, lv) in roots[:int(len(roots) * q)]:
            if lv >= 1: cv2.circle(f, (int(x2), int(y2)), 9, (1.0, 0.9, 0.6), -1, cv2.LINE_AA)
        return f
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2, H / 2 + 40, 1.04)], [S(tree, 960, 380)], post=lines, name="roots")


@shot("S55_keepers", 506.6, ("bleed", 0.8))
def s55():
    t0, t1 = 506.6, 514.5; w, h = W + 300, H
    bg = sets.room(w, h, 5501, wall="#B89A70", wall2="#8A6E4E", panel="#6A4A30", windows=[(1900, 160, 200, 380)], dark=0.25)
    gm = F(560, 55001, pose="seat", view="3qr", arms=["down", "carry"], white=True, who="Moriori grandmother 1950s, floral dress, grey hair in a bun, holding a small carved wooden figure, telling a story")
    kids = [F(340, 55002, pose="seat", view="3q", who="1950s Polynesian child in a knitted jumper, listening"), F(320, 55003, pose="seat", view="3q", who="1950s Polynesian girl with plaits, listening")]
    lamp = P("single old kerosene oil lamp, lit", 220, 251, 0.6); frames = P("three old framed family photographs hanging on a wall", 220, 252, 2.2)
    sp = [S(frames, 900, 420, p=0.95), S(lamp, 1260, 820), S(gm, 1500, 1000, breathe=0.012), S(kids[0], 600, 1020, breathe=0.015), S(kids[1], 860, 1030, breathe=0.015, seed=2)]
    fx = [FX("glow", at=(1260, 640), col="#FFB060", r=420, amt=0.4)]
    tv = C("आवाज", 512.8)
    def voice(f, t, cam):
        q = np.clip((t - tv) / 1.0, 0, 1)
        if q > 0:
            for k in range(3):
                r = int((80 + 120 * k + 200 * ((t - tv) % 1.0)) * q); cv2.ellipse(f, (1500, 560), (r, int(r * 0.6)), 0, -60, 60, (1.0, 0.9, 0.7), 3, cv2.LINE_AA)
        return f
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2, 1.06), (t1, W / 2 + 200, H / 2 + 10, 1.14)], sp, front_fx=fx, post=voice, name="keepers")


@shot("S56_marae", 514.5, ("bleed", 0.8))
def s56():
    t0, t1 = 514.5, 521.3; w, h = W + 400, H + 60
    bg = sets.coast(w, h, [(0, "#6AA0D0"), (0.55, "#D8E8F0"), (1, "#D8E8F0")], 5601, sea=(600, SEA_DAY), clouds=7,
                    lands=[([(-60, 720), (w + 60, 700), (w + 60, h + 60), (-60, h + 60)], "#6A9A44", "#3A6A24", "#9AC066")])
    mar = ISO("single modern Maori marae meeting house with carved red front gable and veranda, front view", 520, 262, 1.6)
    ppl = [F(300, 56001 + k, view="back", who=["modern Polynesian man in a black jacket, seen from behind", "modern Polynesian woman in a green dress, seen from behind", "Polynesian child in a red jacket, seen from behind"][k % 3], stride=0.4) for k in range(5)]
    sp = [S(mar, 1200, 760, t_in=t0 + 0.3, intro="grow", dur=2.0)]
    sp += [S(im, 500 + k * 260, 1000, path=[(t0, 400 + k * 280, 1060), (t1, 700 + k * 200, 930)], bob=(4, 1.4), p=1.1, seed=k) for k, im in enumerate(ppl)]
    labs = [Tab(kit.tab("2005", "#E04A9C", "#7A3B9E", 58, 51), C("2005", 515.0), 120, 90), Tab(kit.tab("KŌPINGA MARAE", "#E8862F", "#9E4A1C", 54, 52), C("मराय", 518.5) - 0.3, 1300, 130)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 40, 1.0), (t1, W / 2 + 200, H / 2 + 20, 1.08)], sp, labels=labs, fx=[FX("birds", y=180, count=5, seed=56)], name="marae")


@shot("S57_pillar", 521.3, ("bleed", 0.7))
def s57():
    t0, t1 = 521.3, 529.5; w, h = W, H + 1400
    bg = sets.whare(w, h, 5701, glow=(960, 1400, 900))
    pil = np.zeros((h, 360, 4), np.float32); Lp = Layer(h, 360); Lp.part(shape(h, 360, [(20, 0), (340, 0), (340, h), (20, h)], smooth=False), "#8A5A36", "#5A3820", (-0.6, -0.4), 10, 7, line="#2A1608", lw=4, hi="#B07A4A")
    pil = Lp.finish(8); rng = np.random.default_rng(57)
    for k in range(int(h / 34)):
        x = 50; y = 30 + k * 34
        while x < 310:
            L_ = rng.integers(20, 70); cv2.line(pil, (int(x), y), (int(min(310, x + L_)), y), (0.95, 0.85, 0.6, 1), 3, cv2.LINE_AA); x += L_ + 14
    def glint(img, t):
        q = (t - t0) / (t1 - t0); yb = int(img.shape[0] * (1 - q))
        g = np.zeros(img.shape[:2], np.float32); g[max(0, yb - 120):yb + 20] = 1; g = cv2.GaussianBlur(g, (0, 0), 30)[..., None] * 0.4
        img[..., :3] = np.clip(img[..., :3] + g * hexc("#FFD070"), 0, 1); return img
    tab = Tab(kit.tab("1,500+ NAMES", "#F4ECD8", "#B8A880", 50, 57), C("1500", 525.5) - 0.2, 1350, 120)
    return Shot(t0, t1, bg, [(t0, W / 2, h - H / 2, 1.0), (t1, W / 2, H / 2 + 200, 1.0)], [S(pil, 960, h, fx=glint)], fx=[FX("sparkle", n=90, seed=57, col="#FFE0A0")], labels=[tab], name="pillar")


@shot("S58_petition", 529.5, ("bleed", 0.7))
def s58():
    t0, t1 = 529.5, 537.5; w, h = W + 600, H
    bg = sets.coast(w, h, [(0, "#C89A6A"), (0.5, "#F0D0A0"), (1, "#F0DCB8")], 5801, sea=(640, ("#E0B890", "#9A8A8A", "#6A6A7A")), sun=(1900, 560, 60, "#FFF0C8"))
    pap = sets.parchment(520, 680, 5802)
    for k in range(14):
        y = 70 + k * 40; x = 60
        while x < 450: L_ = np.random.default_rng(k * 31 + x).integers(20, 60); cv2.line(pap, (int(x), y), (int(min(460, x + L_)), y), (0.25, 0.15, 0.08, 1), 2, cv2.LINE_AA); x += L_ + 12
    tf = C("सरकार", 533.6)
    sp = [S(pap, 820, 560, anchor="center", scale=[(t0, 1.0), (tf - 0.3, 1.0), (tf + 0.6, 0.25)], path=[(t0, 820, 560), (tf, 820, 560), (t1, 2100, 380)], rot=[(t0, -4), (tf, -4), (t1, 25)])]
    tab = Tab(kit.tab("1862", "#E04A9C", "#7A3B9E", 58, 58), C("1862", 531.2) - 0.2, 120, 90)
    fx = [FX("sparkle", n=120, seed=58, col="#FFE8A0", t1=tf)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2, 1.0), (t1, W / 2 + 600, H / 2, 1.0)], sp, fx=fx, labels=[tab], name="petition")


# ================================================================== chapter: the settlement (537.5 - 565.4)
@shot("S59_parliament", 537.5, ("bleed", 0.8))
def s59():
    t0, t1 = 537.5, 543.7; w, h = W + 400, H + 60
    bg = sets.coast(w, h, [(0, "#5A90C8"), (0.55, "#D0E0E8"), (1, "#D8E4E8")], 5901, clouds=8, lands=[(sets.hills(w, 820, 20, 59), "#6A8A4A", "#3A5A28", "#8AAA66")])
    bh = ISO("New Zealand parliament buildings, round beehive building beside a stone parliament house, front view", 640, 272, 1.7)
    sp = [S(bh, 1150, 900, breathe=0.0)]
    tab = Tab(kit.tab("2021", "#E04A9C", "#7A3B9E", 58, 59), C("2021", 538.6) - 0.2, 120, 90)
    return Shot(t0, t1, bg, [(t0, W / 2 + 200, H / 2 + 60, 1.12), (t1, W / 2 + 200, H / 2 + 30, 1.0)], sp, labels=[tab], fx=[FX("birds", y=200, count=6, seed=59)], name="parliament")


@shot("S60_apology", 543.7, ("bleed", 0.7))
def s60():
    t0, t1 = 543.7, 550.4; w, h = W + 300, H
    bg = sets.room(w, h, 6001, wall="#6E8A62", wall2="#4A6440", floor="#3E5A34", panel="#6A4A2E", windows=[(260, 90, 180, 440), (1000, 70, 200, 470), (1800, 90, 180, 440)])   # debating chamber, green
    mn = F(620, 60001, view="3qr", bow=0.45, arms=["chest", "down"], who="New Zealand government minister 2021, dark suit, head bowed, hand on heart")
    els = [F(600, 60002, view="3q", white=True, beard="full", who="Moriori elder 2021, white hair and beard, dark jacket with a feather cloak over the shoulders"),
           F(580, 60003, view="3q", who="Moriori woman elder 2021, grey hair, black dress, feather cloak over the shoulders")]
    doc = shots2.document(["MORIORI CLAIMS", "SETTLEMENT ACT", "2021"], w=520, h=380, seed=61)
    sp = [S(els[0], 560, 1000), S(els[1], 820, 1010, seed=2), S(mn, 1480, 1000, breathe=0.01), S(doc, 1060, 720, anchor="center", t_in=C("कानून", 548.4) - 0.6, intro="drop", dur=0.5, rot=[(t0, 6)], shadow=0.5)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2, 1.04), (t1, W / 2 + 150, H / 2, 1.1)], sp, name="apology")


@shot("S61_returned", 550.4, ("bleed", 0.7))
def s61():
    t0, t1 = 550.4, 558.4; w, h = W + 200, H + 200
    mp, xy = sets.nz_map(w, h, 6101, lon0=183.45, lat0=-43.95, ppd=1500, chatham=True, paper_col="#D8C8A0")
    bg = sets.desk(w, h, 6102); bg = over(bg, mp)
    sites = [(183.25, -43.78), (183.6, -43.85), (183.4, -44.0), (183.7, -43.95), (183.5, -43.8)]
    def glow(f, t, cam):
        for k, (lo, la) in enumerate(sites):
            q = np.clip((t - 550.8 - 0.7 * k) / 0.6, 0, 1)
            if q > 0:
                x, y, z = stage.to_screen(*xy(lo, la), cam, 1.0); r = int(34 * z * ease(q))
                cv2.circle(f, (int(x), int(y)), r + 10, (0.5, 0.85, 0.5), 3, cv2.LINE_AA); cv2.circle(f, (int(x), int(y)), r, (0.3, 0.7, 0.3), -1, cv2.LINE_AA)
        return f
    money = Text(lambda t: "$18 MILLION" if t > C("18", 553.4) - 0.2 else "", "#2A6A3A", 1500, 230, size=96, t=C("18", 553.4) - 0.2)
    qm = Text(lambda t: "?" if t > C("किस", 557.0) - 0.4 else "", "#B8302A", 1650, 760, size=260, t=C("किस", 557.0) - 0.4)
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 100, 0.95), (t1, W / 2 + 100, H / 2 + 100, 1.05)], [], post=glow, labels=[money, qm], name="returned")


@shot("S62_maui", 558.4, ("bleed", 0.7))
def s62():
    maui = dict(head=dict(hair="short", beard="short", age=0.45, jaw=1.2, nose=1.05, brow=1.15, skin=kit.SKIN, hair_col=("#4A4A4A", "#2A2A2A", "#7A7A7A", "#101010"),
                          cloth=("#2A2A34", "#16161E", "#4A4A54", "#08080C"), blush=0.1),
                yaw=0.35, x=860, y=80, size=1000, prompt="Polynesian man in his sixties, short grey hair and short grey beard, dark suit, warm proud face")
    def photo(f, t):
        a = np.clip((t - 559.0) / 0.6, 0, 1); return kit.put(f, photo.img, 180, 300, a)
    if True:
            hd = faces.Head(**TOM["head"]); ex = dict(faces.EXPR["neutral"])
            g0 = faces.render_face(hd, expr=ex, yaw=TOM["yaw"], size=TOM["size"], scale=1.9, cy=-0.42, light=(-0.6, -0.3, 0.6), rim=(0.9, 0.2, -0.3), rim_col="#FFD9A0", warm=None, seed=551)
            p0 = paintchar.repaint(g0, TOM["prompt"], ("pt", 551, 0), seed=551, strength=0.72)
            p0 = cv2.resize(p0, (420, 420)); g = p0[..., :3].mean(2, keepdims=True); p0[..., :3] = np.clip(g * hexc("#E8C898") * 1.1, 0, 1)
            fr = np.zeros((520, 460, 4), np.float32); fr[..., :3] = hexc("#5A3A20"); fr[..., 3] = 1; fr[30:490, 20:440, :3] = hexc("#E8D8B0"); over(fr, p0, 20, 60)
            photo.img = fr
    return shots2.Portrait(558.4, [maui], [(0, "#5A6A7A"), (0.6, "#C8C8C0"), (1, "#9AA0A0")], 621, strokes_cols=("#7A8A9A", "#B8BCB8", "#6A7A84"),
                           tabs=[(("MAUI SOLOMON", "#E8862F", "#9E4A1C", 58, 62, "GRANDSON OF TOMMY SOLOMON"), C("मावी", 558.6), 1180, 820)], blinks=(561.5,), extra=photo)


# ================================================================== chapter: was it right? (565.4 - end)
@shot("S63_crossroads", 565.4, ("bleed", 0.9))
def s63():
    t0, t1 = 565.4, 572.7; w, h = W + 200, H + 60
    bg = sets.coast(w, h, [(0, "#3A3A6A"), (0.5, "#C08A7A"), (1, "#E8B890")], 6301, lands=[([(-60, 600), (w + 60, 590), (w + 60, h + 60), (-60, h + 60)], "#6A7A44", "#3A4A24", "#8A9A60")])
    L = Layer(h, w); L.fill(shape(h, w, [(1060, 1200), (1180, 1200), (1140, 760), (1100, 760)]), "#C8A878")
    L.fill(shape(h, w, [(1100, 780), (1140, 780), (520, 600), (480, 610)]), "#B89868"); L.fill(shape(h, w, [(1100, 780), (1140, 780), (1700, 610), (1660, 600)]), "#D8C088")
    bg = over(bg, L.finish(6302))
    left = [S(club(110, 30 + k), 560 + k * 170, 640 + k * 40, rot=[(t0, 80)], anchor="center") for k in range(3)]
    right = [S(P("single open empty palm of a hand, painted", 90, 281, 1.0), 1650 - k * 170, 640 + k * 40, anchor="center", seed=k) for k in range(3)]
    man = F(460, 63001, view="back", who=MOR + ", young, seen from behind, standing still")
    sp = left + right + [S(man, 1120, 1080, flip=False, swaps=[(568.6, man[:, ::-1].copy())], breathe=0.012)]
    fx = [FX("glow", at=(1700, 520), col="#FFD080", r=380, amt=0.25), FX("glow", at=(400, 520), col="#C83A2A", r=380, amt=0.25)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 40, 1.0), (t1, W / 2 + 100, H / 2 + 60, 1.08)], sp, front_fx=fx, name="crossroads")


@shot("S64_whatif", 572.7, ("smoke", 0.8))
def s64():
    t0, t1 = 572.7, 579.5; w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#1A2A4A"), (0.5, "#4A6A8A"), (1, "#7A9AB0")], 6401, lands=[([(-60, 640), (w + 60, 630), (w + 60, h + 60), (-60, h + 60)], "#3A4A4A", "#1E2A2A", "#5A6A6A")])
    ghost = [tint(F(460, 64001 + k % 3, view="3q", arms=["down", "raise"], who=MOR + ", young warrior holding a wooden club, charging", stride=0.5), "#9AD0F0", 0.6) for k in range(6)]
    tr = C("दूसरी", 578.4)
    sp = [S(g, 200 + k * 300, 960, alpha=0.55, path=[(t0, 200 + k * 300, 960), (tr - 0.4, 500 + k * 300, 960), (t1, 150 + k * 300, 960)], bob=(6, 1.6), seed=k,
            t_in=t0 + 0.2 * k, intro="fade", dur=0.8) for k, g in enumerate(ghost)]
    fx = [FX("grade", keys=[(t0, "#BFE4F8", 0.0), (tr, "#BFE4F8", 0.0), (t1, "#BFE4F8", 0.35)])]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 40, 1.0), (tr, W / 2 + 200, H / 2 + 40, 1.06), (t1, W / 2 + 150, H / 2 + 40, 1.0)], sp, front_fx=fx, name="whatif")


@shot("S65_ribbons", 579.5, ("sketch", 0.9))
def s65():
    t0, t1 = 579.5, 585.4; w, h = W + 1400, H
    bg = sets.paper(w, h, 6501)
    r1 = blob(200, w - 100, "#C86A5A", 6502, rx=(w - 100) * 0.49, ry=80, edge=0.6); r2 = blob(200, w - 100, "#6AB0A0", 6503, rx=(w - 100) * 0.49, ry=80, edge=0.6)
    bg = over(bg, r1, 50, 220); bg = over(bg, r2, 50, 640)
    war = [P("single crossed swords icon, painted", 120, 291, 1.2), P("single old cannon icon, painted", 110, 292, 1.5), P("single burning castle tower icon, painted", 130, 293, 0.9)]
    peace = [P("single fish icon, painted", 90, 294, 1.8), P("single carved wooden figure icon, painted", 120, 295, 0.7), P("single woven basket icon, painted", 100, 296, 1.2), P("single small canoe icon, painted", 90, 297, 2.0)]
    sp = [S(war[k % 3], 300 + k * 360, 320, anchor="center", t_in=t0 + 0.25 * k, intro="pop", dur=0.4) for k in range(9)]
    sp += [S(peace[k % 4], 300 + k * 360, 740, anchor="center", t_in=t0 + 0.25 * k + 0.12, intro="pop", dur=0.4) for k in range(9)]
    labs = [Text(lambda t: "THE WORLD", "#7A2A1A", 300, 120, size=56, t=t0), Text(lambda t: "RĒKOHU", "#1E5A4A", 300, 960, size=56, t=t0)]
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2 + 1400, H / 2, 1.0)], sp, labels=labs, name="ribbons")


@shot("S66_stand", 585.4, ("bleed", 0.7))
def s66():
    t0, t1 = 585.4, 590.4; w, h = W + 200, H + 200
    bg = sets.coast(w, h, [(0, "#1A1E2A"), (0.5, "#3A4050"), (1, "#5A5A64")], 6601, sea=(800, SEA_NIGHT), clouds=12, cloud_col="#3A3E4A", under="#12141A",
                    lands=[([(600, h + 60), (700, 900), (1400, 880), (1500, h + 60)], "#3A3A30", "#1E1E18", "#5A5A48")])
    el = F(760, 66001, view="3qr", arms=["down", "staff"], white=True, beard="full", who=ELDER + ", standing firm holding a tall wooden staff, cloak blowing in the wind")
    sp = [S(el, 1050, 920, sway=1.6, breathe=0.01)]
    fx = [FX("rain", seed=66, n=500, col="#8A90A0", ang=30), FX("lightning", times=[586.2, 588.8], x=1500, y1=600)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 200, 1.04), (t1, W / 2 + 100, H / 2 + 150, 1.14)], sp, fx=fx, name="stand")


@shot("S67_rainbow", 590.4, ("iris", 0.9))
def s67():
    t0, t1 = 590.4, 596.9; w, h = W + 400, H + 60
    bg = sets.coast(w, h, [(0, "#7AA0C8"), (0.5, "#F0D8B8"), (1, "#F8E8C8")], 6701, sea=(620, SEA_DAY), sun=(1700, 300, 60, "#FFF6D8"),
                    lands=[(sets.hills(w, 760, 40, 67), "#6A9A44", "#3A6A24", "#9AC066")])
    tree = P("single big twisted kopi tree with a carved human figure on its trunk, dendroglyph, side view", 820, 61, 0.9)
    tr = C("जिन्दा", 593.6) - 1.0
    def rainbow(f, t, cam):
        q = np.clip((t - tr) / 2.0, 0, 1)
        if q > 0:
            ov = np.zeros((H, W, 3), np.float32); m = np.zeros((H, W), np.float32)
            for k, c in enumerate(["#E04A4A", "#F09A3A", "#F2D84A", "#6AC05A", "#4A8AD0", "#7A5AB0"]):
                cv2.ellipse(ov, (1300, 900), (700 - k * 22, 560 - k * 22), 0, 180, 180 + 180 * ease(q), hexc(c).tolist(), 22, cv2.LINE_AA)
                cv2.ellipse(m, (1300, 900), (700 - k * 22, 560 - k * 22), 0, 180, 180 + 180 * ease(q), 0.45, 22, cv2.LINE_AA)
            m = cv2.GaussianBlur(m, (0, 0), 4)[..., None]; f = f * (1 - m) + cv2.GaussianBlur(ov, (0, 0), 4) * m
        return f
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 40, 1.08), (t1, W / 2 + 250, H / 2 + 40, 1.0)], [S(tree, 520, 1100, p=1.05)], pre=rainbow,
                fx=[FX("birds", y=260, count=5, seed=67, col="#F8F8F8", speed=3)], name="rainbow")


@shot("S68_descendants", 596.9, ("bleed", 0.9))
def s68():
    t0, t1 = 596.9, 601.9; w, h = W + 200, H + 60
    bg = sets.coast(w, h, [(0, "#5A8AC0"), (0.55, "#E8D8C0"), (1, "#F0E0C8")], 6801, sea=(560, SEA_DAY), clouds=6,
                    lands=[([(-60, 760), (1500, 740), (1700, 820), (w + 60, 900), (w + 60, h + 60), (-60, h + 60)], "#7A9A4A", "#4A6A2A", "#9AB866")])
    gp = F(620, 68001, view="back", arms=["down", "reach"], who="Moriori grandfather 2020s, grey hair, warm jacket, hand on a child's shoulder, seen from behind")
    kid = F(380, 68002, view="back", who="Polynesian child in a pink beanie and puffer vest, seen from behind")
    anc = [tint(F(560, 68010 + k, view="back", who=[MOR, MOR_W, ELDER][k], white=k == 2), "#F0E0C0", 0.5) for k in range(3)]
    sp = [S(a, 600 + k * 260, 880, alpha=0.3, p=0.9, t_in=597.6 + 0.4 * k, intro="fade", dur=1.2) for k, a in enumerate(anc)] + [S(gp, 900, 1060, breathe=0.01), S(kid, 1100, 1070, breathe=0.012)]
    title = Title(["PEACE IS NOT", "WEAKNESS"], "#E8862F", C("अमन", 599.7) - 0.6, 1050, 250, size=110, scales=[0.9, 1.15], seed=73)
    return Shot(t0, t1, bg, [(t0, W / 2 + 100, H / 2 + 60, 1.0), (t1, W / 2 + 100, H / 2 + 40, 1.06)], sp, labels=[title], name="descendants")


@shot("S69_answer", 601.9, ("sketch", 0.9))
def s69():
    t0, t1 = 601.9, 609.5; w, h = W, H
    bg = sets.paper(w, h, 6901)
    left = blob(900, 900, "#C86A5A", 6902, edge=0.7); right = blob(900, 900, "#6AB0A0", 6903, edge=0.7)
    sp = [S(left, 480, 540, anchor="center", t_in=t0 + 0.2, intro="bloom", dur=1.0, seed=1), S(right, 1440, 540, anchor="center", t_in=t0 + 0.7, intro="bloom", dur=1.0, seed=2),
          S(club(300, 40), 480, 520, anchor="center", rot=[(t0, -30)], t_in=t0 + 1.0, intro="pop", dur=0.4),
          S(P("single open empty palm of a hand, painted", 300, 281, 1.0), 1440, 520, anchor="center", t_in=t0 + 1.4, intro="pop", dur=0.4)]
    qm = Text(lambda t: "?", "#2A1A10", 960, 520, size=300, t=C("सोचते", 602.6))
    tf = 607.8
    def fade(f, t, cam):
        q = np.clip((t - tf) / 1.4, 0, 1); return f * (1 - q) if q > 0 else f
    return Shot(t0, t1, bg, [(t0, W / 2, H / 2, 1.0), (t1, W / 2, H / 2, 1.06)], sp, labels=[qm], post=fade, name="answer")


# ================================================================== part-1 replacement: "the whole tribe accepts" (was a reprise of the field)
def p1_accept(t0=56.3, t1=59.3):
    w, h = W + 300, H + 60
    bg = sets.coast(w, h, [(0, "#8A96A8"), (0.55, "#D8D8D0"), (1, "#D8D4C8")], 9101, lands=[([(-60, 560), (w + 60, 550), (w + 60, h + 60), (-60, h + 60)], "#7A8A54", "#4A5A30", "#9AAA70")])
    men = [F(520, 91001 + k, pose="seat", view=["3q", "3q", "3qr"][k], arms=["chest", "down"], bow=0.35, who=MOR + ", sitting cross-legged, eyes closed, hand on heart") for k in range(3)]
    back = [F(300, 91010 + k, pose="seat", view=["3q", "front", "3qr"][k % 3], bow=0.4, who=MOR) for k in range(6)]
    sp = [S(im, 200 + k * 330, 700, p=0.8) for k, im in enumerate(back)] + [S(im, 480 + k * 520, 1080 - 20 * (k % 2), breathe=0.015, seed=k) for k, im in enumerate(men)]
    return Shot(t0, t1, bg, [(t0, W / 2 + 150, H / 2 + 40, 1.08), (t1, W / 2 + 150, H / 2 + 20, 1.0)], sp, fx=[FX("mist", amount=0.35, speed=25, seed=91)], name="accept")
