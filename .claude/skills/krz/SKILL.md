---
name: krz
description: Painted historical-explainer animation direction distilled from a frame-level study of "The Horrors of the Remote Island Rekohu" reference clips. Use when planning, storyboarding, timing, or building animation in that painted documentary style: coastal/landscape parallax reveals, watercolour paper montages, painted maps with ribbons and pins, scenery-integrated brush titles, name/date tabs, character tableaux, blinks and eye motifs, foreground occlusion wipes, particle transitions, and VO-paced sound layout. Also use to analyse any reference video frame by frame (contact sheets, filmstrips, cut/hold detection, camera/parallax measurement, audio envelope cues) or to turn a narration script into timed shot cards and a pilot.
---

# KRZ: painted historical explainer direction

This skill turns a narration script into a painted, documentary-style animation plan, and it can analyse new reference footage the same way the Rekohu reference was analysed. Every rule here comes from measured reference frames. The evidence is in `reference_analysis/` at the repo root: `sections/NN_analysis.md`, `events.csv`, `frames.csv`, `audio_cues.csv`, and the native crops in `evidence/`.

**Read as needed:**
- `references/style_bible.md`: visual registers, palette, character design, staging grammar, motifs, sensitivity rules.
- `references/timing_and_motion.md`: measured camera speeds, easing, reveal/title/label/blink timings, audio findings.
- `references/templates.md`: eight build recipes (T1–T8) with layer names, reference ranges, start values, and controls.
- `references/clip_catalog.md`: which reference clip and frames to look at for any technique.
- `references/scene_variety.md`: **never repeat a composition.** It gives the measured novelty rate (the reference repeats 2.9 % of its seconds), how each beat gets a new drawing, an acting beat or an object event, and the repeat audit tool. Read it before writing any shot plan.
- `references/character_style.md`: **how characters are drawn**: cel-shaded flat colour, coloured outlines, lash-flick eyes, rim light. Read it before designing any character.

## The ten rules that define the look

1. **The camera almost never stops.** Slow trucks/tilts at 0.5–1.2 % of frame width per frame, with long ease-ins (6–12 s) and long ease-out tails. "Holds" keep a 0.2–0.5 px/f drift, and true rest holds last 1–4 s after a reveal.
2. **The camera finds characters; they don't walk in.** Paint beyond the viewport and reveal figures, labels, and landmarks in narrative order as the camera travels.
3. **Use three depth tiers:** dark, cropped foreground observers, a lit midground subject, and the story object far behind. Parallax multipliers are about sky 0.25, mid 1.0, foreground 1.35, occluder 2–3.
4. **Transitions are mostly organic:** wet watercolour blooms, ink-splatter edges, foreground occlusion wipes (foliage, cloth, body, trunk), dissolves under a persistent overlay, and particle assembly/disintegration. Save hard cuts for a register change (painted ↔ paper ↔ graphic).
5. **Titles live in the world.** Brush capitals written on in stroke order (~1.7 f/letter, 20–30 f to readable) on the sky, behind the horizon, or on a tree trunk. Each chapter gets one hue. A title leaves with the camera, not with a fade, and lands in a VO breath gap.
6. **Labels are hand-lettered ribbons and tabs** that unfold centre-out in 6 f and hold 4–5 s. Name tabs go beside the head and are parented to the character. Date tabs go in the sky. Place tags anchor to the geography. Institutions get two tiers (name + descriptor).
7. **Characters are crisp cel-shaded designs set into painterly backgrounds.** Use flat fills, one hard warm cel shadow, a coloured outline, a lash-flick eye and a crisp rim light; never soft airbrushed shading. **Acting is economical.** Use held drawings, pose swaps, eye darts (2 f moves, 6–12 f holds), 6 f human blinks (3 close, 1 shut, 2 open), 9 f slow creature blinks (2/5/2), and occasionally a deliberate no-blink stare. Spend effort on eyes and hands.
8. **Show harm symbolically.** Silhouettes, glowing eyes, red/plum washes, fire, aftermath, symbolic objects (chain-linked hands, skull-shaped steam, a headline, map colour loss). No gore.
9. **Recurring motifs carry the theme** (watcher eyes, a guide animal, carved trees, a rainbow), and they bookend the film. Derive original motifs from your own story.
10. **Sound:** a continuous music bed under the VO, never silence. Put big reveals in VO gaps (median 7 f, longer ones up to ~35 f), and keep VO clear and every mix layer editable. SFX sync in the reference is unverified, so listen before imitating it.

## Workflow A: script → shot plan → pilot

