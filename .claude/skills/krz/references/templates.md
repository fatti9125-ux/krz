# KRZ animation templates

Each template lists: **layers** (back to front, named as they should be in the comp), the **reference range** it was measured from, **reference measurements** (854×480, 24 fps), **pilot start values** (1920×1080, 24 fps), estimated **easing**, and the **controls** to expose. Coordinates are normalised: x, y ∈ [0, 1] of the frame, origin top-left. Reference values are kept separate from start values. Tune start values to your VO.

---

## T1. Painted coastal / landscape reveal

**Reference:** 01 S01-01 (L000–L647), 04 S04-02 (L276–L719), 05 S05-01 (L000–L462), 13 S13-02, 25 S25-02.
**Reference measurements:** truck peaks at 4–10 px/f; ease-in over 6–12 s (04); rest hold of 90 f after the move (05 L373–L462); figures revealed by the camera (05 L180–L264); sky ≈ 0.25× ground speed (01 L48–L143).

**Layers:** `SKY_gradient`, `SKY_clouds_far`, `SUN_or_MOON`, `LIGHT_rays (add, 20–35 %)`, `HORIZON_headland`, `SEA_plate` (with `SEA_foam_strokes` animated), `TERRAIN_mid` (cliffs, grass), `ACTORS_mid` (each actor its own precomp; root at the feet), `BIRDS` (2–4 V-stroke gulls), `FG_grass_or_rocks`, `FG_occluder_tree` (optional carved trunk), `ATMOS_haze`, `GRADE`.
**Paint extent:** width = viewport + total camera travel + 10 % margin on each side. Clip 26 L588–L640 shows art far larger than the camera frame.

**Pilot start values:** camera travel 0.6–1.2 frame widths over 10–15 s. Depth multipliers: sky 0.25, far 0.5, mid 1.0, near 1.35, FG 2.0. Ease-in for the first 40 % of the move, ease-out for the last 30 %, then a 1.5–3 s rest. Gull glide at 0.1–0.2 % width/f. Foam strokes cycle every 36–48 f. Grass sway ±2–4° over 48–72 f, phase-offset per clump.
**Controls:** `cam_travel_x`, `cam_duration`, `ease_in_pct`, `ease_out_pct`, `rest_hold_s`, per-layer `depth_mult`, `light_ray_opacity`, `actor_reveal_order`.
**Verify:** step through every 12th frame. The horizon must stay level. No layer edge may enter the frame. Actors must keep foot contact with the terrain while the terrain scrolls (parent actor roots to `TERRAIN_mid`).

---

## T2. Coastal map + ribbon

**Reference:** 03 S03-02 (L288–L719), 04 S04-01, 12 S12-04 (L384–L719), 19 S19-02, 22 S22-02, 24 S24-01.
**Reference measurements:** ocean drift with clouds faster than the sea; land paints in bottom-up over ~24 f (03 L372–L396); NZ ribbon pops 12 f later (L408→L420) and holds ~5.5 s; pin line + flag ~24 f (03 L636–L660); lens inset scales up in 12 f and holds 48 f (04 L216–L276); BG dissolves under the lens over 72 f (04 L276–L348).

**Layers:** `PAPER_or_OCEAN_base` (depth gradient: shallow cyan → deep blue), `OCEAN_texture`, `REEF_shallows`, `LAND_<name>` (separate fill, `LAND_<name>_shade`, `LAND_<name>_outline`), `ROUTE_wakes` (stroke-reveal paths), `VESSEL_<n>` (sail icon) + `VESSEL_<n>_wake` (trail), `CLOUD_<n>` + `CLOUD_<n>_shadow` (offset down-right, blue at 40–60 %), `HIGHLIGHT_areas` (yellow pulse), `PIN_<place>` (line + flag), `LABEL_<place>`, `LENS_inset` (circular mask + dark rim), `CAMERA`.
**Pilot start values:** state the focal point before land enters (e.g. vessel at x 0.45, y 0.40). Land reveal 24 f. Label in at land reveal + 12 f. Readable hold ≥ 4 s. Cloud speed = 1.6× ocean. Wake trail length = 3–5 vessel lengths. Label cap height 3.5–4.5 % of frame height.
**Controls:** `land_reveal_dir`, `land_reveal_frames`, `label_text`, `label_anchor (x,y normalised to the map layer)`, `label_style (ribbon|tag|pin|paper)`, `route_progress (0–1)`, `cloud_speed_mult`, `lens_scale`, `lens_target`.
**Verify:** check spellings, macrons and period-correct geography against sources. Labels must sit in empty sea, never on coastlines.

---

## T3. Title integrated into scenery

