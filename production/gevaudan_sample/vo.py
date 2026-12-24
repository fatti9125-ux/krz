"""Synthetic narration (Kokoro-82M, Apache-2.0) from original text, laid on the 24 fps timeline -> vo.wav + lines.json"""
import json,os,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
O=os.path.dirname(os.path.abspath(__file__)); M=os.environ.get('KRZ_VOICE','/root/models')
# (text, pause after in s)
L=[("The Beast of Gévaudan.",1.6),
("King Louis the Fifteenth is having a lovely year.",.35),("Then he reads the news.",.6),
("Something in the hills is hunting shepherds. And nobody can stop it.",.8),
("His captain has failed. So the king sends his own hunters.",.7),
("They get rain, then snow, and jagged black rocks.",.7),
("They trample the wheat, and they beat every bush.",.45),
("They never find the wolf. The wolf finds them.",1.1),
("So in June, 1765, comes François Antoine, the king's own gun bearer.",.5),
("He is seventy, and he does not smile. But he does bring fireworks.",2.7),
("Out in the fields, the killing goes on.",.5),
("Then word comes from an old abbey.",.45),
("Forty guns surround the forest.",.9),
("Antoine waits. Only the leaves are moving.",.9),
("One musket. One ball. One chance.",.8)]
k=Kokoro(f'{M}/kokoro.onnx',f'{M}/voices.bin'); v=os.environ.get('VOICE','am_michael'); sp=float(os.environ.get('SPEED','1.0'))
XV=k.tokenizer.phonemize('Xavier','en-us').strip()
t=1.0;out=[];J=[]
for s,p in L:
    ph=k.tokenizer.phonemize(s.replace('Gévaudan','Xavier'),'en-us').replace(XV,'ʒˌeɪvoʊdˈɑːn')   # French name spelled in phonemes
    a,sr=k.create(ph,voice=v,speed=sp,is_phonemes=True)
    a=np.trim_zeros(np.where(np.abs(a)<.003,0,a)); J.append(dict(text=s,start=round(t,3),end=round(t+len(a)/sr,3))); out.append((t,a)); t+=len(a)/sr+p
n=int((t+1)*sr);w=np.zeros(n,np.float32)
for s,a in out: i=int(s*sr);w[i:i+len(a)]+=a
sf.write(f'{O}/vo/vo.wav',w*.9/np.abs(w).max(),sr); json.dump(J,open(f'{O}/vo/lines.json','w'),indent=1,ensure_ascii=False); print('end',round(t,2))
for j in J: print(j['start'],j['end'],j['text'])
