# Thames Torso Killer, the full film (0:00 to 15:53)

Same look as Paris Wolves: beige parchment, soft colour washes, people painted in ink and watercolour. 150 scenes; only about ten short ones are in complete colour (night street, vault, London from above, marsh, bridge, cellar with candles, morning street, Pinchin Street, mud bank, Embankment today).

1. `art.py`, `art3.py`: descriptions of the people, places and props. Every person is repainted **in the natural pose the scene needs**, from the same reference picture, so face and clothes stay the same (`art/*.png`).
2. `guides.py`: jointed guide drawings for the eight steps of each walk and run. The steps are painted over them, and one fixed painted head sits on all eight, so the face never flickers.
3. `living.py`, `living3.py`, `cuts.json`: where the eyes are (blinks), which part turns on which joint, and which white areas are gaps between limbs.
4. `kit.py`: `Man` (poses, blinks, joints), `Walk` (steps with planted feet), light, smoke, chalk, and `Ground`: the painted strip of street or earth that every standing person needs.
   `kit2.py`: map of the Thames, papers and letters, stamps, jigsaw, water, `at('word', second)` to time things to the voice.
5. `film2.py` (0:00 to 2:07), `film3.py` (to 8:14), `film4.py` (to 15:53 and the layout of the whole film), timed to the spoken words in `vo/words.json`.
6. `mix.py VO.wav mix.wav sfx.wav`: quiet sound effects, dipped further under the voice. No music.
7. `tosvg.py OUTDIR name ...`: saves a painted pose as a layered SVG, one layer per moving part (`svg/poses/`).

Look at single moments: `python3 film4.py still out.jpg 3 640 240 480 720` (frame numbers, 24 per second).
Render a piece: `python3 film4.py part out.mp4 0 240`.

The victim is only ever shown as a chalk outline, a dress form or a tied bundle.

The first version (`scenes.py`, `rig.py`, `joints.py`, `trace.py`) bent flat cut-outs of one arms-out drawing. It was dropped: the style was lost and the arms looked wrong. `kit.py` still uses its chalk outline.
