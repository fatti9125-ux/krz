"""Painted plate generator (local Stable Diffusion 1.5 DreamShaper-8 + LCM-LoRA, CPU). Original images; no artist names in prompts.
Usage (module): G = Gen(); G.image(prompt, w, h, seed, steps) -> PIL.Image"""
import os, torch
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from diffusers import StableDiffusionPipeline, StableDiffusionImg2ImgPipeline, LCMScheduler

STYLE = ("2D animated documentary illustration, hand painted gouache, visible textured brush strokes, bold saturated colors, "
         "warm ochre and turquoise palette, crisp colored outlines on characters, expressive stylized characters with clear anatomy, "
         "cel shaded figures, painterly background, cinematic composition")
NEG = ("photo, photorealistic, realistic skin, 3d render, cgi, octane, blurry, deformed, bad anatomy, extra limbs, extra fingers, "
       "text, letters, watermark, signature, frame, border, white background, paper, blank space, nsfw")


class Gen:
    def __init__(self):
        torch.set_num_threads(4)
        p = StableDiffusionPipeline.from_pretrained("Lykon/dreamshaper-8", torch_dtype=torch.float32, safety_checker=None, requires_safety_checker=False)
        p.scheduler = LCMScheduler.from_config(p.scheduler.config); p.load_lora_weights("latent-consistency/lcm-lora-sdv1-5"); p.fuse_lora()
        self.p = p; self.i2i = StableDiffusionImg2ImgPipeline(**p.components)

    def image(self, prompt, w=1024, h=576, seed=1, steps=7, style=True, cfg=1.6):
        pr = f"{prompt}, {STYLE}" if style else prompt
        return self.p(pr, negative_prompt=NEG, num_inference_steps=steps, guidance_scale=cfg, width=w, height=h, generator=torch.manual_seed(seed)).images[0]

    def refine(self, img, prompt, strength=0.35, seed=1, steps=6, cfg=1.6):
        return self.i2i(f"{prompt}, {STYLE}", image=img, negative_prompt=NEG, strength=strength, num_inference_steps=steps,
                        guidance_scale=cfg, generator=torch.manual_seed(seed)).images[0]