**Reference:** 02 S02-02/03 S03-01 (sky title, tilt exit), 08 S08-01 (behind horizon), 11 S11-02 (purple brush, exits with pan), 14 S14-01 (stacked storm title), 21 S21-01 (written on a trunk).
**Reference measurements:** write-on ≈ 1.7 f/letter in stroke order (21 L224–L244); 20–30 f to readable; hold 3–7 s; exit by camera move; titles fall in VO breath gaps.

**Layers:** `BG_far` → `TITLE_lettering` (+ `TITLE_drips`) → `HORIZON_matte` or `FG_carrier` (trunk/sky) → `FG` → `ATMOS`. The coordinate space is the **carrier layer**: sky plate, horizon gap, or trunk. Parent the title to its carrier, not to the screen.
**Pilot start values:** write-on 1.5–2 f/letter with a 2–4 f overlap between letters. Drips grow 6–12 f after their stroke completes, then stop. Readable hold 3–5 s. For a horizon rise, start the title below the sea line and move it up 8–12 % of frame height over 12 f, with the sea occluding it.
**Controls:** `title_lines[]`, `line_scale[]` (stacked hierarchy, e.g. "TO / FIGHT / OR NOT TO / FIGHT" with small connector words), `hue`, `frames_per_letter`, `drip_amount`, `carrier_layer`, `exit_mode (camera|carrier)`.
**Verify:** the title must be fully readable for ≥ 2.5 s at output size. Check that its first visible mark lands in a VO gap.

---

## T4. Paper montage build (2–5 elements)

**Reference:** 05 L463–L719, 06 S06-01/02, 15 S15-02, 17 S17-02, 19 S19-02, 20 (all), 22 S22-01, 23 S23-02.
**Reference measurements:** vignettes bloom in 24–60 f with ragged wet edges; figures assemble from particles in 24–36 f; each grouping holds ≥ 1–2 s before the camera drifts on; elements arrive in narrative order (20: missionary → mission house + ribbon → book → quill → letters → assembly house).

**Layers:** `PAPER_base` (cream texture), then for each element `n`: `VIG_n_wash` (textured mask growing from a seed point), `VIG_n_art`, `VIG_n_label` (optional), plus `CAMERA` (slow drift 0.1–0.3 % width/f the whole time).
**Example timeline (5 elements, 12 s):**

| t (f) | Element | Mask growth | Opacity | Note |
|---|---|---|---|---|
| 0–36 | VIG_1 portrait | seed centre-right, 0 → 100 % in 36 f | 100 % | read hold to f 84 |
| 60–96 | VIG_2 place + ribbon | seed right, grows left | 100 % | ribbon unfolds f 96–102 |
| 132–168 | VIG_3 object (book) | from bottom-right soft edge | 0 → 100 % | |
| 168–216 | VIG_4 secondary action (letters stream) | path animation | — | camera follows down |
| 216–288 | VIG_5 consequence (building) | seed below, grows up | 100 % | label f 264–270 |

**Controls:** per element `seed_xy`, `grow_frames`, `edge_roughness`, `particle_assemble (on/off, frames)`, `hold_frames`, plus `cam_drift_vector`.
**Verify:** at most 2 elements may be in motion at once. Each must reach a still, readable state.

---

## T5. Character tableau and reaction

**Reference:** 01 L440–L640 (ensemble tableau), 09 (opposing eyelines), 13 L372–L576 (big FG character + name ribbon), 14 S14-03 (sustained stare), 16–17 (speaker vs listeners), 18 S18-03 (fire-lit subject + blink).
**Reference measurements:** blink 6 f (3 / 1 / 2) at 18 L443–L448; eye darts with 2 f transitions and 6–12 f holds (16 L256–L292); a 17 s close-up with no blink (14); ribbon in 6 f, beside the head.

