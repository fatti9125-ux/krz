# Camera — measured, finite, independent

## MASTER OVERRIDE — persistent painting, intermittent camera (22 December)

**Continuous painting does NOT mean continually moving camera.** The latest feedback is that the corrected video moves forward all the time. That also fails. Camera forward-only restricts the direction WHEN travel is required; it does not require travel throughout the runtime. This section overrides every earlier example or algorithm that could imply nonstop travel. Hold the camera while the painting, face, gesture or weather develops INSIDE the current composition. The painting persists regardless of the camera state.

### Four independent camera states (mandatory)

| State | Camera | In-world animation |
|---|---|---|
| LOCK (true hold) | Exactly identical world center X/Y, scale and rotation on every frame; zero velocity and zero zoom | Build face, character, objects, landscape, expressions, movement, weather, labels, or allow the completed art to read. |
| LOCAL EMPHASIS | Fixed center or tiny intentional change, optional purposeful slow push-in. Not a true hold and never a substitute for all locks. | Emphasize a face, object, emotion or specific event. |
| TRAVEL | Finite motion from one authored viewpoint to a fresh viewpoint, with distinct acceleration and deceleration. | Old art remains intact while new art develops in neighboring space, potentially from above, below or a side independently of camera bearing. |
| ARRIVE/SETTLE | Ease to a specific framing; stop fully with no overshoot/backtrack. Enter LOCK or an explicitly authored local emphasis. | Finish focal details or show the action in place. |

Maintain repeated TRUE LOCK intervals. Do not call a low-speed crawl a hold. No automatic Ken Burns effect, idle camera drift, endless zoom, or incessant movement triggered by every new narrated word or element. If a new subject fits the current frame and is readable, keep the camera still. Do not erase/mask away established painting to make space. During intentional travel, approach a new area in any motivated direction (up, down, diagonal, side), but do not return to an earlier focal point. Characters and weather have independent motion.

### What the reference camera really does

