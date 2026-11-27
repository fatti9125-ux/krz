# Clip 20 — Mission Label Book Quill and Letters

Source 718–748 s (F017231–F017950). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 63 frames; remaining 657 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S20-01 | L000–L155 | 718.000–724.500 | Chain hands; missionary woman |
| S20-02 | L156–L299 | 724.500–730.500 | Mission house vignette + ribbon |
| S20-03 | L300–L719 | 730.500–748.000 | Book, quill, letters, assembly house, cave fire |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 1.0.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Purple hill wash w/ black silhouette hands joined by chain (captivity/servitude symbol, graphic silhouette) under European man; crates top-left. L060-L132 European woman (missionary, blonde updo, purple dress w/ ruff collar, warm smile, 3/4) assembles from particles over the hill (right), chain-hands fade L144-L168.
- L156-L240 small vignette builds by particles to her right: dark-robed pastor + two kneeling/seated children + mission house (thatched/tile roof, ochre walls) on green wash.
- Cyan ribbon w/ blue folded tails "GERMAN MISSION HOUSE" unfolds CENTRE-OUT: L240 shows only "MISSION", L246 full text (6 frames), holds to ~L300, collapses back toward centre ~L312-L324.
- L300-L372 open book (ruled pages, handwriting) + inkwell + feather quill emerge through soft grey wash edge (bottom right); quill tilts/writes. L432-L516 letters (pink & cream envelopes / folded pages) stream out of the book diagonally down-left in an arc, overlapping, as camera follows down.
- L492-L540 the letters lead to a large building (sandstone, blue slate roof, many windows) rising on a green-to-navy wash island; magenta ribbon "THE SHEDIFICE"(as lettered) + small sub-caption "GENERAL ASSEMBLY HOUSE" appear L552-L576 (two-tier label: name + descriptor).
- L600-L708 camera tilts down: island wash -> night sky w/ crescent moon; purple-brown rocky cave/hollow with small orange campfire and tiny silhouettes; figure enters bottom-right L708.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -1.72 | -1.71 | -1.73 | +0.02 | -0.0020 |
| L048–095 | -2.84 | -2.78 | -2.75 | +0.27 | -0.0033 |
| L096–143 | -3.98 | -3.99 | -4.00 | +0.21 | -0.0047 |
| L144–191 | -4.02 | -4.04 | -4.08 | +0.73 | -0.0047 |
| L192–239 | -2.47 | -2.47 | -2.56 | +0.36 | -0.0029 |
| L240–287 | -1.52 | -1.58 | -1.60 | +0.04 | -0.0019 |
| L288–335 | -2.21 | -2.19 | -2.14 | -0.41 | -0.0026 |
| L336–383 | -2.42 | -2.46 | -2.48 | -1.94 | -0.0029 |
| L384–431 | -1.34 | -1.29 | -1.25 | -1.87 | -0.0015 |
| L432–479 | -0.01 | -0.01 | +0.02 | -2.10 | -0.0000 |
| L480–527 | +0.01 | +0.03 | -0.00 | -3.94 | +0.0000 |
| L528–575 | -0.02 | -0.01 | -0.01 | -2.08 | -0.0000 |
| L576–623 | -0.01 | -0.01 | -0.01 | -5.72 | -0.0000 |
| L624–671 | -0.03 | -0.02 | -0.06 | -1.44 | -0.0000 |
| L672–719 | -0.05 | -0.03 | -0.03 | -1.85 | -0.0000 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E20-01 | S20-02 | ribbon_GERMAN_MISSION_HOUSE | 238/246/252 | ribbon_unfold_centre_out | 'MISSION' only @L240, full @L246 | measured |
| E20-02 | S20-03 | letters_stream | 432/470/516 | object_stream |  | observed |
| E20-03 | S20-03 | ribbon_two_tier | 552/564/576 | ribbon_unfold |  | measured |

## Audio lane (measured envelope; not listened)

- A0106 vo_pause 743.500–743.708 s: RMS dip >=12 dB below clip median (-17.1 dBFS) for 6 frames; likely VO breath/phrase gap with music bed continuing
- A0107 music_bed 718.000–748.000 s: Continuous bed: clip min RMS -31.8 dBFS, median -17.1, p95 -11.0; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 238→249 (+11 f); 432→433 (+1 f); 552→545 (-7 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 718` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
