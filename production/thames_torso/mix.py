"""Sound: every effect of the film on one stereo bus, dipped under the voice, then the original voiceover on top.
mix.py VO.wav OUT_mix.wav OUT_sfx.wav"""
import sys,os,wave,zlib,numpy as np
import scenes as full,show
show.STUB=True
from sfx import S
R=48000
def cues():
    L=[]
    for i,s in enumerate(full.SC):
        L+=[tuple(c) for c in s.sfx];s.items();L+=[tuple(c) for c in s.auto];s.I=None
        if i: L.append(('whoosh',max(0,s.t-.12),.17,(-.35 if i%2 else .35)))
    return [c for c in L if c[2]>0 and c[1]>=0]
def main(vo,out,stem):
    w=wave.open(vo);v=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    if w.getnchannels()==2: v=v.reshape(-1,2).mean(1)
    assert w.getframerate()==R;n=int(full.TEND*R);v=np.pad(v[:n],(0,max(0,n-len(v))));b=np.zeros((n,2),np.float32);C=sorted(cues(),key=lambda c:c[1]);cache={}
    for j,(k,t,g,*p) in enumerate(C):
        sd=zlib.crc32(k.encode())%97+j%3
        if (k,sd) not in cache:
            x=np.asarray(S[k](sd),np.float32);m=np.sqrt((x**2).mean()+1e-9);pk=np.abs(x).max()+1e-6;cache[k,sd]=x*min(.42/pk,.13/m)
        x=cache[k,sd]
        if k in('fire','wind','murmur','runcrowd','rumble','water','cheer'): x=x[:R*7].copy();q=min(len(x)//3,R);x[-q:]*=np.linspace(1,0,q)
        a=int(t*R);x=x[:n-a];pan=p[0] if p else ((j*37)%11-5)/16;b[a:a+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.414;b[a:a+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
    h=R//100;e=np.sqrt(np.convolve(v[:n//h*h].reshape(-1,h).__pow__(2).mean(1),np.ones(9)/9,'same'));act=np.clip(e/.05,0,1);k=np.exp(-np.arange(60)/14.);act=np.minimum(1,np.convolve(act,k/k.sum()*1.25)[:len(act)]);d=np.interp(np.arange(n)/h,np.arange(len(act)),1-.40*act).astype(np.float32)
    rv=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13/rv;b*=d[:,None]*1.30;b[-int(1.2*R):]*=np.linspace(1,0,int(1.2*R))[:,None]
    def save(p,x): x=np.tanh(x*1.0) if np.abs(x).max()>.98 else x;o=wave.open(p,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(R);o.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());o.close()
    save(stem,b);save(out,b+v[:,None]);print(len(C),'cues; sfx rms dB',20*np.log10(np.sqrt((b**2).mean())),'voice',20*np.log10(np.sqrt((v**2).mean())))
if __name__=='__main__': main(*sys.argv[1:])
