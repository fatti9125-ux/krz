# Clip 21 — Tree Title to Visual Metaphor

Source 767–797 s (F018407–F019126). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 68 frames; remaining 652 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S21-01 | L000–L524 | 767.000–788.875 | Sunset coast; MAKING THE MYTH on trunk; eye sky |
| S21-02 | L525–L719 | 788.875–797.000 | Island becomes balance scale |

Hard-cut candidates (mad / hist): L525 (143.1/0.94). Metric holds (mean abs diff < 0.35 for ≥12 f): L541–L566. Fraction of frames moving: 0.942.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Warm sunset coast: ship w/ cream sails at anchor (pink-peach cloud sky, sun), boy pointing at ship (left, 3/4 back), man standing w/ hand on tree, holding small object (right, back view). Camera trucks right L000-L200; tree trunk (dark maroon, FG) grows to fill centre-right — becomes title-bearing foreground layer.
- Title "MAKING / THE / MYTH" (orange-coral brush caps, stacked, slightly wobbly) WRITES ON letter-by-letter ON THE TRUNK (evidence/21_title.jpg): L224 "MA", L228 "MAKI", L232 "MAKING", L236 "+TH", L240 "+THE MY", L244 complete = 20 frames for 12 letters (~1.7 fr/letter, stroke-order reveal). Lettering is parented to trunk (moves w/ FG parallax as camera continues right).
- Beyond trunk: dusk purple sea, cliffs w/ tiny crowd silhouettes on top, sun on horizon, two giant eyes (white/orange) in the sky (watcher motif) L192+. Camera continues right L300-L520 (trunk + title exit left) with slow parallax: trunk fastest, cliffs mid, eyes/sky slowest.
- CUT L525 (S788.875) to cream paper: tiny island w/ figure (arms raised in celebration) blooms on cyan water L528-L564; hold L541-L566.
- L588-L708 VISUAL METAPHOR builds: thin lines draw up from island to a hook -> island becomes a balance-scale pan (purple dish under water ring) -> scale beam draws in from left as brown wood w/ curl, then vertical post slides in at right (L660-L708). Line-draw then fill.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -2.13 | -2.06 | -2.34 | -0.07 | -0.0024 |
| L048–095 | -2.16 | -2.49 | -2.72 | -0.07 | -0.0029 |
| L096–143 | -1.27 | -1.57 | -1.59 | -0.01 | -0.0018 |
| L144–191 | -5.71 | -5.67 | -5.77 | +0.10 | -0.0066 |
| L192–239 | -1.28 | -1.06 | -1.24 | +0.02 | -0.0012 |
| L240–287 | -1.86 | -1.88 | -1.86 | -0.00 | -0.0022 |
| L288–335 | -3.63 | -3.76 | -3.68 | -0.01 | -0.0044 |
| L336–383 | -2.87 | -3.12 | -3.24 | -0.01 | -0.0036 |
| L384–431 | -1.90 | -1.92 | -1.95 | -0.01 | -0.0022 |
| L432–479 | -0.89 | -0.98 | -0.99 | -0.00 | -0.0011 |
| L480–527 | -0.15 | -0.16 | -0.17 | +0.00 | -0.0002 |
| L528–575 | +0.00 | +0.04 | +0.05 | +0.01 | +0.0001 |
| L576–623 | +0.01 | +0.09 | +0.13 | +0.15 | +0.0001 |
| L624–671 | +0.02 | -0.01 | +0.02 | +0.12 | -0.0000 |
| L672–719 | -0.49 | -0.53 | -0.52 | +0.01 | -0.0006 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E21-01 | S21-01 | title_MAKING_THE_MYTH | 222/232/244 | letter_write_on_on_trunk | MA@224 MAKI@228 MAKING@232 +TH@236 +THE MY@240 complete@244 | measured |
| E21-02 | S21-02 | cut | 525/525/525 | hard_cut | mad 143 | measured |
| E21-03 | S21-02 | scale_metaphor | 588/650/708 | line_draw_then_fill |  | observed |

## Audio lane (measured envelope; not listened)

- A0111 vo_pause 775.833–776.083 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 7 frames; likely VO breath/phrase gap with music bed continuing
- A0112 vo_pause 777.208–778.167 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 24 frames; likely VO breath/phrase gap with music bed continuing
- A0113 vo_pause 786.500–786.667 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0114 vo_pause 796.708–796.917 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 6 frames; likely VO breath/phrase gap with music bed continuing
- A0115 music_bed 767.000–797.000 s: Continuous bed: clip min RMS -46.0 dBFS, median -18.3, p95 -11.8; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 222→227 (+5 f); 525→534 (+9 f); 588→644 (+56 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 767` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
