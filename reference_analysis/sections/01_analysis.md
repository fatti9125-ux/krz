# Clip 01 — Opening Painted Coast and Ensemble

Source 0–30 s (F000000–F000718). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S01-01 | L000–L647 | 0.000–27.000 | Painted coast truck to warrior tableau |
| S01-02 | L648–L719 | 27.000–30.000 | Dip to black; dark-blue vignettes bloom |

Hard-cut candidates (mad / hist): L652 (6.2/0.27), L659 (7.7/0.29), L660 (8.2/0.32), L661 (7.1/0.3), L663 (4.7/0.31), L664 (4.2/0.29). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.961.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- One continuous rightward truck/pan L000-~L430: carved trunk+rock cliff FG left, pointing man (3/4 profile, grass cape, arm extended right = eyeline/leading line toward ships); 3 sailing ships at horizon right; birds; sun disc top. Swimmers in surf mid; then beach group: two women holding each other, men with flax kilts; man with spear watching from right.
- ~L380-430 FG over-shoulder heads (dark silhouettes, large, bottom-right) slide in -> camera settles on warrior group tableau (chief w/ feather, bone/feather necklace, spear-holders, fists) held ~L440-L640 with micro motion.
- L648-L672 dip to black (~27.0-28.0s). From L672 dark-blue soft-edged vignettes bloom out of black at separate positions: swimmer head right, then hand/face lower left, pink tab "1835" top-left ~L684 (28.5s).

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.19 | -0.58 | -0.33 | -0.09 | -0.0007 |
| L048–095 | -0.33 | -1.14 | -1.13 | -0.04 | -0.0013 |
| L096–143 | -0.24 | -1.44 | -1.36 | +0.05 | -0.0017 |
| L144–191 | -4.89 | -4.65 | -5.02 | -0.47 | -0.0054 |
| L192–239 | -6.32 | -6.07 | -6.12 | -1.52 | -0.0071 |
| L240–287 | -4.27 | -3.95 | -4.11 | -1.33 | -0.0046 |
| L288–335 | -1.22 | -0.94 | -1.05 | -0.18 | -0.0011 |
| L336–383 | -1.94 | -2.06 | -2.05 | +0.03 | -0.0024 |
| L384–431 | -8.82 | -10.53 | -10.39 | +0.46 | -0.0123 |
| L432–479 | -6.32 | -6.44 | -7.33 | +0.21 | -0.0075 |
| L480–527 | -1.18 | -1.25 | -1.26 | +0.21 | -0.0015 |
| L528–575 | -0.29 | -0.28 | -0.34 | +0.12 | -0.0003 |
| L576–623 | -0.03 | -0.08 | -0.07 | -0.12 | -0.0001 |
| L624–671 | -0.02 | -0.03 | -0.10 | -0.05 | -0.0000 |
| L672–719 | +0.00 | +0.01 | +0.00 | +0.01 | +0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E01-01 | S01-01 | camera | 0/384/560 | camera_truck | pan dx peaks -6.1 px/f @L192-239, -10.4 px/f @L384-431 (854w); ease-out to <0.1 by L576 | measured |
| E01-02 | S01-01 | FG_observer_heads | 380/410/440 | camera_reveal | enter w/ camera move; parallax faster than BG | observed |
| E01-03 | S01-01 | tableau_hold | 560/600/647 | hold | band dx<0.1 px/f L576-L671 | measured |
| E01-04 | S01-02 | matte_black | 648/660/672 | dip_to_black | mad spikes L652-L664; luma falls | measured |

## Audio lane (measured envelope; not listened)

- A0001 vo_pause 3.750–4.000 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 7 frames; likely VO breath/phrase gap with music bed continuing
- A0002 vo_pause 7.083–7.250 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0003 music_bed 0.000–30.000 s: Continuous bed: clip min RMS -119.6 dBFS, median -18.3, p95 -11.7; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 0→373 (+373 f); 380→373 (-7 f); 560→588 (+28 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 0` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
