"""Sankara part 2 (5:01-10:12 of the VO) in the house hybrid style.

Painted passages (Rekohu grammar, video 1): one oversized painting per passage, PCHIP camera that never stops, places change by
paint washes / blooms / foreground occluders, cel characters with pose swaps and neck-warp acting, swallowtail tabs.
Map beats (Aral grammar, video 2): real Blue Marble + Natural Earth geography, slow push, pin micro-sequence, billboard labels,
screen-space dashed routes behind fixed-size non-rotating painted icons with a light keyline. Hard cuts only at register changes.

SEQ = [(name, t0, factory, tin)]; each factory returns an object with .frame(t)."""
from p2lib import *
import p2lib

T_START, END = 301.2, float(os.environ.get("KRZ_END", 612.0))   # KRZ_END: render a shorter cut
SEQ = []


def unit(name, t0, tin=("bleed", 0.8)):
    def deco(fn): SEQ.append((name, t0, fn, tin)); return fn
    return deco


CUT = ("cut", 0)
DAY = [(0, "#4A86BC"), (0.45, "#7EA8CC"), (0.7, "#C8D0C8"), (0.86, "#ECD8B0"), (1, "#F2D49A")]
WARM = [(0, "#5A86B0"), (0.42, "#94A8B8"), (0.62, "#D2C4A8"), (0.80, "#ECD2A0"), (1, "#F2D49A")]
DAWN = [(0, "#2E3A6A"), (0.4, "#B4687A"), (0.7, "#F0A060"), (1, "#F6D08A")]
GOLDSKY = [(0, "#3E78B0"), (0.42, "#6E9CC8"), (0.62, "#A8C4D8"), (0.80, "#E8DCC0"), (1, "#F0DCA8")]
GREEN = ("#9A8A3A", "#6A5A24", "#C8B060")
OUAGA = (-1.5197, 12.3714); PO = (-1.145, 11.17); PARIS = (2.3522, 48.8566); GENEVA = (6.1432, 46.2044); DC = (-77.0369, 38.9072)


# ================================================================== U01 prime minister -> speeches -> the street -> Paris
@unit("U01_prime_minister", 301.2, CUT)
def u01():
    t0, t1 = 301.2, 319.6
    bg = world([(2600, seg_sahel(DAY, 5101)), (2400, seg_sahel(WARM, 5102, col=("#B88A58", "#8A5A34", "#D8AE78"))),
                (2400, seg_room(5103, wall="#A4ACB8", wall2="#6A7488", floor="#4A3A30", panel="#5A4A44"))], seam=600, seed=5104)
    # x: ministry 700, podium 1700, street 2400-3500, Paris office 4400-6200
    bldg = ISO("government ministry building in Ouagadougou in the 1980s, two storeys, white walls, square columns, no flags", 700, 5110, 1.4)
    podium = K.unwhite(ISO("wooden speaker's podium with two microphones, front view", 360, 5111, 0.8))
    sk_a = CH("sankara", 780, view="3q", arms="down", seed=5112)
    sk_b = CH("sankara", 780, view="3q", arms=["down", "raise"], seed=5113, expr="stern")
    sk_c = CH("sankara", 780, view="3q", arms=["down", "reach"], seed=5114, expr="stern")
    crowd = [CH("farmer", 600, view="3q", arms="up", seed=5115, expr="grin"), CH("farmer_w", 580, view="3qr", arms="up", seed=5116, expr="grin"),
             CH("student", 600, view="front", arms=["down", "raise"], seed=5117, expr="grin"), CH("youth_tee", 590, view="3q", arms="up", seed=5118, expr="smile")]
    off = CH("paris_official", 640, pose="seat", view="3q", arms="down", seed=5119, expr="stern")
    desk = K.unwhite(ISO("large wooden office desk with a black telephone and papers, front view", 420, 581, 2.2))
    paper = ISO("folded French newspaper, 1980s", 150, 5120, 1.3)
    import props
    win = props.prop("view of Paris rooftops and the Eiffel Tower under a grey sky, painting", 560, seed=5121, aspect=0.6, cutout=False)
    win = cv2.resize(win, (330, 560)); cv2.rectangle(win, (0, 0), (329, 559), (0.22, 0.16, 0.1, 1), 12); cv2.line(win, (165, 0), (165, 559), (0.22, 0.16, 0.1, 1), 7)
    cv2.line(win, (0, 300), (329, 300), (0.22, 0.16, 0.1, 1), 7)
    trunk = K.silh(K.P("dark silhouette of a thick baobab tree trunk, black", 1500, 3204, 0.7), "#1A100A")
    t_pm, t_fi, t_cor, t_for = C("prime", 304.0), C("fiery", 307.2), C("corruption", 309.0), C("foreign", 310.2)
    t_pop, t_par = C("popular", 313.1), C("Paris", 318.3)
    cam = pcam([(t0, 820, CY, 1.06), (302.0, 870, CY, 1.06), (303.4, 1150, 890, 1.04), (305.0, 1560, 890, 1.02), (306.0, 1650, 890, 1.02),
                (309.5, 1760, 885, 1.04), (311.0, 1800, 885, 1.04), (312.3, 1950, 890, 1.02), (314.4, 3050, 890, 1.0), (315.2, 3200, 890, 1.0),
                (317.2, 5150, 885, 1.02), (318.2, 5320, 880, 1.04), (t1, 5420, 880, 1.06)])
    sp = [S(bldg, 700, GL + 90, p=0.96), S(K.flag_bwr(240, 160), 1180, GL - 230, p=0.97, sway=1.2, pivot=(0.0, 1.0)),
          A(sk_a, 1700, YG - 30, amp=1.4, swaps=[(t_fi, sk_b), (t_for + 0.1, sk_c)]), S(podium, 1720, YG + 40, p=1.001)]
    for k, (im, x) in enumerate(zip(crowd, (2520, 2860, 3200, 3540))):
        sp.append(A(im, x, YG + (k % 2) * 25, amp=3.0, period=1.5 + 0.2 * k, phase=k, bob=(10, 1.3 + 0.15 * k)))
    sp += mid_crowd(crowd, [2300 + 230 * k for k in range(6)], GL + 70, s=0.5, p=0.93, seed=1)
    sp += fg_crowd(1760, (-780, -300, 260, 760), 5130)
    sp += [S(win, 5150, 830, p=1.0),
           A(off, 5420, YG - 60, amp=1.0, keys=[(t0, 0), (t_par - 1.2, 0), (t_par - 0.9, 5)]), S(desk, 5420, YG + 10, p=1.001),
           S(paper, 5330, YG - 330, p=1.002, rot=[(t0, -8), (t_par - 0.9, -8), (t_par - 0.6, -24)]),
           S(trunk, px(4150, 1.6), py(890, 1.6, H + 260), p=1.6, s=1.5)]
    labs = [T("JANUARY 1983", "date", 301.5, 740, 300), T("PRIME MINISTER", "person", t_pm + 0.1, 2020, 400, sub="THOMAS SANKARA"),
            T("AGAINST CORRUPTION", "dark", t_cor, 2150, 450, size=40, hold=3.6), T("AGAINST FOREIGN INTERFERENCE", "dark", t_for + 0.1, 2250, 560, size=40, hold=3.2),
            T("PARIS", "geo", t_par - 0.5, 5700, 470, hold=None)]
    fx = [FX("dust", seed=21, n=60, col="#F6EAD0", t0=t_pop - 1, t1=316.0)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="pm")


