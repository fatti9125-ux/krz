# Clip 06 — Watercolor Reveal and Story Vignettes

Source 110–140 s (F002639–F003358). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S06-01 | L000–L155 | 110.000–116.500 | Canoe/island vignette |
| S06-02 | L156–L551 | 116.500–133.000 | Night vignettes: glowing-eye warriors, smoke, silhouettes |
| S06-03 | L552–L719 | 133.000–140.000 | Elder NUNUKU WHENUA; fire with laid-down weapons |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.996.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Cream paper canoe drift L000-L156; island vignette (green watercolor cloud washes, sun) blooms around it L060-L120; canoe exits bottom L156-L216.
- L156-L204 night vignette erupts from top edge: ragged ink-splatter/particle edge grows; content = indigo starry sky + dark violet silhouette warriors w/ white glowing eyes, spears/clubs; one tall foreground figure w/ glowing eyes center. Glow eyes = recurring motif.
- L264-L312 grey smoke plume (watercolor, dark-lilac) curls in from right with woman holding smoking torch/firestick + second woman + children; pale yellow/green cliffs; warm vignette (character introduction). Smoke rises & drifts left (continuous).
- L384-L420 third vignette rises bottom-right: purple hill, crescent moon in blue sky wash, palm frond silhouettes, figure w/ spear + taller figure w/ staff (silhouette-ish, purple).
- L456-L540 black ink wash rises from bottom w/ purple silhouettes of fighters (clubs raised, leaping) — wash swallows frame up to ~top (total takeover = chapter tension).
- L552 face emerges from darkness: elder w/ long white beard, hood/dark headdress shapes, glowing orange eyes, red-orange wash below chin; orange ribbon tab "NUNUKU WHENUA" (black hand-lettering on cream/orange flag w/ folded tails) enters right side at L552, settles L576 (rises+scales slightly). Hold ~L576-L648 (eyes glow).
- L648-L708 orange/yellow fire paints in from bottom, black spears/clubs scatter/lie in the flames (weapons laid down motif), red brush splatter lines. Fire grows upward.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | +0.00 | -0.12 | -0.07 | +0.63 | -0.0001 |
| L048–095 | -0.50 | -0.31 | -0.12 | +1.03 | -0.0004 |
| L096–143 | -0.41 | -0.82 | -0.67 | +1.80 | -0.0010 |
| L144–191 | -1.92 | -1.80 | -1.73 | +3.61 | -0.0021 |
| L192–239 | -0.96 | -0.69 | -1.12 | +0.17 | -0.0008 |
| L240–287 | -5.73 | -5.77 | -5.53 | -2.25 | -0.0068 |
| L288–335 | -1.81 | -1.87 | -1.88 | -0.34 | -0.0022 |
| L336–383 | -1.74 | -1.75 | -1.73 | +0.07 | -0.0020 |
| L384–431 | -7.99 | -8.02 | -8.02 | +0.23 | -0.0094 |
| L432–479 | +0.00 | +0.06 | +0.14 | -3.65 | +0.0001 |
| L480–527 | +0.33 | +0.36 | +0.27 | -4.03 | +0.0004 |
| L528–575 | +0.01 | +0.00 | -0.00 | -3.89 | +0.0000 |
| L576–623 | -0.01 | +0.01 | +0.00 | +0.07 | +0.0000 |
| L624–671 | -0.02 | +0.00 | -0.00 | +0.13 | +0.0000 |
| L672–719 | -0.01 | +0.00 | +0.00 | +0.01 | +0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E06-01 | S06-03 | ribbon_NUNUKU_WHENUA | 552/566/576 | ribbon_unfold | settles ~24 f | observed |
| E06-02 | S06-03 | fire_weapons | 648/690/719 | paint_up | grows upward from bottom edge | observed |

## Audio lane (measured envelope; not listened)

- A0024 vo_pause 134.417–134.667 s: RMS dip >=12 dB below clip median (-21.0 dBFS) for 7 frames; likely VO breath/phrase gap with music bed continuing
- A0025 vo_pause 136.375–136.583 s: RMS dip >=12 dB below clip median (-21.0 dBFS) for 6 frames; likely VO breath/phrase gap with music bed continuing
- A0026 music_bed 110.000–140.000 s: Continuous bed: clip min RMS -37.9 dBFS, median -21.0, p95 -13.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 648→689 (+41 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 110` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
