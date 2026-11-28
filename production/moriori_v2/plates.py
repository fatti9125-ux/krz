"""Generate the painted plates for Moriori part 1 (v2) with SDXL-Turbo (local, CPU bf16). Resumable: skips existing files.
Usage: python3 plates.py OUT_DIR [ids...]"""
import os, sys, time, json
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import torch
from diffusers import AutoPipelineForText2Image

STYLE = "2D animated film still, gouache illustration, textured brush strokes, colored outlines"
PEOPLE = "brown-skinned Moriori people in brown flax cloaks and sealskin capes, topknots"
NEG = "palm trees, tropical plants, necklace, lei, flowers, robe, monk, duplicate, two heads, extra arms, text, photo, 3d render"
NEG2 = NEG + ", palm tree, coconut, banana leaves, twins, two people"   # used for plates with an explicit seed
W_, H_, WP, WC = 1344, 768, 1792, 1152   # full frame / panorama / close single-subject width

PLATES = [
 ("p01_island", WP, "a low treeless island with dark cliffs and tussock grass in a misty grey ocean, cold wind, fog banks, seabirds, wide view"),
 ("p02_coast", W_, "windswept grassy coast in mist, flax bushes bending in cold wind, grey sea and cliffs, overcast"),
 ("p03_crowd", WP, "wide view from behind of a huge crowd of brown-skinned Polynesian men seated in rows on treeless tussock grassland above the sea, fur capes, topknot buns, elders standing in front, overcast"),
 ("p04_faces", W_, "worried brown-skinned Polynesian men seated close together in a crowd, side view, fur capes over bare shoulders, topknot buns, tense faces, overcast, tussock grass"),
 ("p05_ship", W_, "an 1830s two-masted sailing brig anchored in a rocky island bay, grey sky, small rowboats near the shore"),
 ("p06_ashore", W_, "hundreds of exhausted hungry Maori travellers wading ashore from rowboats onto a beach, weary, wrapped in blankets, overcast"),
 ("p07_kindness", W_, "brown-skinned Polynesian villagers in fur capes giving baskets of fish to weary travellers beside low bark huts on a cold grey southern ocean coast, tussock grass, firelight", 202),
 ("p08_raid", WP, "night village of thatched huts on fire, dark silhouettes of armed men with muskets and axes walking between the huts, orange smoke, no blood"),
 ("p09_flee", W_, "villagers fleeing across dark hills at night away from a burning village, smoke and embers, silhouettes, no blood"),
 ("p10_young", W_, "angry young brown-skinned Polynesian men with topknot buns and fur capes gathered around a campfire at night on a treeless coast, clenched fists, firelight on faces"),
 ("p11_stand", 1024, "medium shot of one young brown-skinned Polynesian man with a topknot bun and fur cape, raising one fist and shouting, a seated crowd behind, grey sky, tussock grassland", 201),
 ("p12_elder_rise", WC, "one old white-bearded Polynesian elder in a fur cape standing up alone in the middle of a seated crowd of men, calm raised hand, overcast treeless coast", 202),
 ("p13_elder_close", WC, "portrait of a single old brown-skinned Polynesian man, long white beard, white topknot, fur cape, calm stern face, misty grey sea behind him", 202),
 ("p14_ancestors", W_, "translucent pale spirits of Polynesian ancestors in fur capes standing in a row in the mist on a treeless hill, an old white-bearded elder in front, moonlight"),
 ("p15_bowed", WP, "a large crowd of brown-skinned Polynesian men in fur capes seated on treeless tussock grassland with heads bowed, wooden clubs laid down on the grass in front of them, overcast"),
 ("p16_empty", W_, "an empty abandoned village of low bark huts at dusk on a bleak cold grey southern ocean coast, tussock grass, one lone figure standing, sorrow", 201),
 ("p17_title", WP, "dusk on a wild treeless coast, a large gnarled old tree with a human figure carved into its trunk in the foreground, purple and orange sky, calm sea, cliffs"),
 ("p18_storm", W_, "dark storm clouds over a treeless headland, silhouettes of many warriors with muskets standing on the cliff edge, red and purple sky, ominous"),
 ("p19_scale", W_, "an old wooden balance scale standing on a flat rock by a grey sea, a single white feather on the left pan and a carved wooden club on the right pan, soft light"),
 ("p20_night", W_, "moonlit cliff at night, an old man in a cloak looking at the sea, a white albatross gliding, stars, deep blue"),
 ("p22_voyage", WP, "a Polynesian double-hulled voyaging canoe with crab-claw sails crossing the open blue ocean, sailors paddling, big swells, sunny clouds"),
 ("p23_rough", W_, "a Polynesian voyaging canoe battling rough grey seas under dark storm clouds near a rocky island, spray, wind"),
 ("p24_bleak", WP, "bleak windswept island coast in rain, wind-bent trees, grey rocks, cold grey sea, low clouds"),
 ("p25_food", W_, "brown-skinned Polynesian people in fur capes fishing on grey rocks of a cold southern ocean shore, baskets of fish, fur seals on the rocks, albatross flying, tussock grass", 201),
 ("p26_family", W_, "a Polynesian family seen from behind standing on a grassy treeless cliff at golden sunset, father, mother and two children in fur capes and flax kilts, looking out to sea"),
]


def main():
    out = sys.argv[1]; only = set(sys.argv[2:]); os.makedirs(out, exist_ok=True)
    torch.set_num_threads(4)
    p = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.bfloat16, variant="fp16")
    meta = {}
    for i, entry in enumerate(PLATES):
        pid, w, prompt = entry[:3]; neg = NEG2 if len(entry) > 3 else NEG
        if only and pid not in only: continue
        fn = os.path.join(out, pid + ".png")
        seed = entry[3] if len(entry) > 3 else 100 + i
        if os.path.exists(fn) and not only: continue
        t = time.time()
        im = p(f"{prompt}, {STYLE}", negative_prompt=neg, num_inference_steps=4, guidance_scale=1.5, width=w, height=H_, generator=torch.manual_seed(seed)).images[0]
        im.save(fn); meta[pid] = dict(prompt=f"{prompt}, {STYLE}", negative=neg, cfg=1.5, seed=seed, w=w, h=H_, model="stabilityai/sdxl-turbo", steps=4)
        print(pid, round(time.time() - t), flush=True)
    mp = os.path.join(out, "plates_meta.json"); old = json.load(open(mp)) if os.path.exists(mp) else {}
    old.update(meta); json.dump(old, open(mp, "w"), indent=1)


if __name__ == "__main__":
    main()
