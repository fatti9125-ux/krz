# Clip 08 — Horizon Title and Ship Scale

Source 241–271 s (F005783–F006502). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S08-01 | L000–L118 | 241.000–245.958 | Ship + THE OUTSIDERS title behind horizon |
| S08-02 | L119–L395 | 245.958–257.500 | Owl cloud eyes; tilt to ship; HMS CHATHAM |
| S08-03 | L396–L719 | 257.500–271.000 | Rowboat to shore; FG observers |

Hard-cut candidates (mad / hist): L119 (54.5/0.34). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.978.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L012: framed-preview remnants still visible (thin red progress bar bottom-left, white pause-like "||" glyph near ship) = return from presenter/UI insert, cleaned off by L024.
- Ship (3-mast, brown hull) on grey-teal sea, cliffs right, pale cloud sky. Orange brush title "THE OUTSIDERS" RISES FROM BEHIND HORIZON: L024 letters cut off by the sea line (horizon matte occludes lower part), L036 fully up; holds to ~L108 with slight drift. Text lives between sky and sea layers.
- L119 transition (soft, mad spike 54) to big translucent blue owl-shaped cloud w/ glowing white round eyes over cyan sky (eye motif). Eyes: open L120-132, closed arcs at L144 (blink as curved lid lines), open L156-L180, dim/fade L192, reopen L204. Owl cloud then dissolves while camera tilts DOWN to a big sailing ship (cream sails, red/navy hull) L240-L276 riding cyan sea.
- L288-L300 pink ribbon "HMS CHATHAM" pops beside ship (L300 readable), drifts with ship/camera; whale tail? (blue fluke) bottom-right L336-L372.
- L396-L480 camera pans down/right: rowboat with ~10 European sailors (red coats, tricorn/round hats, waving) crosses; Moriori man standing at water's edge right (L480+). L576+ foreground Moriori onlookers slide in from bottom (backs/profiles, spears, large scale) = FG observer framing. Continuous waves animate (white foam strokes).

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.02 | +0.01 | +0.01 | +0.36 | +0.0000 |
| L048–095 | -0.01 | -0.00 | +0.03 | +0.22 | -0.0000 |
| L096–143 | +0.04 | +0.04 | +0.01 | +0.07 | +0.0000 |
| L144–191 | +0.28 | +0.16 | +0.01 | -0.20 | +0.0002 |
| L192–239 | +1.75 | +1.92 | +0.40 | -4.20 | +0.0022 |
| L240–287 | +0.45 | +0.42 | +0.46 | -3.97 | +0.0005 |
| L288–335 | -0.43 | -0.39 | -0.54 | +0.02 | -0.0005 |
| L336–383 | -0.18 | -0.61 | -1.37 | +0.23 | -0.0007 |
| L384–431 | -1.69 | -1.60 | -1.27 | -1.93 | -0.0019 |
| L432–479 | -1.91 | -1.81 | -1.73 | -2.21 | -0.0021 |
| L480–527 | -0.60 | -0.51 | -0.56 | -1.73 | -0.0006 |
| L528–575 | +0.16 | +0.08 | -0.15 | -0.98 | +0.0001 |
| L576–623 | +0.29 | +0.14 | -0.12 | -0.73 | +0.0002 |
| L624–671 | +0.21 | +0.19 | -0.02 | -0.57 | +0.0002 |
| L672–719 | -0.22 | -0.19 | -0.20 | -0.10 | -0.0002 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E08-01 | S08-01 | title_THE_OUTSIDERS | 20/30/36 | rise_behind_horizon | held to ~L108 | observed |
| E08-02 | S08-02 | owl_cloud_blink | 132/144/156 | blink | sampled at 12-f step only | estimated |
| E08-03 | S08-02 | camera_tilt | 192/220/287 | camera_tilt_down | dy -4.2/-4.0 px/f | measured |
| E08-04 | S08-02 | ribbon_HMS_CHATHAM | 288/300/312 | ribbon_pop |  | observed |

## Audio lane (measured envelope; not listened)

- A0032 vo_pause 241.167–241.625 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 12 frames; likely VO breath/phrase gap with music bed continuing
- A0033 vo_pause 243.375–243.625 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 7 frames; likely VO breath/phrase gap with music bed continuing
- A0034 vo_pause 244.792–246.250 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 36 frames; likely VO breath/phrase gap with music bed continuing
- A0035 vo_pause 247.792–247.958 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0036 vo_pause 250.958–251.167 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 6 frames; likely VO breath/phrase gap with music bed continuing
- A0037 music_bed 241.000–271.000 s: Continuous bed: clip min RMS -45.7 dBFS, median -19.3, p95 -11.5; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 132→153 (+21 f); 192→196 (+4 f); 288→304 (+16 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 241` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
