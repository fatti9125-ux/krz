# Rekohu Animation Playbook

This playbook is compiled from the `krz` skill references (`.claude/skills/krz/references/`) plus the sections below. Evidence: `reference_analysis/sections/`, `events.csv`, `frames.csv`, `audio_cues.csv`, `evidence/*.jpg`, and `data/`.

**Review mode:** excerpt (26 × 720 frames = 18,720 decoded frames; 707 s of unique source out of 1,049 s). Main-story style rules come from clips 01–25. Clip 26 (production montage) was used only to confirm layer and matte hypotheses.

**Verification status:**
- 1,925 frames were opened and inspected (2 fps sheets for every clip, plus every-frame or every-2–4-frame filmstrips around the short beats).
- 3 frames are byte-identical holds.
- 16,792 frames were decoded and measured only.
- Audio was measured as envelopes and onsets but **not listened to**, so every sound identity is `unverified`.

## Observed variations worth knowing

- **Label colour is not strictly by type.** Dates are pink/magenta. Names are orange (NUNUKU WHENUA, TOREA), magenta (MATIORO), blue (KOCHE) or yellow (TAME HOROMONA REHE, lower third). Places are yellow/orange/pink. Institutions are cyan or magenta. What stays consistent is the colour per person (TOREA is orange in both 13 and 18).
- **Title colour shifts per chapter** (orange → orange → purple → orange-red → coral). The type style stays the same.
- **Close-ups vary their acting.** MATIORO holds a 17 s stare with no blink (14). KOCHE's fire composite has a 6 f blink (18). The grief close-up (19) is carried by a 30 f tear.
- **Watcher eyes vary in medium** — ink cloud (10, 18), blue owl-shaped cloud (08, 24), a moon that doubles (22), eyes in the dusk sky (21), an owl silhouette (25) — but always appear as a pair, large, and above the people.
- **Hard cuts cluster where the register changes.** Within one register, transitions are washes, wipes and camera moves.

## Storyboard example (original placeholder content, 4 beats, ~22 s)

| Shot | VO (provisional) | Register / template | Build | Camera | Text | Sound | End state |
|---|---|---|---|---|---|---|---|
| P01 | "The bay had fed the village for generations…" (0.0–4.2 s) | A / T1 | sky, far headland, sea with foam, mid shore with nets, 3 fishers, FG flax | truck right 0.9 frame widths over 6 s, ease-in 40 % | — | bed + surf ambience | fishers' tableau resting 2 s |
| P02 | "…until the winter of 1851." (4.2–6.4 s) | A / T8 | date tab in the sky top-left | drift 0.3 % w/f | "1851" date tab, 6 f unfold @ VO stress, hold 4 s | VO gap before the line → tab lands | tab readable |
| P03 | "A ship arrived from the north." (6.4–11.0 s) | B / T2 | paper map bloom 36 f; vessel + wake path; cloud + shadow | slow push 3 % | place ribbon 12 f pop after land reveal | bed swells (unverified SFX) | map readable 4 s |
| P04 | "Its letters changed everything." (11.0–22.0 s) | B / T4 | book (36 f) → quill → letters stream → building + two-tier label | follow letters down | institution label 6 f unfold | VO; bed ducked −8 dB | building held 2 s |


---

## KRZ style bible — painted historical explainer (from the Rekohu reference)

Evidence IDs: `Lnnn` = local frame of clip `NN` (24 fps, 854×480 reference). `F0xxxxx` = source frame. Clip/event detail lives in `reference_analysis/sections/NN_analysis.md` and `reference_analysis/events.csv`. "Observed" = seen in opened frames. "Measured" = computed from frame data. "Inferred" = a likely construction method, not proven.

### 1. The five visual registers

The film switches between registers to signal what kind of information is on screen. The register changes are where hard cuts happen (hard cuts are rare: about 15 in the ~11 unique minutes of narrative excerpts; soft cuts/wipes at 08 L119, 10 L444, 18 L112, 24 L299).

| Register | Look | Used for | Reference |
|---|---|---|---|
| **A. Full painted scene** | Edge-to-edge painting, painterly light (sun haze, god rays, rim light), soft atmospheric depth, characters with clean shapes and painted shading, mostly lineless | Establishing places, encounters, named character introductions, emotional close-ups | 01, 04–05, 08–09, 13, 16–18, 21, 25 |
| **B. Cream-paper watercolour vignettes** | Warm cream/white paper ground; vignettes bloom with ragged, bleeding wet edges; empty paper is negative space; elements assemble from paint particles | Montage, cause and effect, chronology, metaphors, institutions and documents | 05 L463+, 06, 15, 17 L410+, 19 L439+, 20–23 |
| **C. Clean graphic / flat** | Flat colour, crisp shapes, stylised waves, cel-style eyes | Chapter punctuation, the owl, iconic objects | 14 S14-02, 16 S16-02, 24 S24-02 |
| **D. Loose wet night watercolour** | Visible paper, washes bleeding into cream, quick figures | Aftermath, chaotic or remembered events | 10 S10-01, 15 |
| **E. Symbolic ink and silhouette** | Black/plum ink clouds, silhouettes with glowing eyes, saturated red/magenta vs. cyan washes, line-art overlays | Threat, violence, fear, death; always non-graphic | 02, 06–07, 13 L036–L108, 16 S16-01, 17 L600+, 18 |

