# Thames Torso Killer, 0:00 to 2:07

Every character is a **layered SVG first**, then its parts are moved on joints. Nothing slides or rocks as a flat picture.

1. `art.py`: descriptions of the 12 characters and 22 places and props, painted as ink and watercolour (`art/*.png`).
2. `joints.py`: where each character's shoulders, elbows, wrists, hips, knees, ankles, neck and eyes sit.
3. `trace.py name`: cuts the drawing into far arm, legs, body and near arm, and writes `svg/name.svg` with one group per part. The groups can be opened and edited in Illustrator, Inkscape or Adobe Animate.
4. `rig.py`: bends the SVG outlines at the joints (`Puppet`): walk and run cycles with planted feet, reaching for a point (`reach`), blinking, gaze, brows and mouth.
5. `stage.py`, `scenes.py`: the 22 scenes, timed to the spoken words in `vo/words.json`.
6. `mix.py VO.wav mix.wav sfx.wav`: sound effects dipped under the voiceover. No music.

Look at single moments: `python3 scenes.py still out.jpg 3 640 240 480 720` (frame numbers, 24 per second).
Render a piece: `python3 scenes.py part out.mp4 0 240`.

The victim is only ever shown as a chalk outline, a dress form or a tied bundle.
