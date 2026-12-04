# Rekohu scene-build study, batch B (S03 + D04, S04, S06, S09, S12, S13, S14, S15, S17)

All evidence comes from frames decoded from the pack clips in `refs2/rekohu/Rekohu_Scene_Style/clips/` (854x480, 24 fps).

**Method**
- Per-frame metrics: `frame_metrics.py`, giving mean abs diff, histogram diff and RGB/luma.
- Camera velocity: `band_motion.py`, phase correlation over the whole frame and over top/mid/bottom bands.
- Region parallax: my own `regpc.py`, cumulative phase correlation of fixed regions.
- Audio envelope onsets: `audio_cues.py`.
- Sampling: 2 fps labelled contact sheets for every clip, then 6-24 fps filmstrips and native-resolution crops around each reveal, blink and swap.

**Audio limits.** I did not listen to the audio. VO and music are continuous in the envelope (RMS mostly -13 to -25 dBFS, with no true silences). Onsets are dense (~1-2 per second), so an onset near a reveal is coincidence-level evidence only. VO words are not transcribed.

**Other evidence limits**
- Times are local clip seconds. Source time is clip start + local time; the CSV gives both.
- Reveal timings are ±1 frame where every frame was inspected, and ±2-3 frames where I sampled at 6-8 fps.
- Blink absence is stated only for ROIs that I measured frame by frame.

Files:
- `progression_B.csv`: 67 beat rows.
- `evidence/<clip>_<t>s.png`: native frames and crops.

Hard-cut scan: no hard cut in any of the nine clips. The only single-frame diff spikes are listed below. Every scene change is a continuous camera move, a paint/ink bloom, or (once, in S04) an occluder pull-back.

| Clip | Frame and time | What the spike is |
|---|---|---|
| S03 | f750, 31.25 s | encoder I-frame |
| S03 | f1250, 52.08 s | encoder I-frame |
| S03 | f1500, 62.5 s | encoder I-frame |
| S04 | f425, 17.71 s | encoder I-frame |
| S12 | f70, 2.92 s | pose-drawing swap |
| S12 | f144, 6.00 s | pose-drawing swap |

---

## 1. Progression chains (observed)

**S03 Myth and silhouettes (src 01:48.3-02:53.1).** D04 is the same footage as S03 0-12 s: per-frame luma and motion match, and the md5 differs only because of re-encoding.
- 0 s: sparse cream page with a red-sail canoe.
- 4.3 s: island and sun brush in above it, during a slow tilt up. The canoe leaves frame at the bottom.
- 8.3 s: navy ink sky blooms with red-eyed silhouette warriors (1.3 s ink spread).
- 12 s: diagonal pan to an ochre shore with a smoke signal and cloaked men.
- 17 s: truck right at 22 %W/s to a moonlit hill confrontation (two silhouettes).
- 20 s: tilt down through a black silhouette melee into smoke.
- 24.5 s: elder face with glowing eyes and a NUNUKU WHENUA name tab. The tilt eases out, then the frame holds for about 5 s.
- 27.5 s: broken weapons and glow paint in under the beard.
- 32 s: the fastest tilt (37 %H/s) to a black silhouette woman on a red field, then a 6 s hold.
- 41.7 s: cyan washes, a diving figure, then net and fish.
- 48 s: tilt to a crowd of spear silhouettes on a cyan glow, with fish swimming.
- 58 s: purple ink swallows the scene and giant eyes emerge. They hold 6 s without blinking.

**S04 Reaction and host bridge (02:53.1-03:16.3)**
- 0 s: close-up of two gasping children. The boy's eyes move from the girl to up-right at 1.3-1.7 s.
- 2 s: diagonal reframe reveals a third boy pointing toward the sea. The children's eyelines and his finger cross.
- 7.6 s: fast tilt up (peak 40 %H/s) reveals the ship off the coast from a high angle, followed by 6 s of slow drift.
- 14.6 s: the image shrinks into a pink-framed screen while the owl host's dark wings rise from the bottom (0.6 s).
- 18.4 s: room lights come on (5 frames). The owl host enters from the right, blinks and squints, and closes its eyes smugly.
- From 14.6 s the material is host/ad-bridge, in a different flat-vector style.

**S06 Net, night and symbols (04:41.2-05:16.5)**
- 0 s: an uncoloured ink line drawing of an islander meeting a tricorn-hatted officer. Watercolour fills it in about 20 frames, ships appear, and the pan starts.
- 3 s: brown smoke rolls in and a rope net is drawn over it.
- 7.5 s: tilt to a musket and its muzzle flash.
- 10.2 s: fleeing figures brush in.
- 12-15 s: fast pan (34 %W/s) across a shore with a soldier firing.
- 15 s: pink/blue wash takes the palette to night: beach, ship, silhouettes, a lying body.
- 19.5 s: bonfire on a hill with raised arms.
- 27.5 s: black ink cloud with giant eyes, carried along by a continuing pan.
- The camera never stops (99 % of frames moving).

