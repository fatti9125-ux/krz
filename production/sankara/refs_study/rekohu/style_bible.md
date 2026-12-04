# Rekohu scene-build style bible

**Source.** 33 clips from `Rekohu_Scene_Build_Style_33_Clips.zip`: S01–S25 story clips and D01–D08 duplicates. Each clip was decoded frame by frame at 854×480 and 24 fps.

**Analysts.** Three independent analyst batches:
- A: S01 S02 S05 S07 S08 S10 S11 S16
- B: S03 S04 S06 S09 S12 S13 S14 S15 S17
- C: S18–S25

**Beat ledger.** The 188 rows from all three batches are merged in `scene_progression.csv`. The `Analyst batch` column says which batch logged each row. Full measurements are in `notes_A.md`, `notes_B.md` and `notes_C.md`.

**Evidence frames.** Native PNGs live in `evidence/`. They are kept local and are gitignored because of their size.

**How to read this file.** Every rule is marked:
- **OBSERVED**: measured or seen in the frames.
- **INFERRED**: my reading of how it was probably built.

Citations use the form `clip local-seconds`.

Audio was **never listened to**. Only envelopes and onsets were measured, so every sound statement is unverified.

**Do not mix this bible with the Aral bible** (`../aral/style_bible.md`). The two styles share nothing by default.

---

## 1. Shot grammar

| # | Rule | Status | Evidence |
|---|---|---|---|
| 1.1 | **No hard cuts inside a story passage.** The diff scan found zero cut candidates in roughly 900 s of story clips. The only cuts are at clip boundaries where the register changes (S19→S20 788.875, S20→S21 835.5, S21→S22 862.2, S23→S24 917.7). | OBSERVED | notes_A "Build and timing" 1; notes_B hard-cut table; notes_C R1 |
| 1.2 | **Places change only by these means:** <br>(a) pan or truck across one large painting (the most common); <br>(b) dark foreground occluder wipe (S08 ×4, S19 trunk 9–12.5, S23 trunks 8–10, S24 body 7.25–8.25); <br>(c) paint or ink bloom, median 1.1 s, range 0.5–2.5 s (S03 8.3, S14 0, S16 14.6/23.6/30.3); <br>(d) fade to black, 0.71 s (S01 27.0–27.7); <br>(e) cross-dissolve, ~3.1 s (S02 31.2–34.4); <br>(f) particle break-up and assembly, ~1.2 s (S11 3.75–4.92). | OBSERVED | A1, B R1/R5, C R3/R7 |
| 1.3 | **New information mostly arrives by the camera finding it**, on a painting larger than the frame. In batch A, 21 of 56 rows are reframe-only reveals. The making-of shows the artwork running past the framing rectangle (S25 19–21.25). | OBSERVED | A2; C R12 |
| 1.4 | **A metaphor grows out of the object already on screen.** It is never a replacement. Island water → scale pan; crown drops and the pan dips 5 % (S20 2.25–10.6). Letters fall from a book onto a building (S18 36.6–40.2). The same map changes colour and its bar drops to 3 % (S20 43–45.5). | OBSERVED | C R4 |
| 1.5 | **Cause and effect read through adjacency plus pan order.** The previous idea stays partly visible when the next becomes readable: bowl, then skull, then ship, then face, then captive (S17). | OBSERVED (sequence) / INFERRED (meaning) | notes_B S17 |
| 1.6 | **Each new idea is attached in space to the last.** Crates sit on an ink stain, hands rest on purple land, and the ground of a building becomes the night sky (S18). | OBSERVED | notes_C S18 |
| 1.7 | **Two registers alternate by story function.** <br>(a) **Cream watercolour-paper collage** for exposition, maps and metaphors (S18, S20, S22, S03, S09). <br>(b) **Full-bleed painted world** for lived moments (S19, S21, S23, S24, S01, S10). <br>A register change is the one place a cut is allowed. | OBSERVED / intent INFERRED | C R9, B R15 |

## 2. Camera

