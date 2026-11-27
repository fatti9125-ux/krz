# Clip 05 — Coastal Parallax and Rainbow

Source 89–119 s (F002135–F002854). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S05-01 | L000–L462 | 89.000–108.292 | Coast pan, figures, rainbow, rest hold |
| S05-02 | L463–L719 | 108.292–119.000 | Cream paper canoe; island + night vignettes |

Hard-cut candidates (mad / hist): L463 (120.0/0.97). Metric holds (mean abs diff < 0.35 for ≥12 f): L373–L462. Fraction of frames moving: 0.865.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Continuation of rightward coastal pan (trunk exits L~120). Sky: dark slate storm bands; light shafts (diagonal soft rays) appear from top-right ~L156+.
- Figures enter from right frame edge as camera arrives: boy L180 (back view, looking up), bearded adult (arm raised pointing up-left at sky) L192-204, more children far right L264+. Staggered entrance = camera reveals, not walk-ins.
- Rainbow arc paints in along its length from left foot upward L216 -> full arc ~L300 (sweep reveal ~4s), semi-transparent, sits behind hills/in sky layer.
- Camera eases to rest; HOLD L373-L462 (metrics <0.35 mad) — tableau rest for reading: adult pointing, kids looking up = shared eyeline toward rainbow.
- HARD CUT L463 (S108.29) to cream paper (#FBF6D8-ish): red crab-claw-sail double canoe w/ white wake lines, drifting up-right slowly (L468-L660). Wake is drawn behind as thin white strokes.
- L564-L600 watercolor island vignette blooms above (green cloud washes, sun disc, island w/ trees & red cliffs) — soft paint-edge mask growing outward.
- L660-L708 dark night vignette erupts from top edge with ragged particle/ink-splatter edge: deep indigo, stars, silhouetted figures with glowing eyes/club weapons; grows down over the cream.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -2.85 | -2.35 | -2.29 | +0.00 | -0.0028 |
| L048–095 | -4.20 | -3.74 | -3.75 | +0.03 | -0.0044 |
| L096–143 | -4.11 | -4.10 | -4.25 | +0.01 | -0.0048 |
| L144–191 | -3.64 | -3.86 | -4.02 | +0.01 | -0.0045 |
| L192–239 | -2.14 | -2.47 | -2.90 | -0.00 | -0.0029 |
| L240–287 | -1.72 | -1.80 | -1.87 | +0.00 | -0.0021 |
| L288–335 | -0.93 | -0.53 | -0.55 | +0.00 | -0.0006 |
| L336–383 | -0.03 | -0.16 | -0.19 | +0.01 | -0.0002 |
| L384–431 | +0.05 | +0.00 | +0.01 | -0.00 | +0.0000 |
| L432–479 | +0.00 | +0.00 | -0.04 | +0.00 | +0.0000 |
| L480–527 | -0.01 | -0.19 | -0.06 | +0.69 | -0.0002 |
| L528–575 | -0.00 | -0.24 | -0.09 | +0.64 | -0.0003 |
| L576–623 | -0.47 | -0.46 | -0.15 | +1.42 | -0.0005 |
| L624–671 | -0.77 | -1.64 | -1.63 | +3.80 | -0.0019 |
| L672–719 | -1.75 | -1.79 | -1.45 | +1.87 | -0.0021 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E05-01 | S05-01 | rainbow | 216/260/300 | sweep_reveal | reveals along arc from left foot | observed |
| E05-02 | S05-01 | tableau_hold | 373/420/462 | hold | mad<0.35 L373-L462 | measured |
| E05-03 | S05-02 | cut | 463/463/463 | hard_cut | mad 120 | measured |
| E05-04 | S05-02 | night_vignette | 660/690/719 | ink_splatter_reveal | ragged particle edge grows down from top | observed |

## Audio lane (measured envelope; not listened)

- A0019 music_bed 89.000–119.000 s: Continuous bed: clip min RMS -33.4 dBFS, median -19.1, p95 -12.3; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 216→270 (+54 f); 373→379 (+6 f); 463→470 (+7 f); 660→650 (-10 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 89` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