1. **Ingest** the script and the VO. Use real VO timings when available; otherwise estimate ~2.6 words/s and mark the timings provisional.
2. **Beat the narration.** One beat per idea or clause. Tag each beat with a purpose: place, person, date, cause, consequence, emotion, or chapter.
3. **Pick a register per beat** (style_bible §1). For a light-blue house-canvas explainer, keep standard scenes on the house canvas and use painted cutaways (A), map/paper montages (B), and brief symbolic inserts (E) where the script calls for them.
4. **Pick a template per beat** (T1–T8) and fill one shot card per shot:
   `shot ID | VO phrase + in/out | visual objective | background layers | actor poses/eye lines | what enters when | camera | map/text | effects | sound | shot end | reuse/new assets | reference evidence`.
   Add normalised layer transforms and a timeline. Every shot ends in a readable state.
5. **Check the plan:**
   - No reprises. Every beat is a new composition (`references/scene_variety.md`).
   - Each cut changes at least two of: size, angle, set, palette, register, lead character.
   - Every shot has an acting beat or an object event.
   - Run `production/moriori/tools/repeat_audit.py` on the cut; the target is ≤ 5 % repeated seconds.
   - No more than 2 simultaneous motions; each label has ≥ 4 s of readable hold; titles sit in VO gaps; reveals follow narrative order; cultural names, spellings, and geography are verified; artist recreations are distinguishable from archive inserts.
6. **Build the pilot** (default 45–60 s, 1920×1080, 24 fps unless the user asks otherwise) in the user's stack: After Effects (named layers + JSX), Adobe Animate (symbol timelines + JSFL), or Remotion (compositions + cue JSON). Deliver a playable MP4 plus the editable project. Validate by stepping key frames at output size, reading captions at output size, and checking A/V sync. Report anything you could not preview.

Write plans to `production/shot_plan.md` and cue data to `production/cues.json`.

**Worked example:** `production/pilot/` is a complete 54 s pilot built this way with no external art: Python + numpy/OpenCV procedural painting, a VO-driven cue timeline, and separate audio stems. Reuse its toolkit `pt.py` for the following:
- `wash` (watercolour with drying edges)
- `strokes` (brush texture)
- `bloom_mask` (wet-edge reveals)
- `paint_text` and `reveal_letters` (brush titles with drips and stroke write-on)
- `ribbon` and `unfold` (6 f centre-out tabs)
- `view` (2.5D parallax camera)

Reuse `characters.py` for spline shapes with volume shading and rims, and for the eye rig with blinks and darts. Reuse `scenes2.Dissolve` for the noise-matte particle transition.

## Workflow B: analyse a new reference video

Scripts are in `scripts/`. Run them with `python3 -I` and pass paths as arguments; they need `ffmpeg`/`ffprobe`, `numpy`, and `Pillow`.

```bash
python3 -I .claude/skills/krz/scripts/frame_metrics.py clip.mp4 out/        # per-frame hash, diffs, 3x3 region diffs, luma/RGB + thumbs
python3 -I .claude/skills/krz/scripts/contact_sheet.py clip.mp4 sheet.png --step 12 --source-in 0   # 2 fps labelled sheet
python3 -I .claude/skills/krz/scripts/contact_sheet.py clip.mp4 strip.png --start 440 --end 450 --step 1 --width 0 --crop 480,0,374,120  # every-frame native crop
python3 -I .claude/skills/krz/scripts/band_motion.py clip.mp4 motion.csv    # camera/parallax: dx,dy per band per frame
python3 -I .claude/skills/krz/scripts/audio_cues.py clip.mp4 out/clip        # RMS/band envelope + onset candidates on the frame grid
```

Method: probe the frame counts and PTS first, and write a manifest. Watch 2 fps sheets for the structure. Find cut/hold candidates from the metrics. Open every frame around short beats (blinks, tab unfolds, title write-ons, particles) at native size. Measure camera speed from `band_motion`. Log events with start/peak/end frames. Keep audio identities `unverified` unless you actually listened. Watch for encoder I-frames, which cause one-frame diff spikes that are not cuts or blinks. Store both local and source time; for clip packs, verify alignment by cross-matching overlapping ranges.

## Guardrails

- Study and reuse techniques, not the reference's characters, artwork, titles, or motifs.
- Treat depictions of real peoples and histories with dignity. Verify names, macrons, and places with sources, and flag anything uncertain to the user.
- Keep evidence and invention separate: say what is measured, what is observed, and what is inferred (rigs, brush tools, exact colours, easing curves, and source stems are not recoverable from a flattened export).
