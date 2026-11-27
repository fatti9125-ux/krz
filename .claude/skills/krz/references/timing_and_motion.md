# KRZ timing and motion reference (measured)

All reference values were measured at **24 fps, 854×480**. Normalised values divide by frame width (854) or height (480). Scale factors to 1920×1080: ×2.248 horizontally, ×2.25 vertically. "Start values" are suggestions for a pilot, not measurements.

## Camera

| Behaviour | Reference measurement | Evidence | Start value @1920×1080/24 |
|---|---|---|---|
| Lateral truck, peak speed | 4–10 px/f (0.5–1.2 % width/f). Typical 4–6 px/f; fast wipes 8–10 px/f | 01 L384–L431 −10.4; 11 L480–L575 −8.0/−8.3; 13 L528 −9.4; 25 L96–L191 −7.9 | 9–14 px/f normal, 18–22 px/f during an occlusion wipe |
| Ease-in | Slow ramp over 6–12 s: 0.06 → 0.3 → 1.5 → 2.1 → 3.8 → 4.7 px/f per 2 s window | 04 L384–L719 | Bezier ease-in with ~70 % influence; never start at full speed |
| Ease-out | Long tail: 7.8 → 3.5 → 1.3 → 0.4 → 0.3 px/f over ~10 s | 03 L336–L671 | Ease-out with 80–90 % influence; let drift continue under the next VO line |
| Tilt | dy 2–4.7 px/f to move from a title/sky down to the subject | 03 L144–L287; 08 L192–L287; 16 L288–L383; 18 L144–L191 | 4.5–10 px/f vertical |
| Moving share | 85–100 % of frames have measurable motion; true holds are short | segments.json | Keep a 0.2–0.5 px/f drift on "holds" unless a deliberate stillness is wanted |
| Rest hold for reading | 1–4 s (25–90 f) | 05 L373–L462; 13 L653–L677; 16 L204–L237; 21 L541–L566; 22 L386–L459 | 1.5–3 s after each reveal |
| Parallax | Sky ≈ 0.25–0.3 × ground plane (01 L48–L143: top −0.33 vs mid −1.14). FG ≈ 1.3–1.4 × midground (18 L288–L335: −5.74 vs −7.93). FG occluders move ~2–3 × BG during wipes | motion CSVs | Depth multipliers: sky 0.25, far 0.5, mid 1.0, near 1.35, FG occluder 2.0–3.0 |

## Reveals and transitions

| Device | Timing | Evidence |
|---|---|---|
| Hard cut | Rare. Used on a register change (painted ↔ paper ↔ graphic) | 02 L507, 05 L463, 09 L509, 11 L193, 12 L384, 13 L113, 14 L183, 16 L255, 17 L410, 19 L439, 21 L525, 22 L420, 23 L245, 24 L617 |
| Dip to black, then vignettes | ~24 f down, then separate soft vignettes bloom over 48–96 f | 01 L648–L672, 02 L060–L170 |
| Watercolour vignette bloom | 24–60 f to read; edges ragged and bleeding; grows from 1 to 3 centres | 05 L564–L600, 19 L444–L492, 17 L420–L480 |
| Ink-splatter dark reveal | 24–48 f, grows from a frame edge with a particle edge | 05 L660–L708, 06 L156–L204 |
| Foreground occlusion wipe (foliage, cloth, black slab, body, trunk) | Occluder crosses in 24–48 f. Full cover lasts only a few frames. The new plate continues the same camera move | 11 L456–L600, 10 L436–L456, 18 L264–L300, 25 L120–L168, 22 L668–L700 |
| Dissolve under a persistent overlay | 72 f BG dissolve while the lens/tag stays; then the overlay fades in 12 f | 04 L276–L360 |
| Particle assembly (in) | 24–36 f; flakes converge into a figure or vignette | 15 L108–L144, L252–L276; 19 L576–L612; 20 L060–L132 |
| Particle disintegration (out) | ~90 f: first flakes L608, >50 % gone L624–L632, clear ~L696; flakes 4–12 px at 854 (0.5–1.4 % width), tumbling, drifting up-left; BG unchanged | 22 L600–L696; matte seen in 26 L276 |
| Wash takeover (mood flip) | Colour wash floods the frame in 48–96 f and carries new content | 06 L456–L540, 17 L600–L708 |
| Line-art then colour fill | Lines first, colour fills under them in 24–40 f | 09 L509–L552, 21 L588–L708 |

