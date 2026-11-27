"""Model sheet of ORIGINAL faces in the reference character style, each on a watercolour paper vignette.
Usage: python3 face_sheet.py OUT.png"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import pt, faces
from pt import hexc

CAST = {
 "ELDER MAREN": faces.Head(hair="bun", age=0.75, hair_col=("#C2BDC6", "#827A8E", "#EEEBF0", "#3E3648"), cloth=("#2E6068", "#163640", "#4C8A8E", "#0D1F25")),
 "IRA (FISHER)": faces.Head(hair="topknot", jaw=1.25, chin=1.15, nose=1.1, brow=1.3, beard="short", hair_col=("#2A1A14", "#120804", "#5A3C2E", "#0A0402"),
                            skin=("#B9744A", "#7C3A24", "#DE9A66", "#4A1E10"), cloth=("#C9A24E", "#8A6424", "#E8C878", "#4A3208"), blush=0.1),
 "WREN": faces.Head(hair="long", jaw=0.85, chin=0.85, nose=0.85, eye_size=1.12, lips=1.15, hair_col=("#3A2418", "#1C100A", "#6E4A34", "#120804"),
                    skin=("#D09068", "#9A5038", "#F0B486", "#5E2C1A"), cloth=("#B4482E", "#7A2C1C", "#D8704E", "#3E1208"), blush=0.3),
 "PIP": faces.Head(hair="curly", jaw=0.7, chin=0.75, nose=0.72, nose_len=0.8, eye_size=1.35, cheek=1.2, hair_col=("#24160E", "#0E0604", "#4E3426", "#080302"),
                   skin=("#A86640", "#6E3420", "#D08A5C", "#401A0C"), cloth=("#D9A040", "#9A6420", "#F2C66E", "#4A3008"), blush=0.35),
 "CAPT. HOLLIS": faces.Head(hair="short" if False else "bun", hair_vol=0.97, beard="full", jaw=1.15, nose=1.2, brow=1.2, iris="#3E6E9A", age=0.45,
                            hair_col=("#7A4A2C", "#4A2A16", "#A87250", "#2A1408"), skin=("#E2AA86", "#B06C52", "#F6CCAE", "#6A3424"),
                            cloth=("#24365E", "#121E38", "#3E5A8E", "#0A1020"), blush=0.35),
}
BGS = ["#6FB7C9", "#E3A94F", "#C97B9E", "#8DB46A", "#7E8FC2"]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "permanent-marker-latin-400-normal.woff")
TILE = 360


def vignette(col, seed):
    h = w = TILE; m = pt.warp(pt.ellipse_mask(h, w, w / 2, h / 2 + 6, w * 0.44, h * 0.42), 14, 40, seed)
    paper = pt.paper(h, w, seed, "#F6EEDB"); wash = pt.wash(m, col, seed, var=0.2, edge=0.55, color2="#FFFFFF")
    out = np.dstack([paper, np.ones((h, w), np.float32)]); return pt.over(out, wash)


def tile(head, seed, **kw):
    bg = vignette(kw.pop("bg"), seed); im = faces.render_face(head, size=TILE, seed=seed, **kw)
    return pt.over(bg, im)[..., :3]


def label(img, text, size=26, col=(40, 28, 20)):
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, size)
    d.text((14, 8), text, font=f, fill=col); return np.asarray(im).astype(np.float32) / 255


def main(out):
    rows = []
    # row 1: turnaround of every cast member (3/4 view, the reference's default angle) + elder turnaround
    r = []
    for i, (name, hd) in enumerate(CAST.items()):
        r.append(label(tile(hd, 10 + i, yaw=0.55, bg=BGS[i], expr="neutral"), name, 24))
    rows.append(np.hstack(r))
    e = CAST["ELDER MAREN"]
    rows.append(np.hstack([label(tile(e, 30 + k, yaw=y, bg=BGS[0], expr="neutral"), t, 22) for k, (y, t) in
                           enumerate([(0.0, "FRONT"), (0.55, "3/4"), (1.25, "PROFILE"), (-0.55, "3/4 REVERSE"), (0.45, "BLINK")])]) if False else None)
    rows.pop()
    tr = []
    for k, (y, t, ex) in enumerate([(0.0, "FRONT", "neutral"), (0.55, "3/4", "neutral"), (1.25, "PROFILE", "neutral"), (-0.55, "3/4 REVERSE", "neutral"), (0.5, "BLINK (6 f)", "blink")]):
        tr.append(label(tile(e, 30 + k, yaw=y, bg=BGS[0], expr=ex), "MAREN  " + t, 22))
    rows.append(np.hstack(tr))
    ira = CAST["PIP"]; ex_row = []
    for k, ex in enumerate(["smile", "grin", "stern", "sad", "surprise"]):
        ex_row.append(label(tile(ira, 50 + k, yaw=0.45, bg=BGS[3], expr=ex), "PIP  " + ex.upper(), 22))
    rows.append(np.hstack(ex_row))
    w = CAST["WREN"]; lt = []
    lights = [("DAYLIGHT", dict(light=(-0.6, 0.5, 0.6), rim=(0.9, 0.2, -0.3), rim_col="#FFE6B8"), "#8FC6D8"),
              ("FIRELIGHT", dict(light=(-0.7, -0.45, 0.55), rim=(0.9, 0.0, -0.3), rim_col="#FFB25A", warm="#FF8A3A"), "#C2502E"),
              ("MOONLIGHT", dict(light=(0.6, 0.6, 0.5), rim=(-0.9, 0.2, -0.3), rim_col="#A8C8FF", warm="#2C4A8A"), "#2C3E6E"),
              ("LANTERN BELOW", dict(light=(-0.3, -0.85, 0.45), rim=(0.9, 0.3, -0.3), rim_col="#FFD08A", warm="#FFB050"), "#5A4A7A"),
              ("STORM", dict(light=(0.4, 0.8, 0.4), rim=(-0.9, 0.0, -0.3), rim_col="#F0D0FF", warm="#6A2A5A"), "#7A2A4A")]
    for k, (t, kw, bgc) in enumerate(lights):
        lt.append(label(tile(w, 70 + k, yaw=0.5, bg=bgc, expr="neutral", **kw), "WREN  " + t, 22, (250, 240, 225) if k in (1, 2, 4) else (40, 28, 20)))
    rows.append(np.hstack(lt))
    sheet = np.vstack(rows)
    head = np.ones((90, sheet.shape[1], 3), np.float32) * hexc("#F6EEDB")
    head = label(head, "KRZ CHARACTER FACES  -  original cast in the reference character style", 34)
    sheet = np.vstack([head, sheet])
    cv2.imwrite(out, cv2.cvtColor((np.clip(sheet, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
    print(out, sheet.shape)


if __name__ == "__main__":
    main(sys.argv[1])