| # | Rule | Status | Evidence |
|---|---|---|---|
| 2.1 | **The camera is almost always moving:** 57–99 % of frames exceed 2 %/s. Examples: S06 99 %, S14 93 %, S03 57 %. | OBSERVED | B R2 |
| 2.2 | **Speeds** are given as a percentage of frame width (%W/s) or height (%H/s) per second: <br>- drift: 0.6–4 %W/s (S02 19.5–27.5, S05 23–35) <br>- travel: 11–23 %W/s (S02 14, S07 7.5, S10 7) <br>- transfer pans: 26–44 %W/s (S06 14 at 34, S20 9–10 at 43, S23 8–9 at 44) <br>- tilts: 17–40 %H/s (S02 9.5, S03 33 at 37, S04 8.5 at 40) | OBSERVED | A4, B R2, C R2 |
| 2.3 | **Every move is eased.** It ramps in over 1–1.5 s and out over 1–4 s; S13 decelerates 6→0 %W/s over about 4 s. Direction changes happen without stopping (S09 23 s reverses x). | OBSERVED | B R3 |
| 2.4 | **Default direction is a rightward truck,** so content moves left. Vertical moves follow things that fall or rise (the S18 letter fall, the S20 rise to the tower). | OBSERVED | C R2 |
| 2.5 | **Holds sit only on payoffs:** <br>- 2–6 s inside a passage (S03 elder 5 s, red silhouette 6 s, giant eyes 6 s; S17 captive 4.5 s; S20 tower 6 s) <br>- 3–5 s at a clip's end (S20 4.6, S22 4.2) <br>- one 21.6 s close-up hold (S11) | OBSERVED | A3, B R2, C R11 |
| 2.6 | **Parallax is mild and selective.** Foreground-to-background ratios run 1.15–2.4: S05 2.4, S01 1.7, S19 trunk 1.46, S15 1.32, S08 1.15. Desk, map and collage shots move as a single plane (S07, S02 11–28, S13, S18, S20, S22). | OBSERVED | A9, B R4, C R7 |
| 2.7 | **Beat length** has a median of 4.6–5.4 s (IQR about 3–7.5 s; range 1–21.6 s). | OBSERVED | A3, B R14 |
| 2.8 | **Closing gesture:** a very slow ease-in pan from 0.2 to 7.5 %W/s over about 19 s, then a near-hold, then the image scales into a picture frame over about 10 frames (S24 11–33). | OBSERVED | C R10 |

## 3. Reveals and props

| # | Rule | Status | Evidence |
|---|---|---|---|
| 3.1 | **A paint bloom takes about 0.6–1.2 s** (large figures up to ~1.8 s) and can be read before it finishes. Edges are soft watercolour or ragged dry-brush ink. Large figures paint in feet-up or body-first, with the face last (S18 10.25, 20.9–22.75). Sometimes line art comes first and colour fills after (S06 0, S14 16). | OBSERVED; mask mechanism INFERRED | B R5, C R3 |
| 3.2 | **Physical props arrive from outside the frame fast:** <br>- flag drops in 6 frames (S18 2.6) <br>- crown drops in 4 frames (S20 10.25) <br>- newspaper swings in over 6 frames while rotating (S21 22.1) <br>- paper sheet slides in over 1.5 s (S07 1.0–2.5) | OBSERVED | C R3, A S07 |
| 3.3 | **Hands place props.** A gloved hand grips a model ship, sets it on the map and releases it (S07 11.5–12.5). | OBSERVED | A13 |
| 3.4 | **Simultaneous motion stays low:** camera plus one local change. Three at once is the maximum (S15 7.5–8.7). | OBSERVED | B R13 |

## 4. Text: titles and tabs

| # | Rule | Status | Evidence |
|---|---|---|---|
| 4.1 | **Chapter titles are large drippy brush capitals written on in 0.6–1.5 s.** They are written whole-word (S02), centre-out (S08) or word by word (S10: TO 28.88 / FIGHT 29.13 / OR NOT TO 29.63 / FIGHT 30.13). Titles live in world space and leave with the camera (S02 out the top, S08 out the left). | OBSERVED | A5 |
| 4.2 | **The best titles are painted on a scenery object.** "MAKING THE MYTH" is written on a tree trunk while the pan slows to about 6 px/s, then the pan re-accelerates and carries it off (S19 12.96–14.0). | OBSERVED | C R6 |
| 4.3 | **Tabs are swallowtail ribbons with dark hand lettering.** They unfold centre-out in 4–12 frames, usually with no visible overshoot: 1835 in 9 f, 1832 in 5 f, HMS CHATHAM in 4 f, MATORO in 4 f, 1842 in 4 f. They hold 2–6 s, then fold, shrink (HMS CHATHAM over 10.3–11.9) or get covered (S18 by the book). | OBSERVED | A6, C R5 |
| 4.4 | **Tab colour:** magenta for dates, people, ships and places (1835, 1832, HMS CHATHAM, MATORO, REKOHU); yellow or orange for geography and map names (NEW ZEALAND, THE CHATHAM ISLANDS, TOREA). Batch C saw yellow on dates and people and cyan on places. **The colour code is not consistent across the film,** so pick one per chapter. | OBSERVED (conflict noted) | A6, C R5 |
| 4.5 | **Placement:** <br>- name tabs sit in the lower third beside the figure (S18 0.45–0.6 W / 0.83 H) <br>- place tabs sit beside the building or map <br>- date tabs sit in the sky <br>- landscape tabs are world-attached and drift with the pan (S10 1832 moves from x0.45 to x0.12) <br>- institutions get a two-tier tab: name plus descriptor (S18 40.5) | OBSERVED | A6, C R5 |
| 4.6 | **A pre-printed empty banner can be written into later.** The yellow banner is visible from 9.0 s and is written centre-out at 13.04–13.54 (S07). | OBSERVED | A7 |

## 5. Maps

