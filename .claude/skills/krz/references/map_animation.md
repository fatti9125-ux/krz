# Map animation (house style, from the Aral-style test, "video 2")

Use this for every map beat: places, borders, routes, journeys, wars, and dates on a map. The painted characters and painted world still follow the Rekohu rules (see `SKILL.md`). The full evidence, with citations, is in `production/sankara/refs_study/aral/style_bible.md`. The working code is `production/sankara/tests/aral_test.py`.

## 1. Base imagery: real geography, satellite look

- Start from NASA Blue Marble, multiplied by a high-pass of Natural Earth shaded relief (`map_canvas(w, h, lon0, lat0, ppd, seed)`).
- Run `detail_pass(img, seed, strength=0.35)`. It is SDXL img2img, but only its **high-pass** is added back, so coastlines and borders never move.
- Borders come from Natural Earth 1:10m (`geo/countries-10m.json`, via `geo.country`, `geo.Proj`, `geo.all_rings`). Draw them as thin lines, not as country fills. To highlight a shared border, use `shared_border(a_iso, b_iso)`.
- Never hand-draw a coastline. If a place's position is approximate, say so in an on-screen footnote.

## 2. Camera: slow push, hard cuts between maps

- Each map shot is one `MapShot(img, proj, t0, t1, k0, k1)`, with keys `(cx, cy, zoom, rot_deg)` eased in and out.
- Push 1.05–1.25× over the shot, with 3–6° of rotation. A hero move can go up to about 1.9×.
- Cut hard between representations (continent → country → region). A map has no painted bloom.
- Change a year on the same map with a dissolve of about 10 frames between date states.
- **Hybrid rule:** going from a painted Rekohu passage into a map, or back out of one, is a register change, so a hard cut is allowed there (Rekohu rule 4). Inside a painted passage there are still no hard cuts.

## 3. Pins: a fixed micro-sequence (`pin()`)

| Step | Timing |
|---|---|
| Dot pops in | 1–2 f |
| Pulse ring expands | 0.55 s (gold; crimson when it is an alarm, such as a war or crisis) |
| Leader line draws | about 3 f, diagonal, then a 60 px horizontal tail |
| Label fades in | 3–5 f |

- Pins are fixed to lon/lat (`ms.scr(lon, lat, t)`), so they ride the push.
- Labels are **billboards**: they keep a fixed screen size and offset, and they never scale or rotate with the map.
- Stagger the pins in VO order, at least about 0.4 s apart.
- Dot `#E0B771` with a dark 2 px ring; leader `#E8A84A`.

## 4. Type (`text_rgba`)

Inter Bold, white or cream `#F8EDC8`, with a soft drop shadow and **no outline**. Sizes are cap heights at 1080p:

| Use | Size |
|---|---|
| Year stamp | 50–71 px cream, condensed (`squash`) |
| Title | ~50 px |
| Emphasised name | ~45 px |
| Place label | 24–34 px |
| Subtitle | 20–28 px |
| Country name | ~21 px, tracked 0.5 em |
| Footnote / source | 11–14 px |

People and dates in a map shot may still get a magenta Rekohu swallowtail tab, so a name reads the same in both registers. Geography uses the map type above, not tabs.

## 5. Routes and vehicles

- Draw dashes in **screen pixels** (`dashes()`), so they stay constant at any zoom.
  - Land route: cream `#FDE5BB`, 18 px dash, 12 px gap, 5 px wide.
  - Sea wake or flight: pale cyan `#B7E8E1`, 12/8 px dashes, 3–4 px wide.
- A route grows **only behind the vehicle**: `route_partial(ms, t, ll, q)`, with the head at the vehicle. Curve long hops with `arc_ll(a, b, bend)`.
- Vehicle icons keep a fixed screen size (about 300 px at 1080p, or smaller to keep the destination readable), **never rotate**, and have a 2–4 px light keyline.
- **Hybrid rule:** draw icons and people inside map shots in the painted cel style of video 1 (`cast.paint`, `props.t2i`), with dark-brown contours, one hard shadow plane and a rim light. Keep Aral's light keyline, fixed screen size and no rotation. The Aral test's photographic plates and photo cutouts are **not** the house style.
- Remove any real-world insignia from vehicles; `deinsignia()` shows how.

## 6. People on a map

- A person stands on the map as a cel cutout from `cast.paint`, with a contact shadow (`contact_shadow`) and a light keyline of about 3 px.
- Legs stay planted; only the head and eyes act (`acting.Puppet` neck warp, blinks, eye darts).
- Use at most two figures per map shot, with their name tab or label clear of faces and hands.

## 7. Checklist for a map shot

- [ ] Geography comes from data, and anything approximate is footnoted on screen.
- [ ] The push stays within 1.05–1.25× (or a single hero move) and the rotation within 6°.
- [ ] Each pin follows the micro-sequence; labels stay fixed-size, with at least 4 s of readable hold.
- [ ] Routes grow behind the vehicle, and dashes are in screen px.
- [ ] Icons and people are painted cel art with a keyline; none rotate.
- [ ] No label is clipped at the frame edge at the end of the push. Check the last frame.
