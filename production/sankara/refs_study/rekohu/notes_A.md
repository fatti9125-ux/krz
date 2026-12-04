# Rekohu scene-build study, batch A (S01, S02, S05, S07, S08, S10, S11, S16)

Beat table: `progression_A.csv` (56 rows). Evidence PNGs (native 854x480, some native crops): `evidence/<clip>_<local t>.png`.

## Method and evidence limits

- **What was decoded.** All 8 S clips were decoded in full: 6,911 frames at 24 fps, 854x480. Per-frame `frame_metrics` (global/region MAD, histogram diff, luma), `band_motion` (phase correlation of the top, middle and bottom thirds) and `audio_cues` (RMS/flux envelope) were run on every frame. I looked at contact sheets at 1-2 fps for all clips and at 4-24 fps around each reveal. I also measured hue-mask pixel counts (title, tab and pin timing) and tracked patches by phase correlation for parallax.
- **D clips are overlaps.** Thumbnail MAE against the S clip at the same offset:
  - D05 = S07 (MAE 0.0)
  - D02 = S02 0-12 s (0.47)
  - D03 = S02 19.875-33.875 s (0.50)
  - D06 = S08 0-10 s (0.74)
  - D07 = S16 0-11 s (0.64)
  - D01 ≈ S01 at about +1 frame (4.07; a different encode)

  I used them only as confirmation. They add no story time.
- **Cross-check with the earlier study.** The earlier study (`reference_analysis/sections/02_analysis.md`) puts the 1835 tab at partial L084 and full L090 and the title at partial L528 and readable L540. This matches my S01 28.29→28.67 s and S02 0.71→1.29 s to within about 2 frames.
- **Audio.** I did not listen to any audio. The audio column records only flux-onset times from the envelope, and every sound identity is unverified. Onsets coincide with some reveals:
  - S10 title "TO" at 28.875 s, the strongest onset in the clip (z 14.3)
  - S11 particle transition at 3.33-3.67 s (z ~10)
  - S01 1835 tab at 28.125 s
  - S07 label at 13.29 s, about 0.25 s after write-on starts

  Others do not: S02 has no onset during its title write-on, and S08's title starts at 5.83 s with no onset nearby. So no sound-per-reveal rule can be claimed.
- **Resolution limits.** At 480p, blinks were resolvable only on S05 (the owl) and S11 (Matoro close-up). They are not resolvable on small full-body figures. Finger poses on small figures are approximate.
- **Not determined.** I cannot tell from the frames whether the paint-reveal masks, cross-dissolves or occluders are mattes, opacity or animated strokes. Every implementation note below is labelled INFERRED.

## Progression chains (observed)

**S01 (source 0:00-0:46)**
Complete painted coast at frame 0 (carved tree foreground, pointing man, ships, swimmers) → slow truck right (1.5 px/f) → accelerating truck (6.1 px/f) carries the pointer out left and reveals swimmers hauling ashore → shore rescue tableau (near-hold) → fast truck (11.6 px/f) past a foreground observer's head → warrior group tableau, drifting to a ~4 s near-hold → **fade to black 0.71 s** (27.0-27.7) → black → separate night-sea vignettes bloom from black with textured edges, and the magenta **1835 tab unfolds centre-out in 9 frames** → terrified face plus red blood bloom → vignettes merge into a full dark-sea plate → tab folds out (~34.5 s) → diagonal top-down move from sea to orange sand → warriors dragging a figure, with red smears.

**S02 (0:46-1:48)**
White paper with a watercolour cyan sky patch, sun and islands already present → **"LAND OF THE MISTY SUN" written on in ~0.6 s** (f17-31), with drips still lengthening until 2.75 s → slow tilt down (0.2 px/f), then faster (3.45 px/f = 17% H/s); the title rises out the top → sailboat appears bottom right and is tracked by a fast pan (8.2 px/f = 23% W/s) → New Zealand revealed by the pan → **yellow "NEW ZEALAND" tab unfolds in 0.5 s** and rides with the map → slow drift (0.45→0.13 px/f) → camera rests → **"REKOHU" pin-label drops in ~0.3 s** → circular **magnifier inset scales up in 0.46 s** → 2 s hold → map cross-dissolves (~3.1 s) into the carved-tree landscape while the inset survives, then **shrinks to a point in 8 frames** → 3 s landscape hold → pan right (4.2 px/f) with sky held and the tree foreground faster → man and children revealed by the pan; the rainbow arc grows (52.2→53.5 s) → pan eases to rest, 3.7 s hold.

