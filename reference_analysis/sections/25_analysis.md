# Clip 25 — Closing Parallax Tree and Owl Blink

Source 920–950 s (F022079–F022798). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 129 frames; remaining 591 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S25-01 | L000–L119 | 920.000–925.000 | Child + adult hand hand-off |
| S25-02 | L120–L551 | 925.000–943.000 | Coastal path; ancestor; rainbow; carved trunk |
| S25-03 | L552–L719 | 943.000–950.000 | Owl silhouette blinks |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.967.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Modern kid (pink cap, purple puffer vest, orange long sleeve, jeans, sneakers) holding forked sapling branch; adult's large dark-sleeved hand (FG, off-frame body right) reaches toward it L000-L072 (hand-off beat); kid lowers branch, turns L060-L120. Painterly realism: sun rays, turquoise sea, golden grass.
- L120-L168 FG adult's dark body (huge, cropped) slides left as occluder -> reveals coastal boardwalk path: adult (cap, jacket) w/ kid walking away (back view), translucent PALE GHOST-LIKE ancestor figure (sepia/white desaturated, standing frontal, arms down) stands on path facing them — ancestor presence through desaturated translucency.
- L180-L560 slow lateral drift LEFT->RIGHT? (camera trucks right, FG gnarled tree w/ white-grey trunk enters R, path & figures slide left): FG tree fastest, figures mid, sea/horizon slowest; rainbow arc (sky layer) top-right paints in by L204 — echoes clip 05 rainbow (bookend). Light shafts.
- Carved dendroglyph on trunk (human figure w/ round face, rib lines) enters right L444-L528 = callback to clip 04/22 tree carvings.
- Owl silhouette (black, white glowing eyes, ear tufts) on branch revealed L552-L600 (callback to clip 16/24 owls). BLINKS every-frame (evidence/25_blink.jpg): open L600-L602, closing L603-L604 (half-bar), closed L605-L609 (thin white lid line), opening L610-L611, open L612 = slow 9-fr "owl" blink. Second blink L702 half, L703-L705 closed, L706-L707 opening, L708 open (7 fr). Camera keeps drifting right; owl moves w/ branch.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -2.06 | -0.46 | -0.49 | -1.10 | -0.0005 |
| L048–095 | -0.19 | -0.18 | -0.29 | -0.12 | -0.0002 |
| L096–143 | -7.90 | -7.95 | -7.89 | +0.15 | -0.0093 |
| L144–191 | -7.40 | -7.35 | -7.43 | +0.15 | -0.0086 |
| L192–239 | -0.08 | -0.07 | -0.05 | +0.00 | -0.0001 |
| L240–287 | -0.21 | -0.23 | -0.23 | -0.00 | -0.0003 |
| L288–335 | -0.46 | -0.51 | -0.43 | +0.01 | -0.0006 |
| L336–383 | -1.07 | -1.18 | -0.87 | -0.01 | -0.0014 |
| L384–431 | -1.60 | -1.60 | -1.38 | -0.02 | -0.0019 |
| L432–479 | -1.82 | -1.70 | -1.76 | -0.01 | -0.0020 |
| L480–527 | -1.89 | -1.84 | -1.94 | +0.01 | -0.0022 |
| L528–575 | -2.08 | -2.04 | -2.15 | +0.03 | -0.0024 |
| L576–623 | -2.41 | -2.36 | -2.74 | +0.01 | -0.0028 |
| L624–671 | -2.61 | -2.66 | -3.18 | -0.02 | -0.0031 |
| L672–719 | -0.77 | -0.89 | -0.91 | +0.00 | -0.0010 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E25-01 | S25-02 | FG_body_wipe | 120/144/168 | FG_occlusion_wipe | pan -7.9/-7.4 px/f | measured |
| E25-02 | S25-03 | owl_blink_1 | 603/607/611 | blink | close L603-604, shut L605-609, open L610-611 (9 f) | measured |
| E25-03 | S25-03 | owl_blink_2 | 702/704/708 | blink | 7 f | measured |

## Audio lane (measured envelope; not listened)

- A0148 vo_pause 927.875–928.042 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0149 vo_pause 928.125–928.583 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 12 frames; likely VO breath/phrase gap with music bed continuing
- A0150 vo_pause 933.375–933.583 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 6 frames; likely VO breath/phrase gap with music bed continuing
- A0151 vo_pause 942.167–942.333 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0152 vo_pause 948.417–949.917 s: RMS dip >=12 dB below clip median (-19.3 dBFS) for 37 frames; likely VO breath/phrase gap with music bed continuing
- A0153 music_bed 920.000–950.000 s: Continuous bed: clip min RMS -71.7 dBFS, median -19.3, p95 -11.5; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 120→137 (+17 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 920` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