Measured on every frame pair: the full per-second table is in [royal-study.md, section 2](royal-study.md#2-camera-per-second) and the per-frame values in [royal-frames.csv](data/royal-frames.csv). In short:

- **One true lock, about one second (48–49 s)**, while Antoine's face starts to be painted.
- **Three centre-held pushes:** 26–32 s (weather, ~3 % per second), 59–66.6 s (fireworks, ~0.45 % per second, +3.5 % total) and 99.5–103.8 s (musket, ~2 % per second). Position is fixed; scale is not. Earlier editions called 59–66 s a "TRUE HOLD". It is not one.
- **Everything else moves**, usually at a calm 5–10 % of the frame width per second, with 2–3 s bursts of 20–38 % to change subject.

So the reference shows **how little** motion is needed, not that cameras must stop. **Repeated true locks are Fatima's rule**, made because earlier KRZ edits crawled forward without end. Keep the rule. For a lock, use identical transforms; for the reference's held look, use LOCAL EMPHASIS at 0.4–3 % per second and label it as such.

Other reviewed clips reinforce this: 08 (~11–21 s) sustained conversation composition with clothing/face changes; 09 (~27.5–35 s) developed tableau given time to read; 20 (~15–20 s) seated figure emphasis before next zone; 23 (~16–24.5 s) fixed night tableau and repeated local effects; 29 (~5–25 s) room/people sustained through expression/detail changes; 31 (~3–8 s) figure builds beside portrait; 36 (~30–36.8 s) new people/environment alongside existing area. These are qualitative sampled observations, not exact camera transforms. Contrast the active traveling passages in clips 04, 22, 24, 32, 34, 37. Do not copy sponsor segments or reference cuts as permission to reset Paris artwork.

### Implementation, not just style words

- Separate camera cues, permanent world reveals, acting, FX, labels and audio. All clocks advance even while camera is locked. Never calculate camera X as elapsed time divided by runtime times world width, scene index times constant spacing, or from a single interpolated global spline. No minimum camera speed. This is the specific failure mode.
- Storyboard to original VO first. For each cue, determine whether the next subject fits inside current view. If it does, choose LOCK and build it locally. Travel only to establish a new relation or enter new area. Author start/end frame, center X/Y, scale, angle, anchor, easing, destination, and following hold. A 2-second true hold at 24 fps uses identical transform for 48 frames.
- For After Effects, duplicate exactly the same position/scale/rotation keys at both ends of each locked span with no spatial Bezier overshoot, or use explicit hold segments; don't let one auto-Bezier spline drift in the gap. For Remotion/Canvas/other code-driven renderer, use piecewise camera states; gaps inherit the previous exact transform. Use monotonic smoothstep only on finite authored travel intervals. Never use progress of reveal as camera progress.
- Recommend typical LOCK spans of 1–3s for a brief local build, 3–7s or longer for a key portrait, interaction or atmosphere if script warrants it. Travel can be rapid or measured, occasionally longer if meaningful. These are production starting ranges, not exact reference percentages or a metronomic cycle. Some consecutive narration beats belong in the same locked composition.
- Choose wide/elevated layout for surroundings, eye-level or 3/4 portrait for expressions, tight detail to see features, low framing for feet/paws; choose a direction based on the next meaningful spatial subject. Independent reveal entry directions include top-down (hand), bottom-up (figures/ground), side, diagonal, and localized marks. A change in reveal direction does not itself require a camera move.
- Example structure (illustrative 30s proof; adapt to original VO): 0–4 LOCK, wash/city and face builds; 4–6.5 TRAVEL to adjoining street; 6.5–11 LOCK, new characters and gesture/eye blink; 11–13 TRAVEL toward new region; 13–18 LOCK, painted wolf develops and turns head; 18–21 TRAVEL, old and new coexist; 21–26 LOCK, scene gets established then weather starts; 26–30 LOCK or intentional local emphasis. Show both camera movement AND meaningful animation with camera fully stopped. Not a requirement to use these exact events or timings in the film.

Pseudocode:
    transformAt(frame):
        cue = authoredCameraCueContaining(frame)
        if cue is absent: return previousExactTransform
        if cue.type == LOCK: return cue.startTransform
        if cue.type == LOCAL_EMPHASIS: return authoredLocalTransform(frame, cue)
        if cue.type == TRAVEL:
            u = clamp((frame - cue.in) / (cue.out - cue.in), 0, 1)
            return lerp(cue.start, cue.end, u*u*(3-2*u))
        if cue.type == ARRIVE: return easeToTargetWithoutOvershoot(frame, cue)
    render(frame):
        viewport = transformAt(frame)
        compositePersistentWorld(viewport, cumulativeBrushCoverage(frame),
                                 actorsAt(frame), weatherAt(frame))

### Pass/fail gate before expensive rendering

1. Every-frame camera transform audit: export frame, state, X, Y, scale, rotation, deltaX/Y/scale. For LOCK span, all transforms equal start transform (floating point tolerance only), not just first/last. Plot camera speed vs time. Must show real zero plateaus, several intentional moves and settles, not one long increasing or crawling curve. No automatic drift between cues. Never reverse on travel.
2. Camera-only pass: all static art visible, disable reveals/actors/FX. Verify anchor x/y/scale at start/mid/end of every LOCK. True stationary framing is required, not a slow push.
3. Reveal-only pass: camera frozen, see individual face shapes, clothing, foreground, background and weather build in the appropriate sequence. Old art alpha and world position cannot decrease/change. No global fades, replacing painting, scene wipes or reverse reveal. 
4. Composite internal test: 12–18 seconds over one representative scene junction; LOCK → directed TRAVEL → LOCK. Both locks must contain meaningful local animation/reveal; old and new coexist during travel. Compare the portrait lock at 48–49 s and the centre-held fireworks at 59–66 s with the source. A constantly moving camera is AUTOMATIC FAIL even if cumulative painting now works. Fix this before rendering the full film.
5. Keep original artwork, editable assets and VO; only fix faulty camera schedule, scene staging, reveal/acting layers. Do not regenerate the entire 14 minute Paris video to correct camera. Keep natural staggered blinks and selected meaningful body/hand/wolf actions; painterly human AND animal artwork is mandatory. Hold camera, not audio. Maintain sync with original narration.
6. Review at playback speed and step the frames around every authored camera start/stop and reveal onset. Do not treat frame comparisons alone as evidence that the original editable project has been repaired. 



## Non-negotiable KRZ rules

1. **Camera must alternate TRUE LOCKS and intentional travel, never backtrack.** Forward-only restricts travel direction, never requires travel throughout the runtime. Forward means toward the next story beat along the planned route, not always screen-right. The route may rise, turn sideways or run diagonally or downward into new material; don't retrace a leg, return to an earlier focal point, or reverse to settle a move. Use fixed scale, a motivated push, or a purposeful widening into NEW space as at 44–48 s in Royal Intervention; never return to a previous view. Old paint MUST persist in world space; it can exit the viewport only via camera travel, never by erasing it. See the hard accumulation rule below.
2. **Natural eye blinks are required.** Animate organic eyelid closure and reopening on visible human and animal eyes, especially in readable holds, dialogue and reactions. At 24 fps start with a quick 3–5-frame open → closed → open beat and vary spacing by character. Use painted eyelid poses that preserve the eye shape and face identity. Stagger blinks between characters; avoid clockwork loops, synchronized blinks, face smear or blinks that hide an important gaze cue. Don't force blinks on eyes too small or occluded to read.
3. **Character movement in selected scenes.** Mark each cue ACT or HOLD. On ACT cues, animate a visible, motivated action on its own track: an attached hand gesture, a head or body turn, a grounded step or wolf gait, or a shift in weight. Show anticipation, pose change and settle/contact. On HOLD cues, an expressive still pose is fine. Paint, weather or camera movement alone does not count as acting.


### Shot notation

Use **screen x right, y down**; on a 1280×720 reference, zero is top-left. A landmark moving left or up on screen means the camera travels right or down, once zoom is separated out. Give path bearing in 2D only; the render does not reveal lens, pitch or rig. A pointing finger from the top or marks growing at the bottom are reveals, not camera moves.

Motion cue diagrams (screen-local, not physical angles):

```text
~18–21 s             ~23–31 s                      ~79–83 s
     sleeve               cloud + flash                 pale paper above
        ↘ finger          ↙ rain / flecks               large pointing figure →
           croucher       rider  hill  figures          violet wash → upright trees
   boot ─ shadow ↗        ↑ near lower occluders        ↑ little figures along bottom
   viewport →             viewport eases / pushes       viewport → + pullback
```

For production, give each shot a concise line: `source_ref | cue/frame range | framing + horizon/eye line | camera (X,Y,scale) from→to | bearing + duration + hold | anchor coordinates from→to | reveal zones + stroke directions | registration confidence`. Compare start, middle and stop in a contact strip. A direction estimate from one animated hand or rainfall fails registration.


## Camera, layout and paint timing

| Setup | When to choose it | Layout and move |
|---|---|---|
| Wide / slightly elevated | Locate Notre-Dame, people, ground and route | Let the cathedral silhouette establish orientation. Keep useful paper above, below or to either side as the next cue requires. Choose a measured move or hold, not constant zoom. |
| 3/4 waist-up / eye level | Show intent, response or a grip | Eyes and hands need clean negative space. Keep the body and background held while eyes, head or hand lead attention. |
| Ground-level lateral | Prove the paws meet the cobbles | Hold a stable curb or cobble row. Track the animal only after the first clear planted contact. Do not drag the ground with the actor. |
| Profile or 3/4 portrait | Introduce Courtaud or a named person | Begin with a readable silhouette, develop head/facial mass and one crisp feature, then bring fur/clothes and light into focus. Keep the reveal from swallowing the eye. |
| Tight match detail | Carry focus across a deliberate transition | Align the meaningful feature in frame, preserve visual direction, and let detail change after the eye lands. Not a default cutaway every sentence. |

- Mark anchor coordinates in **world space** before choosing camera curves. The camera window moves over the layout; earlier paint is allowed to travel out of frame but never disappears underneath the viewer. If using parallax, favor small separation between depth planes; never let feet, chairs, paw shadows or objects separate from the ground plane.
- Place story action and the leading painting edge where both are visible. Use a true LOCK while a first expression, name, grip or paw contact develops and reads; move only when needed. Local emphasis is separately authored and never a substitute for every lock. No identical zoom at every beat or abrupt resets to full paper.
- Make a reveal mask per form, with an authored stroke direction: wide wash, opaque body shapes, then small hard accents. Use contour-aware organic stroke edges and fine dry-brush detail. Do not reveal as random scalloped patches. Let coverage overlap and hold. Do not use a uniformly noisy screen wipe or global opacity dissolve as the main transition.
- Safe correction order: lock the key pose and composition first; adjust the reveal mask second; change camera speed third. A faster camera does not fix empty staging.


## Interpret correctly
The “forward” route is spatial/story progress, not x>0 in all frames. Reframe toward NEW surroundings (including deliberate widening); no revisit, no overshoot, no return. A local push is NOT a true hold. Art screen shift is opposite world camera translation after scale. Use 2D path bearing only; do not invent physical camera lens/angle.