**S05 (4:06-4:41)**
Owl-shaped cloud with glowing eyes, **blinking twice** (1.00 s and 2.92 s, ~8 frames each) → tilt down (4.2 px/f = 21% H/s); the owl exits the top and HMS Chatham is revealed → **"HMS CHATHAM" tab unfolds in 4 frames** (7.33-7.46 s), holds ~3 s, then **scales down and vanishes** (10.3-11.9 s) → diagonal pan/tilt reveals the rowboat of officers (red-coat waving) and a Moriori man on the shore → back-view foreground islanders rise in from below with strong parallax → near-static hold: the officer swings an oar with a tied bundle down to the shore man (27.0-28.3 s), then holds ~7 s.

**S07 (5:16-5:31), the desk-map sequence**
Top-down desk with the Britain/Ireland paper map; a blue-sleeved hand carrying a model ship exits left (≤0.5 s) → the Australia paper **slides in from the right** (1.0-2.5 s) and overlaps the Britain sheet → red pins pop in (4.5 s, 4.9 s) → the truck accelerates to 8.0 px/f (22.6% W/s) over parchment sheets of seal and whale studies → Chatham map paper with an **empty yellow banner already printed** → the blue hand enters bottom right, **places the model ship on the map** and leaves (11.5-12.5 s) → **"THE CHATHAM ISLANDS" written centre-out into the banner in 12 frames** (13.04-13.54 s) → camera eases to rest at 14.5 s.

One single continuous truck carries the whole sequence. All three bands move at the same speed, so the desk is one flat plane with no parallax.

**S08 (5:31-6:06)**
Rear-view rider seated on a board over turquoise sea and a pink sky → truck right plus tilt; sun and breaking wave with a second rider are revealed → **"MĀORI ON THE MOVE" written centre-out** ('O' at 5.83 s → full at 7.33 s, 1.5 s). The title is in world space and leaves left with the pan → **four successive pans through black/dark-red foreground foliage** (peaks 8.8, 12.1, 9.9 and 11.0 px/f), each replacing the world:
1. beach with a fish-holding woman and a pointing man looking at the ship
2. trade-goods still life (muskets, food, pig, timber) in a white vignette
3. moonlit exchange between two men
4. burning village with silhouettes

There are no cuts.

**S10 (6:55-7:27)**
Man with a net in a canoe; the composition holds ~1 s → truck right reveals:
1. an albatross that flies in from top right
2. nesting birds on the mound
3. a man with his hand on a carved tree and a child peeking
4. a large chest-up foreground figure

**"TOREA" tab unfolds in 0.5 s** → fast pan (9.2 px/f) to a family on a headland watching a red-sail canoe → **"1832" tab unfolds centre-out in about 5 frames**, rides with the pan, then folds out at 24.0-24.4 s → 2 s hold → storm cloud darkens the sky (luma 169→112, ~3.5 s) → **"TO FIGHT OR NOT TO FIGHT" written word by word** (TO 28.88 / FIGHT 29.13 / OR NOT TO 29.63 / FIGHT 30.13; full at 30.25 s) → 1.7 s hold.

**S11 (7:27-7:53)**
Double-sail canoe establishing shot with a slow tilt (3.7 s) → **particle transition**: the canoe breaks into brown paint flecks while Matoro's close-up assembles torso first, then head (3.75→4.92 s) → **"MATORO" tab, 4-frame unfold**, held 4.8 s → **21.6 s held close-up**. Only the eyes animate: blinks every ~72 frames (3.0 s) and 1-frame eye darts.

**S16 (10:35-11:07)**
Blank ochre watercolour paper → hero warrior **painted in from the waist outward in ~0.9 s** → 1.5 s hold → companions bloom behind him from a speck (2.6-4.3 s) → bush, palms and birds brushed in (4.3-5.6 s) → pan starts, and a contrasting red vignette paints in on the right: red splashes → weapon crowd → tattooed elder → spreading purple smoke (6.4-10 s) → fast pan (12.7 px/f = 35.6% W/s) to fire washes → dark ink blooms reveal a battle (14.6-16.1 s) → pan to the blood-marked carved tree and a speared body → white bloom paints in a man with raised hands (23.6-24.4 s) → a purple ink mass paints in the red spear warrior (24.4-25.6 s) → red slash, then grip and blood splatter (26.6-30 s) → **red-to-orange paint flood** over ~70% of the frame (30.3-31.1 s).

## Measured style rules (OBSERVED, with citations)

### Build and timing

