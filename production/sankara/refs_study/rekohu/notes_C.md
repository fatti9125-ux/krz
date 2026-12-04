# Batch C notes: S18–S25 + D08 (Rekohu scene-build study)

How I worked: every clip was decoded with ffprobe/ffmpeg. I made 2 fps contact sheets for all clips (`/tmp/claude-0/rekC/cs/`). Around entrances I made 4–8 fps strips, and every-frame strips for the S20 crown, the S21 newspaper and the S24 frame pull-back (`/tmp/claude-0/rekC/st/`). I also ran `frame_metrics.py` (cut detection), `band_motion.py` (top/mid/bottom bands), a custom region phase-correlation tracker (landmark vs. foreground) and `audio_cues.py` on all 9 clips.

Units:
- Times are clip-local seconds. Source time = clip start + local (S18 699.292, S19 763.167, S20 788.875, S21 835.5, S22 862.208, S23 904.458, S24 917.708, S25/D08 1003.417).
- Speeds are in px/s at native 854×480 and as % of frame width per second (%W/s).

Audio: I did not listen to the audio. I only measured the envelope and onsets, so every sound identity is unverified. All clips show a continuous, speech-like envelope (median RMS −17 to −18 dBFS, onset candidates every 0.4–1.2 s).

Beat rows are in `progression_C.csv`. Evidence PNGs are full native frames in `evidence/<clip>_<t>.png`.

---

## 1. Progression chains (OBSERVED)

### S18 Globe → buildings → letters (63.9 s, 1 continuous shot, 0 hard cuts)
- 0.0 An island blooms on paper and spreads into a cyan globe sea.
- 2.6 A Union flag drops in from above.
- 4.0 A "1842" tab unfolds.
- 5.0 A "SYDNEY" crate rises out of a purple ink splash. A second crate, "SAN FRANCISCO", follows. Purple ink keeps bleeding over the globe for about 4 s.
- 9.6 An officer is painted in from the feet up.
- 16.8 (camera starts tilting down) Black chained hands bloom, and the chain draws on link by link.
- 20.9 A royal female portrait blooms. The gown comes first and the face last.
- 24.7 A missionary with converts blooms, then the mission house.
- 28.5 A "GERMAN MISSION HOUSE" tab appears.
- 30.9 A book flutters in from the right. An ink pot and quill follow.
- 36.6 A chain of letters falls downward. The camera tilts down with it.
- 39.0 An assembly building blooms where the letters land, followed by a magenta two-tier tab.
- 43.5 The mound's dark underside turns into night sky with a moon, and a cliff with a fire appears.
- 48.0 Sir George Grey blooms, reading a paper. His name tab follows.
- 52.4 Newspapers multiply from the bottom.
- 57.0 Warrior silhouettes appear in smoke between the sheets.

Each new idea is spatially attached to the last one:
- The crates sit on the stain.
- The hands sit on the purple land.
- The letters physically fall from the book to the building.
- The building's ground becomes the night sky.

### S19 Shore → tree title → dusk cliffs (25.7 s, 0 cuts)
- 0.0 Sunset ship scene.
- 1.0 A boy is revealed at the bottom by the camera move.
- 3.0 An adult is revealed at the right edge.
- 5–10 A tree trunk enters as a foreground divider. Left of the trunk the scene stays in daylight. Right of it the scene is dusk and purple, with two eyes in the sky (revealed at 12.0).
- 12.96–14.0 The title "MAKING THE MYTH" writes itself onto the trunk.
- 14.5–25.7 The pan continues to a cliff crowd at sunset, with a long ease-out.

The chapter title is painted on a set object that already exists, not on a card.

### S20 Island → scale/crown → map/flag → figures/institution → loss bar (46.6 s, 0 cuts)
- 0.1 An island with a celebrating man blooms.
- 2.25–6.25 The island becomes a balance pan. Strings draw on, the water rim turns into a purple bowl, and the beam and post draw outward.
- 7–10 Whip pan at 368 px/s.
- 10.25 A crown drops in and the pan dips under its weight.
- 15.6 A New Zealand map blooms, south to north, and a flag appears at 18.17.
- 20–25 The camera rises up-left to two Moriori figures pointing at a purple institution tower (24.25). A small map blooms onto the tower at 30.5.
- 32–39 The pan reveals a settler couple, a farmhouse with smoke, and a Moriori mother and child.
- 39.5 A red Chatham map with a bar appears, and a "THE CHATHAM ISLANDS" tab follows.
- 43–45.5 The land converts from red to olive and the bar shrinks to "3%".
- 4.6 s hold to the end.