**S09 Map to boarding vignettes (06:06.0-06:54.7)**
- 0 s: ocean and the New Zealand landmass bloom onto cream (1.3 s). Canoe icons appear, then a NEW ZEALAND tab (4-frame scale-pop at 1.7 s) and a second tab (2.7 s).
- 3.5-11.5 s: long held map while the camera accelerates from 0.5 to 21 %W/s.
- 11.25 s: a warrior vignette brushes in inside the moving map's deep-blue ocean. A map canoe icon stays visible beside him until about 13.5 s.
- 14 s: bay with rowboats.
- 19-26 s: ship spars, plank, and a man carrying a sack up the plank. The pan reverses direction at 23 s.
- 26 s: spilled produce and smoke.
- 30 s: Chatham Islands map and a pink tab, then a ship and a waving figure on a hill.
- 34.8 s: red-coat soldier gesturing to a bearded islander; barrels, seal and pig brush in.
- 41.5 s: foreground silhouette warrior rises.
- 45-48 s: purple-black ink with red-eyed rats and broken eggs.

**S12 Character action and painted passage (07:53.3-08:50.6)**
- 0.3 s: crouched haka warrior brushes in (1 s).
- 2.92 s: one-frame swap to an arms-raised pose.
- 4-5 s: a huge face insert swings and rotates up into place from the lower right.
- 6.0 s: face (pukana: tongue out, eyes rolled) and body swap on the same frame.
- 9 s: forest and women watchers.
- 13-25.5 s: a 12 s constant pan at 11 %W/s across the sea, with a fisherman.
- 26.2 s: a pale "ghost" crowd. Only the lead man is painted to full colour, pointing toward an orange glow.
- 32.3 s: a leaping warrior enters from the right.
- 38-46 s: carved tree in the foreground, then open sea.
- 46.6 s: ink bloom to a back-view haka with foreground shoulders.
- 51.3 s: two giant red-eyed silhouettes ink in. The frame holds 3 s.

**S13 Ship, officer and group (08:50.6-09:20.1)**
- 0 s: owl host in a palm. It is the same owl as the S04 host, now inside the story world.
- 1-6 s: 5 s eased tilt down to the docked ship and locals. A pink "1835" tab wipes up at 5.5 s.
- 7-12.5 s: eased pan to the naval officer, framed by foreground local heads.
- 13.2 s: he raises his hand, then extends a presenting open palm toward the island (held 13.5-19 s).
- 12.5-29.5 s: slow pan easing out over about 4 s to reveal the volcano. The foreground heads move exactly with the background (no parallax).

**S14 Confrontation and colour transition (09:20.1-10:03.7)**
- 0 s: night sea blooms onto cream (2 s).
- 3.3 s: family group brushes in; the elder's hand rests on the boy's head.
- 7.5 s: fast pan to grey village huts. Raider silhouettes brush in (10 s), then crimson smoke blooms over them (11 s).
- 15 s: chief in a red cloak pointing. A staff-bearer appears, line art first and then colour.
- 23.5 s: a man raises his open palm (plea), with frightened women behind.
- 25.8 s: a giant axe paints in.
- 28.3 s: the axe swings (8 frames) and an orange-red splatter fills the frame in 6 frames, turning the palette hot.
- 30-35 s: burning land and crowded boats.
- 35.3 s: purple smoke. Glowing white eyes emerge at 37 s; one lid slowly lowers at 42.3-43.5 s.

**S15 Night fire and group reveal (10:03.7-10:35.1)**
- 0-4 s: eased tilt down from a moonlit sky to a figure on rocks above a bonfire circle.
- 4.5 s: pan brings in foreground black crowd silhouettes. They move 1.32 times faster than the sky, which is real parallax.
- 7.5 s: blue name tab slides in.
- 8.2 s: chief with arms raised in the flames; a giant eye paints in.
- 16.5 s: second man with a carved weapon. An orange TOREA tab slides in at 19 s.
- 22.46 s: the giant eyes blink (5 frames).
- 25.5-31 s: the pan crosses the smoke edge from night into a sunset with a silhouette group on the shore, then eases to a stop.