1. **No hard cuts.** None appear in any of the 8 clips (283 s; the MAD-spike detector found 0 candidates). Every change of place is one of:
   - a pan or truck through continuous painted world (S01, S02, S07, S10)
   - a foreground-occluder wipe (S08 ×4)
   - a paint or ink bloom (S01 27.9 s; S16 14.6, 23.6, 24.4, 30.3 s)
   - a fade to black (S01 27.0-27.7 s, 0.71 s)
   - a long cross-dissolve (S02 31.2-34.4 s, ~3.1 s)
   - a particle transition (S11 3.75-4.92 s, ~1.2 s)
2. **Most new information arrives by camera reframe across one large pre-built painting.** That is 21 of the 56 rows: S01 B2-B5, S02 B2-B4, S07 B4-B5, S10 B2-B5 and others. Tabs, pins, titles and inserts are the only things animated "on" in place.
3. **Beat lengths.** The median continuous beat is 4.6 s (IQR 3.1-7.0 s, range 1.0-21.6 s). Holds usually come at the end of a beat, where the camera eases to rest:
   - S02 hold 58.5-62.2 s (3.7 s)
   - S01 near-hold 23-27 s (~4 s)
   - S10 holds 22-24 s (2 s)
   - S05 hold after the gift is extended (~7 s)
   - S11 acting close-up hold (21.6 s)
4. **Camera speeds** are always eased (in and out, with no linear starts):
   - slow drifts 0.2-1.5 px/f (0.6-4% W/s): S02 19.5-27.5 s, S05 23-35 s
   - travel 4-8 px/f (11-23% W/s): S02 14 s, S07 7.5 s, S08 14 s, S10 7 s
   - fast transitional pans 9-12.7 px/f (26-36% W/s): S01 17.5 s, S08 22.5 s, S10 18 s, S16 11.5 s
   - tilts of 3.5-4.2 px/f (17-21% H/s): S02 9.5 s, S05 3-6 s
5. **Title write-on** uses large drippy brush lettering, written in about 0.6-1.5 s. It is placed in the sky region and stays in world space, so it leaves with the camera:
   - S02: 0.6 s; letters appear across the whole word, then drips extend for another 1.5 s
   - S08: 1.5 s, centre-out from the middle letters
   - S10: 1.4 s, word by word at ~0.25-0.5 s per word, with the colour shifting orange→red on the final word

   S02 exits through the top with the tilt (6-10.5 s). S08 exits left with the pan (10-12.5 s).
6. **Name and date tabs** are a ribbon with swallowtail ends and dark hand lettering. They unfold centre-out in 4-12 frames, usually with no overshoot visible:
   - 1835: 9 frames (S01 28.29-28.67 s)
   - 1832: ~5 frames (S10 19.42-19.63 s)
   - HMS CHATHAM: 4 frames (S05 7.33-7.46 s)
   - MATORO: 4 frames (S11 4.58-4.75 s)
   - TOREA: 0.5 s (S10 12.0-12.5 s)
   - NEW ZEALAND: 0.5 s (S02 16.5-17.0 s)

   Colour code: magenta for dates, ships, people and places (1835, 1832, HMS CHATHAM, MATORO, REKOHU); yellow or orange for geography and names on maps (NEW ZEALAND, THE CHATHAM ISLANDS, TOREA).

   They hold 3-5 s: MATORO 4.8 s, HMS CHATHAM ~3 s, 1832 ~4.4 s, 1835 ~6 s. They exit by folding or scaling down: 1832 at 24.0-24.4 s, 1835 at ~34.5 s, and HMS CHATHAM shrinks over 10.3-11.9 s.

   Tabs placed on landscapes are attached to the world and drift with the pan (S10 1832 moves from x0.45 to x0.12). The MATORO tab sits on a static shot.
7. **Map labels can pre-exist empty and then be written.** In S07 the yellow banner is visible from 9.0 s, and its text is written centre-out over 13.04-13.54 s.

### Maps

8. **Maps are of two kinds, both hand-painted:**
   - **Paper objects on a desk** (S07): grid-ruled pale-blue sheets with flat brown land, torn edges and overlapping sheets. There are physical props: ink bottle, red pins with stems, a model ship placed by a gloved hand, and seal studies on parchment.
   - **A painted ocean world** (S02): the islands sit in a watercolour sea with clouds. The NZ tab is a ribbon. REKOHU is a pin-label with a stem, plus a circular magnifier inset with a pale rim, which scales in 0.46 s and later shrinks to a point in 8 frames.

   No satellite or photographic imagery appears.

