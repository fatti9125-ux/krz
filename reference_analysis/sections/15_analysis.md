# Clip 15 — Water Edge and Ensemble Montage

Source 478–508 s (F011471–F012190). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S15-01 | L000–L107 | 478.000–482.500 | Haka body + pūkana face pose swaps |
| S15-02 | L108–L719 | 482.500–508.000 | Particle-assembled watercolour montage |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.999.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Loose watercolor-on-white style (vignette edges bleed to paper). L000-L096: haka performer full body (red flax skirt, wide stance, fists raised) beside giant face close-up (moko, wide white eyes, tongue out = pūkana). POSE SWAPS rather than tweens: body pose changes at ~L036 and ~L072 (fists up -> one hand to brow -> arm swing); face goes from glare (mouth shut) L000-L024 to tongue-out pūkana L036+ (held drawings w/ boil/drift). Respectful cultural depiction, not caricature.
- L108-L144 new vignette assembles from brush-fragment particles at right (green bamboo/flax grove, two women in profile, man on hill) — particle ASSEMBLY (reverse of disintegration).
- Camera drifts right L180-L330: grove + coast, a man rises in water w/ woven basket (assembles from particles L252-L276), distant ship sail; L336-L348 another group (people on rock, waving) builds in via particles at top-right.
- L432-L520 cream-orange paper cloud bleeds over right side; man w/ basket walks in shallow water; L516-L552 standing figure pointing right (strong diagonal arm) + row of pale cream line-art "ghost" figures (uncoloured sketch silhouettes = crowd implied cheaply / memory) + orange smoke bloom right.
- L660-L708 a warrior leaps in from right (kicking, club) through dark particle burst — action enters via particles.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -2.00 | -2.01 | -2.04 | +0.04 | -0.0024 |
| L048–095 | -3.74 | -3.74 | -3.73 | +0.00 | -0.0044 |
| L096–143 | -5.92 | -5.94 | -5.91 | +0.00 | -0.0069 |
| L144–191 | -6.00 | -5.97 | -5.98 | -0.00 | -0.0070 |
| L192–239 | -1.90 | -1.92 | -1.95 | +0.00 | -0.0022 |
| L240–287 | -2.26 | -2.26 | -2.27 | -0.03 | -0.0027 |
| L288–335 | -3.33 | -3.29 | -3.31 | +0.03 | -0.0039 |
| L336–383 | -3.81 | -3.80 | -3.79 | +0.01 | -0.0044 |
| L384–431 | -3.94 | -3.94 | -3.94 | +0.01 | -0.0046 |
| L432–479 | -3.95 | -3.93 | -3.93 | +0.00 | -0.0046 |
| L480–527 | -3.76 | -3.75 | -3.76 | -0.00 | -0.0044 |
| L528–575 | -2.96 | -2.95 | -2.99 | -0.00 | -0.0034 |
| L576–623 | -1.98 | -2.00 | -2.00 | +0.00 | -0.0023 |
| L624–671 | -0.60 | -0.68 | -0.64 | -0.01 | -0.0008 |
| L672–719 | -1.95 | -2.13 | -2.11 | -0.06 | -0.0025 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E15-01 | S15-01 | pose_swap_haka | 0/36/96 | pose_swap | swaps ~L036, ~L072 | observed |
| E15-02 | S15-02 | particle_assembly | 108/130/144 | particle_assemble |  | observed |

## Audio lane (measured envelope; not listened)

- A0076 vo_pause 486.417–486.708 s: RMS dip >=12 dB below clip median (-17.2 dBFS) for 8 frames; likely VO breath/phrase gap with music bed continuing
- A0077 music_bed 478.000–508.000 s: Continuous bed: clip min RMS -40.7 dBFS, median -17.2, p95 -11.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 0→38 (+38 f); 108→109 (+1 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 478` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
