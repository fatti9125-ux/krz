"""Sankara film cast: one locked design per character (guide costume + prompt), painted with SDXL-Turbo img2img over the
procedural pose guide, then cut out with a matte that cannot eat pale hair, beards or collars.

Why a new cut-out (see production/output/v5_character_defects.jpg): the Moriori painter flooded every bright, low-saturation
pixel touching the border as background, so white hair and white fur collars vanished and heads floated; and it filled every
enclosed hole, so the backdrop stayed visible between arms and legs. Here the backdrop is a flat teal that no costume uses, the
matte is a colour-distance key against the measured backdrop, enclosed holes of backdrop colour are removed too, and the core
of the pose guide is always kept (head, neck and torso stay one piece).
"""
import os, sys, hashlib
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "pilot"))
import bodies, paintchar

CACHE = os.environ.get("KRZ_PAINT_CACHE", os.path.expanduser("~/.cache/krz_paint"))
BG = np.array([0.30, 0.62, 0.64], np.float32)              # flat teal backdrop: far from skin, hair, khaki, red, white
STYLE = ("storybook 2D animation, hand-painted gouache illustration, rich warm saturated colours, thin dark brown outlines, "
         "bold cel shading, one hard shadow, crisp warm rim light, big expressive eyes, large well-drawn hands")
NEG = ("photo, 3d render, realistic, anime, chibi, deformed, bad anatomy, extra limbs, extra fingers, two heads, text, "
       "watermark, scenery, ground, floor, shadow on ground, glow, aura, cropped, tiny eyes, dot eyes, blurry face, mitten hands, fused fingers")
SKIN = "#6E4026"