**House-canvas rule (for a light-blue explainer project):** keep the house canvas for standard explainer scenes. Use register A as a painted cutaway for places and people, B for montage/maps, and E only as a brief symbolic insert. In a fully painted production, use A as the base, B for paper chapters, and E for dark beats.

### 2. Palette logic

- **Sky/sea home key:** cyan → turquoise → deep blue sea; peach/pink/lilac cloud sky at golden hour; slate storm bands for foreboding (04–05, 14 L000–L108).
- **Night key:** indigo/navy sky, crescent moon, purple-pink horizon band, fire orange/yellow as the only warm accent (06, 10, 12, 18).
- **Threat key:** black/plum ink with red/magenta washes, set against cyan/green "life" washes (07 L132–L516). Red means danger or loss. It never stands for blood detail.
- **Paper key:** cream #F7EFD6-ish ground (estimated from frames; exact values not recoverable), with saturated washes inside vignettes.
- **Chapter titles each get one hue:** orange (LAND OF THE MISTY SUN, THE OUTSIDERS), purple (MĀORI ON THE MOVE), orange-red (TO FIGHT OR NOT TO FIGHT), coral on maroon (MAKING THE MYTH).
- **Data colour:** land coverage plus a progress bar showing loss as a shift from red to olive (22 L336–L408, bar to "3%"). Yellow highlight blobs pulse on map areas of emphasis (24 L216–L288).

### 3. Character design

- **Proportions:** adults in wide shots are about 6.5–7 heads tall with broad shoulders. Children run about 4–5 heads. Close-ups have large eyes with a bold upper lid/lash line, strong angled brows, defined nose bridge, and small mouth shapes. Faces are rounded and stylised, not caricature.
- **Rendering:** in register A, cel-like base colour with soft painted shading and a warm rim light from the scene light source (fire rim in 18 S18-03; sun rim in 13). Lineless or thin dark lines. Register B is looser watercolour with ink accents. Register C uses crisp dark outlines.
- **Moriori / Māori costume vocabulary (as depicted):** flax kilts (green, red), feather cloaks with white fringe and red/orange patterning (14 MATIORO), topknots with red/orange feathers, pendants (pounamu/bone), shell necklaces, moko lines across brow and cheek (14, 15), carved staffs/clubs (13 TOREA, 18 TOREA). Verify every cultural detail for your own subject with community or historical sources. Never copy these designs; derive your own.
- **European vocabulary:** naval officer (navy coat, gold epaulettes, white trousers: 16–17), sailors in red/navy with round hats (08–09), missionary/Victorian dress (20, 22), suits/fedora for later periods (23), a modern speaker at a lectern (24).
- **Modern bookend:** a child in pink cap and puffer vest, an adult's hand, and a translucent sepia ancestor figure (24 L617+, 25).
- **Scale continuity:** the same character returns at different scales and keeps the same costume silhouette. TOREA appears in 13 (wide, carved staff) and 18 (fire composite, club). Colour of the name ribbon is consistent per person: TOREA is orange in both.

#### Suggested rig (inferred from the visible motion; the reference shows mostly held drawings)

`root > torso > (head > [brows, upper_lids, lower_lids, eye_whites, irises, pupils, highlights, mouth_set(swap), hair/feathers]) , (shoulder_L > upper_arm_L > forearm_L > hand_L(swap)) , (shoulder_R ...), costume_overlaps(cloak_front, cloak_back), props(staff, club, basket), contact_shadow`.
Most acting is done with **pose swaps** (15 L036, L072), **eye-only animation** (16 L256–L292), **blinks** (18 L443, 25 L603), and **camera drift** over held drawings (14 L312–L719). Keep limb rigs simple. Spend the effort on faces and hands.

### 4. Staging grammar

1. **Three-tier depth.** Dark, cropped foreground observers (heads/shoulders on the bottom edge or a frame side) look at a lit midground subject, with the story object far behind (ship, fire, sail). Examples: 01 L380–L440, 08 L576+, 09, 16–17, 18 S18-03.
2. **Leading eyelines.** A pointing arm or a group's shared gaze leads to the reveal: man points at ships (01), adult and kids look at the rainbow (05), boy points at the ship (21), family watches the sail (13–14).
3. **Opposing eyelines for encounters.** Sailors wave toward shore while observers look toward the boat (09). A dialogue pair faces each other in 3/4 views (09 L509+, 12 S12-02).
4. **Speaker vs. listeners.** A frontal speaker with an open palm, with listeners as large foreground profiles (16 L468+, 17).
5. **Back views for witness figures.** These let the audience share the character's point of view (14, 21, 25).
6. **Camera reveals, not walk-ins.** Characters are found by the camera move (05 L180–L264, 13 L372–L408). They rarely walk into a held frame.
7. **Rest holds.** After a move, the composition settles for 1–4 s so it can be read (05 L373–L462 = 90 f; 22 L386–L459; 21 L541–L566).

