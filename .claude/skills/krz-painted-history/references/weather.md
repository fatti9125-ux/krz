# Weather, color conversion and atmosphere

**Frame-exact order in the reference** (each element lands on its spoken word):

| Frame | Event | VO |
|---|---|---|
| 632–639 | Bolt 1 draws top to bottom, gone by 644 | "Rain" 633 |
| 636 | First thin slanted streaks | |
| 646–654 | Bolt 2, gone by 657. **On 646 all five silhouettes swap to a second, reacting pose** | |
| 651–662 | Snow starts, then dominates; rain thins out | "snow" 660 |
| 682–700 | Bare trees grow from their roots | "deep marshes" 684 |
| 716–737 | Jagged rocks close the frame from below and the sides | "jagged rocks" 716 |

The camera holds its centre and pushes about 3 % per second through all of it. Weather is a reason for characters to react: plan the pose swap on the flash. [Strip](visuals/study-storm-swap-646.jpg).

### 2. 00:24–00:32 — how the parchment illustration becomes a complete colored storm scene

Frame numbers are 0-based at 24 fps. The dark/saturated area measurements are a pixel-classification proxy (mean RGB <165 OR channel spread >70), not an alpha or literal paint coverage estimate; bright painted sky/snow may classify as light. The mechanism is **whole landscape development, then weather continuing over it, then a full-bleed foreground enclosure**.

| Source time / frame | What occurs on screen | Required production translation |
|---|---|---|
| 24.00 / 576 | Previous black silhouettes still on left, cold sky develops right, turquoise-lit horizon and curved gray hill stretch across center/right; small actors are positioned on that hill. Around 50% dark/saturated proxy. Paper remains along right/bottom. | Keep trailing artwork intact; start the contiguous new landscape in its own adjoining world zone. Build upper sky and lower terrain separately, common horizon/ground. |
| 24.25–24.75 / 582–594 | Black/charcoal canopy and blue-green gradation extend; rider-like silhouette already readable; foreground person and dog develop to right on the same ground. | Don't fade a pre-made entire illustration in. Broad strokes first, characters and contacts follow, each in intended depth. |
| 25.00–26.25 / 600–630 | Prior black vignette crops out near left; terrain, teal sky, distant and near silhouettes form a stable composition. Proxy grows from ~64% to ~70%. Unpainted paper still visible strongly at lower edge/right. Lateral progress diminishes. | Establish meaningful composition and connected ground BEFORE weather. Ease toward HOLD/local emphasis; keep figures registered as scene fills. |
| 26.42–26.75 / ~634–642 | First branching white lightning and narrow diagonal rain streaks are visible over the established hill. Bright flashes are local, not a screen-transition matte. | Activate rain and lightning as FX tracks after sky/ground/subjects read. The user wants the impression of a colored scene with rain, not rain covering empty paper. Reference weather starts slightly before final four-edge completion, so it can overlap the final build instead of waiting for a numerical 100%. |
| 27.00–27.75 / 648–666 | Repeated flashes, long fine slanted rain; thicker white precipitation flecks begin to overlap. | Two depth bands with varied sizes and motion, weather visible within the developing color environment. Do not animate entire scene by displacement to simulate rain. |
| 28.00–29.75 / 672–714 | Fine rain becomes visibly dense, broad snow-like white flakes; dark trunks sprout from hill and branches fan into sky. Short lower twig marks and distinct tree silhouettes develop. Main actors remain recognizable. | Trees grow/root in the scene, independent of precipitation and camera. Dark side details add depth but avoid obscuring faces. Small local push is allowed if motivated; stationary camera is also valid. |
| 30.00–30.75 / 720–738 | Near black rocks/branches and jagged framing shapes grow from bottom and side edges. Dark/saturated proxy climbs ~82% to ~95%. Scene occupies essentially the entire screen; tiny pale marks are light/precipitation or ground. | Deepest foreground passes in from bottom/side and naturally closes exposed margins. The scene has become a coherent immersive painting. No flat black frame/no full-screen matte fade. |
| 31.00–32.75 / 744–786 | Completed scene: near dark foreground, middle figures on terrain, cyan atmospheric opening and upper dark canopy; precipitation moves, count of dark/saturated pixels stays around 95–96%. | Allow scene to live and read while FX move. Do not immediately pan again or switch to another painting because fill is complete. |

Full-color layout reference: at ~30.75–32 s dark canopy spans the top, cyan light sits behind subjects in upper-middle, middle figures grounded on the grey hill, foreground rocks/trees fill lower and lateral borders. Light from scene remains inside the scene. Layer ordering matters more than copying that exact color palette: background / far sky → ground → far silhouette → nearer actor → foreground foliage/occluders → weather by depth. For Paris nocturnal streets, equivalents are roofs, stone walls, cobbles, foreground arch or trees and weather appropriate to script. Build an actual connected street/forest all the way across viewport. Do not force rain into a scene that does not call for it. No corner should show unintentional paper slivers at IMMERSIVE_HOLD; explicitly mark why a light corner is painted snow/light or deliberate open edge. Sample at 1920×1080 and phone size. In a selected immersive scene, use edge-to-edge artwork with overscan at the biggest chosen viewing scale; do not crop out the main face to cover blank edges.


## Effect timing
Weather onset is a narration/story cue after established terrain and figures; source precip begins slightly before final enclosure. Paint rain, snow/air flecks, localized lightning/rim illumination and tree/foreground depth as independent tracks, mask to relevant zone. Effects may change; underlying artwork cannot disappear. Avoid noise filters, full-frame glow and jitter; use restrained highlights and keep eyes/gesture legible. Inspect pre-onset, first marks, dense state, and completed hold. No unrequested weather.
