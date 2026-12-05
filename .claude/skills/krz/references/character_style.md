# KRZ character style (second, native-size study)

The evidence crops are native-resolution grabs from the reference:
- `reference_analysis/evidence/charstudy_A.jpg`: clip 14 L500, 13 L470, 18 L360
- `reference_analysis/evidence/charstudy_B.jpg`: 19 L250, 20 L130, 24 L660
- `reference_analysis/evidence/charstudy_C.jpg`: 17 L060, 16 L520

The first pilot missed this. The characters are **not** soft-shaded paintings: they are drawn like a modern 2D TV-animation design and dropped into painterly backgrounds. Keep the backgrounds loose and painterly, and the characters crisp and graphic.

## Rendering recipe (applies to every character)

| Element | Reference look | Implementation (`production/pilot/toon.py`) |
|---|---|---|
| Fill | Flat local colour; a very light brush grain inside the fill | `Layer.fill` + `finish()` grain ≈ 3–4 % |
| Shadow | **One hard-edged cel shadow** in a warmer, more saturated dark (skin: red-brown), with a slightly brushed edge. Placed by form: far side of the face, under the brow, nose side plane, under the nose, under the lower lip, under the chin onto the neck | `cel_shadow()` (shape minus itself shifted toward the light) + hand-drawn `extra_shadow` shapes |
| Highlight | Small hard light shapes on the lit edge (forehead, cheekbone, shoulders, hair band) | `part(..., hi=..., hi_depth=6–14)` |
| Outline | Thin **coloured** line (dark warm brown on skin, dark of the local colour on clothes), never pure black; ~2–3 px at 1080p | `outline()` with `line=` set to the darker local colour |
| Rim light | Crisp 3–5 px rim on the edge facing the key light: warm cream by daylight/fire, cool blue by moonlight. Foreground heads in crowds get cream rims (C) | `Layer.rim(light, width, colour)` |
| Feature lines | Tapered lines: nostril, mouth, crease, a few age lines | `stroke()` / `Layer.line` |

## Faces

