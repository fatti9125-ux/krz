# Clip 11 — Ocean Title and Foliage Wipe

Source 323–353 s (F007751–F008470). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S11-01 | L000–L192 | 323.000–331.042 | Charts; hand places ship; CHATHAM tab |
| S11-02 | L193–L455 | 331.042–342.000 | Ocean rider; MĀORI ON THE MOVE |
| S11-03 | L456–L719 | 342.000–353.000 | Foliage wipe to beach |

Hard-cut candidates (mad / hist): L193 (67.8/0.47). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.982.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Table charts continue; camera trucks right L000-L096. L120-L144 a large purple-blue sleeved hand (FG prop actor, partly out of frame) places a small sailing-ship model onto the Chatham chart, withdraws right L144-L156. Yellow paper tab "THE CHATHAM ISLANDS" (black hand lettering) appears under island L168, holds.
- CUT L193 (S331.04) to bright cyan ocean: rider sits on orange board (rear view, long hair, flax skirt), sunset sky (pink/peach/lilac clouds, sun right). Rider bobs; a wave curls up at right (L300-L336) with a small figure on it.
- Purple brush title "MĀORI ON THE MOVE" (macron on A — preserve) writes on L336 (partial "MOVE")-> L360 complete, dripping; holds ~L372-L444 while camera slowly pans right; title is world-anchored (exits left with the scene L456-L504).
- Foreground foliage wipe: black silhouette palms w/ dark-red fronds + one green palm sweep in from right L456-L540 (moving faster than BG = near layer), fully occlude, then the new beach plate is revealed behind as the foliage continues left (L540-L600): two Māori men (one w/ club pointing left), baskets, waka on sand, large ship at anchor, grey-teal storm sky. Foliage stays as a frame on left/top (L576-L700) then a second wipe enters right L708.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -7.97 | -7.97 | -7.98 | -0.00 | -0.0093 |
| L048–095 | -6.12 | -6.11 | -6.11 | -0.00 | -0.0072 |
| L096–143 | -2.89 | -2.87 | -2.97 | -0.00 | -0.0034 |
| L144–191 | -0.54 | -0.54 | -0.58 | +0.01 | -0.0006 |
| L192–239 | -0.62 | -0.64 | -0.83 | +0.09 | -0.0007 |
| L240–287 | -2.23 | -2.24 | -2.52 | +0.57 | -0.0026 |
| L288–335 | -1.92 | -2.10 | -2.39 | +1.54 | -0.0025 |
| L336–383 | -2.07 | -2.06 | -1.94 | +0.46 | -0.0024 |
| L384–431 | -1.79 | -1.79 | -1.70 | +0.09 | -0.0021 |
| L432–479 | -4.30 | -4.27 | -4.03 | -0.01 | -0.0050 |
| L480–527 | -8.01 | -8.00 | -8.00 | -0.02 | -0.0094 |
| L528–575 | -8.32 | -8.34 | -8.30 | -0.00 | -0.0098 |
| L576–623 | -4.94 | -4.76 | -5.35 | -0.01 | -0.0056 |
| L624–671 | -2.39 | -2.49 | -2.67 | -0.01 | -0.0029 |
| L672–719 | -3.95 | -4.02 | -4.07 | -0.01 | -0.0047 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E11-01 | S11-01 | hand_places_ship | 120/136/156 | prop_actor | hand enters/exits right | observed |
| E11-02 | S11-01 | tab_THE_CHATHAM_ISLANDS | 160/168/180 | tab_pop |  | observed |
| E11-03 | S11-02 | cut | 193/193/193 | hard_cut | mad 68 | measured |
| E11-04 | S11-02 | title_MAORI_ON_THE_MOVE | 330/348/360 | brush_write_on | world-anchored; exits w/ pan L456-L504 | observed |
| E11-05 | S11-03 | foliage_wipe | 456/520/600 | FG_occlusion_wipe | pan -8.0/-8.3 px/f peak L480-L575 | measured |

## Audio lane (measured envelope; not listened)

- A0048 vo_pause 340.375–341.167 s: RMS dip >=12 dB below clip median (-17.9 dBFS) for 20 frames; likely VO breath/phrase gap with music bed continuing
- A0049 vo_pause 352.500–352.667 s: RMS dip >=12 dB below clip median (-17.9 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0050 music_bed 323.000–353.000 s: Continuous bed: clip min RMS -45.6 dBFS, median -17.9, p95 -10.9; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 120→119 (-1 f); 160→163 (+3 f); 193→181 (-12 f); 456→515 (+59 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 323` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