# ---------------------------------------------------------------- locked character designs
CAST = {
    "sankara": dict(dress=dict(costume="uniform", top="#6E6A3E", pants="#5E5A34", beret="#B8262A", skin=SKIN, stache=0.45, jaw=0.86, build=0.86),
                    who="very slim young West African army captain in his thirties, long narrow face, high cheekbones, close-cropped black hair, thin pencil moustache, warm wide smile, "
                        "olive green military fatigues, red beret, pistol holster on belt"),
    "sankara_track": dict(dress=dict(costume="tracksuit", top="#C8302C", pants="#B8282A", shoe="#E8E4DC", skin=SKIN, stache=0.45, jaw=0.86, build=0.86),
                          who="very slim young West African man in his thirties, long narrow face, high cheekbones, close-cropped hair, thin pencil moustache, red tracksuit with white stripes"),
    "sankara_cadet": dict(dress=dict(costume="uniform", top="#B8A878", pants="#A89868", skin=SKIN, jaw=0.86, build=0.84, age=0.0),
                          who="West African military cadet aged twenty, short black hair, clean shaven, eager eyes, khaki cadet uniform"),
    "sankara_guitar": dict(dress=dict(costume="shirt", top="#E8D8B0", pants="#4A4038", skin=SKIN, stache=0.45, jaw=0.86, build=0.86),
                           who="slim young West African man, short black hair, thin moustache, big grin, cream short shirt, dark trousers"),
    "thomas_child": dict(dress=dict(costume="tee", top="#E8DCC0", pants="#8A6A40", skin=SKIN, age=0.0, build=0.8),
                         who="West African boy aged eight, short black hair, big curious eyes, cream cotton shirt, brown shorts, barefoot"),
    "compaore": dict(dress=dict(costume="uniform", top="#4E5A3A", pants="#46502E", skin="#5E3420", jaw=1.2, build=1.08),
                     who="West African army officer in his early thirties, round full face, broad nose, full cheeks, short black hair, clean shaven, calm guarded eyes, "
                         "dark green military fatigues"),
    "father": dict(dress=dict(costume="uniform", top="#B8A274", pants="#8A7A56", skin="#5E3420", stache=True, age=0.6, build=1.0),
                   # Joseph Sankara was a gendarme (Wikipedia, "Thomas Sankara", early life); no portrait found, face is interpretive
                   who="West African father aged fifty, greying short hair, moustache, kind serious face, khaki colonial gendarme uniform shirt and trousers"),
    "thomas_priest": dict(dress=dict(costume="dress", top="#1A1A20", pants="#1A1A20", skin=SKIN, age=0.0, build=0.8),
                          who="West African boy aged eight dressed as a young catholic priest, long black cassock with a white clerical collar, small wooden cross, "),
    "mother": dict(dress=dict(costume="dress", top="#7A2E6A", pants="#E0A030", skin="#6A3E26"),
                   who="West African mother aged forty, hair wrapped in an orange headscarf, gentle face, plum and gold patterned wrap dress"),
    "farmer": dict(dress=dict(costume="tee", top="#C89A5A", pants="#7A5A38", skin="#5E3420", age=0.4),
                   who="West African millet farmer, short hair, lean, ochre cotton tunic, brown trousers, barefoot, holding a hoe"),
    "farmer_w": dict(dress=dict(costume="dress", top="#B8482E", pants="#D8A040", skin="#6A3E26"),
                     who="West African woman farmer, colourful headscarf, red and ochre wrap dress"),
    "aide": dict(dress=dict(costume="shirt", top="#8A9A6A", pants="#4A4A3A", skin="#5E3420", stache=True),
                 who="West African government aide in his thirties, short hair, glasses, khaki short-sleeved shirt"),
    "soldier": dict(dress=dict(costume="uniform", top="#5A5E3A", pants="#4E5232", beret="#3A4A2A", skin="#5E3420"),
                    who="West African soldier, plain olive fatigues, green beret, stern face"),
    "student": dict(dress=dict(costume="tee", top="#E8C84A", pants="#3A4A6A", skin="#6A3E26"),
                    who="young Malagasy protester, short hair, yellow shirt, shouting, fist raised"),
    "official": dict(dress=dict(costume="suit", top="#3A3E4A", pants="#3A3E4A", skin="#E8C0A0"),
                     who="French colonial official 1950s, pale skin, slicked grey hair, dark suit, tie"),
    # ---- part 2 (301-612 s): generic, unnamed roles; no real person other than Sankara and Compaore is depicted
    "paris_official": dict(dress=dict(costume="suit", top="#4A4E58", pants="#4A4E58", skin="#E8C4A8", age=0.5),
                           who="French government official in the 1980s, middle-aged pale man, grey hair, glasses, grey suit and dark tie, displeased frown"),
    "minister": dict(dress=dict(costume="suit", top="#3A3A40", pants="#3A3A40", skin="#5E3420", stache=True, age=0.3, build=1.1),
                     who="West African government minister in his forties, short hair, glasses, moustache, dark grey suit with rolled-up sleeves, tie loosened"),
    "nurse": dict(dress=dict(costume="dress", top="#F2F0EA", pants="#2E5A8A", skin="#6A3E26"),
                  who="West African nurse, white coat with a red cross armband, blue headscarf, kind determined face"),
    "health_worker": dict(dress=dict(costume="shirt", top="#F2F0EA", pants="#4A4A3A", skin="#5E3420"),
                          who="young West African male health worker, white short-sleeved coat, cap, cheerful, carrying a vaccine cool box"),
    "chief": dict(dress=dict(costume="dress", top="#F2ECDC", pants="#D8C8A0", skin="#5E3420", age=0.8, build=1.2),
                  who="wealthy elderly West African traditional chief, flowing embroidered white boubou robe, red fez cap, gold rings, proud stern face"),
    "village_child": dict(dress=dict(costume="dress", top="#E8B83A", pants="#E8B83A", skin="#6A3E26", age=0.0, build=0.75),
                          who="West African village girl aged seven, short braided hair, simple yellow cotton dress, barefoot"),
    "schoolboy": dict(dress=dict(costume="tee", top="#C8B88A", pants="#7A6A48", skin=SKIN, age=0.0, build=0.8),
                      who="West African schoolboy aged ten, khaki school uniform shirt and shorts, cloth satchel on his back"),
    "woman_y": dict(dress=dict(costume="dress", top="#2E3E7A", pants="#2E3E7A", skin="#6A3E26"),
                    who="young West African woman, hair in long braids, indigo wrap dress, dignified calm face"),
    "woman_minister": dict(dress=dict(costume="dress", top="#1E6A5A", pants="#E0A030", skin="#5E3420", age=0.3),
                           who="West African woman government minister in the 1980s, elegant tall green headwrap, green and gold patterned boubou, confident"),
    "market_man": dict(dress=dict(costume="shirt", top="#C8582E", pants="#3A3A44", skin="#5E3420", stache=True),
                       who="West African man in a bright orange patterned shirt, puzzled comic expression, out of his depth at the market"),
    "youth_tee": dict(dress=dict(costume="tee", top="#E8E4DC", pants="#3A4A6A", skin="#5E3420"),
                      who="young African man in a plain white t-shirt and jeans, short hair, proud smile"),
    "cdr": dict(dress=dict(costume="shirt", top="#8A7A4A", pants="#3A3A30", beret="#3A3A2A", skin="#5E3420"),
                who="young West African militiaman in a khaki shirt with a red armband, dark beret, hard unfriendly face"),
    "teacher": dict(dress=dict(costume="shirt", top="#F0EEE6", pants="#3A3A44", skin="#5E3420"),
                    who="West African schoolteacher in his thirties, white short-sleeved shirt, dark trousers, glasses, holding schoolbooks"),
}