### S21 Elder/eyes → dissolve → handshake → Rehe → newspaper (26.7 s, 0 cuts)
- 2.25 A second moon fades in, making a sky owl-face over the elder.
- 8.25–11 The elder dissolves into flakes while a carving shows on the tree.
- 11.5–13 Pan to a foreground handshake.
- 16.5 Tame Horomona Rehe, in suit and hat, is revealed. His name tab follows at 18.75.
- 22.125 A "MORIORI EXTINCT" newspaper swings in from the right and holds to the end.

### S22 TV → sketchbook → torn portraits → harbour town → 2020 speaker → walking ancestors → map overlay (42.25 s, 0 cuts)
- The TV screen opens as an expanding band (0.5–1.0).
- The book paints in bottom-up (3.75–5.0), and its map page fills with colour (6–10).
- Torn-paper face shards appear (11.75).
- The town is revealed by the pan (16.5).
- The speaker at a podium blooms (20.75), with a "2020" tab at 22.5.
- Dark walking figures emerge from white wash (25.5–27).
- An olive Chatham map blooms translucent over the landscape (33.5–35).
- Yellow patches fade in (38.5–40), then a 4 s hold.

### S23 Owl-cloud ship → Moriori watchers → forest wipe → cove (13.25 s, 0 cuts inside; starts on a soft cut and ends on a hard cut)
- The owl-cloud's eyes fade in (0.5–1.0), blink (3.25) and fade out (4–4.75).
- The sailor carries a box with both hands under it while a second man works at the barrel or chest.
- A pan reveals the watchers (5.75–7).
- Foreground trunks wipe across during the fastest pan of the batch (377 px/s, 44 %W/s).
- The camera stops hard on the pointing man and the canoe (10.5), then holds for 2.75 s.

**The pack index says S23 contains a "contemporary child/adult interaction". It does not.** That material begins at S24 0.0 (source 917.708), right after the hard cut at S23's end.

### S24 Modern child → foreground body wipe → memorial path → carved tree → owl → frame pull-back into host room (46.25 s)
- 1.25 An adult hand enters from the right with an open palm.
- The child holds the branch up with both hands, lowers it (4.0–4.75) and walks.
- A foreground body wipes across (7.25–8.25) to reveal the memorial-path tableau with a translucent ancestor and a rainbow.
- 11–31 A very slow ease-in pan runs past the carved tree to the owl, and the owl blinks.
- 30.7–32.5 Near-silence.
- 32.58–33.0 The whole painted image scales down, with a slight rotation, into a torn-edged picture frame in the host's room. The host owl slides in from the left (33.0–33.75).
- 39.29 Lights out over 3 frames.
- 44.5 Advert material (excluded).

### S25 / D08 Making-of (45.9 s / 19 s; D08 is identical to S25 0–19)
| Time | What is visible |
|---|---|
| 0–9.46 | UI: a character on a grey canvas, with a particle-dissolve preview |
| 9.46 | Cut. Eyes comp with a timeline. A separate eyebrow shape is selected, showing vertex path outlines, and at least 8 layer bars are visible |
| 14.21 | Cut. An ink silhouette on a transparency checkerboard |
| 16.79 | Cut. A smoke/fire comp with an orange rectangle |
| 19.0 | Cut. Beach artwork larger than a green rectangle; the artwork moves relative to the box at 21.1–21.25 |
| 21.5 | Cut. Layer-by-layer build of the S19 tree scene, then the title write-on |
| 28.5 | Storyboard pencil with a red "pan" arrow and a "130,000 MEN" tab |
| ~31.5 | Inked rough |
| 34 | Animatic with labels |
| 35.83 | Cut. Layer build of a fortress shot |
| 40.83 | Cut. Layer build of a snow scene |
| 45.3 | Fade to black |

---

## 2. Measured rules (with citations)

**R1. Each story S clip is one continuous camera shot. Hard cuts happen only at clip boundaries. (OBSERVED, high)**
- `frame_metrics` finds zero hard-cut candidates in S18, S19, S20, S21, S22 and S23. Within-clip peak mean abs diff is 10.6 / 8.7 / 21.0 / 21.7 / 20.0 / 33.2, and every peak is a pan frame with hist_diff < 0.08.
- Boundary cuts are confirmed against the earlier analysis: 788.875 (S19→S20), 835.5 (S20→S21), 862.2 (S21→S22), 904.46 (soft cut into S23) and 917.71 (S23→S24).
- Ideas change through pans plus in-place reveals over 13–64 s, not through edits. The only near-cut inside S24 is the lights-out darkening (39.29–39.375, hist 0.35).

**R2. The camera mostly trucks one way: image content moves left, so the camera travels right. (OBSERVED, high)**
- Speeds vary like breathing: slow, then a burst, then slow.
- Typical moving speed is 40–100 px/s (5–12 %W/s): S18 3–15, S19 4–9, S22 9–20.
- Transition bursts:

