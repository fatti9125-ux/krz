"""Generate the painted plates for Moriori part 1 (v2) with SDXL-Turbo (local, CPU bf16). Resumable: skips existing files.
Usage: python3 plates.py OUT_DIR [ids...]"""
import os, sys, time, json
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import torch
from diffusers import AutoPipelineForText2Image

STYLE = "2D animated film still, gouache illustration, textured brush strokes, colored outlines"
PEOPLE = "brown-skinned Moriori people in brown flax cloaks and sealskin capes, topknots"
COLD = "cold treeless island, no palm trees, no necklaces"
W_, H_, WP = 1344, 768, 1792          # full frame / panorama width

PLATES = [
 ("p01_island", WP, "a low treeless grassy island with cliffs in the misty grey Pacific ocean, cold wind, fog banks over the water, seabirds, overcast, wide view"),
 ("p02_coast", W_, "windswept grassy coast in mist, flax bushes bending in cold wind, grey sea and cliffs, overcast"),
 ("p03_crowd", WP, f"wide view from behind of a thousand {PEOPLE} seated in rows on a grassy headland, elders standing in front facing them, overcast sky, sea"),
 ("p04_faces", W_, f"close group of worried {PEOPLE} seated in a crowd, side view, tense faces, overcast light, grassy field"),
 ("p05_ship", W_, "an 1830s two-masted sailing brig anchored in a rocky island bay, grey sky, small rowboats near the shore"),
 ("p06_ashore", W_, "hundreds of exhausted hungry Maori travellers wading ashore from rowboats onto a beach, weary, wrapped in blankets, overcast"),
 ("p07_kindness", W_, f"{PEOPLE} giving baskets of fish and food to weary travellers in a village of thatched huts, warm firelight, kindness"),
 ("p08_raid", WP, "night village of thatched huts on fire, dark silhouettes of armed men with muskets and axes walking between the huts, orange smoke, no blood"),
 ("p09_flee", W_, "villagers fleeing across dark hills at night away from a burning village, smoke and embers, silhouettes, no blood"),
 ("p10_young", W_, f"angry young {PEOPLE} gathered around a fire at night, clenched fists, intense faces, firelight on faces"),
 ("p11_stand", W_, f"a young brown-skinned Polynesian Moriori man in a brown flax cloak with topknot standing with raised fist, shouting to a seated crowd, grey sky"),
 ("p12_elder_rise", W_, f"an old Polynesian elder with white beard and topknot in a sealskin cape rising to stand among a seated crowd, calm, overcast coast"),
 ("p13_elder_close", W_, "single portrait of one old brown-skinned Polynesian Moriori elder, white beard, white topknot, sealskin cape, calm stern face, three-quarter view, misty sea"),
 ("p14_ancestors", W_, "translucent pale spirits of Polynesian ancestors, men and women in flax cloaks standing in a row in the mist on a hill, an old elder in front, moonlight"),
 ("p15_bowed", WP, f"{PEOPLE} seated in a large crowd with heads bowed, wooden clubs laid down on the grass in front of them, overcast sky, peaceful decision"),
 ("p16_empty", W_, "an empty abandoned village of thatched huts at dusk on a bleak coast, one lone figure standing, cold wind, sorrow"),
 ("p17_title", WP, "dusk on a wild coast with a large old tree with a carved human figure in its trunk in the foreground, purple and orange sky, calm sea, cliffs"),
 ("p18_storm", W_, "dark storm clouds over a headland, silhouettes of many warriors standing on the cliff, red and purple sky, ominous"),
 ("p19_scale", W_, "an old wooden balance scale on a rock by the sea, a white albatross feather on one pan and a wooden club on the other, soft light"),
 ("p20_night", W_, "moonlit cliff at night, an old man in a cloak looking at the sea, a white albatross gliding, stars, deep blue"),
 ("p22_voyage", WP, "a Polynesian double-hulled voyaging canoe with crab-claw sails crossing the open blue ocean, sailors paddling, big swells, sunny clouds"),
 ("p23_rough", W_, "a Polynesian voyaging canoe battling rough grey seas under dark storm clouds near a rocky island, spray, wind"),
 ("p24_bleak", WP, "bleak windswept island coast in rain, wind-bent trees, grey rocks, cold grey sea, low clouds"),
 ("p25_food", W_, f"{PEOPLE} fishing on a rocky shore, baskets of fish, fur seals resting on the rocks, seabirds and albatross flying, bright sea"),
 ("p26_family", W_, f"a family of {PEOPLE} standing on a grassy cliff at golden sunset seen from behind, looking out to sea, warm light"),
]


def main():
    out = sys.argv[1]; only = set(sys.argv[2:]); os.makedirs(out, exist_ok=True)
    torch.set_num_threads(4)
    p = AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo", torch_dtype=torch.bfloat16, variant="fp16")
    meta = {}
    for i, (pid, w, prompt) in enumerate(PLATES):
        if only and pid not in only: continue
        fn = os.path.join(out, pid + ".png")
        seed = 100 + i
        if os.path.exists(fn) and not only: continue
        t = time.time()
        im = p(f"{prompt}, {COLD}, {STYLE}", num_inference_steps=4, guidance_scale=0.0, width=w, height=H_, generator=torch.manual_seed(seed)).images[0]
        im.save(fn); meta[pid] = dict(prompt=f"{prompt}, {COLD}, {STYLE}", seed=seed, w=w, h=H_, model="stabilityai/sdxl-turbo", steps=4)
        print(pid, round(time.time() - t), flush=True)
    mp = os.path.join(out, "plates_meta.json"); old = json.load(open(mp)) if os.path.exists(mp) else {}
    old.update(meta); json.dump(old, open(mp, "w"), indent=1)


if __name__ == "__main__":
    main()