def _cutout(im, sil):
    """Matte: backdrop colour keyed against the measured border colour (border-connected AND enclosed holes);
    the eroded pose guide is always foreground, so head, neck and torso cannot separate."""
    h, w = im.shape[:2]
    border = np.concatenate([im[:8].reshape(-1, 3), im[-8:].reshape(-1, 3), im[:, :8].reshape(-1, 3), im[:, -8:].reshape(-1, 3)])
    bg = np.median(border, 0)
    lab = cv2.cvtColor(np.clip(im, 0, 1).astype(np.float32), cv2.COLOR_RGB2LAB); bl = cv2.cvtColor(bg[None, None].astype(np.float32), cv2.COLOR_RGB2LAB)[0, 0]
    d = np.sqrt(((lab[..., 1:] - bl[1:]) ** 2).sum(-1) + 0.25 * (lab[..., 0] - bl[0]) ** 2)      # chroma-weighted distance
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)
    bh = cv2.cvtColor((bg[None, None] * 255).astype(np.uint8), cv2.COLOR_RGB2HSV)[0, 0, 0]
    teal = (np.abs(hsv[..., 0].astype(np.int16) - int(bh)) < 11) & (hsv[..., 1] > 70) & (hsv[..., 2] > 35)   # backdrop hue, any shade
    bgish = ((d < 14) | teal).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(bgish)
    edge = set(np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]]))) - {0}
    big = set(np.nonzero(st[:, cv2.CC_STAT_AREA] > 40)[0]) - {0}                     # enclosed gaps between limbs
    bgm = np.isin(lb, list(edge | big))
    k = max(5, int(w * 0.012)) | 1; core = cv2.erode((sil > 0.5).astype(np.uint8), np.ones((k, k), np.uint8)) > 0
    zone = cv2.dilate((sil > 0.3).astype(np.uint8), np.ones((max(5, int(w * 0.08)) | 1,) * 2, np.uint8)) > 0
    fg = ((~bgm) & zone) | (core & (d >= 14))            # the guide core is kept unless it is plainly backdrop
    fg = cv2.morphologyEx(fg.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lb, st, _ = cv2.connectedComponentsWithStats(fg)
    if n > 1:
        keep = 1 + np.nonzero(st[1:, cv2.CC_STAT_AREA] > st[1:, cv2.CC_STAT_AREA].max() * 0.02)[0]   # main body + detached hands/props
        fg = np.isin(lb, keep).astype(np.uint8)
    band = (cv2.dilate(1 - fg, np.ones((9, 9), np.uint8)) > 0) & (fg > 0)          # 4 px inside the edge
    fg[band & ((d < 30) | teal)] = 0                                                  # teal fringe left by the painter
    a = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 0.8)
    return a, bg


