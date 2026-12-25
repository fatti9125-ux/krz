# Paris Wolves – the whole film (14:43)

Painted-history animation cut to the user's own voiceover, 1920x1080, 24 fps.

- `art.py`, `art2.py` picture list (prompt, size, seed, reference) · `art/` the painted pictures
- `paris.py` the opening minute · `scenes1.py` 1:01–7:38 · `scenes2.py` 7:39–14:43 · `full.py` joins them
- `show.py` scene engine: ink reveals, camera, breathing, acting, walk and run cycles, labels, tilting scale
- `blink.py` + `eyes.py` eyelids and eye positions · `cuts.json` see-through gaps in the cut-outs
- `wolfrig.py`, `manrig.py` jointed guides for the walk/run drawings (`rg` gallop, `rw` walk, `cw`/`cg` Courtaud, `hd` hounds, `mw`/`ww` man and woman walking, `mr` running, `ms` marching, `mc` charging, `lg` legs only)
- `horserig.py` horse and rider guides (`kg` raider gallop, `hg` royal hunters, `kw` knight at a walk) and the plough ox (`ox`)
- `walkers.py` painted groups that really step (own legs swapped for walking ones, wheels turn), the flag, the torch marchers and the front gate that opens (`Door`)
- `halfstep.sh`, `mklegs.py`, `mktail.py`, `mkpaw.py` small helpers that finish the painted steps
- `mg.py` motion graphics: maps, counters, grids, calendars, timeline, graphs, brush titles
- `sfx.py` sound effects (made in code, plus public-domain and CC0 recordings listed in `sfx/SOURCES.md`; every animal, horse, door and crowd is a recording) · `mix.py` places them under the voice
- `vo/` voiceover, word times, transcript

Render: `sh render_full.sh VO.wav OUT.mp4` (48 kHz mono WAV). It works in 24 resumable pieces, about 40 minutes on four cores.
Stills: `python3 full.py still out.jpg 4 640 2500 9000` (frame numbers at 24 fps).
New or changed pictures: `KRZ_ARTDIR=$PWD KRZ_RAW=$PWD/art python3 ../gevaudan_sample/gen.py encode`, then `paint [ids]`.
The shared toolkit (engine, effects, picture generator) is in `../gevaudan_sample`.

`render.sh` renders only the opening minute, without sound effects. No music is used.
