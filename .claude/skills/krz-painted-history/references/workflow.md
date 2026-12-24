# Production and editable handoff

## Run this workflow

1. **Resolve inputs:** open the current project's source audio, editable shot/project files, reference clips, and approved artwork. Do not silently start a second project. If the previous export is visually wrong but contains the user's verified VO, preserve its source audio, not its look. A prior assistant's statement that audio exists is not access to that audio.
2. **Lock voice and story:** log the first/last relevant words and their exact source timestamps, and place the original audio unchanged on an edit timeline. Mark subject introductions, pauses, acts, and transition words. If voice is unavailable, explicitly make a visual-only style test and mark its timings provisional.
3. **Design style frames:** pick a reference frame for the paint, one for composition and one for progression. Paint one original Paris civilian and Courtaud on plain ivory; compare at 100% and playback size. Use their approved faces and silhouette as the model sheets. Also make one staging frame where the environment supports rather than hides the actors.
4. **Build a low-res animatic, then one finished representative passage:** show a pose change and planted contact, an organic reveal, and prior and new paint coexisting. Fix failed layers before extending. The initial technical check can be internal when the user explicitly asks for a 30-second delivery.
5. **Finish and verify the requested duration:** compare the decoded render with the reference checkpoints, review the original narration against motion, then export. If a result fails, name the exact defect instead of calling it an exact match.


## Reusable cue sheet and 30-second Paris example

Fill this for each cue before animation. Each object visible or named must have an asset or an explicit reason to stay offscreen.

| Cue / VO in-out ms and quoted words | New paint and retained anchor | Framing and travel | Actor pose/contact | GFX and sound hit | Asset IDs and status |
|---|---|---|---|---|---|
| 01 / from original audio | Object revealed, material and landmark held | Camera X/Y, hold or ease | Main action, eyes, feet, grip | Cue type and exact frame | Existing / needs art / verified |

The following is a **visual planning example**, not a claim about the voiceover's exact words or timing. Snap each cue to the original track. If the original mentions a different event inside the first 30 seconds, prioritize the narration over this sample.

| Rough time | Build in this order | Camera and acting |
|---|---|---|
| 0–5 s | Open on ivory. The city wash and pointed cathedral silhouette emerge; selected stone and window accents finish after the broad shape. | Establish a stable wide landmark; keep the street area ahead open. |
| 5–10 s | Ground and layered crowd form below the existing city. Clearly paint the nearer civilian's cheek, eye and coat folds before the smaller garments. | Civilian glances toward the street, then gives one readable hand/torso response. Feet remain planted on the new ground. |
| 10–17 s | Cobbles grow into the bottom band and cool wash develops from a side or diagonally. Wolves appear from the new darkness; older city paint remains in the trailing viewport. | Camera follows after the first readable paw contact. Keep crowd gaze and wolf direction coherent. |
| 17–24 s | Courtaud's larger painted silhouette grows beside the street scene. Face planes and ruff precede eye and muzzle accents. | Briefly settle the camera so a head turn, ear twitch or weight shift reads. Do not stretch the live wolf into its portrait. |
| 24–30 s | Add the next relevant piece of wall, cobbles or negative space for continuation. Only introduce a label or a new event when cued. | End on a composed hold with the next image direction apparent; no arbitrary fade to blank. |

## Production handoff, checks and scope

- Organize editable assets by sequence, cue, depth and character. Suggested pattern: `01_paris/c03/WORLD_ground`, `ACTOR_courtaud_nearFore_contact`, `MATTE_ruff_detail`, `CAM_01`, `AUDIO_VO_original`, `AUDIO_foley`. Reuse stable pivots and bounds across replacement poses. Keep original edits reversible.
- **After Effects:** use one overscanned two-dimensional precomp per continuous journey; a camera/null or world transform controls viewport motion. Put ground, attached props and contacts in the same world. Split masks and subtitles from the painted art. **Animate/other renderers:** use a wide world or linked scenes with shared coordinates, held replacement poses, and separate reveal groups. Keep a clean silhouette at the edges of depth layers. Match the existing project instead of requiring a new app.
- Preview target if not specified: 16:9, 1920×1080, 24 fps, H.264 MP4 with AAC for playback. 30.00 seconds at 24 fps is 720 frames; at a different project frame rate verify its actual equivalent. Export 4K only when requested or specified by the project. Inspect the decoded video, not merely the timeline. Watch at normal speed, then step through anticipation, each key contact, reveal midpoint, and final hold.
- Use a cheap first pass: one approved character proof and one short internally verified motion passage, then reuse good art across the requested delivery. If a gate fails, repair the specific pose, mask, composite or cue, not the whole minute. Never deliver a short proof as the requested 30-second preview. Do not spend on a full video, buy credits, publish, change models/settings or install software based on this document alone.


## Host-specific notes
Use the existing approved project when possible. In AE, use stable world parent, independent component mattes, hold transforms with exact repeated values, and overscanned comp. In Animate use nested symbols and explicit world coordinates, local timeline for poses; no scene-wide fade. In an authored frame-based engine, time-driven independent functions evaluate at the given frame, never dependence on order of rendering. Existing fonts and media licenses must be reviewed. No program install or renderer implied. Render only after request, check actual output; project file plus frame preview does not prove Adobe successfully opened it.