EXPR_WORDS = {"neutral": "calm friendly expression", "stern": "stern determined expression, lowered brows", "sad": "sad worried expression, raised inner brows",
              "joy": "joyful open smile", "smile": "warm smile", "surprise": "surprised wide eyes"}


HAND_WORDS = {"up": "one raised clenched fist seen from the front, fingers curled tightly into the palm, thumb folded across the fingers, empty hand",
              "raise": "one raised clenched fist seen from the front, fingers curled tightly into the palm, thumb folded across the fingers, empty hand",
              "reach": "one hand pointing with the index finger straight out, the other three fingers curled, thumb tucked, empty hand",
              "down": "one relaxed open hand hanging down, five fingers, empty hand"}
HAND_NEG = ", stick, pole, rod, wand, cigarette, pen, holding an object, extra fingers, six fingers, missing fingers"
HAND_V3 = ("up", "raise", "reach")            # figures with these arms were repainted with pose-aware hand prompts (key "h3")


def _arm_of(arms, k):
    if isinstance(arms, (list, tuple)): return arms[k] if k < len(arms) else arms[-1]
    return arms


def _img2img(crop, prompt, size, strength, seed, neg=None):
    import torch
    from PIL import Image
    h, w = crop.shape[:2]
    big = cv2.resize(crop, (size, size), interpolation=cv2.INTER_CUBIC)
    out = paintchar.pipe()(prompt, image=Image.fromarray((np.clip(big, 0, 1) * 255).astype(np.uint8)), negative_prompt=NEG if neg is None else neg, strength=strength,
                           num_inference_steps=8, guidance_scale=2.0, generator=torch.manual_seed(7000 + seed)).images[0]
    return cv2.resize(np.asarray(out, np.float32) / 255, (w, h), interpolation=cv2.INTER_AREA)


def _box(m, grow, minside, H_, W_):
    ys, xs = np.nonzero(m > 0.4)
    if len(xs) < 12: return None
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    side = int(max(minside, max(xs.max() - xs.min(), ys.max() - ys.min()) * grow))
    side = min(side, H_, W_)
    x0 = int(np.clip(cx - side / 2, 0, W_ - side)); y0 = int(np.clip(cy - side / 2, 0, H_ - side))
    return x0, y0, side


def detail(im, pm, c, expr, seed, arms=None):
    """Second pass in the reference's character style: re-paint the face and each hand at ~2-3x resolution (img2img on a crop),
    then feather it back. Fixes dot eyes and mitten hands from the full-body pass."""
    H_, W_ = im.shape[:2]; im = im.copy()
    skin = "dark brown skinned"
    jobs = [("head", 1.45, 150, 512, 0.42,
             f"close-up portrait of the face of a {c['who']}, {EXPR_WORDS.get(expr, '')}, big expressive almond-shaped eyes with large dark brown irises and white catchlights, "
             f"heavy dark upper eyelash line, thick angular eyebrows, defined nose and lips, plain flat teal background, " + STYLE)]
    negs = [None]
    for i, k in enumerate(("hand0", "hand1")):
        arm = _arm_of(arms, i) if arms is not None else None
        if arm in HAND_WORDS:
            jobs.append((k, 2.3, 110, 384, 0.45, f"close-up of {HAND_WORDS[arm]}, {skin}, clearly drawn fingers and knuckles, "
                                                  f"sleeve of the costume at the wrist, plain flat teal background, " + STYLE)); negs.append(NEG + HAND_NEG)
        else:
            jobs.append((k, 2.3, 110, 384, 0.45, f"close-up of one {skin} hand with five clearly separated fingers, knuckles and fingernails, "
                                                  f"sleeve of the costume at the wrist, plain flat teal background, " + STYLE)); negs.append(None)
    for j, (k, grow, mins, size, st, pr) in enumerate(jobs):
        if k not in pm: continue
        b = _box(pm[k], grow, mins, H_, W_)
        if b is None: continue
        x0, y0, sd = b; crop = im[y0:y0 + sd, x0:x0 + sd]
        new = _img2img(crop, pr, size, st, seed * 7 + j, negs[j])
        yy, xx = np.mgrid[0:sd, 0:sd].astype(np.float32) / max(1, sd - 1)
        fe = np.clip(np.minimum(np.minimum(xx, 1 - xx), np.minimum(yy, 1 - yy)) / 0.16, 0, 1)[..., None]
        im[y0:y0 + sd, x0:x0 + sd] = crop * (1 - fe) + new * fe
    return im


