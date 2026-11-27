# Clip 14 — Face Closeup and Paper Transition

Source 439–469 s (F010535–F011254). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 119 frames; remaining 601 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S14-01 | L000–L182 | 439.000–446.625 | Storm cliff; TO FIGHT OR NOT TO FIGHT |
| S14-02 | L183–L263 | 446.625–450.000 | Graphic double-sail waka |
| S14-03 | L264–L719 | 450.000–469.000 | Particle transform to MATIORO close-up hold |

Hard-cut candidates (mad / hist): L183 (69.3/0.39). Metric holds (mean abs diff < 0.35 for ≥12 f): L170–L182. Fraction of frames moving: 0.954.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Cliff family looking at distant sail; storm darkens (purple-grey cloud wash rolls in, light shafts) L000-L108.
- Title "TO FIGHT / OR NOT TO / FIGHT" orange-red brush lettering, stacked (small connector words, big FIGHT x2), writes on L120 (TO FIGHT) -> L144 complete; sky-anchored; holds to ~L180.
- CUT L183 (S446.625; also I-frame) to flat graphic style: double-sail waka (crab-claw sails w/ orange/red koru-like patterns) on stylized purple/blue waves, cream sun, bird flock. Push-in L192-L264.
- L264-L300 transition: canoe dissolves into fragments/brush particles (sail breaks into flakes drifting right) while a CLOSE-UP portrait assembles: Māori chief (topknot w/ red/orange feathers, facial moko lines over brow/cheek, feather cloak w/ white fringe and orange-red pattern, staff in L hand (striped), raised R hand holding long staff) — frontal, eyes slightly left, stern brow.
- Magenta ribbon "MATIORO" pops at L300-L312 right of head, holds, shrinks out ~L408-L420.
- Sustained close-up L312-L720 (~17 s): mad 0.3-1.2 = held drawing + slow push + tiny head drift/bob. Native eye crops (L430-437, L497-505, L513-520, L660-667, L680-687): NO blink found; single-frame spikes L433, L683 are I-frames (codec), not acting. Acting = restraint; the stare is the performance.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.03 | -0.02 | -0.14 | +0.19 | -0.0000 |
| L048–095 | -0.23 | +0.04 | -0.25 | +0.56 | +0.0001 |
| L096–143 | -0.03 | -0.04 | -0.08 | +0.13 | -0.0000 |
| L144–191 | -0.01 | -0.04 | -0.06 | +0.02 | -0.0001 |
| L192–239 | -0.03 | +0.03 | +0.01 | +0.39 | +0.0000 |
| L240–287 | +0.02 | -0.01 | -0.07 | +2.29 | -0.0000 |
| L288–335 | +0.00 | -0.08 | -0.00 | +1.60 | -0.0001 |
| L336–383 | -0.04 | -0.00 | -0.00 | +0.04 | -0.0000 |
| L384–431 | +0.03 | +0.00 | +0.02 | -0.01 | +0.0000 |
| L432–479 | -0.03 | -0.01 | +0.03 | +0.00 | -0.0000 |
| L480–527 | +0.17 | +0.00 | +0.02 | -0.01 | +0.0000 |
| L528–575 | +0.04 | -0.00 | +0.02 | +0.03 | -0.0000 |
| L576–623 | -0.04 | -0.01 | +0.01 | -0.03 | -0.0000 |
| L624–671 | -0.04 | -0.01 | +0.01 | +0.03 | -0.0000 |
| L672–719 | +0.20 | +0.00 | +0.01 | +0.02 | +0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E14-01 | S14-01 | title_TO_FIGHT | 114/120/144 | brush_write_on | 'TO FIGHT' L120, complete L144 | observed |
| E14-02 | S14-02 | cut | 183/183/183 | hard_cut | mad 69; also I-frame | measured |
| E14-03 | S14-03 | particle_transform | 264/288/300 | particle_crossfade |  | observed |
| E14-04 | S14-03 | ribbon_MATIORO | 296/306/312 | ribbon_pop | exits L408-L420 | observed |
| E14-05 | S14-03 | closeup_hold | 312/500/719 | held_drawing_push | mad 0.3-1.2; no blink in native crops | measured |

## Audio lane (measured envelope; not listened)

- A0063 vo_pause 440.875–441.500 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 16 frames; likely VO breath/phrase gap with music bed continuing
- A0064 vo_pause 443.250–443.542 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 8 frames; likely VO breath/phrase gap with music bed continuing
- A0065 vo_pause 444.167–444.333 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0066 vo_pause 448.292–448.583 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 8 frames; likely VO breath/phrase gap with music bed continuing
- A0067 vo_pause 452.292–452.583 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 8 frames; likely VO breath/phrase gap with music bed continuing
- A0068 vo_pause 459.667–459.958 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 8 frames; likely VO breath/phrase gap with music bed continuing
- A0069 vo_pause 466.958–467.333 s: RMS dip >=12 dB below clip median (-18.2 dBFS) for 10 frames; likely VO breath/phrase gap with music bed continuing
- A0070 music_bed 439.000–469.000 s: Continuous bed: clip min RMS -45.3 dBFS, median -18.2, p95 -11.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 114→110 (-4 f); 183→195 (+12 f); 264→263 (-1 f); 296→298 (+2 f); 312→509 (+197 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 439` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
