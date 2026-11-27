# Shot plan (awaiting script)

No target script or VO was supplied with the reference pack, so no project shot plan or pilot exists yet. When you provide a script (and VO, if any), the `krz` skill fills this file with one card per shot in the format below. It also writes `production/cues.json` (the T8 cue schema in `.claude/skills/krz/references/templates.md`) and builds a 45–60 s pilot at 1920×1080/24 fps (unless you ask for another format) in your chosen stack: After Effects + JSX, Animate + JSFL, or Remotion.

## Card format

| Field | Content |
|---|---|
| shot ID | P01, P02… |
| VO phrase / in / out | exact words; seconds (actual VO timing, or provisional at ~2.6 words/s) |
| visual objective | what the viewer must understand by the end of the shot |
| background layers | back → front, named (e.g. `SKY_gradient`, `SEA_plate`, `TERRAIN_mid`, `FG_occluder_tree`) |
| actor poses / eye lines | facing, gaze target (normalised x, y), active hand/prop, blink frames |
| what enters when | element → frame, method (camera reveal, bloom, particle assembly, unfold) |
| camera | path in normalised units, duration, ease-in/out %, rest hold |
| map / text | text exactly as scripted (accents/macrons preserved), style, anchor layer, unfold/hold/exit frames |
| effects | washes, particles, glow, atmosphere with parameters |
| sound | VO lane, bed, ambience, SFX candidates (mark unverified) |
| shot end | the readable end state |
| reuse / new assets | asset IDs, provenance (original / licensed / archive with credit) |
| reference evidence | clip + local frames from `reference_analysis/` |

## Asset provenance rule

All characters, backgrounds and motifs must be original or approved assets. Archive images get a distinct presentation and a credit. Artist recreations are labelled as illustrations.