| # | Rule | Status | Evidence |
|---|---|---|---|
| 5.1 | **Maps are hand-painted and never satellite or photographic.** There are two kinds: <br>(a) **paper on a desk**: ruled pale-blue sheets, flat brown land, torn overlapping edges, red pins, ink bottle, and a hand placing a model ship (S07); <br>(b) **painted ocean world**: islands in a watercolour sea, a ribbon tab, a pin-label with a stem, and a circular magnifier inset that scales in over 0.46 s and shrinks to a point in 8 frames (S02 16–35). | OBSERVED | A8 |
| 5.2 | **Maps hand off to characters inside the map's own colour field.** A warrior brushes in within the ocean blue while the map canoe icon is still visible (S09 11.25–13.5). | OBSERVED | B R12 |
| 5.3 | **Map land blooms on in geographic order** (NZ south to north, S20 15.6) and can recolour to show change (S20 43–45.5). | OBSERVED | C S20 |

## 6. Characters and acting

| # | Rule | Status | Evidence |
|---|---|---|---|
| 6.1 | **Cel mode:** thin dark-brown contours (not black), flat skin, one hard darker reddish shadow plane, warm highlights, a rim light, and a white sclera with a dark iris and heavy brows (S11 6.0 face crop, S15 fire rim). <br>**Watercolour-ink mode:** loose ink contour with transparent washes and paper showing through (S16, S03, S06). <br>Keep one mode per passage. | OBSERVED | A11, B R15 |
| 6.2 | **Acting is limited and punctual:** <br>- blinks every ~3 s (72 f), ~6 f each: half, closed ×3, half, open (S11) <br>- 1-frame eye darts (S11 f249→250) <br>- single-frame pose swaps (S12 f69→70, f143→144) <br>- hand-state changes: clasped, then raised palm, then presenting arm (S13 11.5–19) <br>- eyes close and stay closed, then a single tear over 0.8 s (S17 26.75–30.6) <br>No lip-sync was resolved. | OBSERVED | A12, B R9 |
| 6.3 | **Eyelines and pointing lead to the next reveal.** The S04 children look up-right, a finger aims at the sea, and the tilt to the ship follows 3.5 s later. The S12 lead points right and the attacker enters from the right 5 s later. | OBSERVED | B R10 |
| 6.4 | **Contacts are drawn in:** fish gripped by the tail (S08 18), hand on carved bark (S10 7.5), elder's hand on the boy's head (S14 3.3–7.5), two-handed box carry (S23), feet on a plank in a walk (S09 22–26). | OBSERVED | A13, B R16 |
| 6.5 | **Silhouettes carry action and faces carry emotion.** Conflict is shown as flat purple-black silhouettes with glowing eyes; feeling is shown in large readable faces. | OBSERVED | B R8 |
| 6.6 | **Historical figures are painted portraits with a name tab, never photographs** (Grey S18 48, Rehe S21 16.5, the officer S18 9.6). Identity is anchored by the tab more than by realism. | OBSERVED | C R8 |
| 6.7 | **Foreground framing figures** (heads and shoulders, back views) sit across the bottom 25–30 % of the frame and overlap the subject's lower body, never the face (S13, S12 50, S15). | OBSERVED | B R11 |

## 7. Colour, mood and symbols

| # | Rule | Status | Evidence |
|---|---|---|---|
| 7.1 | **Mood shifts as local washes that advance with the camera, not as global grades.** Examples: S10 storm luma 169→112 over 3.5 s; S15 night→fire→sunset across a smoke edge; S19 trunk divides day from dusk. | OBSERVED | B R6, C S19 |
| 7.2 | **Violence is shown by a red or orange bloom over silhouettes** (S14 28.3 splatter fills the frame in 6 f, S16 30.3 flood). There is no gore at readable size. | OBSERVED | B R6, A14 |
| 7.3 | **Menace is shown by purple-black ink with giant eyes** in the upper third. They are fixed to the plate and close passages (S03 58, S06 27.5, S14 37, S15 8.4). Blink behaviour varies: none, a 5-frame blink, or a slow lid. | OBSERVED | B R7 |

## 8. INFERRED build recipe (for our pipeline)

These are inferences, not measured facts.
- **One oversized painting per passage.** Build each passage (20–60 s) as one long layered canvas with an eased 2D camera, and use a separate foreground plane only where an occluder or a crowd is the point.
- **Reveals.** Use animated watercolour-texture masks for blooms, and a write-on stroke mask for titles.
- **Tabs and props.** Unfold tabs by horizontal scale from the centre. Drop props with a squash-settle over 4–6 frames.
- **Characters.** Use cel cut-out characters with 2–4 drawings per beat: a pose swap, a blink and an eye dart. Spend animation on eyes and hands.

## 9. What this means for the Sankara film (a gap to flag)

The delivered 5-minute Sankara cut uses about 41 separate shots joined by transitions. The Rekohu reference instead builds each passage as **one continuous painted world, crossed by eased pans**, with metaphors grown out of existing objects. The 20–30 s test in `../tests/` rebuilds one passage (141–166.5 s) in that grammar.
