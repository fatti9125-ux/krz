# Aral map-scene reference: style bible

Source: `refs2/aral/Aral_Map_Scene_Style/` (18 clips, 1920x1080 at 24 fps, mono AAC; the master was 3840x2160). All numbers come from frames decoded with ffmpeg. They are in 1080p pixels and normalised x/W, y/H. Times are local to each clip, with the source time in brackets where useful. Frame-level ledger: `scene_progression.csv` (67 rows). Full-resolution evidence frames: `evidence/<clip>_<t>.png`. Comparison stills: `stills/`.

How the numbers were made (scripts are in the session scratchpad, not kept):
- **Map camera.** An ORB/RANSAC similarity per frame finds cuts and when the camera moves. A direct SIFT match from the first to the last frame of each continuous segment gives the totals. Chaining the per-frame estimates under-reports zoom (S01 chained 1.71x against direct 1.89x; S04 chained 1.007x against direct 1.126x), so only the direct figures are quoted.
- **Icons and labels.** Multi-scale template matching tracks them. ROI luma/white-fraction time series give the fade frames. Row and column masks give the type heights.
- **Audio.** `audio_cues.py` gives the envelope and spectral-flux onsets only.

Tags: **OBSERVED** means measured in the decoded frames. **INFERRED** means an interpretation or a production guess.

---

## 1. Base imagery and frame occupancy

