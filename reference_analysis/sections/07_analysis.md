# Clip 07 — Silhouettes Color and Owl Eyes

Source 136–166 s (F003263–F003982). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S07-01 | L000–L131 | 136.000–141.500 | Elder/fire tilt |
| S07-02 | L132–L527 | 141.500–158.000 | Silhouette struggle on red/cyan washes, line-art net |
| S07-03 | L528–L719 | 158.000–166.000 | Cyan crowd band, albatross, seal |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 1.0.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Elder hold w/ NUNUKU WHENUA tab exits (L024 gone). Fire + black weapon bundle (spears/clubs crossed) grows L036-L108; camera tilts DOWN (elder exits top L120-L156) into a saturated red/magenta/orange wash field.
- L132-L240 black silhouette figure (crouched, clawed hand, white slit eye, purple rim, thin glowing orange crack lines on body) — held with slow push; L252-L336 cyan/green wash blooms from right in organic blobs (complementary red vs cyan collision).
- L348-L420 second silhouette lunges in from bottom-right reaching left (overlap = struggle/escalation). L432-L516 thin glowing line-art fishing net + cyan line fish w/ bubbles drift in at right (graphic overlay style = luminous line drawing).
- L528-L560 cyan/blue wash swells from bottom carrying a dense crowd silhouette band (heads, spears) + standing leader w/ staff (back view, dark navy); white albatross glides in L552-L600 (painted, not silhouette); pink/lilac seal swims in from right L624-L708. Layer stack: red wash top / cyan field / animal accents / crowd silhouette FG band at bottom.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.02 | +0.00 | -0.00 | +0.13 | +0.0000 |
| L048–095 | -0.00 | +0.00 | +0.00 | +0.01 | +0.0000 |
| L096–143 | +0.09 | +0.09 | +0.08 | -6.56 | +0.0001 |
| L144–191 | +0.00 | +0.01 | +0.06 | -4.42 | +0.0000 |
| L192–239 | -0.12 | -0.16 | -0.18 | -0.02 | -0.0002 |
| L240–287 | -1.36 | -0.19 | -0.18 | +0.10 | -0.0002 |
| L288–335 | +0.07 | -0.35 | -0.30 | +0.06 | -0.0004 |
| L336–383 | -1.82 | -0.78 | -1.48 | -0.80 | -0.0009 |
| L384–431 | -1.73 | -1.23 | -1.62 | -0.95 | -0.0014 |
| L432–479 | -1.54 | -1.37 | -2.11 | -1.27 | -0.0016 |
| L480–527 | +0.57 | -0.05 | +0.08 | -2.39 | -0.0001 |
| L528–575 | +0.02 | -0.09 | -0.03 | -0.20 | -0.0001 |
| L576–623 | -0.11 | -0.11 | -0.12 | -0.07 | -0.0001 |
| L624–671 | -0.11 | -0.13 | -0.11 | -0.03 | -0.0002 |
| L672–719 | -0.08 | -0.13 | -0.08 | -0.04 | -0.0002 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E07-01 | S07-03 | crowd_wash | 528/560/600 | wash_swell |  | observed |

## Audio lane (measured envelope; not listened)

- A0028 vo_pause 136.250–136.583 s: RMS dip >=12 dB below clip median (-20.7 dBFS) for 9 frames; likely VO breath/phrase gap with music bed continuing
- A0029 vo_pause 144.250–144.833 s: RMS dip >=12 dB below clip median (-20.7 dBFS) for 15 frames; likely VO breath/phrase gap with music bed continuing
- A0030 music_bed 136.000–166.000 s: Continuous bed: clip min RMS -36.1 dBFS, median -20.7, p95 -11.9; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 528→517 (-11 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 136` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