### 5. Recurring motifs (derive your own equivalents)

- **Watcher eyes:** pairs of large eyes appear in ink clouds, owl-shaped clouds, the moon doubled into eyes, or an owl silhouette. They signal history watching or dread (08, 10, 18, 21, 22, 24, 25).
- **The owl:** a bright graphic owl appears mid-film (16) and a silhouetted owl with glowing eyes closes the film (25). Both are bookend guides.
- **Carved trees (dendroglyphs):** introduce the land (04), are passed in the montage (13, 22), and bookend the ending (25).
- **Rainbow:** hope; appears early (05) and at the end (25).
- **Fire:** community (10 bonfire), threat (12, 17, 18), and peace (06: weapons laid down in fire).
- **Symbolic substitution for harm:** skull-shaped steam for disease (19), chain-linked silhouette hands for captivity (20), rat and broken eggs for ecological damage (13), a newspaper headline for erasure (23), map colour and a bar for loss (22), a tear for grief (19).

### 6. Sensitivity rules (mandatory)

- Depict violence only through silhouettes, washes, fire, glowing eyes, and aftermath. No wounds, no gore, no bodies in detail. The reference's red drip marks are tiny and at frame edges. Keep them out unless the script needs them.
- Show real peoples with dignity. Use real names, spellings, and macrons exactly as in the sources (e.g. "MĀORI ON THE MOVE"). Verify period geography and indigenous place names.
- Never present an artist-made illustration as an archival document. Give archive inserts a distinct presentation (paper edge, caption, credit), and label artist recreations as such.
- Derive original motifs and designs from your own story. This skill teaches techniques; it is not a licence to reuse the reference's characters or artwork.

---

## KRZ timing and motion reference (measured)

All reference values were measured at **24 fps, 854×480**. Normalised values divide by frame width (854) or height (480). Scale factors to 1920×1080: ×2.248 horizontally, ×2.25 vertically. "Start values" are suggestions for a pilot, not measurements.

### Camera

| Behaviour | Reference measurement | Evidence | Start value @1920×1080/24 |
|---|---|---|---|
| Lateral truck, peak speed | 4–10 px/f (0.5–1.2 % width/f). Typical 4–6 px/f; fast wipes 8–10 px/f | 01 L384–L431 −10.4; 11 L480–L575 −8.0/−8.3; 13 L528 −9.4; 25 L96–L191 −7.9 | 9–14 px/f normal, 18–22 px/f during an occlusion wipe |
| Ease-in | Slow ramp over 6–12 s: 0.06 → 0.3 → 1.5 → 2.1 → 3.8 → 4.7 px/f per 2 s window | 04 L384–L719 | Bezier ease-in with ~70 % influence; never start at full speed |
| Ease-out | Long tail: 7.8 → 3.5 → 1.3 → 0.4 → 0.3 px/f over ~10 s | 03 L336–L671 | Ease-out with 80–90 % influence; let drift continue under the next VO line |
| Tilt | dy 2–4.7 px/f to move from a title/sky down to the subject | 03 L144–L287; 08 L192–L287; 16 L288–L383; 18 L144–L191 | 4.5–10 px/f vertical |
| Moving share | 85–100 % of frames have measurable motion; true holds are short | segments.json | Keep a 0.2–0.5 px/f drift on "holds" unless a deliberate stillness is wanted |
| Rest hold for reading | 1–4 s (25–90 f) | 05 L373–L462; 13 L653–L677; 16 L204–L237; 21 L541–L566; 22 L386–L459 | 1.5–3 s after each reveal |
| Parallax | Sky ≈ 0.25–0.3 × ground plane (01 L48–L143: top −0.33 vs mid −1.14). FG ≈ 1.3–1.4 × midground (18 L288–L335: −5.74 vs −7.93). FG occluders move ~2–3 × BG during wipes | motion CSVs | Depth multipliers: sky 0.25, far 0.5, mid 1.0, near 1.35, FG occluder 2.0–3.0 |

### Reveals and transitions