### Depth and parallax

9. **Parallax is mild and used selectively** (FG:BG speed ratios):
   - S01 5-7.5 s: ~1.7:1 (tree foreground 273 px vs horizon 160 px)
   - S01 at 2 s: mid band ~3:1 against sky
   - S02 43-47 s: tree band ~1.3×
   - S02 48-50.5 s: sky held at ~0 px/f while the ground moves 4.2 px/f
   - S05 16-23 s: ~2.4:1 (back-view foreground figures against the boat)
   - S08 18-21 s: ~1.15:1
   - S10 2-8 s: ~1.16:1

   Desk and map shots are single-plane (S07 and S02 11-28 s: all bands equal).
10. **Foreground framing is a recurring device:**
    - dark silhouette foliage (black plus dark red) frames the left and top edges (S08)
    - back-of-head observers sit in the bottom-right corner (S01 16.5-27 s, S05 18-35 s)
    - carved tree trunks sit at the left edge (S01, S02 35-46 s)

    Occlusion order is consistently: foreground silhouette > acting figures > props/boats > sea > sky.

### Characters

11. **Two rendering modes:**
    - **Cel mode** (S01, S05, S08, S10, S11): thin dark-brown, not black, contours. Flat skin fill with one hard-edged darker reddish-brown shadow plane and warm lighter highlights. Moko and tattoo linework in the shadow colour. Eyes have a white sclera, dark iris and heavy dark brow strokes. See `S11_6.000_facecrop.png` and `S08_18.000_charcrop.png`.
    - **Watercolour-ink mode** (S16): sketchy dark ink contour with transparent washes, white paper showing through, and bleeding edges.
12. **Acting is limited but punctual:**
    - In the S11 close-up, blinks fall every 72 frames (f159, 234, 306, 378, 450, 522, 594). Each is ~6 frames: half, then closed ×3, then half, then open. Eye darts switch in 1 frame with no in-between (f249→250, f500).
    - The S05 owl blinks are ~8 frames each.
    - Bodies mostly hold a pose while the camera moves (S01 pointer, S10 Torea, S02 man).
    - Hand poses: pointing index finger (S01, S08); open palm (S01 12.5 s, S08 29 s); fist around a staff (S10, S11, S16); both palms raised (S16 24 s).

    No lip-sync mouth shapes were resolved in my clips.
13. **Contacts are drawn in:**
    - fish gripped by the tail (S08 18 s)
    - basket on hip (S08)
    - hand on carved bark (S10 7.5 s)
    - hands on a collapsed person's back (S01 12.5 s)
    - gloved hand gripping a model-ship hull, setting it down, then releasing (S07 11.5-12.5 s)
    - pole held in both hands, carrying a bundle to the recipient (S05 27-28.3 s)
    - warrior gripping a wrist with a blood splatter at the contact point (S16 27.75-30 s)
    - seated rider's hands on the board edge (S08 0-5 s)

    Feet are often hidden by surf, grass or foreground. Where visible they rest on sand (S01 12.5 s, S08 18 s).

### Colour and mood transitions

14. **Mood shifts with palette while the camera keeps moving:**
    - S08 luma 170 (day) → 43 (night) across three occluder wipes
    - S10 storm darkening, luma 169→112 over ~3.5 s, before the title
    - S16 red/orange flood (luma 150→109) as the scene-ending transition
    - S01 black-ground night vignettes after a 0.71 s fade

## INFERRED implementation (not proven by the frames)

- **One large layered canvas per sequence**, moved by a 2D camera with ease curves. Foreground layers sit on separate planes for parallax ratios of 1.15-2.4. Grounds: continuous band velocities and no cuts (S01, S02, S07, S08, S10).
- **Tabs** are probably a ribbon graphic with a horizontal scale (or mask) animated from the centre over 4-12 frames, parented to the world layer (or to the screen in static shots).
- **Write-on titles** are probably animated stroke masks (or frame-by-frame paint) on a pre-painted lettering layer; drips are separate mask growths.
- **Paint and ink blooms** (S01 vignettes, S16 reveals and floods) look like animated watercolour-texture mattes, i.e. luma-keyed spreading masks. They could equally be hand-animated paint frames.
- **S11 particle transition**: a particle or brush-fleck emitter over the outgoing layer, with the incoming character revealed by a growing mask from the torso.
- **S07 Australia sheet**: it moves faster than the camera for ~1 s, which suggests a separate paper layer slid in. It is marked medium confidence.