## Titles

| Property | Measurement | Evidence |
|---|---|---|
| Write-on speed | 12 letters in 20 f (≈1.7 f/letter), in stroke order | 21 L224–L244 |
| Write-on duration | 20–30 f to readable | 02 L515–L540 (readable F001139 = 47.5 s), 14 L114–L144, 11 L330–L360 |
| Rise behind horizon | Readable 6–12 f after first marks; the sea matte occludes the base | 08 L020–L036 |
| Readable hold | 3–7 s | 02/03 L540→L204 (~7 s), 08 ~3.5 s, 11 ~3.5 s, 14 ~1.6 s after completion (2.6 s from the first word), 21 ~11 s while the camera keeps moving |
| Exit | Leaves with the scene (camera tilt/pan); world-anchored, never a screen fade | 03 L204–L252, 11 L456–L504, 21 L300–L520 |
| Audio | Titles sit in VO breath gaps (RMS dips ≥12 dB below the clip median) | 03 dip L107–L121; 08 dip L091–L126; 14 dips L102–L109, L124–L128; 21 dip L245–L268 |

## Labels (ribbons, tabs, pins)

| Property | Measurement | Evidence |
|---|---|---|
| Unfold | Centre-out in **6 f** (partial word on frame 1, full text by frame 6) | 02 L084→L090 "1835"; 18 L300→L306 "KOCHE"; 20 L240→L246 "GERMAN MISSION HOUSE" |
| Pop-scale | Small to full in 12 f | 03 L408→L420 "NEW ZEALAND" |
| Pin line | Thin line grows up from the location, then the flag pops; ~24 f | 03 L636–L660 "REKOHU" |
| Readable hold | 2–7 s; typically 4–5 s | MATIORO ~4.3 s, KOCHE ~4.5 s, NZ ~5.5 s, TOREA (13) ~7 s, 1842 ~2 s, GERMAN MISSION HOUSE ~2.3 s |
| Exit | Collapse back to centre or shrink to a point in ~12 f; or leave with its anchor | 03 L552–L576, 20 L300–L324 |
| Anchor | Name → beside the head, on the open side, parented to the character. Date → sky, top-left/top-right. Place → geography/pin. Institution → under the building. Formal portrait → lower third | 13, 14, 18; 02, 13, 16; 03, 12; 20; 23 |

## Acting

| Beat | Measurement | Evidence |
|---|---|---|
| Human blink | **6 f**: close 3, shut 1, open 2; both eyes together | 18 L443–L448 |
| Owl blink (slow, characterful) | **9 f**: close 2, shut 5, open 2; second blink 7 f | 25 L603–L611, L702–L708 |
| Cloud-eye squint | 6–9 f; the eye shape flattens to a bar | 24 L306–L315, L381–L387; 08 ~L144 |
| Eye darts | 2 f transitions, 6–12 f holds between looks | 16 L256–L292 |
| Sustained stare | Close-up held 17 s with no blink; only push and tiny drift | 14 L312–L719 (mad 0.3–1.2) |
| Tear | ~30 f: bead 8 f → detach → run 10 f → trail fade 10 f | 19 L386–L416 |
| Pose swaps | Big pose changes every ~36 f in a performance | 15 L000–L096 |
| Hand prop action | Hand enters, places the object, exits in ~36 f | 11 L120–L156 |

**Codec caution:** I-frames make one-frame diff spikes (14 L433, L683; 16 L255). Always open the frames before logging a "blink" or "cut".

## Audio (measured envelope; sound identities unverified)

- A continuous music bed runs under everything. The clip minimum is −30 to −46 dBFS against a median of ~−18 dBFS. There is no true silence except at the film head.
- VO breath gaps (≥12 dB dips): median 7 f, p90 15 f. Clips 14, 23 and 24 have 7–8 gaps per 30 s; montage passages run nearly gapless.
- Spectral-flux onsets run about 1 per second, consistent with VO-paced cutting. Onsets fall within ±4 f of visual events at about chance rate, so **the data does not prove frame-locked SFX hits**. Verify by listening before copying any "whoosh on ribbon" convention.
- Pilot rule: put titles and big reveals in VO gaps, keep VO clear (duck the music bed 6–9 dB under VO), and keep SFX/ambience/music on separate editable tracks.
