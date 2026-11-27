# Clip 03 — Brush Title to Painted Map

Source 46–76 s (F001103–F001822). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S03-01 | L000–L287 | 46.000–58.000 | Title hold then tilt down |
| S03-02 | L288–L719 | 58.000–76.000 | Ocean map: canoe, clouds, NZ ribbon, REKOHU pin, lens |

Hard-cut candidates (mad / hist): L003 (127.0/0.86). Metric holds (mean abs diff < 0.35 for ≥12 f): L123–L137, L674–L693, L705–L719. Fraction of frames moving: 0.922.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Title readable L036 (S47.5) -> holds ~L036-L204 with slow drift; then camera tilts DOWN (title exits up through top + fades, drip lines last) L204-L252. Title is painted ON the sky plate (moves with sky), not screen-locked.
- Map-sea plate: turquoise top-down ocean w/ painterly depth gradient (shallow cyan -> deep blue), islands w/ reefs, small sailing canoe (white triangular sail) + white V wake traveling down-right; white clouds w/ offset blue drop-shadow (cloud shadow sells altitude). Camera continues drift down/right; clouds slide faster than sea (parallax).
- L372-L396 New Zealand landmass paints in (orange/ochre gradient, darker outline, small river/terrain marks) — reveal in pieces from bottom up (L384 partial lower, L396 full). Sail exits left.
- L408 small yellow ribbon "NEW ZEALAND" appears, L420 larger (scale pop ~12 fr). Holds to ~L552, shrinks/exits by L564-576.
- L636-L660 thin magenta pin line grows up from tiny island, pink flag "REKOHU" pops at top (L660 readable). L696 circular lens inset (dark ink rim, aged paper green island = Rekohu/Chatham detail) scales up from bottom-right; L708 larger.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | +0.00 | +0.00 | -0.11 | -0.17 | +0.0000 |
| L048–095 | +0.00 | +0.02 | -0.07 | -0.17 | +0.0000 |
| L096–143 | +0.00 | +0.01 | -0.03 | -0.06 | +0.0000 |
| L144–191 | -0.02 | -0.05 | -0.01 | -1.87 | -0.0001 |
| L192–239 | -0.10 | -0.05 | -0.10 | -3.04 | -0.0001 |
| L240–287 | -0.18 | -0.23 | -0.34 | -2.68 | -0.0003 |
| L288–335 | -1.64 | -2.00 | -1.59 | -0.83 | -0.0023 |
| L336–383 | -7.08 | -7.81 | -7.41 | -0.73 | -0.0091 |
| L384–431 | -3.32 | -3.52 | -3.45 | -0.16 | -0.0041 |
| L432–479 | -1.08 | -1.30 | -1.26 | -0.09 | -0.0015 |
| L480–527 | -0.46 | -0.43 | -0.42 | -0.01 | -0.0005 |
| L528–575 | -0.40 | -0.39 | -0.36 | -0.02 | -0.0005 |
| L576–623 | -0.32 | -0.33 | -0.33 | -0.02 | -0.0004 |
| L624–671 | -0.25 | -0.25 | -0.24 | -0.02 | -0.0003 |
| L672–719 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E03-01 | S03-01 | title_exit | 144/204/252 | camera_tilt_down | dy -1.9 -> -3.0 -> -2.7 px/f L144-L287 | measured |
| E03-02 | S03-02 | landmass_NZ | 372/384/396 | paint_reveal | reveal bottom-up in ~24 f | observed |
| E03-03 | S03-02 | ribbon_NEW_ZEALAND | 404/408/420 | ribbon_pop | small @L408 -> full @L420 (12 f scale-up) | observed |
| E03-04 | S03-02 | pin_REKOHU | 636/660/672 | pin_line_grow | line grows up then flag pops | observed |

## Audio lane (measured envelope; not listened)

- A0011 vo_pause 50.458–51.042 s: RMS dip >=12 dB below clip median (-18.6 dBFS) for 15 frames; likely VO breath/phrase gap with music bed continuing
- A0012 music_bed 46.000–76.000 s: Continuous bed: clip min RMS -46.0 dBFS, median -18.6, p95 -12.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 144→213 (+69 f); 372→374 (+2 f); 636→633 (-3 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 46` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