- **Eyes:** almond opening, **heavy dark upper lash line that flicks out at the outer corner**, a large dark-brown iris filling most of the opening, a dark pupil, one white catchlight upper-left (plus an optional tiny second one), a hard lid shadow across the top of the eyeball, a thin crease above, and a partial thin lower lid. In 3/4 view the far eye is smaller and tucked against the nose bridge.
- **Blink:** the lid (in the skin colour sampled just above the eye) drops to the lower lid. When closed, only the lash arc remains (a downward curve).
- **Brows:** thick, angular, tapered. They carry most of the expression (stern in clip 14, warm in clip 20).
- **Nose:** prominent and angular in profile/3/4: a silhouette edge, a cel shadow on the side plane, a short nostril line.
- **Mouth:** one line with a tapered end; lip colour as a small soft-edged shape; a hard shadow under the lower lip. Big grins show the teeth as one flat white shape (17 officer, 18 TOREA).
- **Age:** a few thin lines only (crow's feet, nasolabial, one or two forehead lines). Grey/white hair and brows.
- **Skin palette (as estimated):** warm brown base, red-brown cel shadow, peach highlight. Lit by fire, everything shifts orange; the cool side picks up a blue rim.

## Hair, costume, bodies

- **Hair** is a few big masses with an outline, a cel shadow, a hard highlight band, and 4–8 strand lines that follow the flow toward the tie/bun or the ends.
- **Costume** is drawn as flat shapes with simple fold lines, kept graphic: feather capes as rows of white petals, flax kilts as vertical strokes, uniform buttons and braid as small flat accents, ruffs as scalloped shapes.
- **Bodies:** heroic adults have broad shoulders, defined pecs/arms and large hands (13 TOREA, 18). Women have softer shapes. Children have big heads, round faces and stubby limbs (24 child).
- **Back views and foreground crowd heads:** a dark silhouette mass with one cel shadow plus a cream/warm rim. Detail stays low so the focal character reads.

## Pilot implementation

`production/pilot/characters_v2.py` builds three original characters with this recipe:
- **Elder Maren** (3/4 close-up, lantern hand, eye rig with blinks and gaze)
- **Mother** (back view, cliff)
- **Child** (back view, cliff)

They replace the soft-shaded v1 (`characters.py`, kept for comparison).

## Face research (online) → construction rules

The research combined general face-construction and cel-shading guides, cross-checked against the reference crops above. I could not find the reference video's studio or credits online, so the reference-specific findings come only from the frames.

Sources:
- [Loomis 3/4 method, rapidfireart](https://rapidfireart.com/2024/05/)
- [3/4 face walkthrough, easydrawingguides](https://easydrawingguides.com/how-to-draw-a-face-from-3-4-view/)
- [Manga 3/4 construction, howtodrawmanga](https://www.howtodrawmanga.com/pages/cloud-tutorial-pt2)
- [Model sheets for character designers, Clip Studio](https://www.clipstudio.net/how-to-draw/archives/164740)
- [Drawing faces at different angles, Clip Studio](https://tips.clip-studio.com/en-us/articles/7494)
- [Face proportions, posemy.art](https://posemy.art/blog/face-proportions-guide/)
- [Face anatomy basics, Envato Tuts+](https://design.tutsplus.com/tutorials/human-anatomy-fundamentals-basics-of-the-face--cms-20417)
- [Shading a face in different lighting, animeoutline](https://www.animeoutline.com/how-to-shade-an-anime-face-in-different-lighting/)
- [Cel-shading tips, graphixly](https://graphixly.com/blogs/news/tips-for-cel-shading)
- [Shadow shape and form, webcomics.com](https://www.webcomics.com/articles/art/the-danger-of-shading-on-the-edge-2/)
- [Face shadow maps for toon rendering, Anime Shading Plus](https://erichu33.github.io/ASPDocs/en/articles/character-rendering-example-cel-shading.html)

**Construction**
- Build the head from a cranium ball plus a jaw/face mass (Loomis).
- Hairline, brow, nose base and chin split the face into equal thirds.
- The eyes sit on the head's vertical middle, one eye-width apart.
- The nose is about one eye wide, with the nose wings under the inner eye corners.
- The mouth sits a third of the way from the nose base to the chin.

**3/4 view**
- The far side compresses: the far eye is narrower, and its iris turns into an oval.
- Features wrap around the curve of the head. In profile, the nose, lips and chin break the silhouette.

**Cel-shadow placement** (from the shading guides, confirmed in clips 14, 18 and 19)
- These areas are almost always in shadow:
  - above the eyes (the eye socket under the brow)
  - under the nose
  - the upper lip
  - under the lower lip
  - under the chin onto the neck
  - the far plane of the face
- The shadow covers about 30–70 % of the form; outside that range the light reads as too bright or too dim.
- Add a bounce light on the cheekbone of the shadow side, and a small shadow under the upper lid.
- Lighting setups:
  - **Fire or lantern below:** inverts the pattern, so the forehead and brows go dark and the chin and nose underside light up.
  - **Side light:** splits the face almost evenly.

**Expressions** (the brows and lids do most of the work)

| Expression | Brows | Eyes | Mouth |
|---|---|---|---|
| Stern | inner ends drop | lids lower a little | corners down |
| Sad | inner ends rise, outer ends drop | lids heavy; tear bead in the inner corner | corners down |
| Smile / grin | rise slightly | lower lid squints up (cheeks push) | corners up; open grin shows one flat white tooth shape |
| Surprise | lift | lids open wide | small "O" |

**Implementation:** `production/pilot/faces.py` turns these rules into a parametric builder:
- **Head:** a signed-distance head with jaw, chin, nose, cheek, brow, lip, ear and neck primitives, plus hair masses (bun, topknot, long, curly) and short or full beards. It is ray-marched at any yaw or pitch, which keeps every angle on model.
- **Shading:** normal-based cel shadow (brushed edge), ambient-occlusion second tone, hard highlights, crisp rim, and coloured silhouette and overlap lines.
- **Features:** 2D reference-style features (lash-flick eyes, angular brows, mouth with expressions, age lines) are drawn at surface-snapped 3D anchors, and the nose hides them where it should.

`production/pilot/face_sheet.py` renders the model sheet `production/output/KRZ_character_faces_sheet.jpg`:
- an original cast at 3/4
- a 5-view turnaround (front, 3/4, profile, reverse 3/4, blink)
- five expressions
- five lighting setups (daylight, firelight, moonlight, lantern from below, storm)

Every portrait sits on a watercolour paper vignette like the clips' montages. Use it to design new characters: set the `faces.Head(...)` parameters, then call `render_face(head, yaw, expr, light, rim, ...)`.

## Eyes must follow the head turn (fix after user review)

Never draw two front-facing almond eyes on a head turned beyond about 3/4. The silhouette and the eyes must agree:

| Head turn | Silhouette | Near eye | Far eye |
|---|---|---|---|
| Front | symmetric | full almond | full almond, mirrored |
| 3/4 (~30°) | nose inside or just touching the cheek line | full almond | compressed (~50–70 % width), iris an oval, tucked against the nose bridge, lash flick still at its outer corner |
| ~60–70° | nose breaks the cheek line | full, slightly compressed | a sliver or hidden behind the bridge |
| Profile (90°) | nose, lips and chin form the silhouette | **one** eye in side view: a wedge closed at the outer corner, open toward the nose, cornea bulge at the front, iris a narrow oval at the front, lash flick toward the back | hidden |

`faces.eye_geo` does this automatically:
- It builds each eye between the projected 3D inner and outer corners.
- It morphs from almond to side-view wedge as the eye's facing drops.
- It places the iris by projecting the cornea point.
- It hides an eye that faces away or sits behind the nose.

Elder Maren's close-up in the pilot was re-posed as a true 3/4 view using this method; the earlier profile silhouette had two frontal eyes, which is wrong.

## Second user review: characters at every scale, scenes in a forward-moving series

The user reviewed the Moriori part-1 v1 output and rejected two things:
1. **Puppet characters.** Code-built figures (cone crowds, boxy cloaks, SDF heads) read as puppets.
2. **White/cream paper backgrounds.** They want none at all.

Re-checking the clips at native size (`study2` crowd, small-figure and mid-shot sheets) confirms:
- **Everyone is an illustrated person, at every scale.** Even 40-px figures in a rowboat or a far crowd have real anatomy, poses, faces, costume folds and painted texture (clips 01, 08, 09, 13, 16–17). Distant people are simplified, but they are never shapes or silhouettes, except where silhouettes are a deliberate symbolic device.
- **One illustration style for everyone:** coloured line, warm saturated gouache-like fills, brush texture, cel-ish shadow, expressive faces. A crowd is many individually drawn people in the same style as the hero.
- **Scenes come as a series that keeps moving forward.** Each scene is a full painted world. The next one forms over it (painting in from far to near, or blooming through mist or ink) while the camera keeps travelling. There is no blank page between ideas. (The pack does contain cream-paper montages, e.g. clips 05–06 and 20, but this user does not want them: use full-bleed painted scenes only.)

### Implementation that meets this (production/moriori_v2)

- **Plates:** painted illustration plates come from a local SDXL-Turbo (CPU bf16 with AMX, 4 steps, cfg 1.5, negative prompt), about 40–60 s per 1344×768 or 1792×768 plate (`plates.py`). Prompts are original: there are no artist or studio names, and every prompt fits in 77 CLIP tokens.
- **Prompt rules learned:**
  - Negation inside the prompt ("no palm trees") *adds* the object, so describe what you want instead ("treeless tussock grassland"). Put unwanted things in the negative prompt, which only takes effect with cfg > 1.
  - "Cloak" tends to produce monk-like robes. "Bare-chested, flax kilt, fur cape over the shoulders" gives the right silhouette.
  - Wide frames duplicate a single large subject (two heads). Generate close single-subject shots at 1152×768 and scale them to cover the frame.
- **Animation:** `anim.py` gives each plate a depth map (Depth-Anything-V2-Small). The camera always moves forward (push plus pan) with depth parallax. Each new scene forms over the moving previous one (`form()`: far to near, with a wet edge).
- **Overlays:** labels, titles, eyes, mist, embers and rain are drawn on top in krz style.
- **Disclosure:** generated imagery should be disclosed where platforms require it. Cultural details (clothing, setting) still need checking against Moriori sources.

## Full-source study (the user's Drive copy of the original, 25,182 frames)

I reviewed the whole video at 1 fps (18 one-minute contact sheets) and checked characters at native size: `reference_analysis/evidence/full_chars_a.jpg` and `full_chars_b.jpg`, at source 175, 178.5, 622, 640, 646, 668, 672, 690, 20, 445, 465 and 955 s.

**The character style is a modern 2D storybook / TV-animation illustration, not a rigged puppet or a 3D head:**
- **Line:** thin, slightly broken dark brown (not black) outlines on the silhouette and main folds. Interior detail is drawn with colour, not line.
- **Colour:** warm, saturated, flat local colours (copper-brown skin, green flax, cream or white feather capes, red or black kilts). Painted texture (gouache or dry-brush) shows inside the fills.
- **Shading:** one hard cel shadow in a warmer, deeper hue (skin goes red-brown), placed by form (under the brow, nose side, under the chin, the far side of the torso), plus a soft bounce colour. Highlights are small and painted. A strong rim light picks out the silhouette (fire-orange, sky-cyan or sunset-gold, by scene).
- **Anatomy:** stylised but believable. Heroic adults are broad-shouldered with big chests, arms and hands and a slight V-taper; heads are about 1/7 of the body. Children have big heads, huge round eyes and round cheeks. Elders are sinewy, with grey hair.
- **Faces:** big expressive eyes (large dark iris, white catchlight, heavy upper lash line), thick angular brows, a strong nose, a wide mouth that can open into a full grin or shout, and teeth drawn as one white shape. Acting is broad and readable: shock, grin, sneer, grief, a tear.
- **Hair:** chunky dark masses with a few strand lines: topknots, long hair tied back, curly children's hair.
- **Costume and props:** flax kilts in strands, feather cloaks with white fringes, bone or greenstone pendants, carved clubs and staffs, muskets and axes. Moko and tattoo patterns appear on some invaders (as depicted); Moriori are shown without moko.
- **Scales:** at a distance, figures keep this same drawing style with less detail. Background crowds can drop to simplified figures, or to a deep-tone silhouette band with rim light as a deliberate graphic device (clip 07; 619–633 s).
- **Watercolour vignette register:** in the paper montages (e.g. 640–660 s), characters switch to loose ink line plus watercolour on cream. Same designs, lighter rendering.
- **Animation:** mostly held drawings with camera moves, pose swaps, blinks and mouth changes. Characters are drawn per shot (no rig look).

The video also contains:
- a sponsor segment (an owl mascot plus mattress ads, about 189–240 s)
- presenter and owl inserts
- a behind-the-scenes section at the end

These are not story style and are excluded from the style rules.

**Implication for production:**
- Code-built bodies (`bodies.py`) and SDF heads do not reach this look.
- The closest automated match is to paint each character per shot (`paintchar.paint` / `repaint`) and keep identity through one painted base plus small state variants.
- The best route is still hand-drawn character art (or approved commissioned assets) composited into the krz scenes.

## Third user review (Sankara part 2): eyes, hands, painterly finish, whole props

The user flagged dot eyes, mushy hands, a too-flat look, and props that "don't fully appear" (an air conditioner and a cork board showed as pale ghosts). Fixes now in the pipeline:

- **Guide hands** (`pilot/bodies.py`, `KRZ_HANDS=2`, the default): each hand is a palm, four slightly spread fingers and a thumb, about 1.3× the old size (the reference draws big hands). Hanging hands face the thigh with the thumb forward; other poses show the palm or back of the hand. A raised arm extends the guide canvas upward so the hand is no longer clipped. `figure(..., parts=True)` also returns head/hand masks.
- **Detail pass** (`sankara/cast.py: detail()`): after the full-body img2img, the face is repainted at 512 px and each hand at 384 px, as img2img crops (strength ≈ 0.42–0.45), then feathered back. The face prompt asks for big almond eyes, a large dark iris, a catchlight and a heavy upper lash line.
- **Finish** (`cast.finish()`): +14 % saturation, a crisp cream rim on the edges facing the key light, and 5 % gouache grain. The matte is pulled 2 px inside the painted outline, so no backdrop sliver shows as a pale halo.
- **Props** (`sankara/p2lib.py: prop_whole()`): text prompts such as "small, wide margins" do not stop SDXL-Turbo painting frame-filling close-ups, and the old fix (a ragged oval vignette plus a "pale pixels touching the border" kill) clipped rectangular objects and erased pale ones. Instead, paint img2img (strength 0.82) over a grey canvas with a soft placeholder in the central 70 %. The object then stays whole with a grey margin and is cut by a border flood.
- **What did not work:**
  - A flat teal backdrop for props: SDXL leaks teal into the object (a teal cork board, a teal AC grille).
  - Remote-code segmentation models: blocked in this environment.