def finish(im, alpha, light=(-0.6, -0.5), seed=0):
    """Painterly finish seen in the reference: richer warm colour, a crisp warm rim on the lit edge, light gouache grain."""
    hsv = cv2.cvtColor((np.clip(im, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.14 + 4, 0, 255); im = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32) / 255
    a = cv2.GaussianBlur(alpha.astype(np.float32), (0, 0), 2.0)
    gx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=5); gy = cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=5)
    lx, ly = light; ln = (lx * lx + ly * ly) ** 0.5
    facing = np.clip(-(gx * lx + gy * ly) / (ln * (np.hypot(gx, gy) + 1e-4)), 0, 1)      # edge normal points toward the light
    band = np.clip(alpha - cv2.erode(alpha, np.ones((7, 7), np.uint8)), 0, 1) * (alpha > 0.5)
    rim = cv2.GaussianBlur(band * (facing > 0.35) * facing, (0, 0), 0.8)[..., None]
    im = im * (1 - rim * 0.7) + np.array([1.0, 0.88, 0.66], np.float32) * rim * 0.7
    rng = np.random.default_rng(seed); n = cv2.GaussianBlur(rng.standard_normal(alpha.shape).astype(np.float32), (0, 0), 1.2)
    im = np.clip(im * (1 + 0.05 * n[..., None]), 0, 1)
    return im


