# KRZ style bible — painted historical explainer (from the Rekohu reference)

Evidence IDs: `Lnnn` = local frame of clip `NN` (24 fps, 854×480 reference). `F0xxxxx` = source frame. Clip/event detail lives in `reference_analysis/sections/NN_analysis.md` and `reference_analysis/events.csv`. "Observed" = seen in opened frames. "Measured" = computed from frame data. "Inferred" = a likely construction method, not proven.

## 1. The five visual registers

The film switches between registers to signal what kind of information is on screen. The register changes are where hard cuts happen (hard cuts are rare: about 15 in the ~11 unique minutes of narrative excerpts; soft cuts/wipes at 08 L119, 10 L444, 18 L112, 24 L299).

| Register | Look | Used for | Reference |
|---|---|---|---|
| **A. Full painted scene** | Edge-to-edge painting, painterly light (sun haze, god rays, rim light), soft atmospheric depth, characters with clean shapes and painted shading, mostly lineless | Establishing places, encounters, named character introductions, emotional close-ups | 01, 04–05, 08–09, 13, 16–18, 21, 25 |
| **B. Cream-paper watercolour vignettes** | Warm cream/white paper ground; vignettes bloom with ragged, bleeding wet edges; empty paper is negative space; elements assemble from paint particles | Montage, cause and effect, chronology, metaphors, institutions and documents | 05 L463+, 06, 15, 17 L410+, 19 L439+, 20–23 |
| **C. Clean graphic / flat** | Flat colour, crisp shapes, stylised waves, cel-style eyes | Chapter punctuation, the owl, iconic objects | 14 S14-02, 16 S16-02, 24 S24-02 |
| **D. Loose wet night watercolour** | Visible paper, washes bleeding into cream, quick figures | Aftermath, chaotic or remembered events | 10 S10-01, 15 |
| **E. Symbolic ink and silhouette** | Black/plum ink clouds, silhouettes with glowing eyes, saturated red/magenta vs. cyan washes, line-art overlays | Threat, violence, fear, death; always non-graphic | 02, 06–07, 13 L036–L108, 16 S16-01, 17 L600+, 18 |

**House-canvas rule (for a light-blue explainer project):** keep the house canvas for standard explainer scenes. Use register A as a painted cutaway for places and people, B for montage/maps, and E only as a brief symbolic insert. In a fully painted production, use A as the base, B for paper chapters, and E for dark beats.

## 2. Palette logic

- **Sky/sea home key:** cyan → turquoise → deep blue sea; peach/pink/lilac cloud sky at golden hour; slate storm bands for foreboding (04–05, 14 L000–L108).
- **Night key:** indigo/navy sky, crescent moon, purple-pink horizon band, fire orange/yellow as the only warm accent (06, 10, 12, 18).
- **Threat key:** black/plum ink with red/magenta washes, set against cyan/green "life" washes (07 L132–L516). Red means danger or loss. It never stands for blood detail.
- **Paper key:** cream #F7EFD6-ish ground (estimated from frames; exact values not recoverable), with saturated washes inside vignettes.
- **Chapter titles each get one hue:** orange (LAND OF THE MISTY SUN, THE OUTSIDERS), purple (MĀORI ON THE MOVE), orange-red (TO FIGHT OR NOT TO FIGHT), coral on maroon (MAKING THE MYTH).
- **Data colour:** land coverage plus a progress bar showing loss as a shift from red to olive (22 L336–L408, bar to "3%"). Yellow highlight blobs pulse on map areas of emphasis (24 L216–L288).

## 3. Character design

- **Proportions:** adults in wide shots are about 6.5–7 heads tall with broad shoulders. Children run about 4–5 heads. Close-ups have large eyes with a bold upper lid/lash line, strong angled brows, defined nose bridge, and small mouth shapes. Faces are rounded and stylised, not caricature.
- **Rendering:** in register A, cel-like base colour with soft painted shading and a warm rim light from the scene light source (fire rim in 18 S18-03; sun rim in 13). Lineless or thin dark lines. Register B is looser watercolour with ink accents. Register C uses crisp dark outlines.
- **Moriori / Māori costume vocabulary (as depicted):** flax kilts (green, red), feather cloaks with white fringe and red/orange patterning (14 MATIORO), topknots with red/orange feathers, pendants (pounamu/bone), shell necklaces, moko lines across brow and cheek (14, 15), carved staffs/clubs (13 TOREA, 18 TOREA). Verify every cultural detail for your own subject with community or historical sources. Never copy these designs; derive your own.
- **European vocabulary:** naval officer (navy coat, gold epaulettes, white trousers: 16–17), sailors in red/navy with round hats (08–09), missionary/Victorian dress (20, 22), suits/fedora for later periods (23), a modern speaker at a lectern (24).
- **Modern bookend:** a child in pink cap and puffer vest, an adult's hand, and a translucent sepia ancestor figure (24 L617+, 25).
- **Scale continuity:** the same character returns at different scales and keeps the same costume silhouette. TOREA appears in 13 (wide, carved staff) and 18 (fire composite, club). Colour of the name ribbon is consistent per person: TOREA is orange in both.