**Facing pair layers:** `BG`, `CHAR_A` (3/4 facing right), `CHAR_B` (3/4 facing left), each with `head`, `brows`, `lids`, `irises`, `mouth_swap`, `hand_swap`, plus `LABEL_A`.
**Pair timing:** A speaks with a hand gesture (palm-open pose swap at the VO stress), B listens (slow 2–3 % head tilt toward A, one blink 10–20 f after A's line ends). Settle 24 f.
**Ensemble layers:** `BG_far` (ship/fire), `ENSEMBLE_mid` (4–8 figures in 2–3 scale rows, varied heights), `SUBJECT_lit` (rim light), `FG_observers` (dark heads/shoulders cropped by the bottom edge, 1.35× parallax), `EMBERS/ATMOS`.
**Pilot start values:** blink 6 f human, 8–9 f for a slow or creature blink; first blink ≥ 36 f after the shot starts; 1 blink per 3–5 s in calm shots, none in held "stare" shots. Eye dart transition 2 f, holds 8–12 f. Name ribbon 6 f unfold, 4–5 s hold, parented to the head layer.
**Controls:** `gaze_target (x,y)`, `blink_frames[]`, `blink_style (human|slow)`, `pose_swap_frames[]`, `label_text`, `label_side`, `rim_light_color`.
**Verify:** check every frame of each blink at native size. The lids must cover the irises fully on the shut frame. Nothing may detach at the neck or wrists during the push.

---

## T6. Recurring eye / silhouette reveal

**Reference:** 06 L156–L204 (glowing-eye silhouettes), 10 L264–L432 (eyes in an ink cloud), 16 L108–L237 (red-eyed busts), 18 L000–L108 and S18-03, 22 L480–L504 (moon becomes eyes), 24 L299–L420 (owl cloud), 25 L552–L719 (owl silhouette); comp layers in 26 L360–L470.
**Reference measurements:** a second disc fades in over 24 f to turn the moon into eyes; cloud-eye squint 6–9 f; owl blink 9 f (2 / 5 / 2). Production view: separate lid strokes, sclera + iris + pupil, highlight, glow and embers (26 L384).

**Layers:** `ATMOS_back`, `SHAPE_body_or_cloud` (ink/cloud with feathered edges), `EYE_L/R_sclera`, `EYE_L/R_iris`, `EYE_L/R_pupil`, `EYE_L/R_highlight`, `EYE_lids_top/bottom` (shape layers animated to a horizontal bar), `EYE_glow` (add, blur 20–40 px), `EMBERS`, `FG_silhouettes`.
**Pilot start values:** reveal the shape over 36–60 f, eyes open 12 f later, hold 2–4 s, one slow blink (9 f), then dissolve with the cloud over 24 f. Glow pulse ±10 % over 48 f.
**Controls:** `eye_spacing`, `iris_color`, `glow_intensity`, `blink_frames[]`, `shape_source (cloud|ink|moon|owl)`.
**Use your own motif** derived from your story (an animal, a landmark, an object). Do not reuse the owl/moon-eye designs.

---

## T7. Particle transition (disintegrate / assemble)

**Reference:** 22 L600–L696 (disintegrate), 14 L264–L300 (waka → portrait), 15 L108–L144 (assemble), 19 L576–L612; control matte in 26 L276.
**Reference measurements:** first flakes at L608; > 50 % gone by L624–L632; clear by ~L696 (≈ 90 f total); flakes 4–12 px at 854 (0.5–1.4 % width), tumbling, carried up-left by wind; colour sampled from the character; background edges unchanged.
**Inferred implementation:** an animated fractal-noise/cell matte whose threshold sweeps across the character (white region spreads). Pixels inside the advancing edge are emitted as particles (layer-colour sampling) and removed from the source layer.

**Layers:** `BG_plate` (must be complete behind the character), `CHAR_source`, `MATTE_noise` (fractal or cell noise; animate `threshold` 0 → 1; optional directional gradient), `PARTICLES` (emitter = matte edge; colour from `CHAR_source`), `FG_wipe` (optional trunk entering to carry the cut).
**Pilot start values:** 72–96 f total. Edge feather 6–10 px. Particle size 10–28 px at 1920, lifetime 36–60 f, initial velocity 2–5 px/f up-left plus turbulence, spin ±90°/s, opacity fade over the last 40 % of life. Density high at onset, tapering. For assembly, reverse the time or invert the matte.
**Controls:** `onset_frame`, `sweep_direction`, `sweep_frames`, `particle_size_range`, `lifetime`, `wind_vector`, `turbulence`, `density_curve`.
**Test:** render with a static, sharp-edged BG. Difference the BG region between the first and last frames: it must be ~0 outside the character's matte.

---

## T8. Text / map / gesture sync card

For each timed beat store:

```json
{
  "beat_id": "B07",
  "vo_cue": {"text": "…in 1835…", "in_s": 41.20, "out_s": 43.05, "stress_word_s": 41.62},
  "event_frame": 989,
  "visual_hierarchy": ["date_tab", "ship", "observers"],
  "label": {"text": "1835", "style": "date_tab", "anchor_layer": "SKY", "xy": [0.12, 0.14], "unfold_f": 6, "hold_f": 96},
  "label_room": "top-left sky clear 0.05–0.30 x, 0.06–0.22 y",
  "gesture": {"layer": "CHAR_A/hand_R", "pose_swap_frame": 992},
  "sfx_estimate_frame": 989,
  "sfx_verified": false,
  "end_state": "tab held; camera drifting right 0.3 % w/f",
  "assets": ["SKY_dusk_01", "SHIP_3mast_02", "CHAR_A_v3"],
  "reference_evidence": ["02 L084–L090", "16 L384–L396"]
}
```

Rules: the event frame lands on or up to 2 f after the VO stress word. Labels never compete with another motion in the same 12 f. Every beat ends in a readable state.