# ================================================================== U02 map: May 1983, Paris -> Ouagadougou visit
@unit("U02_map_visit", 319.6, CUT)
def u02():
    t0, t1 = 319.6, 327.15; img, pj = mapbase("eurafr")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-0.6, 30.8), 0.62, 0.0), (*pj(0.0, 30.4), 0.69, -4.0))
    pl_ = ISO("one single small white 1980s passenger jet airliner, side view, no logos, no markings", 110, 3109, 2.2); pl_[..., :3] = AR.deinsignia(pl_[..., :3]); plane = keyline(pl_, 3)
    route = AR.arc_ll(PARIS, OUAGA, 40, -0.10)
    lp = (tx("Paris", 30), tx("French President's adviser on Africa", 24, font=AR.FONT_R)); lo = (tx("Ouagadougou", 30), tx("Official visit", 24, font=AR.FONT_R))
    tv0, tv1 = C("visit", 322.8) - 0.1, C("Africa", 326.1)
    def draw(f, t):
        for n, ll in (("FRANCE", (2.4, 46.6)), ("ALGERIA", (2.6, 28.0)), ("MALI", (-2.4, 18.0)), ("UPPER VOLTA", (-1.9, 11.0)), ("SPAIN", (-3.8, 40.0))):
            country_label(f, ms, t, n, ll)
        stamp(f, t, "MAY 1983", C("May", 319.9) - 0.1)
        AR.pin(f, ms, t, C("shortly", 321.9), *PARIS, lp[0], 150, 40, sub=lp[1])
        if t >= tv0 - 0.2:
            q = AR.ease((t - tv0) / (tv1 - tv0)); pts = AR.route_partial(ms, t, route, q)
            if len(pts) > 1: AR.dashes(f, pts, AR.ROUTE, 18, 12, 5)
            icon_at(f, plane, *pts[-1], AR.fade(t, tv0 - 0.2, 0.2) * (1 - AR.fade(t, tv1 + 0.3, 0.3)))
        AR.pin(f, ms, t, tv1 - 0.1, *OUAGA, lo[0], 150, -70, sub=lo[1])
        foot(f, t, "Schematic route · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "visit")


# ================================================================== U03 arrest (night) -> Compaore makes his move
@unit("U03_arrest", 327.15, CUT)
def u03():
    t0, t1 = 327.15, 332.55
    bg = world([(2000, seg_night(5301, moon=(1500, 260, 60))), (1900, seg_room(5302, wall="#3A3428", wall2="#1E1A14", floor="#2A2018", panel="#3A2E22", dark=0.25))], seam=560, seed=5303)
    sk = CH("sankara", 760, view="3q", arms="down", seed=5304, expr="stern")
    g1 = kit.silhouette_person(s=2.9, col="#0C0A12", weapon="musket", seed=5305); g2 = kit.silhouette_person(s=2.95, col="#0C0A12", weapon="musket", seed=5306)
    cu = acting.Closeup("compaore", 900, yaw=0.35, expr="neutral", seed=5307, t0=t0, t1=t1, expr2="stern", t2=C("move", 331.6), amp=1.0, period=5.0, rim_col="#FFB060")
    flap = K.silh(K.P("dark silhouette of a heavy canvas tent flap hanging, black", 1400, 5308, 0.6), "#120C0A")
    t_ar, t_br = C("arrested", 328.2), C("brother", 330.6)
    cam = pcam([(t0, 980, CY, 1.04), (328.8, 1060, CY, 1.07), (329.2, 1120, CY, 1.07), (330.5, 2250, 890, 1.0), (t1, 2300, 890, 1.03)])
    sp = [A(sk, 1000, YG, amp=0.8, keys=[(t0, 0), (t_ar, 0), (t_ar + 0.3, 5)]), S(g1, 690, YG + 10, p=1.0), S(g2, 1330, YG + 10, p=1.0, flip=True),
          K.CU(cu, 2320, 1500), S(flap, px(1450, 1.6), py(CY, 1.6, H + 200), p=1.6, s=1.4)]
    fx = [WFX("glow", 1550, 980, t1=329.6, col="#FFE0A0", r=360, amt=0.25), WFX("glow", 2700, 700, t0=329.4, col="#FFA850", r=420, amt=0.3)]
    labs = [T("MAY 1983", "date", t0 + 0.25, 560, 330), T("ARRESTED", "dark", t_ar + 0.1, 1000, 390, hold=3.0),
            T("BLAISE COMPAORÉ", "person", t_br + 0.1, 2850, 420, sub="HIS BROTHER-IN-ARMS", hold=None)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="arrest")


# ================================================================== U04a map: Po, near the southern border, Compaore's commandos
@unit("U04a_map_po", 332.55, CUT)
def u04a():
    t0, t1 = 332.55, 340.65; img, pj = mapbase("bf")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-1.35, 11.75), 1.0, 0.0), (*pj(-1.15, 11.45), 1.16, 3.0))
    gh = AR.shared_border(854, 288)
    bc = CH("compaore", 330, view="3q", arms="down", seed=4301)
    bcp = acting.Puppet(bc, neck=0.19, amp=0.8, period=5.0, keys=[(t0, 0), (338.0, 0), (338.4, -4)]); bck = keyline(bc, 3)
    sh = AR.contact_shadow(int(bc.shape[1] * 0.9))
    rib = kit.tab("BLAISE COMPAORÉ", *COL["person"], 40, 4310, sub="COMMANDER · ELITE COMMANDO UNIT")
    lpo = (tx("Pô", 34), tx("Commando training centre", 24, font=AR.FONT_R)); lou = tx("Ouagadougou", 25)
    t_po, t_b, t_bl = C("Po", 333.4), C("southern", 334.6), C("Blaise", 336.2)
    def draw(f, t):
        for n, ll in (("UPPER VOLTA", (-2.6, 13.0)), ("GHANA", (-1.2, 9.9)), ("TOGO", (0.95, 9.85)), ("CÔTE D'IVOIRE", (-4.6, 9.4)), ("NIGER", (1.6, 14.4))):
            country_label(f, ms, t, n, ll)
        x, y = ms.scr(*OUAGA, t); cv2.circle(f, (int(x), int(y)), 9, (0.1, 0.08, 0.06), -1, cv2.LINE_AA); cv2.circle(f, (int(x), int(y)), 7, tuple(float(v) for v in AR.GOLD), -1, cv2.LINE_AA)
        AR.over(f, lou, x - lou.shape[1] / 2, y + 16)
        ring_border(f, ms, t, gh, t_b - 0.1, 0.9)
        AR.pin(f, ms, t, t_po - 0.1, *PO, lpo[0], -150, -60, sub=lpo[1])
        a = AR.fade(t, t_bl - 0.2, 8 / 24)
        if a > 0:
            x, y = ms.scr(-0.45, 11.25, t); im = keyline(bcp(bc.copy(), t), 3) if t > 337.9 else bck
            AR.over(f, sh, x - sh.shape[1] / 2, y - sh.shape[0] / 2 - 4, a); AR.over(f, im, x - im.shape[1] / 2, y - im.shape[0], a)
            map_tab(f, rib, t, t_bl + 0.1, x + im.shape[1] / 2 + 10, y - im.shape[0] + 10)
        foot(f, t, "Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "po")


# ================================================================== U04b map: 4 August 1983, commandos into the capital
@unit("U04b_map_coup", 340.65, CUT)
def u04b():
    t0, t1 = 340.65, 349.45; img, pj = mapbase("bf")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-1.28, 11.72), 1.55, -2.0), (*pj(-1.38, 11.95), 1.72, -5.0))
    truck = keyline(ISO("olive green 1980s military truck with a canvas cover, side view", 120, 4302, 1.8), 3)
    road = [PO, (-1.16, 11.45), (-1.22, 11.72), (-1.33, 11.98), (-1.43, 12.2), OUAGA]
    lpo = (tx("Pô", 34),); lou = (tx("Ouagadougou", 34), tx("The capital", 24, font=AR.FONT_R)); lfa = tx("Government falls", 30)
    com = tx("Commandos", 24, font=AR.FONT_R)
    tv0, tv1, t_cap, t_fall = C("leads", 344.0) - 0.2, C("capital", 345.2) + 0.5, C("capital", 345.2), C("falls", 348.2)
    rng = np.random.default_rng(4); dots = [(PO[0] + rng.normal(0, 0.03), PO[1] + rng.normal(0, 0.025)) for _ in range(7)]
    def draw(f, t):
        country_label(f, ms, t, "UPPER VOLTA", (-1.0, 12.75))
        stamp(f, t, "4 AUGUST 1983", C("August", 341.7) - 0.3)
        AR.pin(f, ms, t, t0 - 2, *PO, lpo[0], -130, 50)
        for k, d in enumerate(dots):
            if t > 341.0 + 0.12 * k and t < tv0 + 0.3:
                x, y = ms.scr(*d, t); cv2.circle(f, (int(x), int(y)), 5, tuple(float(v) for v in AR.AMBER), -1, cv2.LINE_AA)
        if t >= tv0 - 0.2:
            q = AR.ease((t - tv0) / (tv1 - tv0)); pts = AR.route_partial(ms, t, road, q)
            if len(pts) > 1: AR.dashes(f, pts, AR.ROUTE, 18, 12, 5)
            hx, hy = pts[-1]; a = AR.fade(t, tv0 - 0.2, 0.2) * (1 - AR.fade(t, tv1 + 0.3, 0.4))
            icon_at(f, truck, hx - 40, hy - 50, a); AR.over(f, com, hx - com.shape[1] / 2 - 40, hy - 50 - truck.shape[0] / 2 - com.shape[0] - 4, a)   # ahead of the truck, off the route
        AR.pin(f, ms, t, tv1 + 0.75, *OUAGA, lou[0], 150, -70, sub=lou[1])          # after the truck icon has gone (no text under icons)
        if t >= t_fall - 0.1:
            x, y = ms.scr(*OUAGA, t)
            for k in range(3):
                u = (t - t_fall + 0.1 - 0.35 * k) % 1.05
                if u < 0.7: cv2.circle(f, (int(x), int(y)), int(12 + 70 * u / 0.7), tuple(float(v) for v in AR.CRIMSON), 3, cv2.LINE_AA)
            AR.over(f, lfa, x - 170 - lfa.shape[1], y + 50, AR.fade(t, t_fall))
            cv2.line(f, (int(x), int(y)), (int(x - 110), int(y + 70)), tuple(float(v) for v in AR.CRIMSON), 3, cv2.LINE_AA)
            cv2.line(f, (int(x - 110), int(y + 70)), (int(x - 160), int(y + 70)), tuple(float(v) for v in AR.CRIMSON), 3, cv2.LINE_AA)
        foot(f, t, "Schematic route · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "coup")


# ================================================================== U05 detention -> presidency -> chapter title -> the old name
@unit("U05_presidency", 349.45, CUT)
def u05():
    t0, t1 = 349.45, 363.85
    bg = world([(2600, seg_sahel(DAWN, 5501, col=("#B07A50", "#7A4E30", "#D8A070"), sun=(900, 1000, 120, "#FFE0A0"))), (3000, seg_sahel(GOLDSKY, 5502))], seam=600, seed=5503)
    jail = ISO("small whitewashed military detention building with a heavy open metal door, West Africa", 620, 5504, 1.3)
    sk_out = CH("sankara", 700, view="front", arms="down", seed=5505)
    sk_pr = CH("sankara", 760, view="3q", arms="up", seed=5506, expr="grin")
    palace = ISO("presidential palace in Ouagadougou in the 1980s, long white modernist building, front view, no flags", 700, 5507, 1.8)
    sign = np.zeros((300, 960, 4), np.float32); sign[...] = (*hexc("#E8DCC0"), 1); cv2.rectangle(sign, (0, 0), (959, 299), (0.3, 0.2, 0.12, 1), 14)
    tt = K.ink_text("HAUTE-VOLTA", "#2A2420", 110, 5508); over(sign, tt, (960 - tt.shape[1]) // 2, (300 - tt.shape[0]) // 2)
    post = np.zeros((680, 960, 4), np.float32); post[300:, 460:500] = (*hexc("#5A3A22"), 1); over(post, sign, 0, 0)
    stroke = K.ink_text("————", "#C8202A", 170, 5509); stroke = cv2.resize(stroke, (900, 120))
    small = [CH("farmer", 600, view="3q", arms="up", seed=5115, expr="grin"), CH("farmer_w", 580, view="3qr", arms="up", seed=5116, expr="grin")]
    t_walk, t_pres, t_age, t_ren = C("walks", 350.2), C("presidency", 353.2), C("33", 354.9), C("renames", 361.7)
    cam = pcam([(t0, 650, CY, 1.06), (350.6, 700, CY, 1.06), (351.0, 760, CY, 1.05), (353.2, 2520, 880, 1.0), (354.4, 2640, 880, 1.02),
                (356.0, 2700, 870, 1.03), (357.3, 3300, 560, 1.0), (359.4, 3380, 550, 1.0), (361.0, 4300, 790, 1.0), (t1, 4380, 800, 1.04)])
    sp = [S(jail, 650, GL + 70, p=0.97), S(sk_out, 690, YG - 30, t_in=t_walk - 0.3, intro="bloom", dur=0.9, seed=51, t_out=352.2, outro="smoke", dur_out=0.8),
          S(palace, 2700, GL + 80, p=0.96), S(K.flag_bwr(230, 150), 3260, GL - 300, p=0.965, sway=1.3, pivot=(0.0, 1.0)),
          A(sk_pr, 2620, YG, amp=2.0, period=2.5, t_in=t_pres - 0.6, intro="bloom", dur=0.8, seed=52)]
    for k in range(7):
        im = small[k % 2]; sp.append(A(im, 1300 + 170 * k, GL + 150, amp=3, period=1.4 + 0.1 * k, phase=k, s=0.42, p=0.95, flip=bool(k % 3 == 0), bob=(6, 1.5)))
    sp += [S(post, 4380, GL + 40, p=1.0), S(stroke, 4380, GL - 520, p=1.0, anchor="center", t_in=t_ren, intro="wipe", dur=0.45)]
    fx = [WFX("glow", 690, 900, t1=352.4, col="#FFE8B0", r=260, amt=0.35), FX("sparkle", n=70, seed=55, col="#FFF2D0", t0=353.0, t1=358.0)]
    labs = [Title(["THE LAND OF", "UPRIGHT PEOPLE"], "#D89A2A", C("Land", 357.7) - 0.4, 3380, 340, size=118, seed=75),
            T("PRESIDENT", "person", t_pres + 0.1, 3000, 330, hold=5.0), T("AGE 33", "date", t_age, 2250, 360, hold=3.0)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="presidency")


# ================================================================== U06 map: Upper Volta (named after the Volta rivers) -> Burkina Faso, 1984
@unit("U06_map_rename", 363.85, CUT)
def u06():
    t0, t1 = 363.85, 371.65; img, pj = mapbase("bf")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-1.6, 12.25), 0.98, 0.0), (*pj(-1.75, 12.0), 1.10, 3.0))
    ring = bf_ring(); rv = rivers((-6.0, 9.2, 2.6, 15.2))
    rv = [r for r in rv if any(cv2.pointPolygonTest(np.float32(ring), (float(x), float(y)), False) >= 0 for x, y in r[::4])]
    names = [("Black Volta", (-3.3, 12.0)), ("White Volta", (-0.75, 12.0)), ("Red Volta", (-1.35, 11.4))]
    snap = []
    for n, (lo, la) in names:
        best = min(((np.hypot(r[:, 0] - lo, r[:, 1] - la).min(), r[np.argmin(np.hypot(r[:, 0] - lo, r[:, 1] - la))]) for r in rv), key=lambda a: a[0])
        snap.append((tx(n, 24, AR.CYAN, AR.FONT_R), tuple(best[1]))); p2lib._LOW.add(id(snap[-1][0]))   # may step off its river line
    uv, bfn = tx("UPPER VOLTA", 40, track=0.3), tx("BURKINA FASO", 44, AR.CREAM, track=0.3)
    fu, fb = keyline(flag_uv(), 3), keyline(flag_bf(), 3)
    t_riv, t_bec = C("river", 368.5), C("becomes", 369.3)
    def draw(f, t):
        for n, ll in (("MALI", (-3.2, 14.9)), ("NIGER", (1.8, 14.3)), ("GHANA", (-1.2, 9.7)), ("CÔTE D'IVOIRE", (-4.8, 9.6))): country_label(f, ms, t, n, ll)
        q = float(np.clip((t - (t_riv - 2.2)) / 2.0, 0, 1))
        if q > 0:
            for r in rv:
                n = max(2, int(len(r) * q)); pts = np.float32([ms.scr(*p, t) for p in r[:n]])
                cv2.polylines(f, [np.int32(pts * 4)], False, (0.1, 0.18, 0.22), 6, cv2.LINE_AA, shift=2)
                cv2.polylines(f, [np.int32(pts * 4)], False, tuple(float(v) for v in AR.CYAN), 3, cv2.LINE_AA, shift=2)
            for k, (lab, ll) in enumerate(snap):
                x, y = ms.scr(*ll, t); AR.over(f, lab, x + 14, y - 10, AR.fade(t, t_riv - 1.0 + 0.25 * k) * (1 - AR.fade(t, t_bec + 1.2, 0.4)))
        xa = 0.72 * W; ya = 0.80 * H; d = AR.fade(t, t_bec, 10 / 24)   # south-east, clear of the new border line and the rivers
        AR.over(f, uv, xa - uv.shape[1] / 2, ya, 1 - d); AR.over(f, fu, xa - uv.shape[1] / 2 - fu.shape[1] - 30, ya + uv.shape[0] / 2 - fu.shape[0] / 2, 1 - d)
        AR.over(f, bfn, xa - bfn.shape[1] / 2, ya, d); AR.over(f, fb, xa - bfn.shape[1] / 2 - fb.shape[1] - 30, ya + bfn.shape[0] / 2 - fb.shape[0] / 2, d)
        ring_border(f, ms, t, ring, t_bec, 1.0)
        stamp(f, t, "1984", t_bec)
        x, y = ms.scr(*OUAGA, t); cv2.circle(f, (int(x), int(y)), 8, (0.1, 0.08, 0.06), -1, cv2.LINE_AA); cv2.circle(f, (int(x), int(y)), 6, tuple(float(v) for v in AR.GOLD), -1, cv2.LINE_AA)
        foot(f, t, "Rivers: GSHHG / WDB II, labels approximate · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "rename")


# ================================================================== U07 the land of upright people
@unit("U07_upright", 371.65, CUT)
def u07():
    t0, t1 = 371.65, 384.85
    bg = world([(4400, seg_sahel(GOLDSKY, 5701, sun=(3800, 520, 90, "#FFF0C0")))], seed=5702)
    ppl = [CH("farmer", 660, view="front", arms="down", seed=5703), CH("farmer_w", 640, view="front", arms="down", seed=5704),
           CH("soldier", 680, view="front", arms="down", seed=5705), CH("teacher", 670, view="front", arms="down", seed=5706)]
    sk = CH("sankara", 760, view="front", arms=["down", "chest"], seed=5707, expr="smile")
    sk2 = CH("sankara", 760, view="3qr", arms="down", seed=5708)
    huts = K.ISO("cluster of small round mud huts with straw roofs, West African village", 420, 3203, 2.6)
    t_up, t_int, t_true = C("upright", 374.1), C("integrity", 379.7), C("true", 383.6)
    cam = pcam([(t0, 1050, CY, 1.0), (373.0, 1250, CY, 1.0), (375.6, 2000, 885, 1.0), (376.4, 2250, 885, 1.0), (378.2, 3150, 880, 1.02),
                (380.5, 3280, 880, 1.06), (382.0, 3400, 880, 1.06), (t1, 3850, 870, 1.0)])
    sp = [S(huts, 600, GL + 40, p=0.9), S(huts, 2700, GL + 30, p=0.9, flip=True)]
    for k, (im, x) in enumerate(zip(ppl, (900, 1350, 1800, 2250))):
        sp.append(A(im, x, YG - 10 * (k % 2), amp=1.0, phase=k, keys=[(t0, 0), (t_up - 0.2 + 0.15 * k, 0), (t_up + 0.1 + 0.15 * k, -3)]))
    sp += [A(sk, 3300, YG, amp=1.2, swaps=[(t_true - 1.6, sk2)])]
    sp += fg_crowd(1600, (-860, 820), 5730, s=3.0)
    labs = [T("BURKINA", "gloss", C("land", 373.4) - 0.3, 1150, 280, sub="'UPRIGHT', 'HONEST' · MOORÉ", hold=5.5),
            T("FASO", "gloss", C("people", 374.6) - 0.2, 2050, 280, sub="'FATHERLAND' · DIOULA", hold=5.0),
            T("THE LAND OF PEOPLE WITH INTEGRITY", "person", C("land", 378.4) - 0.1, 3300, 300, size=40, hold=4.4)]
    fx = [FX("sparkle", n=60, seed=57, col="#FFF6DA")]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="upright")


