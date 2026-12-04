# Sankara × two reference styles: study + tests

Each style is studied **separately**. The two style bibles are never mixed.

| | Rekohu (painted world) | Aral (map scenes) |
|---|---|---|
| Frame-level beat ledger | `rekohu/scene_progression.csv` (188 rows, 3 analyst batches) | `aral/scene_progression.csv` (67 rows) |
| Style bible (observed vs inferred, clip/time citations) | `rekohu/style_bible.md` (raw notes: `notes_A/B/C.md`) | `aral/style_bible.md` |
| Character research | `rekohu/character_research.csv` | `aral/character_animal_research.csv` |
| Storyboard + build plan for the test | `rekohu/storyboard_and_build_plan.csv` | `aral/storyboard_and_build_plan.csv` |
| Test script | `../tests/rekohu_test.py` (141.6–167.6 s of the VO) | `../tests/aral_test.py` (222.8–249.0 s of the VO) |
| Rendered test (not in git) | `production/output/tests/Sankara_test_Rekohu_style.mp4` | `production/output/tests/Sankara_test_Aral_style.mp4` |

Evidence frames (`*/evidence/`, `aral/stills/`) are kept locally only, because they are about 200 MB.

## What is actually editable

- **Both tests are code, not flattened art.**
  - Timing comes from VO word times (`C("word", t)`).
  - Each layer is its own sprite or label, with its position, intro, duration and parallax set in one line.
  - Camera paths are key lists (`make_cam()` and `MapShot` keys).
  - Tab, pin and label text and colours are literal strings.
- **Generated images are cached PNGs** in `~/.cache/krz_paint`:
  - the painted figures and props;
  - the photo plates;
  - the photo cutouts.

  You can swap any of them by changing its prompt or seed, or by pointing the sprite at your own PNG.
- **Map geography is data:**
  - Natural Earth 1:10m borders (`geo/countries-10m.json`);
  - NASA Blue Marble with Natural Earth shaded relief.

  An SDXL high-pass texture pass adds fine detail without moving any coastline or border.
- **Not editable:** a painted figure's pose inside its PNG. Acting is limited to head and neck warp, breathing, swapping whole drawings, and keyed head turns.

## Research sources (Wikimedia Commons, checked licences)

- **Sankara photos:**
  - [CIA photo, 1984-09-06](https://commons.wikimedia.org/wiki/File:CIA_photo_of_Thomas_Sankara.png) (public domain)
  - [CIA photo, 1986-08](https://commons.wikimedia.org/wiki/File:Photo_of_Thomas_Sankara_by_CIA.png) (public domain)
  - [Harlem, 1984](https://commons.wikimedia.org/wiki/File:Thomas_Sankara_in_Harlem_(1984).png) (Militant / Ernest Harsch, public domain)
  - [The Militant, 1987](https://commons.wikimedia.org/wiki/File:Thomas_Sankara_in_the_Militant,_1987.jpg) (public domain)
- **Compaoré photos (all from his presidency):**
  - [1997 India state visit](https://commons.wikimedia.org/wiki/File:The_President_of_Burkina_Faso,_HE_Mr_Blaise_Compaore_and_his_Madame_Chantal_Compaore_calling_on_the_President_of_India,_Shri_K_R_Narayanan_at_the_North_Drawing_Room_of_Rashtrapati_Bhavan_in_New_Delhi_on_Nov_11,_1997.jpg) (GODL-India)
  - [ITU Council 2008](https://commons.wikimedia.org/wiki/File:ITU_Council_2008_-_Flickr_-_itupictures.jpg) (CC BY 2.0)
  - [VOA illustration, 2023](https://commons.wikimedia.org/wiki/File:Blaise_Compaore_illustration.png) (public domain)
- **Facts** come from Wikipedia ([Thomas Sankara](https://en.wikipedia.org/wiki/Thomas_Sankara)):
  - parents Joseph Sankara (a gendarme) and Marguerite Kinda;
  - officer training at Antsirabe, Madagascar, from 1970, where he saw the 1971–72 uprisings;
  - the 1974 border war with Mali over the Agacher Strip.

## Design corrections from the research

- **Sankara.** The earlier design was too heavy. He is now:
  - very slim, with a long narrow face and high cheekbones;
  - drawn with a thin pencil moustache (`stache=0.45`).
- **Compaoré.** The earlier design had a moustache. He is now:
  - clean-shaven;
  - drawn with a round, full face and a broader build.
- **Father.** He is now in a khaki gendarme uniform. His face is my own design, because no portrait exists.
- **Already-delivered 5-minute cut.** It still uses the old designs. Repainting it means a re-render, because the cache keys changed.

## Gaps (reported, not faked)

- **Compaoré in the 1970s–80s.** Commons has no photo of him from this period, so the 1970s cutouts are illustrative.
- **Colours.** The black-and-white photos can't confirm Sankara's beret or tracksuit colours. Red beret and red tracksuit are kept as conventions.
- **Missing portraits.**
  - There are no childhood or cadet photos of Sankara.
  - There are no portraits of either parent.
  - The child, cadet and parent designs are therefore interpretive.
- **Morocco meeting.** The English Wikipedia extract does not mention it; that claim rests only on the VO script. The test names only the country: no city, no year.
- **Agacher pin.** Its position is approximate: on the northern Mali–Burkina border near the Béli river. The on-screen footnote says so.
- **Rate limits.** Wikipedia and Commons rate-limited some requests (HTTP 429). Two Commons files could not be downloaded and were dropped.
- **Audio.** In both reference packs, audio was measured only as envelope and onsets. Nothing was listened to, so sound identity is unverified.

## Finding to act on

The Rekohu reference **never hard-cuts inside a passage.** Each passage is one large painting that the camera crosses with eased pans. Places change through blooms, foreground wipes and dissolves, and metaphors grow out of objects already on screen.

The delivered 5-minute cut is made of about 41 separate shots joined by transitions. The Rekohu test shows the reference grammar applied to the same VO.
