# Clip 02 — Palette Shift and Date Tab

Source 25–55 s (F000599–F001318). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 62 frames; remaining 658 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S02-01 | L000–L506 | 25.000–46.125 | Night vignettes, 1835 tab, top-down sea/sand struggle (tilt) |
| S02-02 | L507–L719 | 46.125–55.000 | Paper sky; brush title LAND OF THE MISTY SUN |

Hard-cut candidates (mad / hist): L052 (6.2/0.27), L059 (7.7/0.29), L060 (8.2/0.31), L061 (7.1/0.3), L063 (4.7/0.31), L064 (4.2/0.29), L507 (127.0/0.86). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.898.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L060-L072 fade to black of warrior tableau. L084 pink ribbon tab "1835" (magenta flag w/ notched ends, white hand lettering) top-left. Separate vignettes grow from black (organic textured edges): right swimmer (blue rim light), left figure, center struggling figure w/ red paint wash bloom (violence implied by red wash, not gore). Vignettes merge into full dark blue sea plate by ~L170; slow downward tilt/drift reveals orange sand + white surf line (top-down view) L360-L430; second struggle on sand: figure pulled by others, red wash, motion L430-L505.
- HARD CUT L507 (S46.125) to white paper: watercolor cyan sky bloom + sun; orange brush title "LAND OF THE MISTY SUN" writes on as drippy paint (partial at L528, readable L540 = S47.5), drip lines hanging; island strip + small islands bottom; title holds w/ slow drift, scene slowly pushes/pans; by L708 title rising off top, sea grows.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.02 | -0.04 | -0.09 | -0.09 | -0.0001 |
| L048–095 | -0.01 | -0.01 | +0.00 | -0.01 | -0.0000 |
| L096–143 | +0.00 | -0.00 | +0.00 | +0.00 | -0.0000 |
| L144–191 | -0.01 | +0.02 | +0.03 | -0.06 | +0.0000 |
| L192–239 | +0.00 | +0.02 | +0.16 | -0.05 | +0.0000 |
| L240–287 | +0.03 | +0.01 | -0.10 | +0.11 | +0.0000 |
| L288–335 | +0.01 | -0.00 | -0.00 | +0.05 | -0.0000 |
| L336–383 | -2.40 | -2.51 | -1.84 | -1.93 | -0.0029 |
| L384–431 | -5.86 | -5.79 | -6.03 | -3.97 | -0.0068 |
| L432–479 | -1.63 | -2.05 | -2.82 | -3.66 | -0.0024 |
| L480–527 | +0.03 | +0.06 | +0.01 | -0.03 | +0.0001 |
| L528–575 | +0.00 | +0.02 | -0.08 | -0.19 | +0.0000 |
| L576–623 | +0.00 | +0.02 | -0.04 | -0.12 | +0.0000 |
| L624–671 | -0.01 | +0.00 | -0.01 | -0.25 | +0.0000 |
| L672–719 | -0.05 | -0.08 | -0.06 | -2.31 | -0.0001 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E02-01 | S02-01 | date_tab_1835 | 78/84/96 | tab_unfold | partial '33' L084 (centre-out), full L090 | observed |
| E02-02 | S02-01 | vignettes | 96/140/170 | mask_bloom | soft organic edges grow from separate centres | observed |
| E02-03 | S02-02 | cut | 507/507/507 | hard_cut | mad 127, hist 0.86 | measured |
| E02-04 | S02-02 | title_LAND_OF_THE_MISTY_SUN | 515/540/560 | brush_write_on | drips persist after strokes | observed |

## Audio lane (measured envelope; not listened)

- A0007 vo_pause 50.458–51.042 s: RMS dip >=12 dB below clip median (-18.0 dBFS) for 15 frames; likely VO breath/phrase gap with music bed continuing
- A0008 music_bed 25.000–55.000 s: Continuous bed: clip min RMS -45.6 dBFS, median -18.0, p95 -11.0; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 78→76 (-2 f); 96→130 (+34 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 25` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