| Rule | Evidence | Tag |
|---|---|---|
| The overhead base is satellite-photo imagery, not painted. Land is tan/ochre (median #BBA076 to #BFA57B in the lake shots) with relief texture, river traces and white salt flats. In the continental view (S01) the north turns green/olive (median #937F44) and the Caspian is deep blue (#144459). | S04 8.333, S02 10.833, S01 12.667 | OBSERVED |
| Aral water is a deep teal (median #1F4E46 to #204F47) with darker bathymetric streaks and lighter shallows. A thin white/cream stroke traces the 1960 coast in S02 and S04. In S03 a white dotted line marks the "approx. 1960 shoreline" with a small caption. | S02 0.667, S03 1.583 | OBSERVED |
| Contrast is moderate and natural. Luma p5/p50/p95 is 57/157/197 (S04, land-dominant) and 50/81/193 (S02, water-dominant). The map carries no vignette, haze or texture overlay. | stats on S04 f200, S02 f260 | OBSERVED |
| The lake is framed big. In wide lake shots it spans about 40-45% of frame width (S02 x0.28-0.69; S04 x0.33-0.73) and nearly the full height. In island shots the water fills about 60-75% of the frame. The lake sits centre or right-of-centre, leaving the left 25-35% as open land for titles, years and the folder (S04 title at x0.125-0.26; S08 folder at x0.16-0.38; S03 and S04 years lower-left). | S04, S08, S03 | OBSERVED |
| Different years are separate imagery states: 1960 full, 2000 split, 2014 residual. They swap by cross-dissolve at a fixed framing, not by an animated coastline morph (see §5). | S03 1.417-1.833 | OBSERVED |
| The map framing is re-oriented between shots. Hard cuts carry rotation changes of about 3-5° (S02 cut -4.7°; S04→S05 -3°), and slow 3-6° rotations happen inside shots. | pairmatch | OBSERVED |
| The S12 footer reads "Map imagery NASA Earth Observatory · USGS Landsat". This is on-screen text only; the provider has not been verified. | S12 7.333 | OBSERVED (text), provenance unverified |

## 2. Labels, markers and leaders

**Type hierarchy (OBSERVED, cap or numeral height at 1080p):**

| Tier | Examples | Size | Colour and treatment |
|---|---|---|---|
| Photo place title | "Kantubek" (S09) | 74 px | White/cream bold sans with a soft dark drop shadow, left-aligned at x0.12, y0.46-0.53 |
| Year stamp | 1988 (S01) 71 px; 1971 (S11) 69 px; 1936 (S07) 67 px; 1954 (S08) 62 px; 2014 (S03) 50 px; 1960 (S04) ~50-55 px | 50-71 px | Cream (248,237,200) #F8EDC8, condensed bold numerals, soft shadow, screen-locked on open land or the photo foreground |
| Primary map title / area figure | "Aral Sea" (S02, S04) ~50 px; "68,000 km²" ~50 px | ~50 px | White, bold (S04 reads condensed), soft shadow |
| Emphasised place name / code name | "Vozrozhdeniya" (S05) ~45 px (398 px wide); "Aralsk-7" ~45 px | 45 px | White bold |
| Ship name | "Lev Berg" (S11) | ~40 px | White/cream bold, no leader |
| Secondary place labels | "Sverdlovsk" and "Aral Sea" (S01) 25 px; "Vozrozhdeniya" (S02) 34 px; S03/S08/S10 ~25 px | 24-34 px | White bold, soft shadow, mixed case |
| Subtitles / meaning line | "About 1,500 residents" 28 px; "World's fourth-largest lake" ~20 px; "“Rebirth”" ~25 px | 20-28 px | White; "Rebirth" is pale gold (230,206,150) #E6CE96 in curly quotes |
| Country names | KAZAKHSTAN, UZBEKISTAN (S04) | ~20-22 px | All caps, very wide tracking (~0.5 em), white |
| Footnotes | "Schematic route", "Illustrative reconstruction", map credit | 11-14 px | Small regular weight, bottom-left or bottom-right corners, about 0.93-0.95 H |

- **Font family is not identified (INFERRED).** It is a neutral grotesque, Helvetica/Arial-Bold-like. Year numerals and some titles look condensed.
- **Labels are mixed case except country names (OBSERVED).** There is no outline stroke, only a soft dark shadow offset down-right by a few px.

**Pin anatomy (OBSERVED; build order in §6):**
- **Land/place pin (S01 Sverdlovsk).** Gold dot about 10 px. Amber leader about 3 px. The leader runs at a diagonal from the dot to the label and ends in a short horizontal tail under the label's last letters. An expanding gold ring pulses once (about 0.4-0.55 s).
- **Water pin (S01, S02 "Aral Sea").** Pale-cyan dot with ring (183,232,225) #B7E8E1, a pale-cyan leader (with an elbow in S01) and a cyan pulse ring.
- **Island pin.** Gold island outline (224,183,113) #E0B771, about 3 px in S02 and about 6 px at the closer S10 zoom (it may scale with the map: INFERRED). Gold dot with dark ring. Straight or gently curved gold leader. In S10 the pulse is crimson/dark red before settling to gold, which reads as an alarm emphasis (INFERRED intent).
- **Ship name (S11) has no leader.** Year labels, titles, the folder and Aralsk-7 have no pins.

**Attachment (OBSERVED, measured against direct SIFT map transforms):**
- **Pins are geo-anchored.** The S01 Aral marker projected from 8.0 s to 12.667 s lands at (0.521,0.740); it was observed at (0.521,0.742).
- **Label size stays fixed on screen.** The S02 "Aral Sea" width is 226→230 px while the map zooms 1.18x. The S05 name is 397→394 px while the map zooms about 1.25x.
- **Label offset from the pin is also fixed on screen.** The S01 offset is (-170,+27) px at map zoom 1.42 and (-167,+28) px at 1.71. Pins behave like billboards.
- **Years, titles, the folder, Aralsk-7 and footnotes are screen-locked.** "1988" keeps the same bbox through the photo push.
- **The S11 "Lev Berg" label is map-anchored, not vessel-anchored.** It moves 0.02 H while the vessel moves 0.42 H past it.

## 3. Routes and paths

| Rule | Evidence | Tag |
|---|---|---|
| The train route is a warm-cream dash (253,229,187) #FDE5BB. Dashes are 17-19 px with 11-12 px gaps and the stroke is about 5 px wide (FWHM). The dash length stays the same in screen px across map zoom 1.1 to 1.89, so the stroke is drawn in screen space. | S01 f120 vs f304 | OBSERVED |
| The vessel wake is a pale-cyan/white dash, about #BDEAE5, with 12 px dashes, 8 px gaps and a 3-4 px stroke. It is slightly curved toward the destination. | S11 f200; S03, S07 | OBSERVED |
| The route belongs to the moving icon. The dash line grows from the origin pin, its head stays at the train's rear (or the vessel's stern) every frame, and the tail stays at the origin. Nothing is drawn ahead of the vehicle. | S01 2.79-8.6; S03 6.9-9.25; S07 4.0-7.4; S11 3.3-8.3 | OBSERVED |
| The border (S04) is a dashed amber/cream double-tone line. It grows as a path from the south-east across the lake to the west over about 0.8 s (f242-262), after a clean-plate cut. | S04 10.083-11.0 | OBSERVED |

## 4. Cutout icons: animals, vehicles, folder

| Rule | Evidence | Tag |
|---|---|---|
| Animals and vehicles are photo-real cutouts with a light (white/cream) keyline. Map keylines run 2-4 px: train 2 px (FWHM, peak luma about 175, a cream semi-opaque line), gull 3 px, S04 saiga about 4 px. On the flat cross-section the S06 saiga keyline is 6 px. | S01 f063 profile; S02 f260; S06 f150 | OBSERVED |
| Contact shadows appear only on land animals and the human: a soft dark ellipse under the saiga hooves (S04 map, S06 stage) and a faint olive patch beside the researcher's boots (S12). The train, vessel, gull and fish have no shadow. | S04 8.333; S06 6.250; S12 7.333 | OBSERVED |
| Icons are sized for legibility, not geography, and their size is fixed on screen. Train width 307-320 px (0.16 W) at map zoom 1.0 and 1.89. Vessel width 300-315 px (S03, S07) and 345 px (S11). Gull wingspan 180-230 px. Fish 95-120 px. Saiga adult about 180 px wide on the map and about 210 px tall on the stage. | template scale ≈1.00 throughout | OBSERVED |
| Icon position follows the map. After arrival the train is pinned at its rear-bottom route-head point: the projected pin plus a fixed screen offset matches within 3 px. The S02 gull follows the map transform within about 0.01 W. | S01 8.6-12.7; S02 8.25-12.75 | OBSERVED |
| Vehicles never rotate to the path heading. The S11 vessel's bow faces right while it travels north. The train faces right while it travels south. | template rot 0 throughout | OBSERVED |
| Gull motion is a fast ease-out slide-in (250-440 px in 0.5-0.67 s), then a hover or slow drift (4-40 px/s), a ±0.02 H bob and a wing-angle oscillation (period about 0.6-0.7 s; template scale 0.85-1.08). Whether the wing motion is mesh warp or sprite swap is not determined. | S02 7.5-12.8; S06 1.6-8.5 | OBSERVED motion; method INFERRED |
| Saiga motion is a short slide in its facing direction (70-85 px over 0.6-0.75 s, ease-out), then a fully static hold. No leg cycle appears: the template stays identical from 1.25 to 8.25 s. | S04 1.54-2.2; S06 0.42-1.25 | OBSERVED |
| Fish fade in staggered about 5 frames apart and drift slowly. In S06 the school swims left about 0.09 W, then back. | S02 8.79-9.33; S06 3-8.5 | OBSERVED |
| The folder (S08) is the only flat-vector icon on the map: a manila folder with a document card and check mark, a dark outline and a soft shadow, about 0.22 W. It fades in with a slight scale-down/settle. | S08 0.125-0.375 | OBSERVED |
| Staging errors present in the reference, not to copy: the S04 saiga's hooves overhang the water at the shoreline, and in S07 and S11 the vessel parks on top of the island and hides its marker. | S04 8.333; S07 6.917; S11 8.333 | OBSERVED |

## 5. Transitions and camera

- **The video uses only hard cuts and dissolves (OBSERVED).** No wipes, whip pans or morphs.
  - **Representation changes are single-frame hard cuts.** Photo→map (S01 f62, MAD 67.8), map→cross-section (S06), map→photo (S09, S12).
  - **Map-to-map jump cuts:** punch-in 1.32x (S02 4.75), 1.81x (S03 4.29), pull-back 0.50x (S03 9.33), and a clean-plate re-frame (S04 9.54, scale 0.99, all overlays removed).
  - **Date states are cross-dissolves at a locked framing:** about 10 frames (S03 f34-44; f67-76). The year text swaps within about 2 frames, or as a dip-fade of about 0.35 s (S08 f140-148).
- **Map camera (OBSERVED, direct SIFT totals).** Almost every map shot runs a slow continuous push with a little rotation:
  - 1.05-1.25x over 5-11 s (about 1-2.5%/s) with 3-5° rotation: S02 1.21x/1.25x, S03 1.13x/1.12x, S04 1.126x, S07 1.177x, S08 1.049x, S11 1.087x.
  - Hero moves: S01 1.89x with +6.4° over 10 s (avg about 6.6%/s, ease-in-out, peak about 10%/s at 6.5 s, travelling south to the destination); S05 1.69x with +4.8° over 8.6 s.
  - One pull-out: S10 0.891x with -2.9°.
- **Photo plates get a gentle push:** S01 1.058x ease-out over about 2 s, S09 1.091x over 10.3 s, S12 1.077x over 7.3 s. None rotates.
- **The S06 cross-section is locked off** (bank pixels identical from f0 to f204).

## 6. Build patterns and cadence (OBSERVED unless marked)

**Label build micro-sequence.** It recurs for every pinned label: S01 ×2, S02 ×2, S03, S05, S10.
1. Optional island outline. Then the dot or marker pops in 1-2 frames.
2. Optional pulse ring, 0.4-0.55 s.
3. The leader draws outward from the pin in 2-4 frames.
4. The label opacity-fades in 3-5 frames (0.125-0.21 s), with no slide and no scale.

Total from dot to readable label is 0.17-0.7 s. Unpinned text (years, titles, subtitles, names) uses only the 3-5 frame fade. Some year stamps and the folder enter with a small scale-down settle while fading (S03 1960, S08 folder, 6-10 frames).

**Shot-level build patterns:**
- **Establish → locate → travel → arrive (S01).** Photo with year (2.6 s) → hard cut to the continental map with the vehicle already present → origin pin (+0.08 s) → footnote (+0.33 s) → vehicle travels with a growing route for 6 s, slowing to a stop → destination pin lands as the vehicle arrives (7.75 s) → about 4 s hold while the camera keeps pushing toward the destination.
- **Lake → name → pin → closer → name → wildlife (S02).** Primary label at 0.54 s → island marker at 1.9 s → punch-in cut at 4.75 s → island outline and name at 5.5 s → gull at 7.5 s → staggered fish at 8.8-9.3 s → 3.5 s hold.
- **Then → now comparison (S03).** Three dated states held about 1.4 s each at a locked frame, joined by 0.4 s dissolves → cut in to a past-state detail (vessel voyage, 3.3 s) → cut back out to the present state with land animals on the dry bed.
- **Title → date → fauna stack → statistic (S04).** Elements arrive about every 0.25-1.0 s at a static framing: title 0.33 → year 1.29 → saiga 1.54 → subtitle 2.29 → gull 3.29 → fish 4.08 → subtitle-to-area swap 5.0 → island marker 6.96 → hold. Then a clean-plate cut resets to political geography (border plus country names) on the same map.
- **Name → meaning (S05).** Pin 0.4 s → wildlife 1.0 s → large name 3.0 s → fish 4.5 s → gold meaning line "Rebirth" 7.5 s → 2.2 s hold, all during one long 1.69x push.
- **Overhead → cross-section (S06).** Hard cut to an empty vector stage (0.4 s) → land animals 0.42/0.83 s → bird 1.58 s → fish 2.96/3.6 s → about 4.8 s hold with idle motion. Each animal stays in its zone: hooves on the bank lip, gull in the sky band, fish below the dashed surface line.
- **Date → vehicle → voyage → arrival (S07, S11).** Year at 0.7-0.8 s → vessel fades in place at 1.7-2.3 s → sails with a growing wake for 4.8-5.8 s → name label mid-voyage (S11 4.96 s) → arrival at the end of the shot.
- **Document → date → place → date change → codename (S08).** Folder and year at 0.13-0.38 s → island name 2.75 s → year swap 5.83 s → "Aralsk-7" 7.63 s → 3.2 s hold.
- **Location photo → title → subtitle (S09).** Footnote 0.33 s → title 1.88 s → subtitle 4.5 s → 5.8 s hold under a slow push.
- **Character beat (S12).** Empty deck for 3 frames → figure fades in over 8 frames (0.13-0.46 s) → about 7 s of standing pose variation.

**Cadence numbers:**
- **Shot lengths.** Map shots run 2.4-12.7 s, median about 8.5 s. Photo and stage shots run 7.4-10.3 s.
- **New-element spacing.** New informational elements arrive about 0.25-3 s apart; the typical gap is about 1.0-1.5 s.
- **Final holds.** The last new element of a shot is held 1.2-5.8 s, typically 2-4 s.
- **Layer lifetime.** Labels and icons are almost never removed mid-shot. They persist until the next cut. The exceptions are the S04 subtitle swap and the S03/S08 year swaps.

**Overall chapter grammar (INFERRED from the 12 sequences):**
1. establishing photo + year
2. locate on map (pin, route, vehicle)
3. lake identity + wildlife
4. date-state comparison
5. scale statistic + wildlife
6. political border
7. island name + meaning
8. side-view ecological cutaway
9. dated voyages
10. document + codename
11. location photo + title/subtitle
12. map return with alarm pulse
13. named ship voyage
14. character on deck

## 7. Cross-section (S06/D04)

- **Construction (OBSERVED).**
  - **Sky:** flat #DDE4CB.
  - **Sun:** flat pale-yellow disc #FEEEBB, about 156 px across, with an #E9D098 ring about 8-10 px wide, at (0.78,0.16).
  - **Background bands:** a flat far-land band #D7C8A0 at y about 0.36-0.50, with sage hill silhouettes #B6C09A.
  - **Banks:** two flat brown banks #7E7056 / #8A785A, each topped by a tan lip band #B8A981 about 20 px thick.
  - **Basin:** V/U-shaped, filled with a vertical linear gradient from #51867F at the surface (y≈0.53) to #273E47 at the frame bottom, with a light dashed surface line and small bubble dots.
  - **Lighting:** no texture and no lighting on the shapes; the only depth cue is the gradient.
- **Animals are the same photo-cutout family as the map icons** (keyline, contact shadow on the saiga), placed at stage scale.
- **The camera is locked.**

## 8. Photo-style plates

- **S09 settlement (OBSERVED).** Photo-real, AI-generated-looking golden-hour scene: single-storey whitewashed and red-brick houses, corrugated roofs, dirt road, steppe shrubs, sea horizon at about 0.46 H, sun at the right edge, warm orange grade. Title, subtitle and footnote as in §2. No animated elements were detected in the plate.
- **S01 train (OBSERVED).** Photo-real diesel freight train in warm low sun. The year stamp sits lower-left on the foreground.
- **S12 deck (OBSERVED).** Weathered wooden deck, white rusty railing, wheelhouse at the left edge, teal sea, pale cliffs on the horizon (about 0.36 H), soft daylight.

## 9. Human cutout (S12/D06)

**Observed:**
- **Figure and keyline.** Natural-proportion adult in a khaki overshirt with rolled sleeves, white tee, grey trousers and dark boots. The light-cream keyline is about 3 px (peak luma about 240). The figure is about 535 px tall (0.49 H) at 0.5 s and grows to about 610 px.
- **Pose changes.** The head turns from 3/4 screen-right (0.46-1.8 s) toward camera (about 4.1-5.0 s) and back to screen-right (5.5-7.3 s). The viewer-right forearm, bent at the elbow, shifts slightly and the hand lifts toward the rail by about 6-7 s.
- **What does not move.** Legs and feet stay fixed: no step, no walk cycle. Mouth movement could not be verified at 1080p.
- **Keyline tracking.** The keyline follows the changing silhouette, so a per-frame matte and stroke are likely (INFERRED). The figure layer could be a generated video or a puppet; the decoded frames do not settle which (see §11).
- **Layer drift.** The figure layer has its own push (head/boot template scale 1.12-1.14x against a plate push of 1.076x). The boots slide about +35 px right and about 52 px up relative to the deck point under them across 7 s, which is a contact error. The faint olive shadow patch does not travel with the boots convincingly.

## 10. Audio (envelope only)

- **OBSERVED.** Continuous programme audio runs throughout (median about -19 to -27 dBFS per clip). The only near-silences are S01 frame 0 (-57.7 dBFS) and a dip in S12 (-64 dBFS). Spectral-flux onsets come every 0.3-1.5 s.
- **Onsets near cuts.** Some onsets fall within 1 frame of a hard cut: S01 2.625 (cut 2.583), S02 4.708 (cut 4.75), S03 9.292 (cut 9.333).
- **Onsets near entries.** Some fall near element entries: S06 0.5 (saiga 0.42), 1.458 (gull 1.58), 2.833 (fish 2.96).
- **Not identified.** Onset identity (speech, SFX or music) is unverified. Nothing was listened to or transcribed.

## 11. Evidence limits

- These are 1080p re-encodes of a 4K master, so thin-line widths (keylines, leaders, dashes) carry about ±1 px uncertainty. Pixels a third the width of a keyline are not resolvable.
- Shot boundaries and fades are frame-exact within these files; mapping to source times may be off by about one frame (pack note).
- Contact sheets made with the ffmpeg `fps=2` filter mislabel times by up to about 0.25 s. All times quoted here come from frame-indexed grabs instead.
- Per-frame camera chaining under-reports slow zooms. Only direct start-to-end SIFT totals are quoted. Ease profiles are qualitative, drawn from the per-frame rate curves.
- **Unidentified:** font family, map provider (beyond the on-screen credit text), whether images are generated or stock, rig method (mesh, sprite or video) for the gull wings and the human, and gull/fish species.
- **Not checked as facts:** dates, figures and names (1936, 1948/1954, 1971, 68,000 km², "About 1,500 residents", Lev Berg, Aralsk-7) are on-screen text only.
- Audio identity is unverified (envelope and onsets only). No claims are made about narration content or sound effects.
- Behaviour outside these 120 s is not represented.
- Saiga legs and fish fins showed no articulation in the sampled frames. Very subtle motion below template sensitivity cannot be ruled out.