**S17 Faces, objects and symbols (11:07.3-11:39.3)**
- 0 s: men working bent over in the rain.
- 1.5-3 s: a giant grinning profile head slides in as a foreground occluder; its eyes look at the workers.
- 10 s: food bowl. Steam rises at 10.5 s, and the green smoke forms a skull at 11.0-11.5 s.
- 11.5 s: night ship.
- 15.5 s: wounded European profile with blood and sad brows.
- 19.8 s: dim interior with a crouching captive. Hold 22-26.5 s.
- 26.75 s: the man's eyes close and stay closed.
- 29.8-30.6 s: a single tear runs down his cheek.

**Cause and effect in S17 (observed sequence; the meaning is my inference):** labour (men bent in the rain) → the gloating overseer → food → poison skull → ship/night (departure) → wounded European → captive in a dark room → grief and a tear. Each new image enters on the same left-to-right pan and is placed beside the previous one, never replacing it in place. The previous idea is still partly on screen when the next one is readable (bowl and skull visible with the ship; ship visible with the face; face held with the captive). The link is spatial adjacency plus pan order, not a cut.

---

## 2. Measured style rules

**R1. No hard cuts. Scene changes ride a continuous camera move or an ink/paint bloom.**
- *Observed:* the diff scan shows zero cuts across about 330 s in nine clips.
- *Observed:* every new composition is reached by a pan or tilt across one long plate, for example S12 13-25 s, S06 throughout, S14 7.5-11 s.
- *Observed:* or it is reached by ink/wash blooming from the paper or an existing dark mass, for example S03 8.3 s, S09 11.25 s, S14 35.3 s.
- *Observed:* the single exception is S04 14.6-15.2 s: the shrink-to-screen plus owl-wing occluder bridge into host material.
- *Inferred implementation:* long horizontal plates with stacked vignettes, and a camera keyframed with eased segments. Treat the painted-mask mechanism as an inference; only the visible soft or ragged reveal edges are evidence.

**R2. The camera is almost always moving; holds are rare and reserved.**
- *Observed:* share of frames moving faster than 2 %/s:

  | Clip | Frames moving |
  |---|---|
  | S06 | 99 % |
  | S14 | 93 % |
  | S12 | 91 % |
  | S15 | 88 % |
  | S09 | 86 % |
  | S13 | 76 % |
  | S04 | 67 % |
  | S17 | 62 % |
  | S03 | 57 % |

- *Observed:* median moving speed is 6-14 %W/s.
- *Observed:* transfer pans peak at 17-34 %W/s, for example S06 14 s at 34 %W/s, S14 9 s at 27 %W/s, S03 18 s at 23 %W/s, S12 45 s at 24 %W/s.
- *Observed:* tilts peak at 20-40 %H/s, for example S03 33 s at 37, S04 8.5 s at 40, S09 45 s at 39.
- *Observed:* holds of 1 s or more appear only on emotional or symbolic payoffs:

  | Clip and time | Hold | Payoff |
  |---|---|---|
  | S03 26-31 s | about 5 s | elder face |
  | S03 35-41 s | 6 s | red silhouette |
  | S03 59-64.8 s | 6 s | giant eyes |
  | S12 54.5-57.4 s | 3 s | giants |
  | S17 22-26.5 s | 4.5 s | captive |

**R3. Camera moves are eased; each beat is one ease-in, cruise, ease-out move.**
- *Observed:* S13 12.5-29.5 s decelerates from 6 to 0 %W/s over about 4 s.
- *Observed:* S13 1-6 s tilt ramps 2, 10, 19, 10, 3 %H/s.
- *Observed:* S15 0.5-4 s tilt ramps 6, 30, 1 %H/s.
- *Observed:* S09 3.5-11.5 s accelerates over 8 s.
- *Observed:* ramps typically last 1-1.5 s in and 1-4 s out.
- *Observed:* direction changes happen without stopping: S09 23 s reverses x, and S06 7 s switches from pan to tilt.

**R4. Parallax is used selectively; most moves are flat plate translation.**
- *Observed:* top, mid and bottom band velocities are equal within 0.5 %W/s in S03 17-20 s, S12 13-25 s, S13 and S17.
- *Observed:* in S13 the foreground heads and the distant mountain shift equally (-418 px against -411 px over 12 s).
- *Observed:* real parallax appears in S15 5-12.5 s, where the foreground black silhouettes move 1.32 times the sky (851 px against 643 px).
- *Inferred:* use flat pans as the default. Add a parallax foreground layer only when a foreground crowd or occluder is the point.