def paint(name, height, pose="stand", view="3q", arms="down", seed=0, expr="neutral", strength=0.6, steps=8, bow=0.0, stride=0.0,
          extra="", light=(-0.6, -0.5)):
    """Painted RGBA figure of a cast member, feet on the bottom edge, about `height` px tall."""
    c = CAST[name]; os.makedirs(CACHE, exist_ok=True)
    _al = list(arms) if isinstance(arms, (list, tuple)) else [arms]
    _ver = "sk2h3" if any(a_ in HAND_V3 for a_ in _al) else "sk2"
    key = hashlib.md5(repr((_ver, name, c["who"], sorted(c["dress"].items()), pose, view, arms, seed, expr, strength, steps, bow, stride, extra)).encode()).hexdigest()[:16]
    fn = os.path.join(CACHE, "sk_" + key + ".png")
    if not os.path.exists(fn) and os.environ.get("KRZ_STUB"):
        return bodies.figure(int(height), pose=pose, view=view, arms=arms, seed=seed, light=light, bow=bow, stride=stride, expr=expr, dress=c["dress"], hair="short")
    if not os.path.exists(fn):
        g, gm = bodies.figure(940 if pose == "stand" else 640, pose=pose, view=view, arms=arms, seed=seed, light=light, bow=bow, stride=stride,
                              expr=expr, dress=c["dress"], hair="short", parts=True)
        hh, ww = g.shape[:2]; Hc = 1024; Wc = int(np.ceil(max(ww * 1.4, 640) / 64) * 64) if pose == "stand" else 896
        if hh > Hc - 40: s_ = (Hc - 40) / hh; g = cv2.resize(g, (int(ww * s_), int(hh * s_)), interpolation=cv2.INTER_AREA); hh, ww = g.shape[:2]
        if ww > Wc - 40: s_ = (Wc - 40) / ww; g = cv2.resize(g, (int(ww * s_), int(hh * s_)), interpolation=cv2.INTER_AREA); hh, ww = g.shape[:2]
        gm = {k_: cv2.resize(v_, (ww, hh), interpolation=cv2.INTER_AREA) for k_, v_ in gm.items()}
        can = np.ones((Hc, Wc, 3), np.float32) * BG; x0 = (Wc - ww) // 2; y0 = Hc - hh - 24
        a = g[..., 3:4]; can[y0:y0 + hh, x0:x0 + ww] = can[y0:y0 + hh, x0:x0 + ww] * (1 - a) + g[..., :3] * a
        sil = np.zeros((Hc, Wc), np.float32); sil[y0:y0 + hh, x0:x0 + ww] = g[..., 3]
        pm = {}
        for k_, v_ in gm.items(): z_ = np.zeros((Hc, Wc), np.float32); z_[y0:y0 + hh, x0:x0 + ww] = v_; pm[k_] = z_
        v = {"back": "seen from behind", "front": "front view", "3q": "three-quarter view", "3qr": "three-quarter view", "side": "side view"}[view]
        p = {"seat": "sitting", "stand": "standing", "kneel": "kneeling"}[pose]
        a_ = paintchar.ARM_WORDS.get(arms if isinstance(arms, str) else (arms[1] if arms[1] != "down" else arms[0]), "")
        prompt = f"full body {c['who']}{extra}, {p}{a_}, {v}, plain flat teal background, " + STYLE
        raw = fn.replace("sk_", "skraw_").replace(".png", ".jpg")
        if os.path.exists(raw):                                  # re-cut an existing painting without repainting
            im = cv2.cvtColor(cv2.imread(raw), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
        else:
            import torch
            from PIL import Image
            out = paintchar.pipe()(prompt, image=Image.fromarray((can * 255).astype(np.uint8)), negative_prompt=NEG, strength=strength,
                                   num_inference_steps=steps, guidance_scale=2.0, generator=torch.manual_seed(5000 + seed)).images[0]
            im = np.asarray(out, np.float32) / 255
            im = detail(im, pm, c, expr, seed, arms)
            cv2.imwrite(raw, cv2.cvtColor((im * 255).astype(np.uint8), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 97])
        alpha, bg = _cutout(im, sil)
        alpha = cv2.GaussianBlur(cv2.erode((alpha > 0.5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))).astype(np.float32), (0, 0), 0.8)  # sit inside the painted outline
        spill = np.clip((im[..., 1] + im[..., 2]) / 2 - im[..., 0] - 0.12, 0, 1)[..., None] * (1 - cv2.erode(alpha, np.ones((5, 5), np.uint8)))[..., None]
        im = np.clip(im - spill * (bg - bg.mean()), 0, 1)
        ow = 2; ring = np.clip(alpha - cv2.erode(alpha, np.ones((2 * ow + 1, 2 * ow + 1), np.uint8)), 0, 1)
        im = im * (1 - ring[..., None] * 0.85) + np.array([0.20, 0.11, 0.06], np.float32) * ring[..., None] * 0.85
        im = finish(im, alpha, light, seed)
        ys, xs = np.nonzero(alpha > 0.05)
        rgba = np.dstack([im, alpha])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        cv2.imwrite(fn, cv2.cvtColor((np.clip(rgba, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGBA2BGRA))
    rgba = cv2.cvtColor(cv2.imread(fn, cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
    s = height / rgba.shape[0]
    return cv2.resize(rgba, (max(1, int(rgba.shape[1] * s)), int(height)), interpolation=cv2.INTER_AREA)