| Device | Timing | Evidence |
|---|---|---|
| Hard cut | Rare. Used on a register change (painted ↔ paper ↔ graphic) | 02 L507, 05 L463, 09 L509, 11 L193, 12 L384, 13 L113, 14 L183, 16 L255, 17 L410, 19 L439, 21 L525, 22 L420, 23 L245, 24 L617 |
| Dip to black, then vignettes | ~24 f down, then separate soft vignettes bloom over 48–96 f | 01 L648–L672, 02 L060–L170 |
| Watercolour vignette bloom | 24–60 f to read; edges ragged and bleeding; grows from 1 to 3 centres | 05 L564–L600, 19 L444–L492, 17 L420–L480 |
| Ink-splatter dark reveal | 24–48 f, grows from a frame edge with a particle edge | 05 L660–L708, 06 L156–L204 |
| Foreground occlusion wipe (foliage, cloth, black slab, body, trunk) | Occluder crosses in 24–48 f. Full cover lasts only a few frames. The new plate continues the same camera move | 11 L456–L600, 10 L436–L456, 18 L264–L300, 25 L120–L168, 22 L668–L700 |
| Dissolve under a persistent overlay | 72 f BG dissolve while the lens/tag stays; then the overlay fades in 12 f | 04 L276–L360 |
| Particle assembly (in) | 24–36 f; flakes converge into a figure or vignette | 15 L108–L144, L252–L276; 19 L576–L612; 20 L060–L132 |
| Particle disintegration (out) | ~90 f: first flakes L608, >50 % gone L624–L632, clear ~L696; flakes 4–12 px at 854 (0.5–1.4 % width), tumbling, drifting up-left; BG unchanged | 22 L600–L696; matte seen in 26 L276 |
| Wash takeover (mood flip) | Colour wash floods the frame in 48–96 f and carries new content | 06 L456–L540, 17 L600–L708 |
| Line-art then colour fill | Lines first, colour fills under them in 24–40 f | 09 L509–L552, 21 L588–L708 |

### Titles

| Property | Measurement | Evidence |
|---|---|---|
| Write-on speed | 12 letters in 20 f (≈1.7 f/letter), in stroke order | 21 L224–L244 |
| Write-on duration | 20–30 f to readable | 02 L515–L540 (readable F001139 = 47.5 s), 14 L114–L144, 11 L330–L360 |
| Rise behind horizon | Readable 6–12 f after first marks; the sea matte occludes the base | 08 L020–L036 |
| Readable hold | 3–7 s | 02/03 L540→L204 (~7 s), 08 ~3.5 s, 11 ~3.5 s, 14 ~1.6 s after completion (2.6 s from the first word), 21 ~11 s while the camera keeps moving |
| Exit | Leaves with the scene (camera tilt/pan); world-anchored, never a screen fade | 03 L204–L252, 11 L456–L504, 21 L300–L520 |
| Audio | Titles sit in VO breath gaps (RMS dips ≥12 dB below the clip median) | 03 dip L107–L121; 08 dip L091–L126; 14 dips L102–L109, L124–L128; 21 dip L245–L268 |

### Labels (ribbons, tabs, pins)

| Property | Measurement | Evidence |
|---|---|---|
| Unfold | Centre-out in **6 f** (partial word on frame 1, full text by frame 6) | 02 L084→L090 "1835"; 18 L300→L306 "KOCHE"; 20 L240→L246 "GERMAN MISSION HOUSE" |
| Pop-scale | Small to full in 12 f | 03 L408→L420 "NEW ZEALAND" |
| Pin line | Thin line grows up from the location, then the flag pops; ~24 f | 03 L636–L660 "REKOHU" |
| Readable hold | 2–7 s; typically 4–5 s | MATIORO ~4.3 s, KOCHE ~4.5 s, NZ ~5.5 s, TOREA (13) ~7 s, 1842 ~2 s, GERMAN MISSION HOUSE ~2.3 s |
| Exit | Collapse back to centre or shrink to a point in ~12 f; or leave with its anchor | 03 L552–L576, 20 L300–L324 |
| Anchor | Name → beside the head, on the open side, parented to the character. Date → sky, top-left/top-right. Place → geography/pin. Institution → under the building. Formal portrait → lower third | 13, 14, 18; 02, 13, 16; 03, 12; 20; 23 |

### Acting

| Beat | Measurement | Evidence |
|---|---|---|
| Human blink | **6 f**: close 3, shut 1, open 2; both eyes together | 18 L443–L448 |
| Owl blink (slow, characterful) | **9 f**: close 2, shut 5, open 2; second blink 7 f | 25 L603–L611, L702–L708 |
| Cloud-eye squint | 6–9 f; the eye shape flattens to a bar | 24 L306–L315, L381–L387; 08 ~L144 |
| Eye darts | 2 f transitions, 6–12 f holds between looks | 16 L256–L292 |
| Sustained stare | Close-up held 17 s with no blink; only push and tiny drift | 14 L312–L719 (mad 0.3–1.2) |
| Tear | ~30 f: bead 8 f → detach → run 10 f → trail fade 10 f | 19 L386–L416 |
| Pose swaps | Big pose changes every ~36 f in a performance | 15 L000–L096 |
| Hand prop action | Hand enters, places the object, exits in ~36 f | 11 L120–L156 |

**Codec caution:** I-frames make one-frame diff spikes (14 L433, L683; 16 L255). Always open the frames before logging a "blink" or "cut".

### Audio (measured envelope; sound identities unverified)

