# Clip 04 — Map to Carved Tree and Coast

Source 66–96 s (F001583–F002302). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 60 frames; remaining 660 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S04-01 | L000–L275 | 66.000–77.500 | Map lens inset |
| S04-02 | L276–L719 | 77.500–96.000 | Dissolve to carved-tree coast; lateral pan |

Hard-cut candidates (mad / hist): none. Metric holds (mean abs diff < 0.35 for ≥12 f): L194–L213, L225–L249, L378–L390. Fraction of frames moving: 0.886.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- Map holds (NZ ribbon exits L084-L096: shrinks into point). L156-L180 pin "REKOHU" grows; L204 hold.
- L216-L228 circular lens inset (dark teal rim, pale-yellow island w/ green shading = Rekohu detail) scales up from pin location to ~half-frame on right; REKOHU flag moves to sit on the lens (re-anchored). Holds ~L228-L276.
- L276-L348 cross-dissolve UNDER the lens: map plate -> live landscape (carved tree trunk with dendroglyph human figure - head w/ eyes, rib lines, raised arms; grass coast; stormy grey sky). Lens & tag persist on top then dissolve out ~L348-L360 (layer handoff: overlay persists across BG change = continuity bridge).
- L360-L720 slow rightward pan (trunk exits left ~L600), long-grass FG blades sway, gulls (white V-strokes) glide; dark storm sky bands, teal sea w/ white wave dashes, red-brown cliffs, distant headland. Warm light bloom from right ~L696+.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -0.45 | -0.43 | -0.41 | -0.01 | -0.0005 |
| L048–095 | -0.39 | -0.39 | -0.37 | -0.02 | -0.0005 |
| L096–143 | -0.33 | -0.33 | -0.33 | -0.02 | -0.0004 |
| L144–191 | -0.25 | -0.25 | -0.25 | -0.02 | -0.0003 |
| L192–239 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L240–287 | +0.00 | +0.00 | +0.00 | +0.00 | +0.0000 |
| L288–335 | +0.00 | +0.00 | -0.00 | +0.00 | +0.0000 |
| L336–383 | +0.00 | +0.00 | +0.02 | +0.01 | +0.0000 |
| L384–431 | -0.06 | -0.08 | -0.07 | -0.02 | -0.0001 |
| L432–479 | -0.32 | -0.34 | -0.37 | -0.01 | -0.0004 |
| L480–527 | -1.52 | -1.34 | -1.32 | +0.01 | -0.0016 |
| L528–575 | -2.12 | -1.96 | -1.96 | +0.01 | -0.0023 |
| L576–623 | -3.83 | -3.24 | -3.42 | +0.01 | -0.0038 |
| L624–671 | -4.74 | -4.01 | -4.12 | +0.03 | -0.0047 |
| L672–719 | -3.90 | -4.08 | -4.31 | -0.00 | -0.0048 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E04-01 | S04-01 | lens_inset | 216/228/276 | scale_up | 12 f scale-up then hold ~48 f | observed |
| E04-02 | S04-02 | bg_dissolve | 276/312/348 | cross_dissolve_under_overlay | lens+tag persist above, fade L348-L360 | observed |
| E04-03 | S04-02 | camera | 384/624/719 | camera_truck | ease-in: -0.06,-0.32,-1.5,-2.1,-3.8,-4.7 px/f per 2 s window | measured |

## Audio lane (measured envelope; not listened)

- A0016 music_bed 66.000–96.000 s: Continuous bed: clip min RMS -33.7 dBFS, median -18.8, p95 -12.1; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 276→304 (+28 f); 384→377 (-7 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 66` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
