# Clip 18 — Night Composite and Named Characters

Source 599–629 s (F014375–F015094). Decoded 720/720 frames, local PTS 0.000000–29.958333. Visually opened: 91 frames; remaining 629 decoded/measured only. Audio: envelope measured, not listened.

## Shot list

| Shot | Local frames | Source s | Content |
|---|---|---|---|
| S18-01 | L000–L111 | 599.000–603.667 | Watcher-eye cloud over waka |
| S18-02 | L112–L263 | 603.667–610.000 | Night coast campfire pan |
| S18-03 | L264–L719 | 610.000–629.000 | Fire composite; KOCHE; eye blink; TOREA |

Hard-cut candidates (mad / hist): L112 (90.3/0.26). Metric holds (mean abs diff < 0.35 for ≥12 f): none. Fraction of frames moving: 0.999.

## Frame-by-frame observations (scene build, characters, acting, text, effects)

- L000-L108: magenta/plum ink cloud w/ two blank glowing white round eyes (owl-like "watcher" motif) looming over a pink-sailed waka and a figure on rocks carrying a child/bundle; holds w/ slow drift.
- CUT L112 (S603.67; soft) to night coast: purple-pink sunset band, crescent moon, dark sea, cliffs, FG black reeds/flax silhouettes. Camera pans right/down L120-L240: lone man on rock (back view, arm extended), campfire on beach w/ radiating yellow line-glow, figures sitting around fire.
- L264-L300 black FG silhouette slab wipes in from right (near-layer occluder) revealing new comp: wall of fire (orange/yellow flame shapes) + FG black silhouettes of spectators (heads/shoulders bottom) + subject rim-lit in centre; giant pair of eyes (white sclera, orange iris) in black sky top-right; stars; floating ember streaks (yellow-green dashes).
- Blue tab "KOCHE" (white rect? blue flag, black hand letters) unfolds from left edge L300->L312 (6 fr, readable L312 S612.0) beside subject #1 (Māori chief, beard, topknot, shell necklace, cloak; gesturing hands). Holds to ~L420.
- EYE BLINK verified every-frame (evidence/18_eyes.jpg, crop 480,0,374,120): open L430-L442, top lid descends L443 (partial)-L445, closed L446, opening L447, open L448. Close 3 fr / hold 1 / open 2 = 6-frame blink, both eyes together.
- L504-L564 camera trucks right: subject #2 (younger man, wide smile, carved club in right hand, pounamu pendant) — orange tab "TOREA" folds in at right L564-L576, holds to end. Sky brightens to cyan/peach at far right (dawn edge). Fire flicker continuous throughout.

## Camera / parallax (phase correlation, px per frame at 854×480; top/mid/bottom bands; − = content moves left = camera trucks right)

| Window | dx top | dx mid | dx bot | dy all | norm. dx (÷854) |
|---|---|---|---|---|---|
| L000–047 | -1.28 | -1.55 | -1.58 | +0.00 | -0.0018 |
| L048–095 | -0.32 | -0.54 | -0.53 | -0.02 | -0.0006 |
| L096–143 | -0.01 | +0.00 | -0.14 | -0.25 | +0.0000 |
| L144–191 | +0.08 | +0.02 | +0.05 | -4.67 | +0.0000 |
| L192–239 | -0.03 | -0.04 | -0.03 | -0.13 | -0.0000 |
| L240–287 | -5.50 | -5.93 | -5.90 | -0.04 | -0.0069 |
| L288–335 | -5.74 | -7.76 | -7.93 | -0.04 | -0.0091 |
| L336–383 | -2.08 | -2.85 | -2.90 | +0.01 | -0.0033 |
| L384–431 | -0.32 | -0.80 | -0.60 | +0.04 | -0.0009 |
| L432–479 | -1.34 | -1.76 | -1.79 | -0.00 | -0.0021 |
| L480–527 | -4.05 | -5.66 | -5.88 | -0.01 | -0.0066 |
| L528–575 | -1.82 | -2.38 | -2.16 | +0.04 | -0.0028 |
| L576–623 | -0.56 | -1.25 | -1.27 | -0.01 | -0.0015 |
| L624–671 | -0.58 | -1.38 | -1.45 | +0.03 | -0.0016 |
| L672–719 | -0.93 | -1.52 | -1.56 | -0.00 | -0.0018 |

Band velocities are dominated by the strongest texture in each band, so equal values mean a camera move over a mostly flat composite; differences flag parallax. Verify any parallax claim against the stills.

## Events

| Event | Shot | Layer | Start/Peak/End | Trigger | Keys | Confidence |
|---|---|---|---|---|---|---|
| E18-01 | S18-02 | cut | 112/112/112 | soft_cut | mad 90 | measured |
| E18-02 | S18-03 | FG_slab_wipe | 264/282/300 | FG_occlusion_wipe |  | observed |
| E18-03 | S18-03 | tab_KOCHE | 300/306/312 | ribbon_unfold | 6 f | measured |
| E18-04 | S18-03 | eye_blink | 443/446/448 | blink | close L443-L445, shut L446, open L447-L448 (6 f) | measured |
| E18-05 | S18-03 | tab_TOREA | 560/570/576 | ribbon_unfold |  | observed |

## Audio lane (measured envelope; not listened)

- A0095 music_bed 599.000–629.000 s: Continuous bed: clip min RMS -30.4 dBFS, median -17.0, p95 -10.8; no true silence except clip01 head
- Onset candidates near visual events (unverified identity): 112→123 (+11 f); 264→276 (+12 f); 300→311 (+11 f); 443→449 (+6 f); 560→549 (-11 f)

## Evidence

- 2 fps contact sheets: regenerate with `python3 -I .claude/skills/krz/scripts/contact_sheet.py <clip> sheet.png --start 0 --end 359 --step 12 --cols 6 --width 213 --source-in 599` (and 360–719).
- Native crops committed in `reference_analysis/evidence/` (files prefixed with this clip id).