- A continuous music bed runs under everything. The clip minimum is −30 to −46 dBFS against a median of ~−18 dBFS. There is no true silence except at the film head.
- VO breath gaps (≥12 dB dips): median 7 f, p90 15 f. Clips 14, 23 and 24 have 7–8 gaps per 30 s; montage passages run nearly gapless.
- Spectral-flux onsets run about 1 per second, consistent with VO-paced cutting. Onsets fall within ±4 f of visual events at about chance rate, so **the data does not prove frame-locked SFX hits**. Verify by listening before copying any "whoosh on ribbon" convention.
- Pilot rule: put titles and big reveals in VO gaps, keep VO clear (duck the music bed 6–9 dB under VO), and keep SFX/ambience/music on separate editable tracks.

---

## KRZ animation templates

Each template lists: **layers** (back to front, named as they should be in the comp), the **reference range** it was measured from, **reference measurements** (854×480, 24 fps), **pilot start values** (1920×1080, 24 fps), estimated **easing**, and the **controls** to expose. Coordinates are normalised: x, y ∈ [0, 1] of the frame, origin top-left. Reference values are kept separate from start values. Tune start values to your VO.

---

### T1. Painted coastal / landscape reveal

**Reference:** 01 S01-01 (L000–L647), 04 S04-02 (L276–L719), 05 S05-01 (L000–L462), 13 S13-02, 25 S25-02.
**Reference measurements:** truck peaks at 4–10 px/f; ease-in over 6–12 s (04); rest hold of 90 f after the move (05 L373–L462); figures revealed by the camera (05 L180–L264); sky ≈ 0.25× ground speed (01 L48–L143).

**Layers:** `SKY_gradient`, `SKY_clouds_far`, `SUN_or_MOON`, `LIGHT_rays (add, 20–35 %)`, `HORIZON_headland`, `SEA_plate` (with `SEA_foam_strokes` animated), `TERRAIN_mid` (cliffs, grass), `ACTORS_mid` (each actor its own precomp; root at the feet), `BIRDS` (2–4 V-stroke gulls), `FG_grass_or_rocks`, `FG_occluder_tree` (optional carved trunk), `ATMOS_haze`, `GRADE`.
**Paint extent:** width = viewport + total camera travel + 10 % margin on each side. Clip 26 L588–L640 shows art far larger than the camera frame.

**Pilot start values:** camera travel 0.6–1.2 frame widths over 10–15 s. Depth multipliers: sky 0.25, far 0.5, mid 1.0, near 1.35, FG 2.0. Ease-in for the first 40 % of the move, ease-out for the last 30 %, then a 1.5–3 s rest. Gull glide at 0.1–0.2 % width/f. Foam strokes cycle every 36–48 f. Grass sway ±2–4° over 48–72 f, phase-offset per clump.
**Controls:** `cam_travel_x`, `cam_duration`, `ease_in_pct`, `ease_out_pct`, `rest_hold_s`, per-layer `depth_mult`, `light_ray_opacity`, `actor_reveal_order`.
**Verify:** step through every 12th frame. The horizon must stay level. No layer edge may enter the frame. Actors must keep foot contact with the terrain while the terrain scrolls (parent actor roots to `TERRAIN_mid`).

---

### T2. Coastal map + ribbon

**Reference:** 03 S03-02 (L288–L719), 04 S04-01, 12 S12-04 (L384–L719), 19 S19-02, 22 S22-02, 24 S24-01.
**Reference measurements:** ocean drift with clouds faster than the sea; land paints in bottom-up over ~24 f (03 L372–L396); NZ ribbon pops 12 f later (L408→L420) and holds ~5.5 s; pin line + flag ~24 f (03 L636–L660); lens inset scales up in 12 f and holds 48 f (04 L216–L276); BG dissolves under the lens over 72 f (04 L276–L348).

**Layers:** `PAPER_or_OCEAN_base` (depth gradient: shallow cyan → deep blue), `OCEAN_texture`, `REEF_shallows`, `LAND_<name>` (separate fill, `LAND_<name>_shade`, `LAND_<name>_outline`), `ROUTE_wakes` (stroke-reveal paths), `VESSEL_<n>` (sail icon) + `VESSEL_<n>_wake` (trail), `CLOUD_<n>` + `CLOUD_<n>_shadow` (offset down-right, blue at 40–60 %), `HIGHLIGHT_areas` (yellow pulse), `PIN_<place>` (line + flag), `LABEL_<place>`, `LENS_inset` (circular mask + dark rim), `CAMERA`.
**Pilot start values:** state the focal point before land enters (e.g. vessel at x 0.45, y 0.40). Land reveal 24 f. Label in at land reveal + 12 f. Readable hold ≥ 4 s. Cloud speed = 1.6× ocean. Wake trail length = 3–5 vessel lengths. Label cap height 3.5–4.5 % of frame height.
**Controls:** `land_reveal_dir`, `land_reveal_frames`, `label_text`, `label_anchor (x,y normalised to the map layer)`, `label_style (ribbon|tag|pin|paper)`, `route_progress (0–1)`, `cloud_speed_mult`, `lens_scale`, `lens_target`.
**Verify:** check spellings, macrons and period-correct geography against sources. Labels must sit in empty sea, never on coastlines.