### Suggested rig (inferred from the visible motion; the reference shows mostly held drawings)

`root > torso > (head > [brows, upper_lids, lower_lids, eye_whites, irises, pupils, highlights, mouth_set(swap), hair/feathers]) , (shoulder_L > upper_arm_L > forearm_L > hand_L(swap)) , (shoulder_R ...), costume_overlaps(cloak_front, cloak_back), props(staff, club, basket), contact_shadow`.
Most acting is done with **pose swaps** (15 L036, L072), **eye-only animation** (16 L256–L292), **blinks** (18 L443, 25 L603), and **camera drift** over held drawings (14 L312–L719). Keep limb rigs simple. Spend the effort on faces and hands.

## 4. Staging grammar

1. **Three-tier depth.** Dark, cropped foreground observers (heads/shoulders on the bottom edge or a frame side) look at a lit midground subject, with the story object far behind (ship, fire, sail). Examples: 01 L380–L440, 08 L576+, 09, 16–17, 18 S18-03.
2. **Leading eyelines.** A pointing arm or a group's shared gaze leads to the reveal: man points at ships (01), adult and kids look at the rainbow (05), boy points at the ship (21), family watches the sail (13–14).
3. **Opposing eyelines for encounters.** Sailors wave toward shore while observers look toward the boat (09). A dialogue pair faces each other in 3/4 views (09 L509+, 12 S12-02).
4. **Speaker vs. listeners.** A frontal speaker with an open palm, with listeners as large foreground profiles (16 L468+, 17).
5. **Back views for witness figures.** These let the audience share the character's point of view (14, 21, 25).
6. **Camera reveals, not walk-ins.** Characters are found by the camera move (05 L180–L264, 13 L372–L408). They rarely walk into a held frame.
7. **Rest holds.** After a move, the composition settles for 1–4 s so it can be read (05 L373–L462 = 90 f; 22 L386–L459; 21 L541–L566).

## 5. Recurring motifs (derive your own equivalents)

- **Watcher eyes:** pairs of large eyes appear in ink clouds, owl-shaped clouds, the moon doubled into eyes, or an owl silhouette. They signal history watching or dread (08, 10, 18, 21, 22, 24, 25).
- **The owl:** a bright graphic owl appears mid-film (16) and a silhouetted owl with glowing eyes closes the film (25). Both are bookend guides.
- **Carved trees (dendroglyphs):** introduce the land (04), are passed in the montage (13, 22), and bookend the ending (25).
- **Rainbow:** hope; appears early (05) and at the end (25).
- **Fire:** community (10 bonfire), threat (12, 17, 18), and peace (06: weapons laid down in fire).
- **Symbolic substitution for harm:** skull-shaped steam for disease (19), chain-linked silhouette hands for captivity (20), rat and broken eggs for ecological damage (13), a newspaper headline for erasure (23), map colour and a bar for loss (22), a tear for grief (19).

## 6. Sensitivity rules (mandatory)

- Depict violence only through silhouettes, washes, fire, glowing eyes, and aftermath. No wounds, no gore, no bodies in detail. The reference's red drip marks are tiny and at frame edges. Keep them out unless the script needs them.
- Show real peoples with dignity. Use real names, spellings, and macrons exactly as in the sources (e.g. "MĀORI ON THE MOVE"). Verify period geography and indigenous place names.
- Never present an artist-made illustration as an archival document. Give archive inserts a distinct presentation (paper edge, caption, credit), and label artist recreations as such.
- Derive original motifs and designs from your own story. This skill teaches techniques; it is not a licence to reuse the reference's characters or artwork.

## Project note (Moriori series)

- **No owl mascot.** The user excludes the owl, both the sponsor/presenter mascot and the owl-as-guide motif. Use other original motifs (the watcher eyes in clouds, carved trees, the albatross).
- **Characters:** option 2 (AI-repainted per shot, high-quality pass `paintchar.paint_hq`). Hand-drawn art can replace it later.
