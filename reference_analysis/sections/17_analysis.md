# Clip 17 — Crowd Depth and Dialogue Staging

Source 543–573 s (F013031–F013750). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S17-01 | L000–L409 | 543.000–560.083 | Officer speech; crowd depth pan |
| S17-02 | L410–L719 | 560.083–573.000 | Night family vignette -> village fire |

Hard-cut candidates (mad / hist): L410 (138.1/0.81). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.996.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Officer speech scene continues: officer (centre-left, frontal, open palm extended toward crowd, gentle smile) vs. FG listeners (big heads/shoulders bottom-right: woman in profile w/ hair bun & red cloak, smiling bearded man, others); midground figures carry goods/flax bundles; volcanic peak + palms right. Slow pan right/tilt (camera reveals crowd rows) L000-L408; officer exits left ~L300. FG heads drift faster than mountain = 3-plane parallax.
- CUT L410 (S560.08) to cream paper; deep-blue night sky wash blooms from left (ragged edge) L420-L480: crescent moon, stars, two pink-sailed waka on dark sea.
- L480-L540 green hill wash + family assembles via particles: mother kneeling w/ food basket, child, father standing w/ hand on child's shoulder (warm, tender; frontal smiles).
- L600-L672 grey-blue ink smoke rolls in from right carrying a village (thatched whare, palisade, lilac buildings) — L660-L708 dark silhouettes (dancing/fighting raised clubs) + red-orange fire wash erupts behind them. Mood flip in ~3 s by wash takeover.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.50 | -0.51 | -0.41 | +0.00 | -0.0006 |
| L048–095 | -0.44 | -0.50 | -0.40 | -0.06 | -0.0006 |
| L096–143 | -1.06 | -1.15 | -1.11 | -0.12 | -0.0013 |
| L144–191 | -1.90 | -1.93 | -1.90 | -0.15 | -0.0023 |
| L192–239 | -2.01 | -2.08 | -2.11 | -0.06 | -0.0024 |
| L240–287 | -1.82 | -1.92 | -1.99 | -0.00 | -0.0023 |
| L288–335 | -1.46 | -1.57 | -1.53 | -0.04 | -0.0018 |
| L336–383 | -0.77 | -0.47 | -0.52 | -0.08 | -0.0005 |
| L384–431 | -0.20 | -0.13 | -0.13 | -0.01 | -0.0001 |
| L432–479 | -3.58 | -3.12 | -1.15 | -0.73 | -0.0037 |
| L480–527 | -4.09 | -4.47 | -4.30 | -0.23 | -0.0052 |
| L528–575 | -2.06 | -2.05 | -2.04 | +0.02 | -0.0024 |
| L576–623 | -4.79 | -4.55 | -4.83 | +0.27 | -0.0053 |
| L624–671 | -7.95 | -7.88 | -8.07 | +0.35 | -0.0092 |
| L672–719 | -1.73 | -1.73 | -1.72 | -0.02 | -0.0020 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E17-01 | S17-02 | cut | 410/410/410 | hard_cut | mad 138 | measured |
| E17-02 | S17-02 | village_fire | 600/672/708 | wash_takeover |  | observed |

## Audio lane (measured envelope; not listened)

- A0087 vo_pause 543.833–544.000 s: RMS dip >=12 dB below clip median (-16.9 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0088 vo_pause 559.792–560.292 s: RMS dip >=12 dB below clip median (-16.9 dBFS) for 13 frames; likely VO breath/phrase gap with music bed continuing
- A0089 vo_pause 566.333–566.875 s: RMS dip >=12 dB below clip median (-16.9 dBFS) for 14 frames; likely VO breath/phrase gap with music bed continuing
- A0090 vo_pause 567.750–567.917 s: RMS dip >=12 dB below clip median (-16.9 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0091 vo_pause 569.000–569.417 s: RMS dip >=12 dB below clip median (-16.9 dBFS) for 11 frames; likely VO breath/phrase gap with music bed continuing
- A0092 music_bed 543.000–573.000 s: Continuous bed: clip min RMS -41.2 dBFS, median -16.9, p95 -10.9; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 410→399 (-11 f); 600→679 (+79 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 543` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
