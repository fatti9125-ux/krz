# Royal Intervention: every-frame study

The measured record of the reference: 104.000 s, 1280×720, 24 fps, 2,496 frames. Frame numbers are 0-based (`t = frame / 24`).

**How it was studied.** All 2,496 frames were looked at in order, 48 to a sheet at 240 px wide. Characters and effects were then re-cut at or near native size with the camera path removed, so any motion left over is acting or FX. Camera shift and scale were fitted for every frame pair. The narration was transcribed with word times by a small speech model.

**What it cannot tell you.** It is a flattened render: no rigs, brush tools, fonts, easing curves or layer names. First-mark frames are read by eye and good to about ±3 frames. Word times are good to about ±0.1 s. Nobody has listened to it, so music and SFX are still unverified.

Reference facts are not house rules. Where Fatima's rules differ on purpose, [the table at the end](#reference-versus-house-rules) says so, and the house rule wins.

Data: [every frame](data/royal-frames.csv) · [every reveal](data/royal-reveals.csv) · [every VO word](data/royal-vo-words.csv). Cast and drawing style: [royal-characters.md](royal-characters.md).

## 1. Structure: three long paintings, a title and a teaser

There are exactly four hard cuts: frames **93, 1012, 1600, 2492**. Nothing else is a cut, wipe or dissolve.

| Frames | Time | Passage |
|---|---|---|
| 0–92 | 0–3.83 | Title card in a storm |
| 93–1011 | 3.88–42.13 | **A.** King → beast → battlefield → Duhamel and hunters → storm → farmer → bushes → wolf in the moon |
| 1012–1599 | 42.17–66.63 | **B.** Night village → Antoine's portrait → fireworks |
| 1600–2491 | 66.67–103.79 | **C.** Victims → chapel → pointing Antoine and gunmen → forest path → musket |
| 2492–2495 | 103.83–104.0 | Close-up eye, four frames, the start of the next scene |

One painting carries about 25–38 seconds. A cut comes only when both place and mood change. The cuts at 1012, 1600 and 2492 fall in a breath between sentences; the one at 93 lands 4 frames into the word "King".

## 2. Camera, per second

Values are the shift of the art at screen centre in px (camera travel is the opposite sign), then scale.

| Seconds | Art shift per second | Scale per second | What it is |
|---|---|---|---|
| 0–4 | y −59, −34, −18, −5 | 1.00 | Title drifts up and settles |
| 4–8 | 5, 7, 4, −12 | .993 → .980 | Near-still, slow pull-back while king and reader build |
| 8–17 | −81 to −127 | .970 → .981 | Steady glide with pull-back |
| 17–20 | **−384, −457, −346** | 1.03, 1.04, 1.02 | Fast travel to blank paper as the hand arrives |
| 20–22 | −148, −142 | ~1.00 | Slow for Duhamel and the hunters |
| 22–25 | −252, −278, −265 | 1.03–1.04 | Travel to the storm |
| 26–32 | under 12 | 1.034 → 1.021 | **Centre held, slow push** for all the weather |
| 33–36 | **−482, −482, −308** | .901, .873, .928 | Fastest move: storm to wheat, widening |
| 36–39 | −230, −214, −211 | .963 → 1.068 | Cruise past the farmer |
| 39–42 | −266, −261, −159 with y +78, +85, +53 | **1.216, 1.166, 1.080** | Climb and push to the moon |
| 42–45 | −7 to −37 | .996 → .945 | Slow pull-back on the village |
| 45–48 | −75, −171, −77 with y −51, −117, −52 | .899, **.792**, .903 | Diagonal widening that opens the portrait's space |
| 48–49 | 0 | .999 | **The only real lock in the film: 23 of 24 frames still** |
| 49–59 | −4 growing to −115 | .999 → .977 | Creep that speeds up very slowly while the portrait is painted |
| 59–66.6 | 0 | 1.004–1.005 | **Centre held, slow push, about +3.5 % in total** |
| 67–75 | −8 → −249 → −138 | ~1.00 | One long ease in and out: victims to chapel |
| 75–81 | −59 to −79 | **.941–.959** | Glide with strong pull-back for gunmen and forest |
| 82–99 | −78 easing to −39 | 1.00 → 1.009 | Constant glide, 18 seconds long |
| 99.5–103.8 | 0 | 1.019–1.023 | Centre held, push onto powder and shot |

What to take from it:

- **Speed is contrast.** Cruise is 60–130 px/s (5–10 % of the frame width). Travel between subjects is 250–480 px/s (20–38 %) and lasts 2–3 s. A move always eases in and out over a second or more, and there is no overshoot anywhere.
- **"Held" shots are usually a centred push of 0.4–3.5 % per second.** The older claim of a seven-second true hold at 59–66 s was wrong: position is locked but scale grows on every frame.
- **Portraits, weather and inventories get the held camera.** Travel is for changing subject.
- **The camera never runs backwards.** Apart from drifts under 12 px/s, every shift leads screen-right. Real vertical moves appear only at 8–11 s, 33–35 s, 39–42 s, 44–48 s and, slightly, 71–73 s.

