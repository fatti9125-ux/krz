# Clip 09 — Boat to Shore Character Blocking

Source 260–290 s (F006239–F006958). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S09-01 | L000–L508 | 260.000–281.208 | Boat-to-shore blocking |
| S09-02 | L509–L719 | 281.208–290.000 | Line-art dialogue pair coloured; smoke, net, musket |

Hard-cut candidates (mad / hist): L509 (117.2/0.81). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 1.0.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Continuous slow push/pan down-right: rowboat with sailors (one red-coat officer waving, others in navy/white, some in purple shadow-silhouette = de-emphasized background crew via flat violet fill) approaches; Moriori man stands in shallows (frontal, arms at sides, watching). FG Moriori onlookers (large, back/3-4 views: woman w/ spear, man shoulders, grey-haired elder) slide in from bottom-right, creating 3 depth tiers: ship far / boat mid / FG observers.
- Opposing eye lines: sailors look/wave toward shore (right); FG observers look left toward boat. Held group poses w/ small arm moves (officer wave L000-L120, offering gesture ~L324-L500: standing Moriori man receives/holds item).
- Waves: white foam strokes scroll; boat bobs.
- HARD CUT L509 (S281.21) to warm cream plate with LINE ART of Moriori man (frontal 3/4, curly hair, bare torso) + European officer (bicorne/tricorne, red coat, white waistcoat) -> colour fills in (paint wash appears under lines) L516-L552; ship sketch at right also colours in. Faces each other (dialogue pair), officer smiling, hand gesture.
- L576-L708 camera pans right; dark brown smoke/ink cloud blooms from right with a hand-drawn orange-brown rope NET drawn over it (net spreads), musket barrel slides in from bottom-right L684+ (threat foreshadow).

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -1.99 | -1.79 | -1.88 | -2.22 | -0.0021 |
| L048–095 | +0.05 | -0.01 | -0.15 | -1.20 | -0.0000 |
| L096–143 | +0.25 | +0.11 | -0.16 | -0.81 | +0.0001 |
| L144–191 | +0.25 | +0.19 | -0.07 | -0.67 | +0.0002 |
| L192–239 | +0.01 | +0.01 | -0.02 | -0.35 | +0.0000 |
| L240–287 | -0.26 | -0.21 | -0.21 | -0.04 | -0.0002 |
| L288–335 | -0.28 | -0.18 | -0.17 | +0.02 | -0.0002 |
| L336–383 | -0.28 | -0.24 | -0.21 | +0.03 | -0.0003 |
| L384–431 | -0.24 | -0.21 | -0.16 | +0.05 | -0.0002 |
| L432–479 | -0.23 | -0.20 | -0.14 | +0.06 | -0.0002 |
| L480–527 | -0.20 | -0.21 | -0.13 | +0.04 | -0.0002 |
| L528–575 | -6.12 | -6.15 | -6.07 | +0.01 | -0.0072 |
| L576–623 | -7.67 | -6.57 | -6.45 | +0.00 | -0.0077 |
| L624–671 | -3.94 | -3.74 | -3.67 | -0.06 | -0.0044 |
| L672–719 | -0.12 | -0.25 | -0.20 | -3.59 | -0.0003 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E09-01 | S09-02 | cut | 509/509/509 | hard_cut | mad 117 | measured |
| E09-02 | S09-02 | colour_fill | 512/530/552 | fill_under_lines |  | observed |

## Audio lane (measured envelope; not listened)

- A0041 music_bed 260.000–290.000 s: Continuous bed: clip min RMS -36.5 dBFS, median -18.4, p95 -11.3; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 509→516 (+7 f); 512→516 (+4 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 260` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
