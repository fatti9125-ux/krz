"""Sound: every effect of the film on one stereo bus, dipped under the voice, then the original voiceover on top.
mix.py VO.wav OUT_mix.wav OUT_sfx.wav"""
import sys,os,wave,zlib,numpy as np,show
show.STUB=True
import full
from sfx import S
R=48000;f=lambda n:n/24.
OPEN=[('murmur',0.,.42,-.2),('steps',.6,.35,.3),('wind',3.6,.4),('swish',7.4,.5),('squeak',7.5,.35),('thud',8.35,.55),('heart',11.3,.5),('prowl',12.6,.5),('prowl',14.8,.6),('wind',16.8,.3),('prowl',19.3,.8),('prowl',21.0,.5),('swish',23.1,.3),
 ('whisper',26.2,.6),('boom',28.0,.55),('heart',28.9,.5),('wind',30.9,.45),('prowl',31.6,.6),('wind',32.6,.4),('flame',35.9,.6)]
OPEN+=[('snuff',f(884+k*4),.32,((k*7)%10-5)/9) for k in range(10)]
OPEN+=[('bell',f(945)+.3125+1.25*k,g) for k,g in enumerate((1.7,1.5,1.0))]+[('bell',f(945)+.9375+1.25*k,g) for k,g in enumerate((.95,.7))]
OPEN+=[('march',41.6,.55),('march',43.4,.5),('clang',43.2,.5,-.3),('shout',43.8,.4),('swish',f(1079),.55,-.5),('swish',f(1088),.5,.5),('crack',f(1101),.5,.4),('crack',f(1112),.5,-.4),('swish',f(1105),.5,-.4),('swish',f(1115),.45,.5),('crack',f(1128),.4,.3),('snarl',47.3,.8,-.3),('bark',48.0,.7,.3),('snarl',48.6,.75),('runcrowd',48.6,.4),
 ('gallop',49.0,.95),('shout',49.6,.45,-.4),('clang',50.1,.5,.5),('snarl',51.1,.5),('clang',51.6,.4,-.5),('gallop',51.4,.8),('wind',53.8,.55),('bellfar',57.2,.5),('whoosh',58.7,.55),('click',f(1449),.6)]+[('thud',f(t),.55,(i%3-1)*.4) for i,t in enumerate((1312,1326,1340,1354,1370))]+[('pop',f(1450+i*4),.28,.4) for i in range(8)]+[('ping',60.6,.4)]
OPEN+=[('howlfar',.9,.55,-.4),('howlfar',5.2,.45,.5),('howls',10.9,.62),('growl',12.2,.5),('snarl',13.0,.4,.3),('howl',15.2,.55,-.3),('howl',20.6,.62,.2),('howls',31.0,.6),('howlfar',34.0,.45,-.5),('howl',55.2,.4,.3)]
def cues():
    L=list(OPEN)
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