---

### T3. Title integrated into scenery

**Reference:** 02 S02-02/03 S03-01 (sky title, tilt exit), 08 S08-01 (behind horizon), 11 S11-02 (purple brush, exits with pan), 14 S14-01 (stacked storm title), 21 S21-01 (written on a trunk).
**Reference measurements:** write-on ≈ 1.7 f/letter in stroke order (21 L224–L244); 20–30 f to readable; hold 3–7 s; exit by camera move; titles fall in VO breath gaps.

**Layers:** `BG_far` → `TITLE_lettering` (+ `TITLE_drips`) → `HORIZON_matte` or `FG_carrier` (trunk/sky) → `FG` → `ATMOS`. The coordinate space is the **carrier layer**: sky plate, horizon gap, or trunk. Parent the title to its carrier, not to the screen.
**Pilot start values:** write-on 1.5–2 f/letter with a 2–4 f overlap between letters. Drips grow 6–12 f after their stroke completes, then stop. Readable hold 3–5 s. For a horizon rise, start the title below the sea line and move it up 8–12 % of frame height over 12 f, with the sea occluding it.
**Controls:** `title_lines[]`, `line_scale[]` (stacked hierarchy, e.g. "TO / FIGHT / OR NOT TO / FIGHT" with small connector words), `hue`, `frames_per_letter`, `drip_amount`, `carrier_layer`, `exit_mode (camera|carrier)`.
**Verify:** the title must be fully readable for ≥ 2.5 s at output size. Check that its first visible mark lands in a VO gap.

---

### T4. Paper montage build (2–5 elements)

**Reference:** 05 L463–L719, 06 S06-01/02, 15 S15-02, 17 S17-02, 19 S19-02, 20 (all), 22 S22-01, 23 S23-02.
**Reference measurements:** vignettes bloom in 24–60 f with ragged wet edges; figures assemble from particles in 24–36 f; each grouping holds ≥ 1–2 s before the camera drifts on; elements arrive in narrative order (20: missionary → mission house + ribbon → book → quill → letters → assembly house).

**Layers:** `PAPER_base` (cream texture), then for each element `n`: `VIG_n_wash` (textured mask growing from a seed point), `VIG_n_art`, `VIG_n_label` (optional), plus `CAMERA` (slow drift 0.1–0.3 % width/f the whole time).
**Example timeline (5 elements, 12 s):**

| t (f) | Element | Mask growth | Opacity | Note |
|---|---|---|---|---|
| 0–36 | VIG_1 portrait | seed centre-right, 0 → 100 % in 36 f | 100 % | read hold to f 84 |
| 60–96 | VIG_2 place + ribbon | seed right, grows left | 100 % | ribbon unfolds f 96–102 |
| 132–168 | VIG_3 object (book) | from bottom-right soft edge | 0 → 100 % | |
| 168–216 | VIG_4 secondary action (letters stream) | path animation | — | camera follows down |
| 216–288 | VIG_5 consequence (building) | seed below, grows up | 100 % | label f 264–270 |

**Controls:** per element `seed_xy`, `grow_frames`, `edge_roughness`, `particle_assemble (on/off, frames)`, `hold_frames`, plus `cam_drift_vector`.
**Verify:** at most 2 elements may be in motion at once. Each must reach a still, readable state.

---

### T5. Character tableau and reaction

**Reference:** 01 L440–L640 (ensemble tableau), 09 (opposing eyelines), 13 L372–L576 (big FG character + name ribbon), 14 S14-03 (sustained stare), 16–17 (speaker vs listeners), 18 S18-03 (fire-lit subject + blink).
**Reference measurements:** blink 6 f (3 / 1 / 2) at 18 L443–L448; eye darts with 2 f transitions and 6–12 f holds (16 L256–L292); a 17 s close-up with no blink (14); ribbon in 6 f, beside the head.

