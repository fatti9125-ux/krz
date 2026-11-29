# Scene variety: never repeat a composition (from the 32 × 40 s clip pack)

Source: `Rekohu_32_Scene_Clips_40sec.zip` (32 chronological excerpts, 854×480, 24 fps), watched as 1 fps contact sheets. The excerpts are chosen to avoid overlap: 01, 02, 03, 05, 07, 09, 12, 14, 16, 18, 19, 21, 23, 25, 26, 28, 29, 30. Measurement tool: `production/moriori/tools/repeat_audit.py`. It takes 32×18 Lab thumbnails at 1 fps and flags a second as "repeated" when it sits within 9.0 mean-abs-diff of any second at least 10 s earlier.

## Measured

| | Seconds | Repeated-looking seconds |
|---|---|---|
| Reference (18 non-overlapping clips) | 720 | **21 (2.9 %)** |
| Moriori v4 (our first full cut) | 610 | **306 (50.2 %)** |

The reference shows a **new composition every 5–8 s**, about 5–8 distinct set-ups per 40 s. Almost nothing comes back. The returns that do happen are deliberate bookends: the carved tree, the rainbow and the watcher eyes. Each return is **redrawn in a new composition**, never replayed.

## How the reference keeps every beat new (observed)

1. **One idea = one new drawing.** Each VO clause gets its own staging. Examples:
   - people → smoke → silhouettes on a hill → a giant elder face in ink → fire of broken weapons → a leaping red silhouette → fish/seal net → a crowd → watching eyes → children's faces → a pointing boy → a ship (05, 04)
   - a ship arrives → a rowboat of sailors → a shore greeting → a sketch handshake → a net drops over it → a musket fires → people flee → night fire → watcher eyes (07–08)
2. **Scenes flow into each other inside one long camera move.** On paper, the camera keeps travelling and the next vignette is painted into the empty paper ahead of it (15, 20, 22, 25). In painted scenes, a foreground occluder passes the lens and the next scene is behind it: palm silhouettes (09), a tree trunk with a title (23), a cliff (12).
3. **Shot sizes and angles vary all the time.**
   - Close-ups and wide shots alternate.
   - A head-and-shoulders close-up of one face can pop in beside the full figure (the haka in 14–15).
   - Top-down desk shots (09) and globe/curved-horizon shots (22) appear.
   - Low angles on chiefs (16 officer, 12 TŌREA) and over-the-shoulder views of the foreground crowd (07, 16) are used.
4. **Something always acts.** Characters do things, not just stand: point, row, wade with a fish basket, haka, climb a plank with a sack, dig/plant, shake hands, read a newspaper, speak at a lectern, cry. Objects do things too:
   - coins spill from a sack (11)
   - a net drops over the scene (08)
   - a musket fires with a flash and smoke (08)
   - a scale tips and a crown lands on the pan (25)
   - letters fly out of a book (22–23)
   - a TV switches on (27)
   - a book page turns into a map (28)
   - weather rolls in with rain and darkening sky (12)
   - a rainbow forms (03)
5. **Transitions are part of the action.** Examples:
   - ink smoke swallows a scene, and the next one is in the smoke (04)
   - **sketch-to-colour**: line art first, then colour washes in (08 L000)
   - wave or water wash (02)
   - an object grows into the next scene: a scale pan becomes an island (25), a newspaper becomes a TV (27)
   - map paint blooms outward from the island (21)
   - a particle burst carries the old scene into the new one (27)
6. **Symbolic substitutes are invented per beat, never reused:** skull steam over a food bowl (21), chained shadow hands (22), a rat and broken eggs (12), a lantern-lit coin pile (11), a newspaper "EXTINCT" headline (27), and a crate labelled with destination ports (21–22).
7. **Recurring cast is redrawn at new scales and angles,** with the same costume and name ribbon colour (TŌREA in 12, 19, 20).

## Rules (add to every shot plan check)

- **No reprises.** A VO callback ("the field where our story began") gets a new angle or set-up, for example the same field from the hill behind the elders, at dusk, or with one empty seat. It never replays the earlier scene.
- **Change at least two of these per cut:** shot size, camera angle, location/set, time of day/palette, register (painted/paper/ink/graphic), main character.
- **Every shot has one acting beat** (a person doing something) **or one object event** (something moving because of the story).
- **Every 30 s, use at least three shot sizes.** At least one shot per minute is a close-up with eye/mouth acting.
- **Run `repeat_audit.py` on each cut.** Target ≤ 5 % repeated seconds (reference 2.9 %).

## Behind the scenes (clips 31–32, observed)

- The animators work in After Effects with many layers per scene: separate character parts, eye layers, and particle passes.
- They use a particle-disintegration effect on full figures (a character bursts into paint flecks).
- Eyes are animated close-ups on a black field with a scale-up.
- The "Making the Myth" title is painted on the tree trunk inside the scene.
- Roughs run from pencil storyboard → flat colour blocking → painted frame. The storyboard frames show the planned shot variety: a crowd, a cavalry charge, a city wall, a map with counters, and a final snow scene. Each is a new composition.