**R5. A paint reveal takes about 1 s, can be read before it finishes, and rides on a moving camera.**
- *Observed:* first-visible to fully-readable times for the 29 painted/brush-mask reveals have a median of 1.1 s (range 0.5-2.5 s; the S03 weapons glow takes about 2.5 s).
- *Observed:* most reveals happen while the camera is moving (S09 11.25 s, S14 3.3 s, S14 10 s, S06 10.2 s). The exceptions are S09 0 s, S03 27.5 s and S03 58 s, where the camera is static.
- *Observed:* edges are soft watercolour blooms, as in S03 4.3 s, S09 0.2 s and S14 0 s.
- *Observed:* or edges are ragged dry-brush ink, as in S03 8.3 s, S06 27.5 s, S12 46.6 s and S12 51.3 s.
- *Observed:* in S06 0 s and S14 16 s the ink line art is visible first and colour fills after.
- *Observed:* in S12 26 s the background crowd is left half-painted (pale) as a depth layer.

**R6. Colour and mood shifts are local washes that advance with the camera, not global grades.**
- *Observed* palette shifts (mean frame RGB):
  - S03: cream (251, 247, 217) → night ink (luma 183) → black elder (luma 70) → red field (about 170, 55, 60) → cyan/magenta (88, 114, 138) → purple dark (37, 40, 66).
  - S14: blue night → grey village → crimson smoke at 11 s → hot orange at 28.5 s (246, 159, 111; blue drops about 40 in 6 frames) → purple (107, 69, 102).
  - S15: night (61, 52, 55) → fire (86, 51, 33) → sunset (134, 113, 98), crossed by panning over a smoke edge at 25.5-28 s.
  - S17: day (140, 131, 92) → night blue (44, 50, 61) → brown interior.
- *Observed:* violence is signalled by a red/orange bloom over silhouettes (S14 11 s, S14 28.3 s, S03 32 s).
- *Observed:* menace is signalled by purple/black ink with giant eyes (S03 58 s, S06 27.5 s, S14 37 s, S15 8.4 s).

**R7. Symbolic giant eyes are a recurring end-of-passage device.**
- *Observed:* they appear in S03 58.1 s, S06 27.5 s, S14 37.0 s and S15 8.4 s, and the red-eyed giants in S12 51.3 s are related.
- *Observed:* the eyes emerge from an ink cloud within 0.5-1 s.
- *Observed:* they are placed in the upper third (y about .15-.45), each about 7-14 %W.
- *Observed:* they are fixed to the plate and pan with it (S06 29-35 s, S15).
- *Observed:* blink behaviour varies:
  - S15 22.46 s: one 5-frame blink (half, closed, closed, half, open).
  - S14 42.3-43.5 s: a slow 1.2 s lid lowering to a squint.
  - S03 59-64.8 s: no blink across 6 s.

**R8. Silhouettes carry action; faces carry emotion.**
- *Observed:* group conflict is drawn as flat purple-black silhouettes with glowing eyes or highlights (S03 9-24 s, S14 10 s, S15 fg crowd, S12 51 s).
- *Observed:* individual feeling gets large readable faces: the S04 children, the S12 pukana face insert, the S17 grin, and the S17 wounded man.
- *Observed:* silhouettes keep readable outlines: spears, clubs, raised arms and feathers stay clear against the light fields.

**R9. Character acting uses limited drawings: pose-to-pose swaps, single gesture changes, a few eye states.**
- *Observed:* the S12 haka changes pose on single frames (f69 to f70, and f143 to f144) with no in-betweens. Face and body swap on the same frame at 6.0 s.
- *Observed:* the S13 officer moves through three hand states: clasped (11.5 s), raised palm (13.17 s), then a presenting extended arm (13.5-19 s).
- *Observed:* the S04 boy's eyes travel from the girl to up-right in about 8 frames.
- *Observed:* the S17 man's eyes close in 6 frames or less and stay shut, followed by a tear that runs about 0.8 s (29.83-30.6 s).
- *Observed:* I found no mouth flaps or human blinks in the sampled holds. That is not proof that none exist.
- *Observed:* the owl host (S04) blinks in 2-3 frames and holds its eyes closed.
- *Inferred:* about 2-4 drawings per character per beat, carried by camera motion.

**R10. Eyelines and pointing aim the viewer at the next reveal, and the camera then goes there.**
- *Observed:* in S04 the children look up-right, the pointing boy's finger aims at the sea, and the tilt up to the ship follows 3.5 s later.
- *Observed:* the S12 lead man points right toward the orange glow, and the leaping attacker enters from the right 5 s later.
- *Observed:* the S14 chief points right toward the staff-bearer.
- *Observed:* the S17 grinning head looks left at the workers, back toward the previous idea.
- *Observed:* in S13 the foreground locals' eyelines converge up-left on the officer.