# ================================================================== U08 austerity: Mercedes -> Renault 5 -> no air conditioning -> salary -> assets -> school
@unit("U08_austerity", 384.85, ("bleed", 0.8))
def u08():
    t0, t1 = 384.85, 415.55
    bg = world([(3400, seg_sahel(DAY, 5801)), (3000, seg_room(5802, wall="#D8C8A0", wall2="#B0A078", floor="#6A4A30", panel="#8A6440")),
                (2600, seg_sahel(WARM, 5803))], seam=600, seed=5804)
    # x: sedans 700-1600, Renault 2450, office 2800-5800 (window 3100, AC 3650, desk 4100, salary 4750, notice 5250), school 6600
    sedan = ISO("one black 1980s four-door saloon car, side view, chrome bumpers, no logos, no badges", 250, 5810, 2.2)
    r5 = ISO("small boxy white 1980s French hatchback car, five doors, side view, no logos", 220, 5811, 1.8)
    ac = ISO("old beige window air conditioner unit", 190, 5812, 1.3)
    import props
    street = props.prop("dusty West African street under a blazing sun, people walking, painting", 520, seed=5813, aspect=0.6, cutout=False)
    street = cv2.resize(street, (300, 500)); cv2.rectangle(street, (0, 0), (299, 499), (0.25, 0.17, 0.1, 1), 12); cv2.line(street, (150, 0), (150, 499), (0.25, 0.17, 0.1, 1), 7)
    sk = CH("sankara", 600, pose="seat", view="3q", arms="down", seed=5814)
    desk = K.unwhite(ISO("large wooden office desk with a black telephone and papers, front view", 420, 581, 2.2))
    card = K.vignette_card(K.ink_text("$450 / MONTH", "#3A2414", 76, 5815), 600, 300, 5816)
    board = ISO("cork notice board with one paper sheet pinned on it", 400, 5817, 0.9)
    ad = K.ink_text("ASSETS DECLARED", "#2A1E18", 34, 5818)
    school = ISO("small West African public primary school building, mud brick walls, tin roof, blackboard by the door", 560, 5819, 1.6)
    boy = CH("schoolboy", 400, view="back", arms="down", seed=5820)
    t_sell, t_r5, t_off, t_say = C("sells", 385.3), C("Renault", 391.8), C("switches", 396.2), C("saying", 399.4)
    t_sal, t_450, t_dec, t_ch = C("salary", 403.5), C("$450", 406.3), C("declares", 410.0), C("children", 412.8)
    cam = pcam([(t0, 1000, CY, 1.04), (385.6, 1050, CY, 1.04), (389.4, 1300, CY, 1.02), (390.2, 1450, CY, 1.02), (392.0, 2350, CY, 1.0),
                (394.6, 2450, CY, 1.05), (395.4, 2550, CY, 1.05), (397.2, 3800, CY, 1.0), (399.0, 3880, CY, 1.02), (401.8, 4000, CY, 1.05),
                (403.0, 4150, CY, 1.04), (404.8, 4700, CY, 1.02), (408.6, 4800, CY, 1.04), (410.2, 5200, CY, 1.02), (411.6, 5260, CY, 1.03),
                (412.0, 5350, CY, 1.02), (413.8, 6450, CY, 1.0), (t1, 6560, 870, 1.03)])
    sp = [S(sedan, 700 + 450 * k, YG - 20 + 10 * k, p=1.0) for k in range(3)]
    sp += [S(r5, 2450, YG - 10, t_in=t_r5 - 0.2, intro="pop", dur=0.3)]
    sp += [S(street, 3100, 830, p=1.0), S(ac, 3650, 640, p=1.0), A(sk, 4100, YG - 70, amp=1.2, keys=[(t0, 0), (t_say, 0), (t_say + 0.3, -5), (402.2, -5), (402.6, 0)]),
           S(desk, 4100, YG + 10, p=1.001), S(card, 4750, 560, anchor="center", t_in=t_450 - 0.6, intro="bloom", dur=0.9, seed=58),
           S(board, 5260, 900, p=1.0), S(ad, 5260, 640, anchor="center", t_in=t_dec + 0.2, intro="wipe", dur=0.5),
           S(school, 6650, GL + 90, p=0.97), S(boy, 6300, YG, path=[(t_ch - 0.4, 6300, YG), (t1, 6520, YG - 40)], bob=(6, 1.8), scale=[(t_ch, 1.0), (t1, 0.92)]),
           S(boy, 6420, YG + 10, flip=True, path=[(t_ch - 0.4, 6420, YG + 10), (t1, 6640, YG - 30)], bob=(6, 1.7), scale=[(t_ch, 1.0), (t1, 0.92)], s=0.93)]
    sp += fg_crowd(2400, (-900, 900), 5840, s=2.8)
    def air(f, t, cam):
        if t > t_off + 0.4: return f
        a = 1.0 if t < t_off else 1 - (t - t_off) / 0.4
        x, y, z = to_screen(3650, 650, cam, 1.0)
        for k in range(5):
            ph = (t * 1.4 + k * 0.2) % 1.0; yy = y + 20 + ph * 260
            pts = [(x - 90 + j * 12, yy + 8 * np.sin(j * 0.7 + t * 6 + k)) for j in range(16)]
            cv2.polylines(f, [np.int32(pts)], False, (0.82, 0.93, 1.0), 2, cv2.LINE_AA)
        return f
    labs = [T("SOLD", "dark", t_sell + 0.3 + 0.35 * k, 700 + 450 * k, 820, size=40, hold=3.5) for k in range(3)]
    labs += [T("RENAULT 5", "good", t_r5 + 0.2, 2450, 650, sub="THE NEW OFFICIAL CAR"), T("AIR CONDITIONING OFF", "dark", t_off + 0.4, 3650, 300, size=40, hold=4.0),
             T("REPORTED", "dark", C("reportedly", 404.3), 4750, 760, size=34, hold=4.0), T("HIS CHILDREN", "person", t_ch, 6380, 520, sub="ORDINARY PUBLIC SCHOOL", hold=None)]
    return Shot(t0, t1, bg, cam, sp, labels=labs, post=air, name="austerity")


