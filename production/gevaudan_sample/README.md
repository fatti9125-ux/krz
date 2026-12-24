# The Beast of Gévaudan: 60 s style sample

1920x1080, 24 fps, 1,440 frames. Built to `.claude/skills/krz-painted-history` (cast, finishes and timing from `references/royal-study.md`).
Final file: `../output/Gevaudan_sample_60s.mp4`.

| File | Role |
|---|---|
| `art.py`, `gen.py` | Prompt list and painter (FLUX.2-klein-4B, Apache-2.0, on CPU). Pictures land in `art/`. No reference pixels are used: second poses are edits of our own pictures. |
| `vo.py`, `words.py` | Placeholder narration (Kokoro-82M, Apache-2.0) and its word times, in `vo/` |
| `engine.py` | Ink-blot reveal, sprites, eased camera with true locks, paper |
| `fx.py` | Mattes, ribbons, title, lightning, rain, snow, fireworks, wind, leaves |
| `film.py` | The 60 s timeline. `film.py still out.jpg COLS WIDTH frame...` makes a contact sheet |
| `render.sh OUT.mp4` | Full render in four parallel parts (about 2 minutes on 4 cores) |

Cuts: 97, 680, 1026, 1392. Everything else changes by ink blots inside a passage.
Not included: music and sound effects. The narration is synthetic and meant to be replaced; if its timing changes, re-run `words.py` and move the reveal frames.
Fonts: Caesar Dressing and Permanent Marker (licences in `fonts/`).