**Facing pair layers:** `BG`, `CHAR_A` (3/4 facing right), `CHAR_B` (3/4 facing left), each with `head`, `brows`, `lids`, `irises`, `mouth_swap`, `hand_swap`, plus `LABEL_A`.
**Pair timing:** A speaks with a hand gesture (palm-open pose swap at the VO stress), B listens (slow 2–3 % head tilt toward A, one blink 10–20 f after A's line ends). Settle 24 f.
**Ensemble layers:** `BG_far` (ship/fire), `ENSEMBLE_mid` (4–8 figures in 2–3 scale rows, varied heights), `SUBJECT_lit` (rim light), `FG_observers` (dark heads/shoulders cropped by the bottom edge, 1.35× parallax), `EMBERS/ATMOS`.
**Pilot start values:** blink 6 f human, 8–9 f for a slow or creature blink; first blink ≥ 36 f after the shot starts; 1 blink per 3–5 s in calm shots, none in held "stare" shots. Eye dart transition 2 f, holds 8–12 f. Name ribbon 6 f unfold, 4–5 s hold, parented to the head layer.
**Controls:** `gaze_target (x,y)`, `blink_frames[]`, `blink_style (human|slow)`, `pose_swap_frames[]`, `label_text`, `label_side`, `rim_light_color`.
**Verify:** check every frame of each blink at native size. The lids must cover the irises fully on the shut frame. Nothing may detach at the neck or wrists during the push.

---

### T6. Recurring eye / silhouette reveal

**Reference:** 06 L156–L204 (glowing-eye silhouettes), 10 L264–L432 (eyes in an ink cloud), 16 L108–L237 (red-eyed busts), 18 L000–L108 and S18-03, 22 L480–L504 (moon becomes eyes), 24 L299–L420 (owl cloud), 25 L552–L719 (owl silhouette); comp layers in 26 L360–L470.
**Reference measurements:** a second disc fades in over 24 f to turn the moon into eyes; cloud-eye squint 6–9 f; owl blink 9 f (2 / 5 / 2). Production view: separate lid strokes, sclera + iris + pupil, highlight, glow and embers (26 L384).

**Layers:** `ATMOS_back`, `SHAPE_body_or_cloud` (ink/cloud with feathered edges), `EYE_L/R_sclera`, `EYE_L/R_iris`, `EYE_L/R_pupil`, `EYE_L/R_highlight`, `EYE_lids_top/bottom` (shape layers animated to a horizontal bar), `EYE_glow` (add, blur 20–40 px), `EMBERS`, `FG_silhouettes`.
**Pilot start values:** reveal the shape over 36–60 f, eyes open 12 f later, hold 2–4 s, one slow blink (9 f), then dissolve with the cloud over 24 f. Glow pulse ±10 % over 48 f.
**Controls:** `eye_spacing`, `iris_color`, `glow_intensity`, `blink_frames[]`, `shape_source (cloud|ink|moon|owl)`.
**Use your own motif** derived from your story (an animal, a landmark, an object). Do not reuse the owl/moon-eye designs.

---

### T7. Particle transition (disintegrate / assemble)

**Reference:** 22 L600–L696 (disintegrate), 14 L264–L300 (waka → portrait), 15 L108–L144 (assemble), 19 L576–L612; control matte in 26 L276.
**Reference measurements:** first flakes at L608; > 50 % gone by L624–L632; clear by ~L696 (≈ 90 f total); flakes 4–12 px at 854 (0.5–1.4 % width), tumbling, carried up-left by wind; colour sampled from the character; background edges unchanged.
**Inferred implementation:** an animated fractal-noise/cell matte whose threshold sweeps across the character (white region spreads). Pixels inside the advancing edge are emitted as particles (layer-colour sampling) and removed from the source layer.

**Layers:** `BG_plate` (must be complete behind the character), `CHAR_source`, `MATTE_noise` (fractal or cell noise; animate `threshold` 0 → 1; optional directional gradient), `PARTICLES` (emitter = matte edge; colour from `CHAR_source`), `FG_wipe` (optional trunk entering to carry the cut).
**Pilot start values:** 72–96 f total. Edge feather 6–10 px. Particle size 10–28 px at 1920, lifetime 36–60 f, initial velocity 2–5 px/f up-left plus turbulence, spin ±90°/s, opacity fade over the last 40 % of life. Density high at onset, tapering. For assembly, reverse the time or invert the matte.
**Controls:** `onset_frame`, `sweep_direction`, `sweep_frames`, `particle_size_range`, `lifetime`, `wind_vector`, `turbulence`, `density_curve`.
**Test:** render with a static, sharp-edged BG. Difference the BG region between the first and last frames: it must be ~0 outside the character's matte.

---

### T8. Text / map / gesture sync card

For each timed beat store:

```json
{
  "beat_id": "B07",
  "vo_cue": {"text": "…in 1835…", "in_s": 41.20, "out_s": 43.05, "stress_word_s": 41.62},
  "event_frame": 989,
  "visual_hierarchy": ["date_tab", "ship", "observers"],
  "label": {"text": "1835", "style": "date_tab", "anchor_layer": "SKY", "xy": [0.12, 0.14], "unfold_f": 6, "hold_f": 96},
  "label_room": "top-left sky clear 0.05–0.30 x, 0.06–0.22 y",
  "gesture": {"layer": "CHAR_A/hand_R", "pose_swap_frame": 992},
  "sfx_estimate_frame": 989,
  "sfx_verified": false,
  "end_state": "tab held; camera drifting right 0.3 % w/f",
  "assets": ["SKY_dusk_01", "SHIP_3mast_02", "CHAR_A_v3"],
  "reference_evidence": ["02 L084–L090", "16 L384–L396"]
}
```

Rules: the event frame lands on or up to 2 f after the VO stress word. Labels never compete with another motion in the same 12 f. Every beat ends in a readable state.

---

## Reference clip catalog (Rekohu 26-clip pack)

Each clip is 720 frames at 24 fps, 854×480. Source time = source_in + local frame / 24. Source frame F = round(source_s × 24) − 1. Full per-frame notes are in `reference_analysis/sections/NN_analysis.md`. Use these as lookup targets when you need a precedent.

| Clip | Source | Shots (local frames) | Best precedent for |
|---|---|---|---|
| 01 | 0–30 s | S01-01 L000–647 coast truck → warrior tableau; S01-02 L648–719 dip to black | T1 coastal reveal, FG observers, tableau hold |
| 02 | 25–55 | S02-01 L000–506 dark vignettes, 1835 tab, top-down struggle; S02-02 L507–719 brush title | dark vignette blooms, date tab unfold, sky title |
| 03 | 46–76 | S03-01 title hold/tilt; S03-02 L288–719 ocean map, NZ ribbon, REKOHU pin, lens | T2 map + ribbon, cloud shadows |
| 04 | 66–96 | S04-01 lens inset; S04-02 L276–719 dissolve to carved-tree coast pan | dissolve under overlay, ease-in pan |
| 05 | 89–119 | S05-01 coast pan + rainbow + 90 f rest; S05-02 L463+ cream canoe, vignettes | staggered reveals, rainbow sweep, ink-splatter reveal |
| 06 | 110–140 | S06-01 canoe; S06-02 night vignettes; S06-03 L552+ elder NUNUKU WHENUA, fire | glowing-eye silhouettes, smoke, name tab, weapons in fire |
| 07 | 136–166 | S07-01 tilt; S07-02 silhouettes on red/cyan washes; S07-03 crowd + albatross | wash collision, line-art overlay |
| 08 | 241–271 | S08-01 THE OUTSIDERS behind horizon; S08-02 owl cloud → ship → HMS CHATHAM; S08-03 rowboat | horizon title, cloud eyes, ship scale |
| 09 | 260–290 | S09-01 boat-to-shore blocking; S09-02 L509+ line-art dialogue pair | opposing eyelines, line → colour |
| 10 | 298–328 | S10-01 night carry; S10-02 bonfire + watcher eyes; S10-03 L444+ tabletop charts | FG cloth wipe, chart layering, pins |
| 11 | 323–353 | S11-01 hand places ship; S11-02 MĀORI ON THE MOVE; S11-03 L456+ foliage wipe | prop hand, purple title, FG foliage wipe |
| 12 | 350–380 | trade goods; night dialogue; burning village; S12-04 L384+ route map | migration routes, place tags |
| 13 | 410–440 | S13-01 rat/eggs; S13-02 L113+ long pan, TOREA, 1832 | name ribbon parented to character |
| 14 | 439–469 | S14-01 TO FIGHT OR NOT TO FIGHT; S14-02 graphic waka; S14-03 L264+ MATIORO close-up | stacked title, particle transform, sustained stare |
| 15 | 478–508 | S15-01 haka/pūkana pose swaps; S15-02 particle montage | pose swaps, particle assembly |
| 16 | 520–550 | S16-01 red-eyed busts; S16-02 L255+ owl eye darts; S16-03 ship 1835, officer | eye darts, tilt reveal, speaker staging |
| 17 | 543–573 | S17-01 officer speech pan; S17-02 L410+ family → village fire | FG listener parallax, mood-flip wash |
| 18 | 599–629 | S18-01 cloud eyes; S18-02 campfire pan; S18-03 L264+ fire composite, KOCHE, blink, TOREA | 6 f blink, FG slab wipe, fire comp |
| 19 | 681–711 | S19-01 grief profile + tear; S19-02 L439+ island map, flag, 1842, crates | tear, symbolic substitution |
| 20 | 718–748 | chain hands + missionary; mission house + ribbon; book/quill/letters/assembly house | T4 paper montage, two-tier label |
| 21 | 767–797 | S21-01 MAKING THE MYTH on trunk; S21-02 L525+ balance-scale metaphor | title on carrier, line-draw metaphor |
| 22 | 818–848 | pillars + couple; S22-02 map colour + 3 % bar; S22-03 L420+ moon eyes, particle dissolve | data map, T7 particles |
| 23 | 852–882 | handshake, TAME HOROMONA REHE, newspaper; S23-02 L245+ TV inset, book map | lower-third portrait label, archive-style insert |
| 24 | 892–922 | speaker + map overlay; owl cloud blinks; S24-03 L617+ modern child | map emphasis, modern bridge |
| 25 | 920–950 | hand-off; ancestor on path + rainbow + carved trunk; owl blinks | bookend callbacks, 9 f owl blink |
| 26 | 998–1028 | production montage (behind the scenes) | layer/matte evidence only; not a style source |
