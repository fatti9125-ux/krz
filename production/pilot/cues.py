"""Timeline for the pilot: VO placement, estimated word times, and every visual event derived from them.
Edit VO_START (or swap in recorded VO + its durations) and re-run render.py; all events follow."""
import json, os, wave, re

FPS = 24
DUR = 54.3
VO_START = {"V1": 3.4, "V2": 9.4, "V3": 12.2, "V4": 16.4, "V5": 24.0, "V6": 31.1, "V7": 36.6, "V8": 40.8, "V9": 46.8}


def vo_lines(vo_dir):
    lines = json.load(open(os.path.join(os.path.dirname(__file__), "script.json")))["lines"]
    out = []
    for l in lines:
        p = os.path.join(vo_dir, l["id"] + ".wav")
        w = wave.open(p); d = w.getnframes() / w.getframerate(); w.close()
        st = VO_START[l["id"]]
        words = re.findall(r"[\w'\-]+[,.]?", l["text"]); weights = [len(x.strip(",.")) + 2 + (4 if x.endswith((",", ".")) else 0) for x in words]
        tot = sum(weights); t = st + 0.12; wt = []
        for wd, wg in zip(words, weights):
            dur = (d - 0.25) * wg / tot; wt.append({"word": wd.strip(",."), "in_s": round(t, 3), "out_s": round(t + dur, 3)}); t += dur
        out.append({"id": l["id"], "text": l["text"], "in_s": st, "out_s": round(st + d, 3), "words_estimated": wt})
    return out


def word_time(lines, lid, word, which=0):
    for l in lines:
        if l["id"] == lid:
            hits = [w for w in l["words_estimated"] if w["word"].lower() == word.lower()]
            return hits[which]["in_s"]
    raise KeyError(word)


def build(vo_dir):
    L = vo_lines(vo_dir); wt = lambda *a: word_time(L, *a)
    ev = {
        # P01 coast
        "title_first_mark": 1.0, "tilt_start": 3.6, "truck_start": 4.6,
        "tab_1846": round(wt("V3", "eighteen") + 1 / FPS, 3),
        "wipe_start": 15.0, "wipe_end": 16.6,
        # P02 map (same paper as montage)
        "map_sea_bloom": [15.3, 16.6], "island_reveal": [16.3, 17.1],
        "pin_grow": [round(wt("V4", "island"), 3), round(wt("V4", "island") + 0.6, 3)],
        "flag_lantern_isle": round(wt("V4", "island") + 0.6, 3),
        "mainland_bloom": [round(wt("V4", "mainland") - 0.2, 3), round(wt("V4", "mainland") + 0.6, 3)],
        "route_draw": [round(wt("V4", "old"), 3), round(wt("V4", "road") + 0.5, 3)],
        "ribbon_whaling_road": round(wt("V4", "whaling"), 3),
        "vessel_move": [17.6, 24.0],
        # P03 montage
        "pan_to_montage": [22.6, 25.8],
        "tower_bloom": [24.0, 25.6], "lantern_ignite": round(wt("V5", "lantern"), 3),
        "ship_bloom": [round(wt("V5", "ships") - 0.6, 3), round(wt("V5", "ships") + 0.6, 3)],
        "storm_erupt": [round(VO_START["V6"] - 0.4, 3), round(VO_START["V6"] + 1.2, 3)],
        "watcher_eyes_open": round(wt("V6", "one"), 3), "watcher_blink": round(wt("V6", "leave") + 0.35, 3),
        "cut_portrait": round(VO_START["V7"] - 0.8, 3),
        # P04 portrait
        "ribbon_elder_maren": round(wt("V7", "Elder") + 1 / FPS, 3), "ribbon_collapse": round(wt("V7", "Elder") + 4.6, 3),
        "blink_1": round(VO_START["V7"] + 1.6, 3), "gaze_to_camera": round(wt("V8", "never"), 3), "gaze_back": round(wt("V8", "taken") + 0.6, 3), "blink_2": round(VO_START["V8"] - 0.4, 3),
        # P05 dissolve + finale
        "dissolve": [round(VO_START["V8"] + 3.9, 3), round(VO_START["V8"] + 7.7, 3)], "beam_period_s": 6.0,
        "heron_blink_1": round(VO_START["V9"] + 3.7, 3), "heron_blink_2": round(VO_START["V9"] + 6.0, 3),
        "fade_out": [DUR - 0.6, DUR],
    }
    cues = {"fps": FPS, "duration_s": DUR, "frames": int(DUR * FPS), "resolution": [1920, 1080], "vo": L, "events": ev,
            "notes": "Word times are estimated (character-weighted) from scratch-VO line durations; replace with forced alignment of the recorded VO."}
    return cues


if __name__ == "__main__":
    import sys
    c = build(sys.argv[1]); json.dump(c, open(os.path.join(os.path.dirname(__file__), "..", "cues.json"), "w"), indent=1)
    print(json.dumps(c["events"], indent=0))