| Clip / time | Speed |
|---|---|
| S18 10 s | 127 px/s (14.9 %W/s) |
| S19 10–12 s | 134 px/s (15.6 %W/s) |
| S21 12–13 s | 231 px/s (27 %W/s) |
| S20 39–40 s | 241 px/s (28 %W/s) |
| S20 9–10 s | 368 px/s (43 %W/s) |
| S23 8–9 s | 377 px/s (44 %W/s) |

- Each burst ramps over about 1–2 s on each side.
- Vertical moves are used when the idea falls or descends: the S18 letter fall is a 142 px/s tilt (29.6 %H/s) at 43 s. The S20 move up toward the "authority" tower is the one exception to the rightward direction (dx +92, dy +176 px/s at 22–23 s).

**R3. New elements mostly bloom in place as watercolour. Entering-from-outside is kept for physical props. (OBSERVED; the mask mechanism is INFERRED)**
- Painted bloom in place: the S18 officer, chained hands, portrait, mission, building and Grey; the S20 island, NZ map, figures, tower and couple; the S22 book, speaker and ancestors.
- Bloom durations are 0.6–1.2 s: S18 officer 9.625→10.75, Grey 47.96→48.75, portrait 20.9→22.75 (≈1.8 s for a large figure), S20 island 0.125→~1.0.
- Large figures read from the bottom up or body-first, with the face last (S18 10.25, 21.5).
- Props that enter from outside the frame:
  - flag dropping from above (S18 2.625→2.875, 6 frames);
  - crown drop (S20 10.25→10.416, 4 frames);
  - book (S18 30.96→32.75);
  - newspaper from the right (S21 22.125→22.375, 6 frames, while it rotates and unfolds);
  - newspapers sliding up from the bottom (S18 52.4–54.4).

**R4. A metaphor is built by extending the object already on screen, not by replacing it. (OBSERVED, high)**
- S20 2.25–6.25: the island's water rim becomes the scale pan, strings draw to a hook, then the beam and post draw on. The island and the man stay on as the cargo.
- S20 10.25–10.6: the crown lands with weight. The pan dips about 0.05 H and settles in about 6 frames.
- S18 5–9.5: the crate's ink splash keeps spreading as a purple stain, and later figures stand on it.
- S18 36.6–40.2: letters physically fall from the book onto the building.
- S20 43–45.5: the same map changes colour from red to olive while its bar drops to 3 %.

**R5. Label tabs are ribbons that unfold from a point in 4–12 frames, hold about 2–3 s, then leave or get covered. (OBSERVED, high)**
| Tab | Unfold | Leaves |
|---|---|---|
| "1842" | 4.0→4.166 | ~6.3 |
| "GERMAN MISSION HOUSE" (centre-out) | 28.5→28.875 | covered by the book 31.5–32.5 |
| "SIR GEORGE GREY" | 49.5→50.0 | ~52.4 |
| "TAME HOROMONA REHE" | 18.75→19.25 | ~22.7 |
| "2020" (S22) | ~22.5 | — |
| Magenta two-tier tab: name plus a smaller descriptor line (S18) | 40.5→40.8 | — |

- Name tabs sit in the lower third, beside the figure (S18 0.45–0.6 W, 0.83 H; S21 0.6 W, 0.78 H).
- Place tabs sit next to the building or map (S18 0.78 W, 0.52 H; S20 0.82 W, 0.1 H).
- Colour codes by role: yellow/orange for dates and people, cyan for places, magenta for institutions or regions.

**R6. Chapter titles are written on a scenery object, stroke by stroke in reading order, during a near-hold. (OBSERVED, high)**
- S19 12.958→14.0, about 25 frames for 3 lines: MA@13.125, MAKING@13.5, THE@13.75, MYTH@14.0.
- The pan slows to about 6 px/s while the title writes, then re-accelerates (37→90 px/s, 14–18 s), carrying the title off-frame left by about 25 s.
- The audio has a near-silent pocket just before (12.67–12.96) and after (14.04–15.04) the title (envelope only).

**R7. Foreground occluders hand over from one composition to the next, and they move faster than the background. (OBSERVED; ratios are low-to-medium confidence)**
| Clip / time | Occluder | What it measures / does |
|---|---|---|
| S19 9–12.5 | trunk | 405 vs sky 278 px (≈1.46×); splits day from dusk |
| S23 8–10 | foreground tree trunks | wipe during the 377 px/s burst |
| S24 6–10 | adult's dark body | right-mid 680 vs top-left 452 px; wipes from the child scene to the memorial path |
| S21 13–18 | handshake hands | 350 vs 324 px |

