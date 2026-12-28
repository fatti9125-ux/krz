# Humans and animals — form, appearance, expression

Apply the latest illustration-first design rule, not realistic oil texture and not uniformly clean sticker vector. Use the original approved people and Courtaud if available. No imported Quill mascot or generic big-headed stick-figure system. Draw anatomy as KRZ requires.

## Read the cast study first

[royal-characters.md](royal-characters.md) describes every figure in the reference, the three drawing finishes (ink and wash, lineless night paint, silhouette), identity tags and palettes. Two corrections apply to the rest of this file:

- On paper scenes the reference **does** use a near-black brush contour around almost the whole figure. Reject even-width vector outlines, not contours. Width must vary, ends taper, and small gaps are welcome.
- In night scenes there is no black outline at all; coloured rim light does that job.

## Character paint lock (hard requirement)

**Evidence for the design, not assets to reuse:**

| Source | What the frames show | Apply to Paris |
|---|---|---|
| Royal 00:18–00:22.3 | A large hand resolves and points before the kneeling figure reads. That small figure has a strong ochre shape, darker bends in the garment, small face/hand marks, and readable grounded posture. The diagonal black gesture leads to darker figures with no extra interior detail. | A large readable focal actor can share a frame with quieter silhouettes. Vary the level of paint detail on purpose. Don't duplicate one small figure four times. |
| Royal 00:34–00:37.7 | The farmer is mostly light ochre and muted brown. A few interrupted marks define folds and hands. The farmer emerges alongside the field, is grounded behind wheat, and remains on the left while cool green shapes and new people arrive on the right. | Edge/overlap embeds the figure in the painting. Leave ivory gaps and reserve the cleanest edges for the focal hand, profile or gesture. The brush contour varies in width and breaks at line ends. |
| Royal 00:48–00:56.5 | First hair/skin masses and a dark body; nose at about 48s, eye detail by 49.5–50s, hat trim by 52s, collar and coat at 53–54.5s, then restrained lighting/expression changes. | Reveal anatomy and color in distinct steps, as in the [frame-by-frame portrait table](royal-study.md#4-antoines-portrait-frame-by-frame). Drawing a feature, undoing it and redrawing it is part of the look. |
| Clip 08, local 00:11–00:15 | The body is substantially held. Two people differ in profile, posture, garment masses and palette. Face/hand contours are much more selective than a uniform outer stroke. Color details appear in stages. | Start with distinctive profiles and purposeful held poses. Animate only the gaze/face or wrist needed by the beat instead of adding constant whole-body bobbing. |
| Clip 03, local 00:06–00:10 | A near-black animal silhouette reads against moonlit negative space; fine irregular strands along the neck and back move separately. Most of the dark mass stays still. | Paint wolf fur in directional clusters with broken edges. Use a dark joined body mass and a few changing fringe marks, not thirty identical fur lines or a sliding outline. |
| Clip 25, local 00:02.6–00:05.2 | A near-black lid, terracotta face planes and a precise cool reflected highlight direct attention; reflected eyes become the next scene. | Sharp eyes are deliberate exceptions. Face volumes are painted masses, not generic polygon patches. Keep a stable focal point in a matched transition. |
| Clip 29, local 00:03–00:07 | Human profiles in front are darker than the field behind; the animal reads from silhouette and selective warm patches, not from a graphic stroke on every edge. | Paint the subject and local lighting as one palette; use painterly value grouping rather than outlining everything to separate layers. |

**Build the actor before motion.** For each foreground human and Courtaud, prepare a neutral, a weight-bearing key pose, and an expression/action pose in the same lighting. At full size the face/coat/fur must still look hand painted with the background hidden. At thumbnail size the same pose must still read when details disappear. Keep a crisp accent (eye, nose, fingertip or paw) next to quieter lost edges.

- **Humans:** draw different skull, nose, jaw, shoulders, stance and gaze. Use two or three interlocking paint masses, small broken fold strokes, and just enough line to locate the eyes, contact and change of plane. Skin shifts subtly between lit cheek, nose plane and cooler jaw. Let foreground fabric have irregular overlapping opaque marks, not a global paper-grain overlay or an even black outline. Preserve medieval Paris silhouettes rather than reproducing the reference costumes. Near characters have individual faces; distant figures can remain purposeful silhouettes.
- **Courtaud:** lock muzzle profile, narrow chest/hips, ruff, pointed ears, short tail (if established by project), and eye mark. Paint irregular fur clumps oriented from shoulder to back and from cheek to neck; paint the lit and shadow masses through shoulder/thigh so they join the rest of the body. Carry that texture across joints. Break exterior ink in selected spots; use thin dark accents around eye and muzzle only where needed. Reject tidy stripe polygons, uniform strokes, round rubber hinges and recolored copies of the same actor.
- **Use layers as a rig, not as an art look.** Separate body, head, face states and moving limbs under painted overlaps. Keep absorbed color/brush variations attached to the part. Repaint or substitute key poses where the silhouette or weight changes, especially the overlapping shoulder/foreleg and pelvis/hind leg. Don't just texture-map one flat path. Foot placement, hand contact and actor weight must work with the camera locked.
- **Performance:** for a human, choose one readable action (eyes lead, head shifts, hand follows, and settle); don't move all figures alike. For a wolf, show contact, loading, passing and push; hold a support paw in world space until lift. Let the spine, head, ears and fur respond at different instants. A held pose is valid when it is expressive and the shot calls for it. 24 fps output does not require a new drawing every frame. Holds and occasional pose swaps may work better than constantly interpolating parts.

**Before animating:** put one original Paris character and Courtaud at preview size on plain warm ivory, and compare directly with the references above. Evaluate actor edges, lighting, paint masses and identity, not whether the colors have been copied. If they still read as a vector/flat sticker, redo the drawings before spending on animation. A background or texture filter cannot pass this gate.


## Model-sheet construction
- Each named character: identity tags, hair, face planes, eyebrows, eyelids/pupils, mouth/jaw, neck, garments, hands, legs and near/far overlaps. Neutral, readable 3/4 and profile when needed; same scale and silhouette across expressions, no universal face. Period-specific clothing indicated with selective folds and paint accents; stylized natural hands, coherent body proportions. No baked scenery.
- Animal: full body studies in neutral, weight-bearing, alert and selected story pose. Head/muzzle/jaw/ears/eye, ruff, spine/torso, haunch, paw groups, tail; keep geometry, marking and light stable. Fine details at focal points only; natural legs and body weight, no neat polygon stripes or thick vector stroke. Use alternate drawings for major pose changes, not distortion. In shot check contact with curb/ground and same value/temperature as illustration.
- Capture contact, anticipation, action and settlement. Painted facial features should remain consistent as separately constructed; no sudden identity changes between poses.

## Lesson from the Thames Torso film (user rejected the first version)
- **Never animate from one arms-out drawing.** Cutting it into flat parts and bending them loses the painted look and gives backwards elbows, floating hands and fists that hold nothing. Repaint the same person (old drawing as reference picture) in each natural pose the scene needs, and swap poses on an action.
- **Walks and runs are eight painted steps** over jointed guides, with one fixed painted head on every step. Elbows bend forward, the standing leg is nearly straight, and hands close on what they carry.
- **Count arms, hands, tools and fingers in every painting** before using it. Extra arms and loose hands are the usual fault; repaint, or mend the area from the matching first pose.
- **Sound effects stay about 18 to 20 dB under the voice** and dip further while it speaks.
