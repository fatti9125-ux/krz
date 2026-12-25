# Paris Wolves – opening minute (0:00–1:01.5 of the voiceover)

- `art.py` picture list (prompt, size, seed, reference) · `art/` the painted pictures
- `paris.py` the timeline: one painted world, camera keys, cues in frames at 24 fps
- `vo/` original voiceover for this minute, word times, full transcript
- `render.sh OUT.mp4` renders and muxes · result: `../output/Paris_Wolves_opening_60s.mp4`

Preview stills: `python3 paris.py still out.jpg 4 640 45 125 318`.
New or changed pictures: `KRZ_ARTDIR=$PWD KRZ_RAW=$PWD/art python3 ../gevaudan_sample/gen.py encode`, then `paint [ids]`.
The shared toolkit (engine, effects, picture generator) is in `../gevaudan_sample`.

The voice is the user's own recording. No music or sound effects were added.
