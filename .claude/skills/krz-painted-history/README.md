# KRZ painted history: skill package

A documentation skill for illustrated historical films on parchment. It holds modular guides, measured reference data, quality gates, blank production forms and one analysis script. It contains no renderer, no art to reuse and no finished video.

**Install.** Claude Code: put this folder in your project's `.claude/skills/`, so that `SKILL.md` sits directly inside `krz-painted-history/`. Claude app: upload the packaged `.skill` file, replacing the older version.

Start with `SKILL.md` and load only the modules the current shot needs. In a production project, fill in `templates/project-inputs.md` to link the source art, audio, references and current edit. Do not overwrite a user's project.

## What changed in the every-frame revision (24 December 2026)
**New:** `references/royal-study.md`, `references/royal-characters.md`, `references/data/` (every frame, reveal and VO word), 19 camera-locked study sheets, `scripts/study.py`.

**Corrected**
| Before | Now |
|---|---|
| 59–66 s is a "true hold" | Centred slow push, about +3.5 %. The only true lock is 48–49 s |
| Glance at frames 1475–1478 | One-frame glance at 1439; 1477 is a whole-picture shift |
| Red "map-like field" or "colour bridge" at 67–73 s | Blood trail linking the victims to the next place |
| "Coloured flashes" | Fireworks on an exact 96-frame loop, lighting edges |
| Figures avoid an outline | Brush contour on paper scenes, none in the night portrait |
| Blinks implied by the reference | No blinks in the clip; they stay as a house rule |
| Voice sync unknown | 41 reveals timed against the spoken words |

**Moved to `references/archive/`:** the sampled timeline and its two data files. **Removed:** the four 60–63 s eye sheets and the old gaze sheet, which showed the wrong moment.

**Still unverified:** music and sound effects, original rigs and fonts. The Gévaudan clips were not re-examined.