# ================================================================== U09 a month's pay -> ministers in the fields -> supporters vs ministers
@unit("U09_fields", 415.55, ("bleed", 0.8))
def u09():
    t0, t1 = 415.55, 436.0
    bg = world([(2800, seg_sahel(DAY, 5901)), (3400, seg_sahel(WARM, 5902, col=GREEN))], seam=600, seed=5903)
    clerk = CH("aide", 640, view="3qr", arms="offer", seed=5904); officer = CH("soldier", 660, view="3qr", arms="offer", seed=5905)
    box = ISO("large wooden collection box with a coin slot on top", 300, 5906, 1.0)
    env = ISO("brown paper pay envelope", 80, 5907, 1.5)
    build = ISO("construction site of a small mud-brick school with wooden scaffolding and workers' tools", 560, 5908, 1.5)
    m1 = CH("minister", 660, view="3q", arms="staff", seed=5909, extra=", holding a farming hoe")
    m2 = CH("minister", 650, view="3qr", arms="staff", seed=5910, extra=", holding a farming hoe")
    sup = [CH("farmer_w", 600, view="3q", arms="up", seed=5911, expr="grin"), CH("farmer", 620, view="3q", arms=["down", "raise"], seed=5912, expr="grin")]
    m3 = CH("minister", 650, view="3qr", arms="staff", seed=5913, extra=", holding a farming hoe")
    m3s = CH("minister", 500, pose="seat", view="3q", arms="down", seed=5914, expr="sad")
    t_don, t_pay, t_proj, t_min = C("donate", 419.7), C("pay", 420.9), C("projects", 421.9), C("Ministers", 423.7)
    t_sup, t_hon, t_mins, t_exh = C("supporters", 427.1), C("honest", 429.2), C("ministers,", 433.1), C("exhausting", 434.5)
    cam = pcam([(t0, 900, CY, 1.04), (416.6, 950, CY, 1.04), (418.0, 1050, CY, 1.03), (421.0, 1350, CY, 1.02), (421.8, 1600, CY, 1.0),
                (422.8, 2050, CY, 1.0), (423.2, 2200, CY, 1.0), (424.8, 3450, CY, 1.0), (427.0, 3600, CY, 1.03), (428.4, 4400, CY, 1.0),
                (431.8, 4500, CY, 1.04), (432.6, 4600, CY, 1.03), (433.8, 5000, CY, 1.02), (t1, 5080, 875, 1.06)])
    sp = [A(clerk, 680, YG, amp=1.0), A(officer, 1000, YG + 15, amp=1.0, phase=1), S(box, 1400, YG + 20)]
    for k in range(2):
        a = t_don + 0.15 + 0.5 * k
        sp.append(S(env, 800 + 300 * k, 760, anchor="center", path=[(a, 800 + 300 * k, 760), (a + 0.7, 1400, 990)], scale=[(a, 1.0), (a + 0.7, 0.6)],
                    rot=[(a, 0), (a + 0.7, 70)], t_in=a - 0.2, intro="fade", dur=0.2, t_out=a + 0.7, dur_out=0.1))
    sp += [S(build, 2050, GL + 100, t_in=t_proj - 0.7, intro="bloom", dur=1.0, seed=59, p=0.98),
           A(m1, 3250, YG, amp=1.5, period=1.2), A(m2, 3700, YG + 15, amp=1.5, period=1.1, phase=1),
           A(sup[0], 4300, YG, amp=3, period=1.4, bob=(8, 1.4)), A(sup[1], 4600, YG + 15, amp=3, period=1.3, phase=1, bob=(8, 1.3)),
           S(m3, 5050, YG, swaps=[(t_exh - 0.15, m3s)])]
    sp += fg_crowd(3500, (-820, 840), 5940, s=2.9)
    labs = [T("ONE MONTH'S PAY", "good", t_pay - 0.3, 1150, 300, sub="FOR PUBLIC PROJECTS"), T("MINISTERS", "person", t_min, 3480, 280, sub="SENT TO WORK IN THE FIELDS", hold=3.6),
            T("THE MOST HONEST GOVERNMENT", "good", t_hon - 0.6, 4450, 300, size=40, hold=4.0), T("EXHAUSTING", "dark", t_exh, 4800, 330, hold=None)]
    fx = [FX("dust", seed=23, n=50, col="#F2E2C0", t0=423.0)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="fields")


# ================================================================== U10 chapter "Four years" -> vaccination commandos arrive
@unit("U10_vaccination", 436.0, ("bleed", 0.9))
def u10():
    t0, t1 = 436.0, 448.6
    bg = world([(3600, seg_sahel(GOLDSKY, 6001, clouds=7))], seed=6002)
    clinic = ISO("small single-storey West African rural health clinic, whitewashed mud-brick walls, flat corrugated metal roof, a big plain red cross painted on the wall, no lettering", 520, 6003, 1.5)
    moped = ISO("small 1980s moped motorbike with a cool box strapped on the back, side view", 260, 6004, 1.5)
    nurse = CH("nurse", 640, view="3q", arms="carry", seed=6005); hw = CH("health_worker", 650, view="3qr", arms="carry", seed=6006)
    mo1 = CH("farmer_w", 620, view="3qr", arms="carry", seed=6007, extra=", carrying a baby wrapped in cloth")
    mo2 = CH("woman_y", 610, view="3qr", arms="carry", seed=6008, extra=", carrying a baby wrapped in cloth")
    kid = CH("village_child", 380, view="3qr", arms="down", seed=6009)
    huts = K.ISO("cluster of small round mud huts with straw roofs, West African village", 420, 3203, 2.6)
    t_days, t_team, t_com = C("days,", 442.2), C("teams", 443.2), C("commandos,", 447.2)
    cam = pcam([(t0, 1100, 560, 1.0), (437.6, 1150, 555, 1.0), (438.4, 1170, 560, 1.0), (440.0, 1350, CY, 1.0), (441.0, 1400, CY, 1.0),
                (443.6, 1520, CY, 1.03), (445.0, 1620, CY, 1.03), (446.8, 2250, CY, 1.0), (t1, 2380, 880, 1.04)])
    sp = [S(huts, 400, GL + 40, p=0.9), S(huts, 3000, GL + 40, p=0.9, flip=True), S(clinic, 1900, GL + 90, p=0.96),
          S(moped, 1350, YG, path=[(t_team - 1.4, 800, YG), (t_team + 0.2, 1350, YG)], bob=(4, 3.0)),
          A(hw, 1580, YG + 10, amp=1.4, t_in=t_team - 0.4, intro="bloom", dur=0.7, seed=61), A(nurse, 2150, YG + 5, amp=1.4, phase=1, t_in=t_com - 1.5, intro="bloom", dur=0.8, seed=62),
          A(mo1, 2500, YG, amp=1.0), A(mo2, 2780, YG + 15, amp=1.0, phase=1), A(kid, 3000, YG + 20, amp=1.5, phase=2)]
    labs = [Title(["FOUR YEARS"], "#2E8A8A", C("Four", 436.4) - 0.5, 1150, 330, size=150, seed=76),
            T("15 DAYS", "date", t_days - 0.3, 1520, 330), T("VACCINATION COMMANDOS", "person", t_com - 0.6, 1900, 300, size=42, hold=None)]
    return Shot(t0, t1, bg, cam, sp, labels=labs, name="vaccination")