## 3. How things appear

Every element has its own matte. Nothing slides in, scales up or fades as a flat layer, except ribbons (scale) and the title and Antoine's dark silhouette (fade).

| Method | Frames | Where |
|---|---|---|
| **Ink blot.** Scattered dark specks → feathered patches with ragged edges → patches merge → last holes close | 8–30, typically 20–25 | Most figures, land and sky. Several seeds at once, never one spreading circle |
| **Fragments of line first.** Bits of contour appear all over the figure, colour fills between them | ~40 | Seated Antoine 2052–2095, farmer 803–835 |
| **Stroke draw-on.** A line is drawn along its path | 3–15 per line | Antoine's features, hat braid 1231–1245, coat seams 1305–1312 |
| **Ragged fill.** Flat colour floods a closed shape with a torn brush edge | 1–5 | Antoine's skin 1140–1141, shirt 1281, coat 1282–1286 |
| **Grow from the root or edge** | 8–25 | Trees from the ground, rocks from the frame edge, hand from the top, smoke from below, flag from its pole |
| **Negative space.** Paper-coloured pines are cut into the violet wash | ~35 | Forest 1948–1985 |
| **Scatter** | 20 | Shot pellets 2456–2476, birds 1994–2010 |

Rules that hold throughout:

1. **The important part is late.** Duhamel's knee and boot come at 462–466, his face at 476. The pointing finger is the last thing on the hand. The chest and sleeve of angry Antoine come before his eyes. Two exceptions put the eyes first: the beast (213) and the owl (1384).
2. **Reveals overlap.** The next subject usually starts while the last one is still closing its holes: Duhamel's shadow (480–510) runs straight into the hunters (498–535).
3. **Figures land with their ground and shadow.** The gunmen and their long shadows arrive together.
4. **Some mattes run on twos.** The bush hunter, the shrugging hunter and seated Antoine change every second frame. Most others, and every camera move, run on ones. The uneven rhythm helps it look handmade.
5. **Finished art stays finished.** No figure is ever unpainted. Only ribbons, weather, fireworks and light go away.

See [Duhamel](visuals/study-duhamel-build.jpg), [hunters](visuals/study-hunters-build.jpg), [victims](visuals/study-victims-build.jpg), [bush hunter](visuals/study-bush-hunter.jpg), [seated Antoine](visuals/study-seated-antoine.jpg).

## 4. Antoine's portrait, frame by frame

The centrepiece: 190 frames (1133–1322) that look like a time-lapse of a painter at work. The village behind it stays put.

| Frames | What is painted |
|---|---|
| 1133–1139 | Dark hat-hair-shoulders shape fades up while a thin pink line draws the face outline: cheek, jaw, brow, then ear |
| 1140–1141 | Skin floods the outline with a torn edge |
| 1143–1148 | Grey hair, left then right |
| 1149–1152 | Navy hat colour; the skin drops to a darker base tone on 1152 |
| 1155–1171 | Nose line. **It is drawn, partly undone and redrawn several times** |
| 1172–1183 | Near eye: lash line, lower lid, crease |
| 1184–1190 | Far eye |
| 1190–1194 | Whites, then irises |
| 1195–1200 | Brows |
| 1202–1216 | Mouth: a first version at 1202–1203, **erased at 1204**, redrawn and filled |
| 1217–1230 | Cheek colour, nose shadow, wrinkles |
| 1231–1245 | Gold hat braid as one long stroke |
| 1250–1264 | Curls modelled inside the flat hair |
| 1267–1280 | Neck cloth, then collar: outline first, fill after |
| 1281–1286 | Pink shirt fills the whole body in one frame, then the navy coat is painted over it from both sides |
| 1288–1322 | Buttons, waistcoat stripes, seams, shading |
| 1328– | Rim light: blue, then violet-red, then teal from about 1371 |
| **1350–1396** | **The face is repainted.** The full mouth is erased (1352) and becomes a thin hard line (1356), the jaw squares off, eye bags darken, the nose bridge is redrawn (1371–1374), brows drop and forehead lines deepen. He ends visibly older and sterner |

The repaint comes about four seconds after "This self-made man of 70 has worked for decades". Reading it as ageing is an inference; the redraw itself is certain.

See [planes](visuals/study-antoine-1-planes.jpg), [features](visuals/study-antoine-2-features.jpg), [costume](visuals/study-antoine-3-costume.jpg), [repaint](visuals/study-antoine-4-repaint.jpg).

## 5. Acting: very little, very well hidden

This is the **complete** list of character acting in 104 seconds:

| Frame | Action | How it is hidden or motivated |
|---|---|---|
| 150 | King swaps from smiling wave to worried hand-on-chin, in one frame | The name ribbon collapses 142–149 and pulls the eye down first. Falls on "events" |
| 646 | Rider, horse, standing man, hound and far soldier **all** swap to a second pose. The man looks up, the horse lifts its head, the hound opens its mouth, the soldier shields his eyes | Same frame as the first frame of the second lightning bolt |
| ~835–905 | Farmer rocks both arms: the pitchfork leans out and returns, the other hand counter-rotates. About 60–70 frames, slow ease both ways. Head, body and mouth stay still | Runs while the camera travels past him |
| 1439 | Antoine's pupils jump toward the first firework, in one frame, and stay there until the cut 160 frames later | At least seven frames after the first burst opens (by 1432). He notices, he does not anticipate |

