# Clip 10 — Firelight to Charts and Labels

Source 298–328 s (F007151–F007870). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S10-01 | L000–L083 | 298.000–301.500 | Watercolour night: carrying companion |
| S10-02 | L084–L443 | 301.500–316.500 | Hilltop bonfire; watcher eyes over bay |
| S10-03 | L444–L719 | 316.500–328.000 | Cloth wipe to tabletop charts |

Hard-cut candidates (mad / hist): L444 (72.0/0.53). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 1.0.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Loose watercolor night (wet-edge washes, visible paper, cream bleed at edges): man carrying a limp companion along beach (rescue/aftermath, non-graphic), ship moored, crescent moon, small dark silhouettes on shore. Camera pans right/up L000-L084 to hilltop bonfire.
- L084-L240 bonfire tableau: yellow-orange flame shape w/ painted flicker, 6-8 figures around (arms raised, dancing/celebrating), one kneeling FG figure; purple sky. Flame tongue streaks up and right (L216-L252) leading the eye to...
- L264-L300 black ink cloud blooms top-right with two large disembodied eyes (pink-white sclera, orange iris, dark pupil, glow) = "watching" motif; eyes hold L288-L432 while camera eases left/down revealing figures + ship on moonlit bay below the eyes. Subtle eye drift/blink-free hold.
- L444 transition: purple-blue cloth/sail wipe from left + ship mast (foreground object wipe) to TABLETOP CHARTS: blue grid chart w/ brown Britain; Australia chart slides in from right overlapping (paper z-order); red map pins pop (Sydney, London) L552-L576; camera trucks right over table; natural-history sheets (whale, seal drawings on tan paper) slide in; inkwell; NZ/Chatham chart with yellow ruler/scale bar + small arrow L660-L708.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -8.01 | -8.03 | -8.03 | -1.68 | -0.0094 |
| L048–095 | -7.89 | -8.07 | -8.03 | +0.20 | -0.0094 |
| L096–143 | -6.32 | -6.22 | -6.27 | +0.36 | -0.0073 |
| L144–191 | +0.36 | +0.23 | +0.20 | +1.43 | +0.0003 |
| L192–239 | -0.12 | -0.19 | -0.20 | +1.58 | -0.0002 |
| L240–287 | -4.14 | -4.13 | -4.10 | +2.65 | -0.0048 |
| L288–335 | -3.79 | -3.90 | -3.70 | -0.24 | -0.0046 |
| L336–383 | -2.88 | -3.45 | -2.51 | -1.69 | -0.0040 |
| L384–431 | -1.76 | -0.98 | -1.73 | -0.26 | -0.0011 |
| L432–479 | -0.30 | -0.31 | -0.31 | -0.00 | -0.0004 |
| L480–527 | -1.87 | -1.86 | -1.86 | +0.00 | -0.0022 |
| L528–575 | -4.00 | -3.99 | -3.99 | -0.00 | -0.0047 |
| L576–623 | -7.07 | -7.12 | -7.11 | -0.00 | -0.0083 |
| L624–671 | -7.84 | -7.85 | -7.81 | -0.00 | -0.0092 |
| L672–719 | -4.27 | -4.27 | -4.26 | +0.00 | -0.0050 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E10-01 | S10-02 | watcher_eyes | 264/288/432 | ink_bloom |  | observed |
| E10-02 | S10-02 | cloth_wipe | 436/444/456 | FG_object_wipe | mad 72 @L444 | measured |
| E10-03 | S10-03 | map_pins | 552/560/576 | pin_pop |  | observed |

## Audio lane (measured envelope; not listened)

- A0044 music_bed 298.000–328.000 s: Continuous bed: clip min RMS -36.6 dBFS, median -16.6, p95 -10.5; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 264→254 (-10 f); 436→425 (-11 f); 552→552 (+0 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 298` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