# ================================================================== U11 map: 2.5 million children in 15 days
@unit("U11_map_vaccines", 448.6, CUT)
def u11():
    t0, t1 = 448.6, 456.25; img, pj = mapbase("bf")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-1.6, 12.25), 0.98, 0.0), (*pj(-1.45, 12.35), 1.08, -3.0))
    ring = bf_ring(); pts = inside(ring, 90, 11, 0.08); pts.sort(key=lambda p: np.hypot(p[0] - OUAGA[0], p[1] - OUAGA[1]))
    cities = [("Ouagadougou", OUAGA, 140, -60), ("Bobo-Dioulasso", (-4.2979, 11.1771), -140, 60), ("Ouahigouya", (-2.4211, 13.5828), 150, -70), ("Fada N'Gourma", (0.35, 12.0617), 130, 60)]
    labs = [tx(n, 26) for n, *_ in cities]
    dis = [(tx("Measles", 28), C("measles", 452.5)), (tx("Meningitis", 28), C("meningitis", 453.7)), (tx("Yellow fever", 28), C("yellow", 454.7))]
    sub = tx("children immunised in 15 days", 26, font=AR.FONT_R)
    tA, tB = C("immunise", 448.7), C("children", 451.4)
    def _clear(p):                                    # no dot under a city label (at either end of the camera move)
        for tt in (t0, t1):
            for lab, (n, ll, dx, dy) in zip(labs, cities):
                x, y = ms.scr(*ll, tt); X, Y = ms.scr(*p, tt); lx = x + dx; ax = lx - lab.shape[1] if dx < 0 else lx
                if ax - 14 < X < ax + lab.shape[1] + 14 and y + dy - lab.shape[0] - 16 < Y < y + dy + 12: return False
            for bx0, by0, bx1, by1 in ((0.05 * W, 0.78 * H, 0.05 * W + 260, 0.80 * H + 90), (0.05 * W, 0.06 * H, 0.06 * W + 520, 0.08 * H + 120),
                                       (0.80 * W - 40, 0.29 * H, 0.80 * W + 230, 0.30 * H + 150)):   # stamp, counter, disease list
                if bx0 < X < bx1 and by0 < Y < by1: return False
        return True
    pts[:] = [p for p in pts if _clear(p)]
    def draw(f, t):
        for n, ll in (("MALI", (-3.2, 14.9)), ("NIGER", (1.8, 14.3)), ("GHANA", (-1.2, 9.7)), ("CÔTE D'IVOIRE", (-4.8, 9.6)), ("BURKINA FASO", (-1.0, 13.6))): country_label(f, ms, t, n, ll)
        for k, (lab, (n, ll, dx, dy)) in enumerate(zip(labs, cities)): AR.pin(f, ms, t, t0 + 0.1 + 0.25 * k, *ll, lab, dx, dy)
        for k, p in enumerate(pts):
            ton = tA + (tB - tA) * k / len(pts)
            if t < ton: continue
            x, y = ms.scr(*p, t); u = t - ton
            if u < 0.4: cv2.circle(f, (int(x), int(y)), int(6 + 22 * u / 0.4), tuple(float(v) for v in AR.GOLD), 2, cv2.LINE_AA)
            cv2.circle(f, (int(x), int(y)), 5, (0.1, 0.08, 0.06), -1, cv2.LINE_AA); cv2.circle(f, (int(x), int(y)), 4, tuple(float(v) for v in AR.CREAM), -1, cv2.LINE_AA)
        q = AR.ease((t - tA) / (tB - tA)); n = int(round(2_500_000 * q / 10000) * 10000)
        if t > tA - 0.2:
            num = tx(f"{n:,}" if q < 1 else "≈ 2,500,000", 58, AR.CREAM, AR.FONT_D, squash=0.9)
            AR.over(f, num, 0.06 * W, 0.08 * H, AR.fade(t, tA - 0.2)); AR.over(f, sub, 0.06 * W + 4, 0.08 * H + num.shape[0] + 4, AR.fade(t, tA))
        for k, (lab, ton) in enumerate(dis):
            x0, y0 = 0.80 * W, 0.30 * H + 52 * k; a = AR.fade(t, ton - 0.1)
            if a > 0: cv2.circle(f, (int(x0 - 22), int(y0 + 16)), 7, tuple(float(v) for v in AR.GOLD), -1, cv2.LINE_AA); AR.over(f, lab, x0, y0, a)
        stamp(f, t, "1984", t0 + 0.2)
        foot(f, t, "Figures as reported · Dot positions illustrative · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "vaccines")


# ================================================================== U12 map: the WHO in Geneva sends its congratulations
@unit("U12_map_who", 456.25, CUT)
def u12():
    t0, t1 = 456.25, 461.3; img, pj = mapbase("eurafr")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(3.2, 29.4), 0.68, 2.0), (*pj(2.4, 29.2), 0.74, -1.0))
    env = keyline(ISO("white paper envelope letter with a red wax seal", 100, 6201, 1.4), 3)
    route = AR.arc_ll(GENEVA, OUAGA, 40, 0.10)
    lg = (tx("World Health Organization", 30), tx("Geneva", 24, font=AR.FONT_R)); lo = (tx("Ouagadougou", 30), tx("Congratulations", 24, font=AR.FONT_R))
    tv0, tv1 = C("sends", 457.9) - 0.2, C("congratulations.", 459.0) + 1.0
    def draw(f, t):
        for n, ll in (("FRANCE", (1.2, 46.0)), ("ALGERIA", (2.6, 28.0)), ("MALI", (-2.4, 18.0))): country_label(f, ms, t, n, ll)   # no ITALY / BURKINA FASO: they collided with the Geneva label and the envelope icon
        AR.pin(f, ms, t, C("World", 456.5) - 0.1, *GENEVA, lg[0], 140, 40, sub=lg[1])
        if t >= tv0 - 0.2:
            q = AR.ease((t - tv0) / (tv1 - tv0)); pts = AR.route_partial(ms, t, route, q)
            if len(pts) > 1: AR.dashes(f, pts, AR.ROUTE, 18, 12, 5)
            icon_at(f, env, *pts[-1], AR.fade(t, tv0 - 0.2, 0.2))
        AR.pin(f, ms, t, tv1 - 0.2, *OUAGA, lo[0], 150, -70, sub=lo[1])
        foot(f, t, "Schematic route · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "who")


# ================================================================== U13 ten million trees -> land to farmers -> poll tax scrapped
@unit("U13_land", 461.3, CUT)
def u13():
    t0, t1 = 461.3, 480.55
    bg = world([(3000, seg_sahel(GOLDSKY, 6301, col=GREEN)), (2800, seg_sahel(DAY, 6302)), (2600, seg_sahel(WARM, 6303))], seam=600, seed=6304)
    # x: planting 500-2000 (+ desert at 2700), chief 3300 / farmer 4000, poll tax 5300, family 5600-6000
    p1 = CH("farmer", 520, pose="kneel", view="3qr", arms="offer", seed=6305); p2 = CH("farmer_w", 500, pose="kneel", view="3q", arms="offer", seed=6306)
    seed_ = ISO("young green acacia tree seedling in a small mound of earth", 150, 6307, 0.8)
    du = dune(1800, 640, 6308)
    chief = CH("chief", 600, pose="seat", view="3qr", arms="down", seed=6309, expr="stern")
    fr = CH("farmer", 640, view="3q", arms="reach", seed=6310)
    deed = ISO("rolled paper land title tied with a red string", 110, 6311, 1.6)
    hut = K.ISO("cluster of small round mud huts with straw roofs, West African village", 420, 3203, 2.6)
    fw = CH("farmer_w", 600, view="3q", arms="down", seed=6312, expr="sad"); fw2 = CH("farmer_w", 600, view="3q", arms="up", seed=6313, expr="grin")
    kid = CH("village_child", 360, view="3q", arms="down", seed=6314)
    tax = ISO("old paper tax demand ledger page with official stamps", 300, 6315, 0.8); tl, tr = halves(tax, 3)
    t_pl, t_tr, t_des, t_land = C("plant", 463.2), C("trees", 464.8), C("advancing", 466.9), C("land", 469.1)
    t_hand, t_scr, t_cru, t_fam = C("hands", 471.4), C("scraps", 475.2), C("crushed", 477.6), C("families.", 478.8)
    cam = pcam([(t0, 900, CY, 1.02), (462.6, 1000, CY, 1.02), (465.0, 1500, CY, 1.0), (467.4, 2300, CY, 1.0), (468.4, 2500, CY, 1.0),
                (470.2, 3600, CY, 1.0), (472.6, 3700, CY, 1.04), (474.0, 3800, CY, 1.03), (475.8, 5250, CY, 1.0), (478.0, 5450, CY, 1.02), (t1, 5600, 880, 1.05)])
    sp = [S(du, 3300, GL + 140, p=0.98, path=[(t0, 2950, GL + 140), (t_des - 0.6, 2950, GL + 140), (t_des + 1.0, 3450, GL + 150)], t_out=t_land - 0.1, dur_out=0.7),
          A(p1, 700, YG, amp=1.2), A(p2, 1500, YG + 10, amp=1.2, phase=1)]
    for k in range(14):
        x = 560 + 110 * k + (k % 2) * 30; y = GL + 120 + (k % 3) * 45
        sp.append(S(seed_, x, y, p=1.0, s=0.75 + 0.1 * (k % 3), t_in=t_pl + 0.16 * k, intro="grow", dur=0.35))
    sp += [A(chief, 3300, YG - 20, amp=0.8, keys=[(t0, 0), (t_hand, 0), (t_hand + 0.3, -4)]), A(fr, 4000, YG, amp=1.0, keys=[(t0, 0), (t_hand + 0.9, 0), (t_hand + 1.2, 3)]),
           S(deed, 3450, 860, anchor="center", t_in=t_land, intro="pop", dur=0.25, path=[(t_hand - 0.2, 3450, 860), (t_hand + 0.4, 3660, 780), (t_hand + 0.9, 3860, 880)],
             rot=[(t_hand - 0.2, 0), (t_hand + 0.9, 25)]),
           S(hut, 5750, GL + 40, p=0.95), S(fw, 5560, YG, swaps=[(t_fam, fw2)]), A(kid, 5820, YG + 15, amp=1.6),
           S(tl, 5300, 640, anchor="center", path=[(t_scr + 0.3, 5300, 640), (t_scr + 1.6, 5150, 1250)], rot=[(t_scr + 0.3, 0), (t_scr + 1.6, -40)], t_out=t_scr + 1.4, dur_out=0.3),
           S(tr, 5300, 640, anchor="center", path=[(t_scr + 0.3, 5300, 640), (t_scr + 1.6, 5470, 1250)], rot=[(t_scr + 0.3, 0), (t_scr + 1.6, 35)], t_out=t_scr + 1.4, dur_out=0.3)]
    sp += fg_crowd(1200, (-900, 880), 6340, s=2.8)
    labs = [T("10 MILLION TREES", "good", t_tr - 0.4, 1250, 300), T("LAND", "good", t_land + 0.2, 3650, 330, sub="FROM WEALTHY CHIEFS TO THE FARMERS"),
            T("RURAL POLL TAX", "dark", t_scr + 0.3, 5300, 300, sub="ABOLISHED", hold=None)]
    fx = [FX("dust", seed=24, n=90, col="#F2D29A", t0=464.0, t1=469.5)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="land")


# ================================================================== U14 map: schools and clinics; nationwide literacy campaign
@unit("U14_map_schools", 480.55, CUT)
def u14():
    t0, t1 = 480.55, 488.45; img, pj = mapbase("bf")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-1.6, 12.25), 1.02, 2.0), (*pj(-1.6, 12.2), 1.14, -2.0))
    ring = bf_ring(); vil = inside(ring, 18, 21, 0.12)
    sch = keyline(ISO("small mud-brick village schoolhouse, simple", 70, 6401, 1.2), 3)
    cli = keyline(ISO("small white rural clinic with a red cross, simple", 70, 6402, 1.2), 3)
    lit = tx("Nationwide literacy campaign", 38); ls, lc = tx("Schools", 26), tx("Clinics", 26)
    poly = np.float32(ring)
    tA, tB, tL = C("Schools", 480.6), C("either.", 483.7), C("literacy", 485.6)
    def draw(f, t):
        for n, ll in (("MALI", (-3.2, 14.9)), ("NIGER", (1.8, 14.3)), ("GHANA", (-1.2, 9.7)), ("BURKINA FASO", (-1.0, 13.6))): country_label(f, ms, t, n, ll)
        if t > tL - 0.7:                                                   # light sweeps across the whole country, west -> east
            q = AR.ease((t - (tL - 0.7)) / 1.8); sc = np.int32([ms.scr(*p, t) for p in ring])
            m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [sc], 1.0, cv2.LINE_AA)
            xs = np.linspace(0, 1, W, dtype=np.float32)[None, :]; x0, x1 = sc[:, 0].min() / W, sc[:, 0].max() / W
            m *= np.clip((x0 + (x1 - x0) * q * 1.15 - xs) / 0.05, 0, 1) * 0.30
            f[...] = f * (1 - m[..., None]) + AR.CREAM * m[..., None]
            AR.over(f, lit, 0.5 * W - lit.shape[1] / 2, 0.12 * H, AR.fade(t, tL - 0.2))
        for k, p in enumerate(vil):
            ton = tA + (tB - tA) * k / len(vil); ic = sch if k % 2 == 0 else cli
            if t < ton: continue
            x, y = ms.scr(*p, t); u = t - ton; s = min(1.0, u / 0.08)
            if u < 0.5: cv2.circle(f, (int(x), int(y)), int(10 + 40 * u / 0.5), tuple(float(v) for v in AR.GOLD), 2, cv2.LINE_AA)
            im = ic if s >= 1 else cv2.resize(ic, (max(2, int(ic.shape[1] * s)), max(2, int(ic.shape[0] * s))))
            icon_at(f, im, x, y, 1.0, "bottom")
        for k, (ic, lab) in enumerate(((sch, ls), (cli, lc))):
            a = AR.fade(t, tA + 0.3 * k); y0 = 0.30 * H + 90 * k
            if a > 0: AR.over(f, ic, 0.05 * W, y0, a); AR.over(f, lab, 0.05 * W + ic.shape[1] + 12, y0 + ic.shape[0] / 2 - lab.shape[0] / 2, a)
        foot(f, t, "Icon positions illustrative · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "schools")


# ================================================================== U15 the rules that trap women -> outlawed -> women in government -> men's market day
@unit("U15_women", 488.45, CUT)
def u15():
    t0, t1 = 488.45, 518.8
    bg = world([(2800, with_wall(seg_sahel(WARM, 6501), 300, 2600, 380, "#C89868", 6502, "#A87850")),
                (2800, seg_room(6503, wall="#C8B48A", wall2="#A08A64", floor="#5A4230", panel="#7A5636", windows=[(900, 160, 240, 440), (1700, 160, 240, 440)])),
                (3000, seg_sahel(DAY, 6504))], seam=600, seed=6505)
    # x: woman 1300 (cords), decree 1900, government table 3600 (2200-5000 room), market 5000-7000
    wy = CH("woman_y", 680, view="front", arms="down", seed=6506, expr="sad"); wy2 = CH("woman_y", 680, view="front", arms=["down", "chest"], seed=6507, expr="smile")
    rope = cords(900, 760, 6508); rl, rr = halves(rope, 4)
    decree = ISO("official government decree on paper with a red wax seal, 1980s", 320, 6509, 0.8)
    table = K.unwhite(ISO("long polished wooden government conference table with microphones and papers, front view", 300, 6510, 2.6))
    wm1 = CH("woman_minister", 600, pose="seat", view="front", arms="down", seed=6511, expr="smile"); wm2 = CH("woman_minister", 600, pose="seat", view="3qr", arms="down", seed=6512)
    stall = ISO("West African open-air market stall with baskets of tomatoes, onions and millet under a straw awning", 560, 6513, 1.5)
    mm1 = CH("market_man", 660, view="3q", arms="carry", seed=6514, extra=", carrying a big woven market basket")
    mm2 = CH("market_man", 640, view="3qr", arms="offer", seed=6515, extra=", stirring a cooking pot with a big wooden spoon")
    pot = ISO("black clay cooking pot over a small wood fire", 230, 6516, 1.1)
    wa = CH("farmer_w", 620, view="3q", arms="hip", seed=6517, expr="grin")
    t_80, t_trap, t_out, t_pol, t_app = C("1980s", 491.8), C("trap", 495.8), C("outlawed.", 500.9), C("polygamy", 503.8), C("appoints", 505.1)
    t_mkt, t_cook, t_like = C("market", 512.5), C("cook", 513.3), C("like.", 517.9)
    cam = pcam([(t0, 900, CY, 1.02), (490.4, 1000, CY, 1.02), (493.0, 1250, CY, 1.05), (496.4, 1300, CY, 1.08), (498.0, 1400, CY, 1.06),
                (500.4, 1600, CY, 1.04), (502.2, 1750, CY, 1.03), (504.4, 3550, CY, 1.0), (507.2, 3650, CY, 1.03), (507.8, 3750, CY, 1.02),
                (509.8, 5150, CY, 1.0), (512.0, 5350, CY, 1.0), (514.0, 6200, CY, 1.02), (517.0, 6450, CY, 1.05), (t1, 6550, 875, 1.06)])
    sp = [A(wy, 1300, YG, amp=0.8, swaps=[(t_out + 0.4, wy2)], keys=[(t0, 0), (t_trap, 0), (t_trap + 0.3, 3)]),
          S(rl, 1300, 860, anchor="center", p=1.01, path=[(t_out, 1300, 860), (t_out + 0.9, 1220, 1300)], rot=[(t_out, 0), (t_out + 0.9, -18)], t_out=t_out + 0.7, dur_out=0.3),
          S(rr, 1300, 860, anchor="center", p=1.01, path=[(t_out, 1300, 860), (t_out + 0.9, 1390, 1300)], rot=[(t_out, 0), (t_out + 0.9, 16)], t_out=t_out + 0.7, dur_out=0.3),
          S(decree, 1900, 700, anchor="center", t_in=t_out - 0.4, intro="drop", dur=0.25, shadow=0.3),
          A(wm1, 3380, YG - 150, amp=1.0), A(wm2, 3860, YG - 150, amp=1.0, phase=1), S(table, 3600, YG + 20, p=1.001),
          S(stall, 5250, GL + 110, p=0.97), A(mm1, 5050, YG, amp=2.0, period=2.2, keys=[(t0, 0), (t_mkt, 0), (t_mkt + 0.3, 6), (t_mkt + 1.2, -4)]),
          A(mm2, 6150, YG, amp=1.2), S(pot, 6420, YG + 20), A(wa, 6880, YG + 10, amp=1.8, period=1.6)]
    sp += fg_crowd(1300, (-820, 840), 6540, s=2.9)
    fx = [WFX("smoke", 6420, 1080, t0=t_cook - 0.5, col="#F0EAE0", size=40, rise=300, puffs=10, speed=0.4, drift=30),
          WFX("smoke", 6420, 1080, t0=t_like - 0.6, t1=t1, col="#FFFFFF", size=85, rise=420, puffs=14, speed=0.9, drift=60, seed=3)]
    labs = [T("1980s", "date", t_80 - 0.2, 700, 320), T("OUTLAWED", "dark", t_out, 1900, 380, sub="FORCED MARRIAGE · FEMALE GENITAL MUTILATION"),
            T("CAMPAIGN AGAINST POLYGAMY", "dark", t_pol - 0.4, 2800, 300, size=38, hold=3.2), T("WOMEN IN GOVERNMENT", "person", t_app, 3600, 300),
            T("A DAY FOR MEN AT THE MARKET", "good", t_mkt - 0.8, 5650, 290, sub="AND AT THE COOKING POT", hold=6.0)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="women")


# ================================================================== U16 map: no IMF loans (Washington -> Ouagadougou route becomes a chain)
@unit("U16_map_imf", 518.8, CUT)
def u16():
    t0, t1 = 518.8, 528.3; img, pj = mapbase("atl")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(-39.0, 25.0), 0.92, 0.0), (*pj(-33.5, 23.0), 1.0, 2.5))
    bag = keyline(ISO("canvas money bag tied with string, dollar sign", 110, 6601, 0.9), 3)
    route = AR.arc_ll(DC, OUAGA, 50, -0.10)
    li = (tx("International Monetary Fund", 30), tx("Washington, D.C.", 24, font=AR.FONT_R)); lo = (tx("Burkina Faso", 30), tx("Loans refused", 24, font=AR.FONT_R))
    tv0, t_imf, t_ch, t_deb = C("rejects", 519.6) - 0.2, C("International", 521.5), C("chain", 524.6), C("debt", 526.5)
    def draw(f, t):
        for n, ll in (("ATLANTIC OCEAN", (-42.0, 30.0)), ("UNITED STATES", (-86.0, 37.0)), ("MALI", (-2.4, 18.0))): country_label(f, ms, t, n, ll)
        AR.pin(f, ms, t, t_imf - 0.2, *DC, li[0], 120, -45, sub=li[1])
        if t >= tv0:
            q = 0.86 * AR.ease((t - tv0) / (t_ch - 0.2 - tv0)); pts = AR.route_partial(ms, t, route, q)
            if t < t_ch:
                if len(pts) > 1: AR.dashes(f, pts, AR.ROUTE, 18, 12, 5)
            elif len(pts) > 1:
                k = int(len(pts) * min(1.0, (t - t_ch) / 0.6)); AR.dashes(f, pts[k:], AR.ROUTE, 18, 12, 5)
                chain_links(f, pts[:max(2, k)], AR.CRIMSON)
            icon_at(f, bag, *pts[-1], AR.fade(t, tv0, 0.2) * (1 - AR.fade(t, t_ch + 0.4, 0.3)))
        AR.pin(f, ms, t, t_deb - 0.4, *OUAGA, lo[0], -150, 70, alarm=True, sub=lo[1])
        foot(f, t, "Schematic · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "imf")


# ================================================================== U17 feed itself, clothe itself, build itself
@unit("U17_self_reliance", 528.3, CUT)
def u17():
    t0, t1 = 528.3, 535.5
    bg = world([(3400, seg_sahel(GOLDSKY, 6701, col=GREEN))], seed=6702)
    millet = ISO("bundles of harvested millet stalks standing in a field", 360, 6703, 1.4)
    gran = K.ISO("West African clay granary with a conical straw roof on stilts", 560, 3202, 1.6)
    loom = ISO("traditional West African narrow-strip cotton loom with colourful striped Faso Dan Fani cloth", 460, 6704, 1.2)
    bricks = ISO("stacks of sun-dried mud bricks and a wooden brick mould", 300, 6705, 1.6)
    mason = CH("farmer", 620, view="3qr", arms="carry", seed=6706, extra=", carrying mud bricks")
    t_feed, t_clo, t_bui = C("feed", 530.7), C("clothe", 532.3), C("build", 533.5)
    cam = pcam([(t0, 760, CY, 1.03), (530.0, 820, CY, 1.03), (530.8, 900, CY, 1.02), (532.3, 1650, CY, 1.0), (532.5, 1700, CY, 1.0),
                (533.5, 2420, CY, 1.0), (t1, 2560, 880, 1.05)])
    sp = [S(gran, 500, GL + 70, p=0.97), S(millet, 900, YG + 10), S(loom, 1650, YG), S(cloth_strip(), 1650, YG + 70, t_in=t_clo - 0.1, intro="wipe", dur=0.9),
          S(bricks, 2350, YG + 20), A(mason, 2680, YG, amp=1.2, bob=(5, 1.6))]
    labs = [T("FEED ITSELF", "good", t_feed, 900, 330, hold=3.0), T("CLOTHE ITSELF", "good", t_clo, 1650, 300, sub="FASO DAN FANI COTTON", hold=3.2),
            T("BUILD ITSELF", "good", t_bui, 2420, 300, hold=None)]
    return Shot(t0, t1, bg, cam, sp, labels=labs, name="selfreliance")


# ================================================================== U18 "Africa's Che Guevara": his face on walls and t-shirts
@unit("U18_mural", 535.5, ("bleed", 0.7))
def u18():
    t0, t1 = 535.5, 541.0
    bg = world([(3200, with_wall(seg_sahel(DAY, 6801), 200, 3100, 300, "#D8B080", 6802, "#B88A58"))], seed=6803)
    mu = mural(760)
    y1 = tee_print(CH("youth_tee", 640, view="3q", arms="down", seed=6804), portrait(), cy=0.35, size=0.13)
    y2 = tee_print(CH("youth_tee", 630, view="3qr", arms="down", seed=6805, expr="grin"), portrait(), cy=0.35, size=0.13)
    t_che, t_face, t_tee = C("Che", 537.7), C("face", 539.7), C("shirts", 542.5)
    cam = pcam([(t0, 1000, 860, 1.04), (537.6, 1150, 860, 1.0), (539.4, 1850, CY, 1.0), (t1, 2050, CY, 1.03)])
    sp = [S(mu, 1150, GL - 20, p=1.0, t_in=t0 + 0.1, intro="sketch", dur=1.6, seed=68),
          A(y1, 1800, YG, amp=1.4, path=[(t0, 1650, YG), (t1, 1950, YG)], bob=(5, 1.8)), A(y2, 2250, YG + 10, amp=1.4, phase=1, path=[(t0, 2400, YG + 10), (t1, 2150, YG + 10)], bob=(5, 1.7))]
    labs = [T("'AFRICA'S CHE GUEVARA'", "person", t_che - 0.6, 1150, 260, hold=None)]
    return Shot(t0, t1, bg, cam, sp, labels=labs, name="mural")


# ================================================================== U19 map: his face far beyond his own borders
@unit("U19_map_faces", 541.0, CUT)
def u19():
    t0, t1 = 541.0, 545.65; img, pj = mapbase("afr")
    ms = AR.MapShot(img, pj, t0, t1, (*pj(12.0, 6.0), 0.86, 0.0), (*pj(10.0, 8.0), 0.96, -3.0))
    md = medallion(64); ring = bf_ring()
    cities = [(-17.45, 14.69), (-8.0, 12.64), (-4.03, 5.36), (-0.19, 5.60), (3.38, 6.52), (15.27, -4.44), (36.82, -1.29), (31.05, -17.83),
              (28.05, -26.2), (3.06, 36.75), (38.75, 9.03), (39.28, -6.80), (13.23, -8.84), (7.49, 9.06)]
    rng = np.random.default_rng(5); order = list(rng.permutation(len(cities)))
    lb = tx("Burkina Faso", 28)
    def draw(f, t):
        ring_border(f, ms, t, ring, t0 - 2, 0.1)
        x, y = ms.scr(*OUAGA, t); AR.over(f, lb, x - lb.shape[1] / 2, y - 34 - lb.shape[0])   # above: the coastal faces sit below
        for j, k in enumerate(order):
            ton = t0 + 0.3 + 3.2 * j / len(order)
            if t < ton: continue
            x, y = ms.scr(*cities[k], t); u = t - ton; s = min(1.0, 0.3 + u / 0.1)
            if u < 0.5: cv2.circle(f, (int(x), int(y)), int(20 + 36 * u / 0.5), tuple(float(v) for v in AR.GOLD), 2, cv2.LINE_AA)
            im = md if s >= 1 else cv2.resize(md, (int(md.shape[1] * s), int(md.shape[0] * s)))
            icon_at(f, im, x, y)
        foot(f, t, "Locations illustrative · Borders: Natural Earth 1:10m · Imagery: NASA Blue Marble", t0 + 0.3)
    return MapUnit(ms, draw, "faces")


# ================================================================== U20 chapter: the other side of the revolution -> shadows -> CDRs -> petty tyrants
@unit("U20_shadows", 545.65, CUT)
def u20():
    t0, t1 = 545.65, 565.9
    bg = world([(3000, with_wall(seg_sahel(K.DUSK, 7001, col=("#6A3E34", "#3A2220", "#8A5444")), 900, 2700, 260, "#B07A5A", 7002, "#7A4E3A")),
                (3600, seg_night(7003, moon=(2600, 220, 50)))], seam=600, seed=7004)
    sk = CH("sankara", 780, view="3q", arms=["down", "raise"], seed=5113, expr="stern")
    shd = K.silh(sk, "#2A1424").copy(); shd[..., 3] *= 0.55
    cdr = [CH("cdr", 660, view="3q", arms="down", seed=7005), CH("cdr", 650, view="front", arms="hip", seed=7006), CH("cdr", 640, view="3qr", arms="down", seed=7007)]
    door = ISO("doorway of a mud-brick house at night, wooden door ajar, warm light inside", 560, 7008, 1.0)
    fam = [CH("farmer", 600, view="3q", arms="down", seed=7009, expr="sad"), CH("farmer_w", 580, view="3q", arms="face", seed=7010, expr="sad"),
           CH("village_child", 360, view="3q", arms="down", seed=6314)]
    loom = [K.silh(cdr[0], "#0C080C"), K.silh(cdr[1], "#0C080C")]
    LX = [px(4800, 1.12, -560), px(4800, 1.14, -300)]; LY = [py(CY, 1.12, H + 100), py(CY, 1.14, H + 120)]
    t_sh, t_cdr, t_ty, t_bul = C("shadows", 549.7), C("committees.", 558.5), C("tyrants,", 562.2), C("bullying", 564.6)
    cam = pcam([(t0, 1000, 560, 1.0), (547.6, 1060, 560, 1.0), (549.0, 1350, 860, 1.02), (552.8, 1520, 860, 1.06), (554.2, 1620, 860, 1.05),
                (556.4, 3300, 870, 1.0), (559.2, 3400, 870, 1.03), (559.8, 3500, 870, 1.02), (561.6, 4750, CY, 1.0), (t1, 4850, CY, 1.06)])
    sp = [S(shd, 1620, YG - 10, p=0.995, scale=[(t0, 1.0), (t_sh - 1.2, 1.0), (552.8, 1.75)], path=[(t0, 1620, YG - 10), (t_sh - 1.2, 1620, YG - 10), (552.8, 1900, YG + 40)]),
          A(sk, 1400, YG, amp=1.0)]
    sp += [A(im, x, YG + 10 * k, amp=0.8, phase=k, t_in=t_cdr - 1.4 + 0.3 * k, intro="bloom", dur=0.7, seed=70 + k) for k, (im, x) in enumerate(zip(cdr, (3050, 3350, 3650)))]
    sp += [S(door, 5000, GL + 80, p=0.97), A(fam[0], 4900, YG, amp=0.6), A(fam[1], 5150, YG + 10, amp=0.6, phase=1), A(fam[2], 5320, YG + 20, amp=0.8, phase=2),
           S(loom[0], LX[0], LY[0], p=1.12, s=1.45, t_in=t_ty - 0.6, intro="fade", dur=0.8), S(loom[1], LX[1], LY[1], p=1.14, s=1.5, flip=True, t_in=t_ty - 0.3, intro="fade", dur=0.8)]
    fx = [WFX("glow", 600, 900, t1=555.0, col="#FFB060", r=420, amt=0.35), grade([(t0, "#4A1028", 0.0), (t_ty - 0.8, "#4A1028", 0.0), (t_ty + 0.6, "#4A1028", 0.26)])]
    labs = [Title(["THE OTHER SIDE", "OF THE REVOLUTION"], "#B8282A", C("other", 546.2) - 0.5, 1050, 330, size=112, seed=77),
            T("CDRs", "person", t_cdr - 0.6, 3350, 300, sub="COMMITTEES FOR THE DEFENCE OF THE REVOLUTION", hold=4.6),
            T("PETTY TYRANTS", "dark", t_ty, 4500, 300, hold=None)]
    post = eyes_post([(LX[0], LY[0] - loom[0].shape[0] * 1.45 * 0.93, 1.12), (LX[1], LY[1] - loom[1].shape[0] * 1.5 * 0.93, 1.14)], t_bul - 0.4)
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, post=post, name="shadows")