**There is not one blink, mouth movement, walk cycle, head turn in-between or idle bob.** The reader, the king after 150, the bush hunter, the shrugging hunter, the barking dog, the gunmen, angry Antoine, seated Antoine, the beast and the owl are each a single drawing. The beast's and owl's unblinking stare is part of what makes them unsettling.

> **Corrected:** earlier editions placed a gaze change at frames 1475–1478. On 1477 the whole picture shifts slightly, sky and crowd included. The eyes do not change direction there. The real glance is 1439: see [the strip](visuals/study-gaze-1439.jpg).

See [king](visuals/study-king-swap.jpg), [storm swap](visuals/study-storm-swap-646.jpg), [farmer](visuals/study-farmer-arms.jpg).

## 6. Loops and effects

| Effect | Timing |
|---|---|
| Fireworks | **Exact 96-frame (4 s) loop.** Trail ~5 f → burst of short dashes 4–6 f → soft glow fades ~12 f. Four bursts per loop, about a second apart, each with dashes in one colour over a soft glow in another |
| Light from fireworks | Each burst lights the edges that face it: gold hat braid, nose, cheek and shoulder on Antoine; magenta, red, orange or yellow outlines on two or three crowd heads. The light rises and falls with the glow, over 8–12 f |
| Torn flag | Waves on a 34–35 f loop as soon as it is painted |
| Leaves on the wind | Three or four leaves follow the wind ribbon, tumbling, on a loop of about 85 f. The ribbon itself stays still once painted |
| Lightning | Draws top to bottom in ~8 f, brightest on completion, gone in ~4 f. Two bolts, 14 f apart |
| Rain → snow | Thin slanted streaks from 636. Snow starts at 651, dominates from ~662 and varies in size by depth |
| Village at night | Completely still, windows included |

See [flag](visuals/study-flag-loop.jpg), [owl and fireworks](visuals/study-owl-fireworks.jpg), [wind](visuals/study-wind-leaves.jpg).

## 7. Ribbons

| Ribbon | Colour | Grow | Hold | Collapse |
|---|---|---|---|---|
| KING LOUIS XV | magenta `#E2049E`, tails `#A9236F` | 97–106 | 36 f | 142–149 |
| 1765 | orange | 1036–1047 | 64 f | 1111–1117 |
| FRANÇOIS ANTOINE | red | 1144–1156 | 110 f | 1266–1274 |
| CHAPEL SAINTE-MARIE-DES-CHAZES | sky blue `#34BFF4`, tails `#2A7EC5` | 1781–1792 | 75 f | 1867–1877 |

A ribbon grows from a small point in 10–12 frames while it rises to its place, then stops with almost no bounce. The lettering is masked by the ribbon, so the middle letters show first. It collapses along the same path, faster, in 7–10 frames. Lettering is uneven black brush capitals (white on orange for the date), and the tails fold behind in a darker tone. A ribbon is tied to the art, so it moves with the camera. One colour per category, no two on screen at once. [Strip](visuals/study-ribbon.jpg).

## 8. Picture follows the words

Across 41 reveals with a clear trigger word, the first mark appears a median of **7 frames before** the word starts, and the subject is readable about **18 frames after** it. In 31 of 41 the word falls inside the reveal. So start painting about a third of a second early and let the picture finish on the word.

- **Lists are drawn literally, item by item:** "Rain" 633 / "snow" 660 / "deep marshes" 684 / "jagged rocks" 716, each with its own element on the word. "Five rounds of powder, one lead ball and over 30 smaller pieces of shot" gives five heaps, one ball and a scatter of about thirty pellets. [Musket inventory](visuals/study-musket-inventory.jpg).
- **Abstract lines get a metaphor.** "The king who loses yet another war" is a burning village and a torn white flag. "They have no better luck" is a shrug and a wolf watching from the moon.
- **Names land with the ribbon.** King Louis, 1765 and François Antoine are fully open within 2 frames of the spoken name.
- **Violence is shown as aftermath.** Bodies seen small and from above, joined by a red shape that becomes a river leading to the next place. It is a blood trail, not a map.

## Reference versus house rules

| Topic | Reference does | KRZ house rule (wins) |
|---|---|---|
| Camera | Almost always creeping; one true one-second lock | Repeated true locks between finite moves |
| Blinks | None | Natural staggered blinks on readable eyes |
| Acting | Three pose or gaze swaps and one arm loop | At least one motivated action per ACT cue |
| Scene change | Three hard cuts between passages | One persistent world unless the user asks for a cut |
| Character paint | Closed black brush contours on paper scenes | See [royal-characters.md](royal-characters.md); contours are fine if they are brush-made |

Use the reference's restraint to spend effort well: hide pose swaps under a louder event, and let holds be holds.
