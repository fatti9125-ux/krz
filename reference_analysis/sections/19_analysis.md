# Clip 19 — Face Closeup to Painted Geography

Source 681–711 s (F016343–F017062). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 80 frames; remaining 640 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S19-01 | L000–L438 | 681.000–699.292 | Skull steam; grief profile; tear |
| S19-02 | L439–L719 | 699.292–711.000 | Island map; flag 1842; crates; surveyor |

Hard-cut candidates (mad / hist): L439 (192.1/0.97). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.982.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L060: dark vignette: bowl of food w/ green steam forming a SKULL shape (sickness/death symbol, stylized not graphic) + night ship under crescent moon on deep-blue sea; edge of a figure at left. Camera pans right; large profile close-up of grieving Moriori man slides in from right L036-L096 (downcast eyes, furrowed brow, small red scar marks on cheek, red drip marks at chin bottom edge — implied injury kept minimal).
- L156-L216 BG behind him changes to dark ship-hold interior (wood planks) with a huddled frightened figure (crouched, hugging knees) lit by small yellow lamp glow; man in FG holds (slow drift). Interior figure fades to black L384-L396 (BG darkens = isolation).
- TEAR every 2 frames (evidence/19_tear.jpg): highlight bead forms in eye corner L386-L392, detaches L394, runs down cheek L396-L404 leaving a thin white trail, trail fades L406-L414, gone L416; bead remains at lid L420+. ~30 frames total.
- CUT L439 (S699.29) to cream paper: Rekohu/Chatham island map blooms in watercolor (green land, cyan sea) from centre outward L444-L492; white cloud cutouts w/ blue shadows; British flag (Union Jack) on pole pops onto island L504-L516 (flag waves); yellow tab "1842" pops L540, exits by L588 (shrinks, particle).
- L576-L612 two wooden crates labelled "SYDNEY" and "SAN FRANCISCO" (hand-lettered, stencil-ish) assemble from particles on island (trade/export motif); purple shadow wash creeps in bottom-right; L672-L708 European man (red jacket, white trousers, cap) standing on purple rock shading eyes w/ hand (surveying gesture), assembles from particles.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -4.69 | -4.80 | -4.94 | +0.06 | -0.0056 |
| L048–095 | -4.15 | -4.17 | -4.17 | +0.03 | -0.0049 |
| L096–143 | -2.10 | -2.17 | -2.19 | -0.06 | -0.0025 |
| L144–191 | -5.79 | -5.85 | -5.82 | -0.16 | -0.0068 |
| L192–239 | -0.09 | -0.03 | -0.03 | -0.02 | -0.0000 |
| L240–287 | -0.02 | +0.03 | -0.04 | -0.01 | +0.0000 |
| L288–335 | -0.02 | +0.05 | -0.04 | -0.01 | +0.0001 |
| L336–383 | +0.60 | +1.13 | +0.49 | -0.05 | +0.0013 |
| L384–431 | +0.65 | +0.79 | +0.64 | +0.03 | +0.0009 |
| L432–479 | -0.01 | -0.00 | +0.01 | +0.00 | -0.0000 |
| L480–527 | -0.03 | -0.01 | +0.01 | +0.01 | -0.0000 |
| L528–575 | -2.23 | -2.37 | -2.14 | +0.04 | -0.0028 |
| L576–623 | -1.99 | -2.08 | -2.07 | +0.03 | -0.0024 |
| L624–671 | -3.50 | -3.55 | -3.53 | -0.00 | -0.0042 |
| L672–719 | -4.77 | -4.84 | -4.88 | -0.01 | -0.0057 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E19-01 | S19-01 | tear | 386/396/416 | tear_run | bead L386-392, detach L394, run L396-404, fade L406-414 | measured |
| E19-02 | S19-02 | cut | 439/439/439 | hard_cut | mad 192 | measured |
| E19-03 | S19-02 | flag_and_tab_1842 | 504/540/588 | pop |  | observed |

## Audio lane (measured envelope; not listened)

- A0101 vo_pause 705.000–705.167 s: RMS dip >=12 dB below clip median (-18.3 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0102 music_bed 681.000–711.000 s: Continuous bed: clip min RMS -32.7 dBFS, median -18.3, p95 -11.0; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 386→376 (-10 f); 439→448 (+9 f); 504→535 (+31 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 681` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
