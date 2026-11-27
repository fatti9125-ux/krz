# Clip 26 — Behind the Scenes Particles and Eyes

Source 998–1028 s (F023951–F024670). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 74 frames; remaining 646 decoded/measured only. Audio: envelope measured, not listened.

> Production montage / support plea. Not main-story style evidence; used only to confirm layer and effect hypotheses.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S26-01 | L000–L007 | 998.000–998.333 | Editor UI still |
| S26-02 | L008–L129 | 998.333–1003.417 | Chart composite layer build + support caption |
| S26-03 | L130–L359 | 1003.417–1013.000 | Particle breakup in compositor; noise matte |
| S26-04 | L360–L479 | 1013.000–1018.000 | Eye composite layers |
| S26-05 | L480–L587 | 1018.000–1022.500 | Silhouette/colour comp with frame guide |
| S26-06 | L588–L647 | 1022.500–1025.000 | Tall canvas under camera rect |
| S26-07 | L648–L719 | 1025.000–1028.000 | Depth-plate build of trunk scene |

Hard-cut candidates (mad / hist): L008 (60.3/0.7), L130 (49.4/0.82), L271 (13.9/0.14), L278 (10.7/0.08), L357 (32.2/0.56), L382 (9.0/0.03), L429 (13.3/0.04), L471 (55.0/0.32), L533 (45.3/0.25), L543 (26.5/0.2), L554 (12.9/0.05), L556 (10.5/0.03), L579 (9.1/0.05), L586 (64.9/0.38), L614 (11.5/0.05), L638 (17.1/0.02), L639 (15.1/0.04), L646 (179.7/0.9), L655 (11.3/0.23), L667 (64.5/0.45), L669 (4.2/0.29), L674 (25.2/0.14), L676 (51.7/0.4), L680 (11.3/0.15), L684 (52.6/0.41), L701 (8.4/0.1). Metric holds (mean abs diff < 0.35 for ≥12 f): L017–L061, L073–L107, L185–L197, L198–L212, L316–L335, L336–L353, L406–L425, L513–L529. Fraction of frames moving: 0.291.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L008 editing UI w/ character still (warrior w/ club) -> L008 cut to wide letterboxed table-chart composite (same tabletop charts as clip 10/11) w/ caption box "Consider browsing our shop to support us and if you'd like to dive deeper, take a look at our sources." Charts/ship model/whale drawing slide on in layers L060-L120 (layer-by-layer build of the clip-10 shot shown).
- L130-L340 compositor UI (dark AE-style panels; timeline w/ coloured layer bars): character (elder w/ staff, clip 22) on grey comp; particle breakup previews — L276 shows the CONTROL MATTE: a black/white organic noise/cell pattern (turbulent-displace/fractal-noise style) whose white region spreads across the character while coloured flakes emit from the boundary. => particle disintegration = noise-matte threshold sweep driving a particle emitter that samples layer colour. Plays back L300-L330 then resets.
- L360-L470 giant eyes comp (clip 18 watcher eyes): separate layers visible — black BG, grey brow/lid strokes, white sclera w/ orange iris+pupil + highlight, separate red ember dots; timeline 6+ layers (lids, eyes, glow, particles). L468 eyes + rest of face (beard, mouth) faded in = eyes are a crop of a larger face painting.
- L480-L580 silhouette layer (black figure on white) then the coloured comp (red/cyan wash + dark hair figure + fire) built up w/ orange guide box = camera frame (artwork larger than frame).
- L588-L640 TALL artwork in a 3D/2.5D camera view: beach painting (clip 02 struggle scene) much larger than the green camera rectangle; pink "1835" tab sits on it as a separate layer = paint beyond viewport; camera moves over it (tilt-down shot of clip 02 confirmed).
- L648-L716 LAYER BUILD of clip-21 trunk scene shown one layer at a time on white: sea+cliff plate -> sky/cloud plate -> FG trunk -> purple dusk sea (right) -> sunset sky gradient -> distant cliff. Confirms separate depth plates with holes (white) where other plates fill.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L048–095 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L096–143 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L144–191 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L192–239 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L240–287 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L288–335 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L336–383 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L384–431 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L432–479 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L480–527 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L528–575 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L576–623 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L624–671 | +0.00 | -0.00 | -0.00 | -0.00 | -0.0000 |
| L672–719 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E26-01 | S26-03 | noise_matte | 270/276/330 | particle_control_matte |  | observed |

## Audio lane (measured envelope; not listened)

- A0155 vo_pause 1020.375–1020.792 s: RMS dip >=12 dB below clip median (-15.5 dBFS) for 11 frames; likely VO breath/phrase gap with music bed continuing
- A0156 music_bed 998.000–1028.000 s: Continuous bed: clip min RMS -35.8 dBFS, median -15.5, p95 -11.2; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 270→278 (+8 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 998` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
