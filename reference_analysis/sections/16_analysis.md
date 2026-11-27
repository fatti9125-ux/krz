# Clip 16 — Owl Blink and Ship Reveal

Source 520–550 s (F012479–F013198). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 170 frames; remaining 550 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S16-01 | L000–L254 | 520.000–530.625 | Leader + crowd; giant red-eyed busts |
| S16-02 | L255–L383 | 530.625–536.000 | Owl in palm; tilt down |
| S16-03 | L384–L719 | 536.000–550.000 | Ship 1835; officer + FG listeners |

Hard-cut candidates (mad / hist): L255 (113.0/0.49). Metric holds (mean abs diff < 0.35 for ≥12 f): L204–L237. Fraction of frames moving: 0.935.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L048 dark plum ink/smoke bursts across watercolor cream+sea; warrior leader (back view, feather in hair, white-fringed cloak, both arms raised) assembles; flanking shoulders (FG backs) L060; spears rise; crowd heads row L096.
- L108-L144 pink-lilac paper wash rises behind; two GIANT dark silhouette busts with glowing red eyes/mouth slits loom over crowd (fear personified; ink shapes w/ palm-leaf texture inside). Hold L204-L237 (metric hold).
- CUT L255 (S530.625; I-frame) to clean bright style: blue-grey owl (big round eyes, tan iris, black brow tufts, white face disc) perched in dark palm/nikau fronds against cyan sky.
- Owl eye states, native crops L256-L300 (evidence evidence/16_owl4.jpg): NO full blink here; pupils DART — look up-left L256-L267, centre L268-L276, right L277-L282, toward camera L283-L292 (2-frame transition, 6-12 frame holds). Wing lifts/opens L298-L312 as camera tilts DOWN; owl exits top ~L330. Branch rocks w/ the owl (owl parented to branch).
- Tilt down reveals three-mast ship (cream sails) in bay, sailors on deck; pink date tab "1835" L384-L396 (sky-anchored, top-right) holds to ~L470.
- L468-L520 European officer (navy coat, gold epaulettes, white trousers, grey hair, smiling) rises into frame / camera cranes; FG heads of Moriori onlookers (large, bottom edge, 3/4 back & profile) + mid figures carrying bundles; mountain & bush right. Officer gestures palm open (L576-L708 arm extends) = speaker; FG heads = listeners.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -6.41 | -7.99 | -7.91 | -0.12 | -0.0094 |
| L048–095 | -2.53 | -2.46 | -2.52 | +0.02 | -0.0029 |
| L096–143 | +0.01 | -0.00 | -0.00 | +2.05 | -0.0000 |
| L144–191 | -0.00 | +0.00 | +0.01 | +1.67 | +0.0000 |
| L192–239 | +0.00 | +0.00 | -0.00 | +0.00 | +0.0000 |
| L240–287 | +0.02 | +0.00 | -0.01 | -0.11 | +0.0000 |
| L288–335 | +0.00 | +0.02 | +0.02 | -2.71 | +0.0000 |
| L336–383 | +0.00 | +0.06 | +0.02 | -2.36 | +0.0001 |
| L384–431 | -0.06 | -0.09 | -0.00 | -0.36 | -0.0001 |
| L432–479 | -3.79 | -3.71 | -3.51 | -0.39 | -0.0043 |
| L480–527 | -6.14 | -6.16 | -6.07 | -0.33 | -0.0072 |
| L528–575 | -2.27 | -1.94 | -2.01 | -0.10 | -0.0023 |
| L576–623 | -0.40 | -0.41 | -0.37 | -0.03 | -0.0005 |
| L624–671 | -0.59 | -0.58 | -0.57 | -0.10 | -0.0007 |
| L672–719 | -1.66 | -1.70 | -1.68 | -0.14 | -0.0020 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E16-01 | S16-01 | silhouette_busts | 108/144/237 | looming_reveal | hold L204-L237 | measured |
| E16-02 | S16-02 | cut | 255/255/255 | hard_cut | mad 113 | measured |
| E16-03 | S16-02 | owl_eye_darts | 256/283/292 | eye_dart | 2-f transitions, 6-12 f holds | measured |
| E16-04 | S16-02 | camera_tilt_down | 288/330/383 | camera_tilt_down | dy -2.7/-2.4 px/f | measured |
| E16-05 | S16-03 | date_tab_1835 | 384/396/470 | tab_pop |  | observed |

## Audio lane (measured envelope; not listened)

- A0080 vo_pause 530.000–530.167 s: RMS dip >=12 dB below clip median (-17.5 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0081 vo_pause 533.875–534.417 s: RMS dip >=12 dB below clip median (-17.5 dBFS) for 14 frames; likely VO breath/phrase gap with music bed continuing
- A0082 vo_pause 543.792–543.958 s: RMS dip >=12 dB below clip median (-17.5 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0083 music_bed 520.000–550.000 s: Continuous bed: clip min RMS -43.8 dBFS, median -17.5, p95 -10.8; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 108→99 (-9 f); 288→321 (+33 f); 384→380 (-4 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 520` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
