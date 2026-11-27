# Clip 12 — Night Shore to Route Map

Source 350–380 s (F008399–F009118). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S12-01 | L000–L167 | 350.000–357.000 | Foliage-framed trade goods |
| S12-02 | L168–L311 | 357.000–363.000 | Night dialogue pair |
| S12-03 | L312–L383 | 363.000–366.000 | Burning village silhouettes |
| S12-04 | L384–L719 | 366.000–380.000 | Route map; NEW ZEALAND/TARANAKI; warrior vignette |

Hard-cut candidates (mad / hist): L384 (180.0/0.92). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.989.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Beach plate w/ FG black+dark-red foliage frame; second foliage wipe from right L060-L096 reveals a brighter sunlit vignette (cream-white overexposed edges): trade goods - muskets, baskets of potatoes, flax bundles, a pig (cargo/exchange still life). Foliage frame persists as a vignette mask around it.
- L168-L216 deep-blue night sky w/ crescent moon replaces BG behind the persisting foliage: two figures talk on beach (Māori man w/ musket strap + Māori woman/man in red cloak, gesturing palms open) = dialogue pair facing each other in 3/4.
- L312-L372 camera pans right: fire/burning village erupts (orange-yellow flames, dark smoke), silhouettes with raised arms/weapons, FG black foliage — non-graphic conflict by silhouette + fire.
- CUT L384 (S366.0) to cream paper; blue sea map wash blooms in from left/bottom-left in ragged watercolor edges L396-L420 revealing NZ map (green-to-orange land gradient), multiple small canoe/sail icons w/ cyan/green wake swooshes (migration routes), white clouds w/ deep blue shadows.
- Tabs: yellow "NEW ZEALAND" ribbon (L432), orange rectangular tag "TARANAKI" (L456-L480, black hand lettering, pointer tick to coast). Tabs exit ~L552-L564. Camera drifts right toward Chatham direction; ocean deepens to navy; L636-L672 map wipes off to cream as dark ink wash; L684 new vignette: Māori warrior w/ musket (taiaha-like stance, feather in hair, frown) + palm silhouette, colour-on-cream.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -2.52 | -2.87 | -3.34 | -0.01 | -0.0034 |
| L048–095 | -9.38 | -8.80 | -9.66 | +0.09 | -0.0103 |
| L096–143 | -4.92 | -4.46 | -4.48 | +0.15 | -0.0052 |
| L144–191 | -8.33 | -8.44 | -8.48 | +0.04 | -0.0099 |
| L192–239 | -3.71 | -3.93 | -3.91 | -0.02 | -0.0046 |
| L240–287 | -1.86 | -2.09 | -1.91 | +0.02 | -0.0024 |
| L288–335 | -9.18 | -9.39 | -9.82 | +0.03 | -0.0110 |
| L336–383 | -3.51 | -2.70 | -2.81 | -0.01 | -0.0032 |
| L384–431 | -0.01 | -0.00 | +0.01 | +0.01 | -0.0000 |
| L432–479 | -0.01 | -0.00 | +0.01 | +0.00 | -0.0000 |
| L480–527 | -0.22 | -0.24 | -0.26 | -0.09 | -0.0003 |
| L528–575 | -1.31 | -1.47 | -1.47 | -0.17 | -0.0017 |
| L576–623 | -2.26 | -2.35 | -2.48 | -0.54 | -0.0028 |
| L624–671 | -6.12 | -6.02 | -6.09 | -1.88 | -0.0070 |
| L672–719 | -1.88 | -1.88 | -1.93 | -0.03 | -0.0022 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E12-01 | S12-04 | cut | 384/384/384 | hard_cut | mad 180 | measured |
| E12-02 | S12-04 | tab_TARANAKI | 452/456/468 | tab_pop |  | observed |

## Audio lane (measured envelope; not listened)

- A0055 vo_pause 370.708–371.042 s: RMS dip >=12 dB below clip median (-18.1 dBFS) for 9 frames; likely VO breath/phrase gap with music bed continuing
- A0056 music_bed 350.000–380.000 s: Continuous bed: clip min RMS -46.1 dBFS, median -18.1, p95 -11.8; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 452→454 (+2 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 350` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
