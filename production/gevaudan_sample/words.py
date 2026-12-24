"""Word times of the narration -> words.json (drives reveal starts)."""
import os,json,sys,soundfile as sf,numpy as np
os.environ['HF_HUB_DISABLE_XET']='1'
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
O=os.path.dirname(os.path.abspath(__file__)); a,sr=sf.read(f'{O}/vo/vo.wav'); a=resample_poly(a,2,3).astype(np.float32) if sr==24000 else a
W=[]
for s in WhisperModel('small.en',compute_type='int8',cpu_threads=2).transcribe(a,word_timestamps=True)[0]:
    W+=[[round(w.start,2),round(w.end,2),w.word.strip()] for w in s.words]
json.dump(W,open(f'{O}/vo/words.json','w')); print(' '.join(f'{w[2]}@{round(w[0]*24)}' for w in W))
