# Provenance, precedence and comparison guide

1. Fatima's current attachment: SKILL(20261222-143144) (1).md (465 lines, 97,059 source bytes according to Library), source (private ChatGPT library file); archived in archive/attached-source.md. The comprehensive timing/character/camera evidence remains valuable.
2. Latest illustration-first KRZ master (22 Dec 15:35 UTC version), source (private ChatGPT library file); archived in archive/illustration-correction.md. This controls conflicts: native drawn components, not framed paintings.
3. Royal Intervention reference (private ChatGPT library file), Gévaudan 40 clips (private ChatGPT library file), [earlier Paris output](https://drive.google.com/file/d/11Yj83dKEbOFeJdYuz3DghUetZXnqKL-V/view), illustration versus picture-card comparison board (private ChatGPT library file). Private references stay with authorized user, not distributed publicly. Prior observed screenshots and frame measurements—not underlying project or source audio identity—are evidence. This archive is documentation, not a render or a fresh media audit.
4. Current Paris project's approved source, models, VO and opening take priority for episode content. Do not start a different project or replace approved content with reference art.

## Highest-value visual comparisons
| Time | Check | Required transferable behavior |
|---|---|---|
| 17.79–22.3 | Top hand, lower croucher, shadow | top-down and bottom/local construction; true ground contact |
| 24–32 | Connected colored scene, then lightning/rain, trees and foreground closes edges | establish spatial setting before FX; full-bleed selected scenes |
| 32–39 | Storm leaves view and warm field/figures develop | old art remains on same world; new scene at adjacent space |
| 44–48 | diagonal widening and fresh lower/right context | planned angled move and stop, not reverse route |
| 48–49 | portrait starts on a fixed background | the one true camera lock |
| 47–58 | whole portrait build | strokes, fills, undo and redraw |
| 59–66 | centred slow push, 4 s firework loop, glance at 1439 | light and one glance carry the shot |
| 73.75–78.5 | chapel recognizable silhouette, other figures | illustrate logical objects, not scenic cards |

No claim to match exact pixels, original camera properties, fonts, SFX or soundtrack. Compare at same visible scale and focus on the construction technique.

## Included visual evidence
**Every-frame study (December 24 edition).** Camera path removed, frame numbers printed on each tile:
[cast](visuals/study-cast.jpg) · [king swap](visuals/study-king-swap.jpg) · [Duhamel](visuals/study-duhamel-build.jpg) · [hunters](visuals/study-hunters-build.jpg) · [storm swap](visuals/study-storm-swap-646.jpg) · [farmer](visuals/study-farmer-arms.jpg) · [bush hunter](visuals/study-bush-hunter.jpg) · Antoine [planes](visuals/study-antoine-1-planes.jpg), [features](visuals/study-antoine-2-features.jpg), [costume](visuals/study-antoine-3-costume.jpg), [repaint](visuals/study-antoine-4-repaint.jpg) · [glance](visuals/study-gaze-1439.jpg) · [owl and fireworks](visuals/study-owl-fireworks.jpg) · [victims](visuals/study-victims-build.jpg) · [seated Antoine](visuals/study-seated-antoine.jpg) · [wind](visuals/study-wind-leaves.jpg) · [musket](visuals/study-musket-inventory.jpg) · [flag](visuals/study-flag-loop.jpg) · [ribbon](visuals/study-ribbon.jpg)

**Data:** [frames](data/royal-frames.csv) (change, camera shift, scale, paper share) · [reveals](data/royal-reveals.csv) · [VO words](data/royal-vo-words.csv).

**Earlier sheets, still valid:** [comparison board](visuals/illustration-not-picture-cards.jpg) (failed Paris cards against the target) · [hand](visuals/royal-hand.jpg) · [storm A](visuals/royal-fullcolor-0.jpg), [B](visuals/royal-fullcolor-96.jpg) · [handoff A](visuals/royal-handoff-0.jpg), [B](visuals/royal-handoff-96.jpg) · [portrait A](visuals/royal-portrait-0.jpg), [B](visuals/royal-portrait-96.jpg) · chronology [1](visuals/royal-chronology-01.jpg), [2](visuals/royal-chronology-02.jpg), [3](visuals/royal-chronology-03.jpg), [4](visuals/royal-chronology-04.jpg), [5](visuals/royal-chronology-05.jpg) · framing at [48 s](visuals/royal-cadence-hold-48.jpg) (lock), [59 s](visuals/royal-cadence-hold-59.jpg) and [62 s](visuals/royal-cadence-hold-62.jpg) (centred push) · [40-clip index](gevaudan-atlas.md) with [coverage](gevaudan-frame-coverage.csv).

**Superseded:** [the sampled timeline](archive/royal-timeline-sampled.md), with its [quarter-second registration](archive/royal-registration.csv) and [change metrics](archive/royal-frame-metrics.csv). Kept as a record. Where it disagrees with royal-study.md, the study is right.

The Gévaudan clips were **not** re-examined in this edition; their notes still rest on sampled viewing.

## Study another reference the same way
`python3 -I scripts/study.py --help`. Order that works: `extract` → `metrics` (cuts and camera) → `sheet` through every frame → `stab` on each character → `loop` on each repeating effect. A spike in `stab` output is only a lead: check whether sky and background jumped too before calling it acting.
