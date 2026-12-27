# Paris Wolves – the whole film (14:48)

Painted-history animation cut to the user's own voiceover, 1920x1080, 24 fps.

- `art.py`, `art2.py` picture list (prompt, size, seed, reference) · `art/` the painted pictures
- `paris.py` the opening minute · `scenes1.py` 1:01–7:38 · `scenes2.py` 7:39–14:43 · `full.py` joins them
- `show.py` scene engine: ink reveals, camera, breathing, acting, walk and run cycles, labels, tilting scale
- `blink.py` + `eyes.py` eyelids and eye positions · `cuts.json` see-through gaps in the cut-outs
- `wolfrig.py`, `manrig.py` jointed guides for the walk/run drawings (`rg` gallop, `rw` walk, `cw`/`cg` Courtaud, `hd` hounds, `mw`/`ww` man and woman walking, `mr` running, `ms` marching, `mc` charging, `lg` legs only)
- `skin.py` THE wolf: one painted wolf stretched over the `wolfrig.py` skeleton, so walking, galloping, creeping, digging, looking and howling all keep the same coat (frames are cached; `KIND` lists the variants, `cw`/`cg`/`lc`/`hc` are tailless Courtaud, `n*` are night colours, `t*` starving)
- `puppet.py` joints for the painted people and animals: heads turn, arms wave, dig, hammer and throw around their own joints while the body stands still. Whole pictures are never rocked or slid to fake movement. Test sheet: `python3 puppet.py out.jpg NAME...`
- `show.py` classes added for this: `Howl`, `DigWolf`, `Digger`, `Earth` (flying clods), `Cheer`/`crowd_joy`, `BridgeWalk`
- `horserig.py` horse and rider guides (`kg` raider gallop, `hg` royal hunters, `kw` knight at a walk) and the plough ox (`ox`)
- `walkers.py` painted groups that really step (own legs swapped for walking ones, wheels turn), the flag, the torch marchers and the front gate that opens (`Door`)
- `halfstep.sh`, `mklegs.py`, `mktail.py`, `mkpaw.py` small helpers that finish the painted steps
- `birds.py` flocks: every bird is drawn anew each frame with two jointed wings that beat and glide; they cross the sky or take off from the ground
- second drawings `art/*_b.png` (`POSE2` in `show.py`): people change their pose with arms and hands; `w0-w2`, `b0-b1` the stone throwers (`thrower` in `paris.py`), `Pen` the writing arm, `Scribe` and `Feather` in `scenes1.py`
- `mg.py` motion graphics: maps, counters, grids, calendars, timeline, graphs, brush titles
- `sfx.py` sound effects (made in code, plus public-domain and CC0 recordings listed in `sfx/SOURCES.md`; every animal, horse, door and crowd is a recording) · `mix.py` places them under the voice
- `vo/` voiceover, word times, transcript

Render: `sh render_full.sh VO.wav OUT.mp4` (48 kHz mono WAV). It works in 24 resumable pieces, about 40 minutes on four cores.
Stills: `python3 full.py still out.jpg 4 640 2500 9000` (frame numbers at 24 fps).
New or changed pictures: `KRZ_ARTDIR=$PWD KRZ_RAW=$PWD/art python3 ../gevaudan_sample/gen.py encode`, then `paint [ids]`.
The shared toolkit (engine, effects, picture generator) is in `../gevaudan_sample`.

`render.sh` renders only the opening minute, without sound effects. No music is used.