- In S18, S20 and S22 the bands move equally (no parallax); those are flat paper collages.

**R8. Historical figures are painted portraits in the same illustrated language, with no photo inserts. (OBSERVED, high)**
- Examples: the S18 officer, royal portrait and Grey; S21 Rehe; S22 the speaker and torn face shards.
- Shared treatment: half or three-quarter figures 0.45–0.85 H tall, flat clothing colour masses, ink contours, a cream-paper vignette in the S18/S20/S22 collage passages, and cinematic painterly lighting in the S19/S21/S23/S24 world passages.
- Identity is anchored by a name tab rather than by realism (R5).
- Documents (newspaper, book, letters) are drawn props with illegible "squiggle" text, except the headline (S21 "MORIORI EXTINCT").

**R9. There are two rendering registers, alternated by story function. (OBSERVED; the intent is INFERRED)**
- (a) Cream watercolour-paper collage for exposition, maps and metaphors: S18, S20, S22. White-paper negative space, flat bands of motion, blooms.
- (b) Full-bleed painted world for lived moments: S19, S21, S23, S24. Sky, depth, parallax and lighting.
- Transitions between the registers happen at hard cuts at clip boundaries (R1). Within S21 the world register carries a collage idea (the sky-eyes owl-face) through opacity fades.

**R10. Reflective closing pacing comes from long ease-in pans, foreground framing, and silence before the bridge. (OBSERVED, high)**
- S24 11–31: the pan accelerates smoothly from 1.6 to 64 px/s (0.2→7.5 %W/s) over about 19 s, past a tree-branch foreground frame.
- 30.7–32.5: decelerates to a near-hold with a near-silent envelope (1.8 s).
- 32.54: strong onset (+75.8 dB high-band rise) exactly as the image starts scaling into the host's picture frame (32.58–33.0, about 10 frames).
- In S24 0–6 the child–hand beat shows an offered open palm and NO handover. The hand stays open and the child keeps and lowers the branch (4.0–4.75). Contact or a grip transfer is NOT demonstrated here. The only visible prop grip in the batch is the S23 sailor's two-handed box carry.

**R11. Holds are short inside the move (about 1–3 s) and longer at clip ends. (OBSERVED)**
- Inside: S20 tower 25–31 (about 6 s, the longest mid-clip hold); S19 title near-hold of about 1 s; S20 scale build near-still for 5 s while drawing.
- End holds: S20 4.6 s, S22 4.2 s, S23 2.75 s, S21 about 3 s (the newspaper).
- At its own end, S18 settles into a near-still ending of about 6 s.

**R12. The making-of shows only this much. (OBSERVED; anything further is INFERRED)**
- Artwork is separated into elements with alpha (checkerboard at S25 14.2).
- Facial parts such as an eyebrow are separate shapes, selected with a vertex outline (S25 11.0).
- Timelines hold at least 8 stacked, colour-coded layer bars with staggered in/out points (S25 11, 14.5).
- Painted artwork is larger than a framing rectangle (S25 19–21.25). This supports reading R2 as a camera move over large paintings.
- Shots are assembled background-first in about 6-frame layer steps for the build demo: sea/cliff, then sky, then trunk outline, then fill, then the opposite sea, then ground, then sunset (S25 21.5–24.0).
- Storyboards annotate the camera move with a red "pan" arrow (S25 29.5).
- Particle dissolves are a composited effect previewed on the cut-out character (S25 0–9).
- Software identity, effect names, settings and rig structure are NOT legible at 480p and are not claimed.

---

## 3. Evidence limits
- All positions and scales are estimates from 200–360 px thumbnails, about ±0.03 normalized.
- Bloom "first visible" times are ±1 sampled frame at 8 fps (±0.125 s), except the every-frame checks (S20 crown, S21 newspaper, S24 pull-back).
- Region tracking used integer-pixel phase correlation with confidence 0.25–0.6 during blooms. Parallax ratios are indicative only.
- The masks are only visible as soft painted edges, so "painted/brush-mask-reveal" vs. "opacity-fade" is a judgement call. The S21 carving reveal is uncertain.
- The S18 magenta tab's first word is illegible ("THE S?EDIFICE"). The descriptor reads "GENERAL ASSEMBLY HOUSE" with medium confidence.
- Audio was not listened to, and VO phrases are not transcribed. Onsets near events are coincidences in time only.
- S24 from 33 s onward includes branded host and advert material. Only its transition mechanics were recorded.
- I did not decode the full source film. Clip-boundary cuts rely on the earlier analysis in `/home/user/krz/reference_analysis/` (which matches my timings within 1–3 frames: ribbon unfold, title write-on, newspaper, owl blinks, foreground body wipe).