# ================================================================== U21 tribunals -> teachers fired -> unions -> parties banned -> press shrinks
@unit("U21_crackdown", 565.9, ("bleed", 0.8))
def u21():
    t0, t1 = 565.9, 588.8
    bg = world([(3000, seg_room(7101, wall="#5A3A44", wall2="#3A2430", floor="#3A2620", panel="#4A3028", dark=0.15)),
                (2000, seg_room(7102, wall="#8A7A5A", wall2="#5A4A3A", floor="#4A3A2A", panel="#5A4630", windows=[(400, 170, 240, 420)], dark=0.1)),
                (3200, seg_night(7103, stops=[(0, "#140E22"), (0.55, "#2E2240"), (0.8, "#4A3048"), (1, "#5A3A4A")]))], seam=600, seed=7104)
    # x: tribunal 1300, scales 1850; classroom 2600-4400 (board 3300); street: banner 4500, ballot 5400, newspaper 6100
    bench = K.unwhite(ISO("raised wooden courtroom judges' bench, front view", 420, 7105, 2.0))
    j1 = CH("soldier", 560, pose="seat", view="front", arms="down", seed=7106, expr="stern"); j2 = CH("aide", 560, pose="seat", view="front", arms="down", seed=7107, expr="stern")
    acc = CH("minister", 640, view="back", arms="down", seed=7108)
    scales = ISO("brass scales of justice", 260, 7109, 1.0)
    board = ISO("large blackboard on the wall of a West African classroom", 360, 7110, 1.8)
    desks = ISO("row of empty wooden school desks with benches", 300, 7111, 2.2)
    teach = CH("teacher", 650, view="3q", arms="carry", seed=7112)
    ban = banner("TRADE UNION", 860, 200, "#9A2A22", 7113)
    ballot = ISO("wooden ballot box with a slot on top", 260, 7114, 1.0)
    chain = ISO("heavy iron chain with a big padlock", 260, 7115, 1.4)
    paper = ISO("1980s African newspaper front page held open, headlines", 420, 7116, 0.9)
    t_tri, t_fair, t_str, t_fired = C("tribunals", 567.8), C("fairness.", 574.5), C("teachers", 576.3), C("fired.", 579.1)
    t_uni, t_push, t_ban, t_pre = C("Trade", 580.4), C("pushed", 582.9), C("banned.", 585.6), C("shrinks.", 587.2)
    cam = pcam([(t0, 1100, CY, 1.02), (568.0, 1250, CY, 1.03), (571.0, 1350, CY, 1.05), (574.6, 1550, CY, 1.05), (576.6, 3150, CY, 1.0),
                (579.2, 3350, CY, 1.03), (580.8, 4450, CY, 1.0), (583.4, 4600, CY, 1.02), (585.0, 5380, CY, 1.0), (585.8, 5450, CY, 1.02),
                (587.0, 6080, CY, 1.0), (t1, 6150, 870, 1.06)])
    sp = [A(j1, 1150, YG - 190, amp=0.6), A(j2, 1450, YG - 190, amp=0.6, phase=1), S(bench, 1300, YG - 20, p=1.001),
          A(acc, 1300, YG + 120, amp=0.5, p=1.04), S(scales, 1850, 820, anchor="center", rot=[(t0, 0), (t_fair - 1.0, 0), (t_fair - 0.4, 16)], pivot=(0.5, 0.1)),
          S(board, 3300, 640, anchor="center"), S(desks, 3450, YG + 30),
          A(teach, 2950, YG, amp=1.0, t_out=t_fired - 0.1, outro="smoke", dur_out=0.9),
          S(ban, 4500, YG - 40, path=[(t0, 4500, YG - 40), (t_push - 0.2, 4500, YG - 40), (t_push + 0.8, 4150, YG + 260)], rot=[(t_push - 0.2, 0), (t_push + 0.8, -38)],
            t_out=t_push + 0.9, dur_out=0.4),
          S(ballot, 5400, YG + 20), S(chain, 5400, YG - 120, t_in=t_ban - 0.35, intro="drop", dur=0.25, shadow=0.3),
          S(paper, 6100, 700, anchor="center", scale=[(t0, 1.0), (t_pre - 0.7, 1.0), (t_pre + 1.0, 0.25)])]
    sp += fg_crowd(1350, (-800, -300, 820), 7140, s=3.0, col="#0E080C")
    labs = [T("POPULAR TRIBUNALS", "dark", t_tri, 1300, 280, sub="OFFICIALS OF THE OLD REGIME ON TRIAL"),
            T("TEACHERS' STRIKE", "dark", t_str, 3300, 280, sub="THOUSANDS FIRED", hold=4.0), T("PARTIES BANNED", "dark", t_ban - 0.3, 5400, 330, hold=3.0)]
    fx = [WFX("glow", 1300, 600, t1=575.5, col="#E06A4A", r=500, amt=0.18)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, name="crackdown")


