# Clip 13 — Full Scene Pan and Character Name

Source 410–440 s (F009839–F010558). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S13-01 | L000–L112 | 410.000–414.708 | Cream vignette -> rat/eggs wash |
| S13-02 | L113–L719 | 414.708–440.000 | Long coast pan; TOREA; cliff family; 1832 |

Hard-cut candidates (mad / hist): L113 (119.0/0.7). Metric holds (mean abs diff < 0.35 for ≥12 f): L653–L677. Fraction of frames moving: 0.953.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L024 cream vignette (seal, dark silhouette man w/ spear, pig at top-right, flax skirt edge) -> dark grey smoke wash + magenta wash bloom from bottom L036-L108; within it: black rat silhouette w/ red eye beside broken white eggshells (ecological damage motif; graphic shapes, flat white eggs).
- CUT L113 (S414.71) to bright coast: fisherman standing in wooden boat hauling a net (3/4 back), shark/orca? dark dorsal fins in water, cliffs, sun haze. Camera pans right continuously L120-L700 (long lateral move): mossy FG rocks enter, albatross/gull flies, white bird (albatross chick?) on rock, figures peek from behind rocks (child, adults), carved tree trunk (dendroglyph), standing figure.
- Large FG character slides in from right L372-L408: big muscular Moriori man (3/4 front, smiling, green flax kilt, pendant, carved staff/club in right hand), name ribbon "TOREA" (orange flag, black hand letters, folded tails) appears L396->L408 (readable F010247 S427.0) left of his head, rides with him (attached to character layer), exits w/ him L576.
- Pan continues to cliff edge: family group (adult + kids, back views) look out to sea at a sail (canoe/ship) on horizon; pink date ribbon "1832" appears L588 (top-left, sky-anchored), pans off left L700.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -3.96 | -4.03 | -4.06 | -5.96 | -0.0047 |
| L048–095 | -1.81 | -1.86 | -1.87 | -2.21 | -0.0022 |
| L096–143 | -0.21 | -0.29 | -0.31 | +0.02 | -0.0003 |
| L144–191 | -0.12 | -1.86 | -1.91 | +0.16 | -0.0022 |
| L192–239 | -5.62 | -3.76 | -3.88 | +0.21 | -0.0044 |
| L240–287 | -6.17 | -5.17 | -5.38 | +0.02 | -0.0061 |
| L288–335 | -4.77 | -5.05 | -4.88 | -0.17 | -0.0059 |
| L336–383 | -3.82 | -3.79 | -3.84 | -0.11 | -0.0044 |
| L384–431 | -2.19 | -2.22 | -2.17 | -0.07 | -0.0026 |
| L432–479 | -1.51 | -1.63 | -1.55 | -0.00 | -0.0019 |
| L480–527 | -3.00 | -2.88 | -3.20 | +0.01 | -0.0034 |
| L528–575 | -9.38 | -9.58 | -8.48 | -0.03 | -0.0112 |
| L576–623 | -5.09 | -5.94 | -5.67 | +0.00 | -0.0070 |
| L624–671 | -0.21 | -0.42 | -0.29 | -0.01 | -0.0005 |
| L672–719 | -0.01 | -0.04 | -0.06 | +0.08 | -0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E13-01 | S13-02 | cut | 113/113/113 | hard_cut | mad 119 | measured |
| E13-02 | S13-02 | character_TOREA_enter | 372/396/408 | camera_reveal |  | observed |
| E13-03 | S13-02 | ribbon_TOREA | 400/408/414 | ribbon_unfold | parented to character | observed |
| E13-04 | S13-02 | date_tab_1832 | 582/588/594 | tab_pop | sky-anchored, pans off L700 | observed |

## Audio lane (measured envelope; not listened)

- A0058 music_bed 410.000–440.000 s: Continuous bed: clip min RMS -32.5 dBFS, median -19.1, p95 -12.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 113→119 (+6 f); 372→377 (+5 f); 400→397 (-3 f); 582→596 (+14 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 410` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
