"""Paints art.py with FLUX.2-klein-4B (Apache-2.0) on CPU. encode -> embeds on disk, paint -> raw PNGs. Only missing items are made."""
import os, sys, time, torch
if os.environ.get('KRZ_ARTDIR'): sys.path.insert(0,os.environ['KRZ_ARTDIR'])   # another film's art.py
from art import A
R=os.environ.get('KRZ_RAW',os.path.join(os.path.dirname(os.path.abspath(__file__)),'art')); M=os.environ.get('KRZ_MODEL','/root/models/klein'); os.makedirs(R,exist_ok=True)
from diffusers import Flux2KleinPipeline as P
D=torch.bfloat16; ids=sys.argv[2:] or list(A)
if sys.argv[1]=='encode':
    p=P.from_pretrained(M,transformer=None,vae=None,torch_dtype=D)
    with torch.no_grad():
        for k in [k for k in ids if not os.path.exists(f'{R}/{k}.pt')]: torch.save(p.encode_prompt(A[k][2],device='cpu')[0],f'{R}/{k}.pt'); print(k,flush=True)
else:
    from PIL import Image
    p=P.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=D); p.set_progress_bar_config(disable=True)
    for k in ids:
        o=f'{R}/{k}.png'
        if os.path.exists(o): continue
        w,h,_,ref,seed=A[k]; t=time.time(); im=Image.open(f'{R}/{ref}.png').convert('RGB') if ref else None
        x=p(image=im,prompt_embeds=torch.load(f'{R}/{k}.pt'),width=w,height=h,num_inference_steps=4,guidance_scale=1.0,generator=torch.Generator().manual_seed(seed)).images[0]
        x.save(o); print(k,round(time.time()-t),'s',flush=True)
