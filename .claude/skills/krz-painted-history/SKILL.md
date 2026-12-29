---
name: krz-painted-history
description: Plan, build, animate and inspect original KRZ historical 2D editorial illustrations directly on warm parchment, with separate hand-drawn humans, animals, props and connected landscapes, localized illustrated form builds, occasional full-bleed color tableaux, intermittent locked/forward multi-axis camera, independent gaze and acting, original narration and scene-specific effects. Built on an every-frame study of the Royal Intervention reference (cast, drawing finishes, reveal timing, hidden pose swaps, ribbons, camera, voice sync) and includes scripts to study another reference clip the same way. Use for Paris Wolves and matching historical videos on parchment. Reject framed paintings, oil-landscape cards, wipes, constant camera drift and vector-sticker actors.
---

# KRZ painted history — production director
**Edition: 24 December 2026, every-frame revision.** Fatima's modular guide with the illustration-first correction, now checked against all 2,496 frames of the reference. It is not Quill, Punic, Ink Puppet or the separate `krz` house style. Do not import their styles or render pipelines.

## Start here
- [Illustration contract](references/illustration.md) controls art generation. Read before selecting, generating or editing assets. The later correction wins over every older use of “painted scene,” “vignette,” or “painterly.” They never mean a scenic picture card.
- [Persistent canvas](references/world.md) and [camera](references/camera.md) control scene geography and timing.
- [Scene build](references/build.md), [characters and animals](references/characters.md), [acting](references/acting.md), [backgrounds](references/backgrounds.md), [weather and atmosphere](references/weather.md), [graphics and maps](references/graphics.md), [voice and sound](references/audio.md), [production workflow](references/workflow.md), [quality control](references/quality.md).
- **[Every-frame study](references/royal-study.md)** is the authority on what the reference does: passages and cuts, camera per second, how things appear, the portrait build, acting, effects, ribbons, voice sync. **[Cast and drawing style](references/royal-characters.md)** covers every character, the three finishes and the palettes. Read both before planning a scene.
- [Gévaudan clip pointers](references/gevaudan.md) and [provenance and visual sheets](references/evidence.md) give comparison sources. references/archive holds older text as a record only, including superseded claims.

**Reference fact or house rule?** The study says what the reference does. The absolute rules below are Fatima's and win where they differ: true camera locks, blinks, one action per ACT cue and one persistent world are requirements even though the reference has one lock, no blinks and three passage cuts. Never cite the reference as proof of a house rule.

## What makes the reference work
1. **Paint to the word.** First mark about 7 frames before the trigger word, readable about 18 frames after. Lists are drawn item by item, in number and order.
2. **Many seeds, important part late.** 20–25 frames from scattered ink specks to a finished figure: contact point, body, then face or gesture. Neighbouring reveals overlap.
3. **Hide the pose swap.** Two finished drawings, changed in one frame under a louder event (ribbon collapse, lightning).
4. **Hold still and let light act.** One glance and firework light on the edges carry seven seconds.
5. **Match finish to scene.** Brush contour and wash on paper, lineless paint with rim light at night, pure silhouette for threat and distance.
6. **One saturated colour per region.** The colour change tells the viewer the subject changed.
7. **Contrast in camera speed.** Calm 5–10 % of the frame width per second, brief 20–38 % travels, eased both ways, no overshoot.

## Absolute rules
1. Generate **individual illustrated subjects / logical parts**. No complete scenic paintings with rectangular/rough-edged boundaries pasted on parchment. Even pretty paintings fail. Broad gouache-like planes, sparse expressive contours, asymmetrical hand-drawn shapes and local shading, consistent illustrative medium for characters and animals. Build anatomy and contact before detail.
2. One persistent world on off-white beige parchment. Older permanent art retains its world position and full accumulated paint coverage; it can leave the viewport, never be wiped or dissolved. No new stage reset, no disappearing old painting. Connected land and sky where appropriate; open paper where intentional.
3. Camera must STOP to let the painting or action develop. Forward-only refers to spatial/story route when traveling, not constant movement. Travel may be upward/downward/diagonal/sideways; widening into NEW space is allowed. Never rewind to the earlier scene. Separate all reveals, actors, effects and labels from camera, verify effective composed transform on every LOCK frame.
4. Build objects/figures by actual forms, not one reveal mask over finished cards. Oversized hand can enter from top; figures and ground may develop underneath; eyes and clothing draw sequentially on a locked pose. Stagger local reveals with varied directions; not every part needs a directional wipe.
5. Some scenes become coherent full color, reaching all four edges through connected sky, terrain, characters, foreground and occluders. Establish subjects and ground before weather; rain can overlap final enclosure. Do not convert every scene to full bleed, do not add rain for decoration.
6. Natural independent eye blinks (house rule; the reference has none); local pupil glances and selected character actions (hand/turn/walk/wolf contact) when story requires. No constant idle bob, floating limbs, detached props, or talking merely because off-screen narrator speaks. Keep approved identities and voiceover.
7. Exact original approved VO and script drive the timeline. Use existing authorized audio; do not invent its words or timecodes. If new nonmusical audio is actually requested, use Sound by default, and otherwise leave missing audio pending. No copying music from reference. Maps only when story needs them; real geography, clean type and simple period-appropriate labels.
8. First pass is static asset/composite proof, then short locked/travel/locked motion check, then approved preview or requested runtime. Preserve existing project and fix the smallest offending layer. Never re-render entire film solely because a skill changed.

9. **One face per person.** Never lay a fixed head over a painted figure that keeps its own: cut the painted head off along the neck first, in every walking step, and check nose, hat and beard at full size.
10. **Feet on something.** Everybody who stands, walks or runs gets a visible painted ground (street, boards, earth, bank, boat) with a contact shadow, and the feet are on it in every frame. Nobody hovers on bare wash. A walking picture travels at the speed of its steps.
11. **Few full-colour scenes.** Parchment with one colour wash is the normal look; roughly one complete-colour scene per 1.5 minutes, each a new place.
12. Check every generated picture before use: one hat, two arms, five fingers, right age, right direction, nothing cut off. Repaint faults; do not animate over them.

## Workflow
1. Locate original editable project, VO, reference evidence, existing approved models and previous exports. Inventory source and edits; do not guess a missing file. Fill templates/project-inputs.md and cue-sheet.csv.
2. Establish cue timings from actual source audio, action, transition, asset coverage and camera state; mark untimed if missing. Draw a world plan (world-layout.csv). Use OPEN, IMMERSIVE_BUILD, IMMERSIVE_HOLD or HANDOFF per cue.
3. Make isolated alpha-based cathedral/gate/human/wolf proofs plus a composited still and compare the exact matching reference. Check texture and pose without background. Use asset-register.csv; approve art before motion.
4. Design independent brush, acting, weather, graphics, audio, camera timelines. Use camera-cues.csv, reveal-cues.csv, acting-cues.csv, audio-cues.csv. Verify actual frame/time relationship.
5. Mark one trigger word per reveal from real word times and set reveal starts from it.
6. Internally inspect 12–18s representative junction: held local build → finite forward travel, old/new coexisting → held action or FX. Include real VO if accessible. Compare output at preview resolution and crop. Use qc-report.md and correct failed elements only.
7. Extend approved visual language to requested duration, review actual decoded export, verify frame count/duration, VO, scene continuity and all gates. Preserve editable layers.

No renderer or Adobe installation is included or claimed. Use your available project tools; standalone templates are not a video. `scripts/study.py` only analyses reference footage (needs ffmpeg, numpy, opencv-python-headless).
