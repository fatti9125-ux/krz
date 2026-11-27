# Clip 22 — Vignette Contrast and Particle Effect

Source 818–848 s (F019631–F020350). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 76 frames; remaining 644 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S22-01 | L000–L251 | 818.000–828.500 | Purple pillars; settler couple |
| S22-02 | L252–L419 | 828.500–835.500 | Map red->green + 3% bar |
| S22-03 | L420–L719 | 835.500–848.000 | Moonlit elder; moon eyes; particle dissolve |

Hard-cut candidates (mad / hist): L420 (77.5/0.68). Metric holds (mean abs diff < 0.35 for ≥12 f): L043–L060, L386–L419, L420–L459. Fraction of frames moving: 0.853.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Cream paper: tall purple watercolor pillars (institution/parliament metaphor) with small black silhouette figures on top; a blue/green framed island map "document" assembles on the pillar L036-L060 (inserted graphic). Two Moriori figures (left, one arm raised pointing/protesting) look up at it. Hold L043-L060.
- L120-L156 European couple (man w/ dark suit, beard, cane; woman in pink dress & bonnet) assemble from particles; dark smoke rises from a hut behind; Moriori woman & child appear at right (L192-L216). Camera pans right.
- L252-L300 Chatham Islands map paints in on pale cyan: land fills RED (orange-red wash) then a separate progress bar (red fill in white bar) beneath; magenta ribbon "THE CHATHAM ISLANDS" top-right L312. DATA-VIZ: L336-L408 land colour CONVERTS red->olive-green progressively (evidence/22_map.jpg) while the bar drains from ~95% red to a tiny sliver labelled "3%" (L396-L408). Land change = loss of land ownership/population depicted as colour coverage (no gore).
- Hold L386-L419; CUT L420 (S835.5) to painterly moonlit coast: elder (white hair, red/grey cloak, staff) standing on grassy cliff edge, back 3/4, looking at a pale moon; tall grass sways. Hold L420-L459 then moon DOUBLES into two glowing "eyes" (second disc fades in L480-L504) w/ small blue gem-like nose shape between = eye motif made from the moon.
- PARTICLE DISINTEGRATION (evidence/22_part.jpg every 4th fr): elder solid to L604; flakes peel from centre/right edge L608-L616; body >50% fragments L624-L632; flakes (sampled colours red/green/brown, ~4-12 px, tumbling) drift up-left w/ wind L636-L672; clear by ~L696. Background cliff/grass stays stable (edge stays unchanged = proof it's a character-layer effect). Simultaneously a FG trunk w/ dendroglyph carving (human figure, ribcage) slides in from right L668-L700 (wipe to next scene).

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | +0.04 | -0.01 | -0.03 | +0.03 | -0.0000 |
| L048–095 | -1.06 | -1.10 | -1.16 | -0.00 | -0.0013 |
| L096–143 | -7.50 | -7.60 | -7.60 | -0.00 | -0.0089 |
| L144–191 | -2.43 | -2.41 | -2.43 | +0.01 | -0.0028 |
| L192–239 | -3.54 | -3.54 | -3.52 | +0.13 | -0.0041 |
| L240–287 | -9.42 | -9.58 | -9.59 | +1.87 | -0.0112 |
| L288–335 | -1.63 | -1.60 | -1.50 | +0.14 | -0.0019 |
| L336–383 | -0.04 | -0.05 | -0.06 | +0.01 | -0.0001 |
| L384–431 | -0.01 | -0.01 | -0.01 | +0.00 | -0.0000 |
| L432–479 | -0.01 | -0.02 | -0.06 | -0.00 | -0.0000 |
| L480–527 | -0.20 | -0.17 | -0.14 | +0.03 | -0.0002 |
| L528–575 | -0.25 | -0.21 | -0.23 | +0.03 | -0.0002 |
| L576–623 | -0.37 | -0.33 | -0.33 | +0.06 | -0.0004 |
| L624–671 | -0.40 | -0.13 | -0.54 | +0.05 | -0.0002 |
| L672–719 | -8.19 | -8.06 | -7.91 | +0.03 | -0.0094 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E22-01 | S22-02 | map_colour_bar | 336/372/408 | colour_conversion |  | measured |
| E22-02 | S22-03 | cut | 420/420/420 | hard_cut | mad 78 | measured |
| E22-03 | S22-03 | moon_eyes | 480/492/504 | fade_in_second_disc |  | observed |
| E22-04 | S22-03 | particle_disintegration | 608/636/696 | particle_dissolve | flakes peel L608; >50% L624-632; clear ~L696 | measured |

## Audio lane (measured envelope; not listened)

- A0119 vo_pause 824.417–824.583 s: RMS dip >=12 dB below clip median (-18.7 dBFS) for 5 frames; likely VO breath/phrase gap with music bed continuing
- A0120 music_bed 818.000–848.000 s: Continuous bed: clip min RMS -37.4 dBFS, median -18.7, p95 -11.6; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 336→380 (+44 f); 420→410 (-10 f); 480→472 (-8 f); 608→626 (+18 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 818` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