**R11. Foreground framing heads and shoulders sit across the bottom 25-30 % of frame.**
- *Observed:* S13 local heads at y .70-1.0, S12 50 s crowd backs and shoulders at y .7-1.0, S15 black crowd silhouettes at y .5-1.0.
- *Observed:* the S17 giant head (x .55-1.0, full height) is a larger version used as a side occluder.
- *Observed:* they always overlap the focal figure's lower body and never the face.
- *Observed:* S04 is the opposite case: the children are the foreground, at 100 % height in close-up.

**R12. A map hands off to a character inside the map's own colour field, with map elements kept as a bridge.**
- *Observed:* in S09 11.25-12.25 s the warrior brushes in within the deep-blue ocean while the pan continues at 18-21 %W/s. One map canoe icon and the NZ tip stay visible until about 13.5 s.
- *Observed:* in S09 30-34 s the Chathams map gets a ship and a waving figure on a green hill in the same frame, and a tilt then takes over to the character vignette at 34.8 s.
- *Observed:* labels are hand-lettered swallowtail tabs that arrive in one of two ways:
  - scale-pop in about 4 frames: S09 1.67 s;
  - wipe up or slide in over 7-9 frames: S13 5.5 s, S15 7.5 s and 19 s.
- *Observed:* labels sit in the upper third, are parented to the plate, and leave with it.

**R13. Simultaneous motion stays low: usually the camera plus one local change.**
- *Observed:* most beats combine one camera move with one reveal or gesture.
- *Observed:* the busiest beats run three things at once: camera, label slide and eye reveal (S15 7.5-8.7 s), or camera, axe rotation and splatter (S14 28.3 s).
- *Observed:* ambient loops are sparse: S15 sparks and flames, S03 fish swimming, the S17 rain streaks.

**R14. Beat lengths are measured, not fixed.**
- *Observed:* across 62 main beats the median is 5.4 s (IQR 4.0-7.5 s), ranging from 1 s (S13 owl) to 17 s (S13 officer pan).
- *Observed:* symbolic payoffs hold 3-6 s.
- *Observed:* transfer pans between vignettes take 2-4 s.

**R15. Two rendering families coexist and are never mixed within a passage.**
- *Observed: watercolour/ink family* (S03, S06, S09, S12, S14):
  - loose dark ink contour of varying weight; watercolour fills;
  - paper-cream ground left as negative space;
  - white-paper "unpainted" edges.
- *Observed: clean cel family* (S04 story part, S13, S15, S17):
  - dark-brown contour and soft gradient cel shadow;
  - warm rim light, for example the purple/orange fire rim on the S15 men;
  - eyes drawn with white sclera, iris and highlight.
- *Observed:* the S04 and S13 host owl is a third, flat-vector look used only for host material.
- *Inferred:* the source likely used more than one artist or pipeline. Pick one family per sequence.

**R16. Hand and body contacts are simple and supported.**
- *Observed:* elder's hand resting on the boy's head (S14 3.3-7.5 s).
- *Observed:* woman seated on the ground holding a bowl (S14).
- *Observed:* figure's hand on the cliff (S15 0-4 s).
- *Observed:* man carrying a sack with his feet on the plank, in a walk cycle (S09 22-26 s).
- *Observed:* workers' hands at the ground (S17).
- *Observed:* captive crouched on the floor, hugging her knees (S17 20 s).
- *Observed:* hand poses in use: index-finger point (S04, S12, S14), open palm presenting (S06, S09, S13), raised stop palm (S14 24 s and 28 s), haka fists and hands on knees (S12), weapon grips (S09, S15).
- *Observed:* no objects are handed between characters in these clips.

## 3. Evidence limits

- **Audio:** onsets were not listened to and sound identity is unverified. VO content is unknown, so beat-to-phrase alignment cannot be stated.
- **Sampling:** human blink frequency was checked by frame-by-frame ROI only in S03 (25-31 s, 59-65 s), S15 (eyes) and S17 (eye close). Other holds were sampled at 3-8 fps.
- **Readability:** the small text on the S09 red tab and the S15 blue tab is not reliably readable at 480p.
- **Paint-reveal mechanism:** whether a reveal is an animated mask, a frame-by-frame paint, or an alpha matte with a texture is not recoverable. Only the visible edge behaviour is reported.
- **Brief camera artefacts:**
  - The S14 28.0 s band-velocity spike (-52 %W/s) has low confidence (0.33) and coincides with the splatter, so I don't treat it as a real camera whip.
  - The S04 14.6-15.2 s values are distorted by the occluder.