# ================================================================== U22 Sankara knows -> loosening the grip -> tired people -> watchers in the dark
@unit("U22_tired", 588.8, ("bleed", 0.9))
def u22():
    t0, t1 = 588.8, END + 0.4
    bg = world([(2600, seg_room(7201, wall="#3A3446", wall2="#1E1A28", floor="#2A2026", panel="#3A2C30", dark=0.25, windows=[(2000, 170, 260, 440)])),
                (3400, with_wall(seg_night(7202), 300, 2400, 360, "#5A4A4A", 7203, "#3A3036"))], seam=600, seed=7204)
    cu = acting.Closeup("sankara", 1000, yaw=0.35, expr="sad", seed=7205, t0=t0, t1=600.5, expr2="neutral", t2=C("talks", 593.6), amp=1.0, period=7.0, rim_col="#FFC070")
    rt = ISO("thick rope tied in a tight knot, pulled taut", 240, 7206, 1.6); rlo = ISO("thick rope with a loosened untied knot, slack", 240, 7207, 1.6)
    sit = [CH("farmer", 520, pose="seat", view="3q", arms="down", seed=7208, expr="sad"), CH("farmer_w", 500, pose="seat", view="3qr", arms="down", seed=7209, expr="sad"),
           tee_print(CH("youth_tee", 520, pose="seat", view="front", arms="down", seed=7210, expr="sad"), portrait(), cy=0.42, size=0.13, alpha=0.45)]
    mu = mural(560, alpha=0.5, fade=0.7)
    t_last, t_loose, t_tired, t_dang, t_find = C("last", 592.6), C("loosening", 597.5), C("tired.", 605.2), C("dangerous", 608.2), C("find.", 610.8)
    cam = pcam([(t0, 1000, CY, 1.06), (591.0, 1050, CY, 1.10), (594.0, 1100, CY, 1.12), (597.0, 1300, CY, 1.08), (599.6, 1420, CY, 1.04),
                (601.6, 2950, CY, 1.0), (605.0, 3250, CY, 1.02), (606.0, 3400, CY, 1.02), (608.0, 4450, 870, 1.0), (t1, 4560, 860, 1.07)])
    sil = [kit.silhouette_person(s=2.6, col="#06050A", weapon="musket", seed=7220 + k) for k in range(3)]
    sp = [K.CU(cu, 1050, 1500), S(rt, 1700, 880, anchor="center", swaps=[(t_loose, rlo)], t_in=594.6, intro="fade", dur=0.5),
          S(mu, 3250, GL - 80, p=1.0)]
    sp += [A(im, x, YG + 10 * k, amp=0.5, phase=k, keys=[(t0, 0), (t_tired - 0.6 + 0.2 * k, 0), (t_tired + 0.2 * k, 4)]) for k, (im, x) in enumerate(zip(sit, (2850, 3250, 3650)))]
    sp += [S(s_, 4300 + 220 * k, YG + 20 - 20 * k, p=0.98, flip=bool(k % 2), t_in=t_dang - 0.6 + 0.3 * k, intro="fade", dur=1.0) for k, s_ in enumerate(sil)]
    fx = [WFX("glow", 1600, 700, t1=601.0, col="#FFC070", r=380, amt=0.32), grade([(t0, "#0A0610", 0.0), (t_tired + 0.4, "#0A0610", 0.0), (t_find, "#0A0610", 0.45)])]
    eyes = [(4300 + 220 * k, YG + 20 - 20 * k - sil[k].shape[0] * 0.93, 0.98) for k in range(3)] + [(4950, 880, 1.0), (5120, 960, 1.0)]
    labs = [T("1987", "date", t_last - 0.2, 650, 300, sub="HIS LAST MONTHS", hold=4.6)]
    return Shot(t0, t1, bg, cam, sp, fx=fx, labels=labs, post=eyes_post(eyes, t_dang + 0.2, hw=16, hh=7), name="tired")


SEQ.sort(key=lambda s: s[1])
