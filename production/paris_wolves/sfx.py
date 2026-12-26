"""Sound effects. Every voice, crowd, dog, wolf, sheep and horse is a public-domain recording from sfx/ (see sfx/SOURCES.md); objects, bells and weather are generated here.
S['name'](seed) -> mono float array at 48 kHz, peak about 1."""
import numpy as np,os,functools,subprocess
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
R=48000;N=lambda d:int(round(d*R));D=os.path.dirname(os.path.abspath(__file__))
t_=lambda d:np.arange(N(d))/R
def nz(d,g): return g.standard_normal(N(d))
def bp(x,a,b,o=2): return sosfilt(butter(o,[max(a,15)/(R/2),min(b,R*.49)/(R/2)],'band',output='sos'),x)
def lp(x,b,o=2): return sosfilt(butter(o,b/(R/2),output='sos'),x)
def hp(x,b,o=2): return sosfilt(butter(o,b/(R/2),'high',output='sos'),x)
def nrm(x,p=.95): return x*p/max(np.abs(x).max(),1e-9)
def ad(d,a,k): t=t_(d);return np.minimum(1,t/a)*np.exp(-np.maximum(t-a,0)*k)
def mix(d,*L):
    o=np.zeros(N(d))
    for at,x,g in L:
        i=max(0,N(at));n=min(len(x),len(o)-i)
        if n>0: o[i:i+n]+=x[:n]*g
    return o
def room(x,d=1.2,w=.25,seed=1,dark=3500):
    g=np.random.default_rng(seed);h=lp(nz(d,g)*np.exp(-t_(d)*6/d),dark);h/=np.sqrt((h**2).sum());y=np.r_[x,np.zeros(len(h)-1)];return y+w*fftconvolve(x,h)[:len(y)] if len(x) else x
def slow(n,g,hz): k=max(int(n/R*hz)+3,4);return np.interp(np.arange(n)/n*(k-1),range(k),g.random(k))
S={}
def sfx(f): S[f.__name__]=lambda seed=0:nrm(f(np.random.default_rng(1000+seed)));return f
@functools.lru_cache(None)
def rec(n):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{D}/sfx/{n}.ogg','-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float);return hp(x,90)
def cut(n,a,d,fi=.03,fo=.2,rate=1.):
    """Piece of a recording from second a, d seconds long, optionally played faster or slower."""
    x=rec(n)[N(a):N(a+d*rate)];x=x if rate==1. else np.interp(np.arange(int(len(x)/rate))*rate,np.arange(len(x)),x);return fade(x.copy(),fi,min(fo,len(x)/R*.4))
# --- bell: partials of a real minor-third church bell (hum, prime, tierce, quint, nominal ...), each split into a slow beating pair
def _bell(f0,d,g,bright=1.):
    t=t_(d);x=0
    for r,a,k in((.5,.55,.35),(1,.75,.55),(1.19,.85,.8),(1.5,.35,1.2),(2,1.,1.1),(2.52,.45,1.9),(2.99,.55,2.2),(4.02,.45,3.),(5.35,.3,4.2),(6.8,.22,5.6),(8.4,.15,7.5)):
        for s in(-1,1): x=x+.5*a*(bright if r>2.2 else 1)*np.sin(2*np.pi*f0*r*(1+s*.0011*g.uniform(.6,1.4))*t+g.random()*6)*np.exp(-k*t*3.2/d*1.4)
    return x*np.minimum(1,t/.004)+bp(nz(d,g),900,5000)*np.exp(-t*70)*.9+np.sin(2*np.pi*95*t)*np.exp(-t*18)*.8
@sfx
def bell(g): return room(_bell(196,5.5,g),2.,.35)
@sfx
def bellfar(g): return lp(room(_bell(262,4.5,g,.5),2.5,.8),1600)
@sfx
def handbell(g): return _bell(1250,1.6,g)
@sfx
def howl(g):
    """One clean falling howl; the recording's low moaning opening is never used."""
    a,d=((3.35,3.6),(8.45,3.9),(20.4,5.4))[int(g.integers(3))];return room(hp(cut('Wolf_howls',a,d,.10,.9,float(g.uniform(1.16,1.28))),330),1.8,.30)
@sfx
def howlfar(g): return lp(room(S['howl'](int(g.integers(60))),2.6,.75,2,2200),1900)
@sfx
def howls(g):
    """A pack answering one another."""
    P=((3.35,3.6),(8.45,3.9),(20.4,5.4));L=[]
    for i,o in enumerate((0,.7,1.5,2.2,3.0)): a,d=P[(i+int(g.integers(3)))%3];L.append((o+g.uniform(0,.2),hp(cut('Wolf_howls',a,d,.12,.9,float(g.uniform(1.05,1.42))),330),(1,.7,.8,.55,.6)[i]))
    return room(mix(8.2,*L),2.2,.40)
@sfx
def rally(g): return S['howls'](int(g.integers(60)))
@sfx
def sheep(g): x=rec('Sheep_bleating');return fade(x[:N(3.6)] if g.random()<.5 else x[N(3.8):],.02,.4)
def fade(x,a,b): x=x.copy();n,m=N(a),N(b);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
@sfx
def growl(g): return cut('angry_dog',float(g.choice([0.,2.2,3.6])),2.2,.08,.5)
@sfx
def snarl(g): return cut('dog_snarl',.05,.65,.02,.25,float(g.uniform(.72,.86)))
@sfx
def bark(g): return cut('dog_snarl',.05,.5,.01,.2,float(g.uniform(.9,1.05)))
@sfx
def dogs(g): return cut('barking',0,4.,.05,.8)
# --- feet
@sfx
def snowstep(g): d=.26;x=bp(nz(d,g),350,3800)*(slow(N(d),g,160)**3)*ad(d,.03,11);return x+.35*lp(nz(d,g),200)*ad(d,.01,30)
@sfx
def paw(g): d=.16;return lp(nz(d,g),260)*ad(d,.004,34)*2.2+.22*bp(nz(d,g),900,4000)*ad(d,.006,45)
def _run(g,d,cyc,beats,sn,v=.15): return mix(d,*[(c*cyc+b*cyc+g.uniform(-.008,.008),S[sn](int(g.integers(60))),g.uniform(1-v*2,1)) for c in range(int(d/cyc)) for b in beats])
@sfx
def gallop(g): return _run(g,2.4,.58,(0,.10,.46,.58),'paw')
@sfx
def pack(g): return sum(np.roll(_run(g,3.,.58*k,(0,.1,.46,.58),'paw'),N(o)) for k,o in((1,0),(1.04,.13),(.96,.27),(1.08,.4)))
@sfx
def prowl(g): return _run(g,3.,1.,(0,.22,.5,.72),'paw')*.8+.35*_run(g,3.,1.,(0,.22,.5,.72),'snowstep')
@sfx
def steps(g): return _run(g,3.,1.,(0,.5),'snowstep')
@sfx
def stonestep(g): d=.14;return bp(nz(d,g),700,2600)*ad(d,.002,55)+.8*np.sin(2*np.pi*150*t_(d))*ad(d,.002,45)
@sfx
def march(g): return sum(np.roll(_run(g,3.,.95,(0,.5),'stonestep'),int(g.uniform(0,.05)*R)) for _ in range(5))
@sfx
def runcrowd(g): return (lambda L:sum(l[:min(map(len,L))] for l in L))([cut('running_steps',a,4.2,.15,.8,r_) for a,r_ in((0.,1.),(1.3,1.08),(2.7,.93),(4.1,1.13))])
@sfx
def hoof(g): d=.12;return (np.sin(2*np.pi*g.uniform(280,380)*t_(d))+.7*bp(nz(d,g),500,1800))*ad(d,.002,48)+.6*lp(nz(d,g),160)*ad(d,.003,30)
@sfx
def horses(g): x=cut('horse_hooves',0,4.6,.2,.9,1.75);y=cut('horse_hooves',2.,4.6,.2,.9,1.9);z=cut('horse_gallop',0,4.4,.2,.9);n=min(len(x),len(y),len(z));return x[:n]/np.abs(x).max()+.8*y[:n]/np.abs(y).max()+.7*z[:n]/np.abs(z).max()
# --- people
def _voice(g,d,f0,vow,jit=1.):
    n=N(d);f=f0*(1+.10*(slow(n,g,3)-.5)*2*jit);x=np.exp(-(np.cumsum(f)/R%1)*7)+.06*g.standard_normal(n);return sum(a*bp(x,c*.9,c*1.12) for c,a in vow)
VOW=[((700,1),(1150,.6),(2500,.2)),((450,1),(900,.5),(2400,.15)),((350,1),(1900,.35),(2600,.2)),((550,1),(1700,.4),(2500,.2))]
def _crowd(g,d,n,hi,rate):
    o=np.zeros(N(d))
    for _ in range(n):
        at=g.uniform(0,d-.25);l=g.uniform(*rate);v=_voice(g,l,g.choice([115,135,150,210,240,270])*hi,VOW[g.integers(4)])*np.sin(np.pi*np.linspace(0,1,N(l)))**.7;o+=mix(d,(at,v/max(np.abs(v).max(),1e-6),g.uniform(.3,1)))
    return o
@sfx
def murmur(g): return cut('crowd',float(g.uniform(0,3)),6.5,.9,1.6)
@sfx
def cheer(g): return cut('cheering',float(g.uniform(0,6)),4.2,.2,1.6)
@sfx
def gasp(g): return cut('crowd_gasp',0,2.4,.02,.6)
@sfx
def whisper(g): d=2.2;n=N(d);return fade(bp(nz(d,g),1400,5500)*np.clip(slow(n,g,9)*1.7-.45,0,1)**1.3,.05,.3)
@sfx
def shout(g): return cut('cheering',float(g.uniform(0,9)),1.3,.12,.7,.92)
# --- air, fire, water
@sfx
def wind(g): d=7.;n=N(d);w=nz(d,g);s=slow(n,g,.9);return fade(bp(w,180,520)*(.3+s)+bp(w,600,1100)*s**3*1.2,1.2,1.8)
@sfx
def fire(g):
    d=5.;x=lp(nz(d,g),320)*.18
    for _ in range(150): l=g.uniform(.004,.03);x+=mix(d,(g.uniform(0,d-.05),bp(nz(.05,g),900,6500)*np.exp(-t_(.05)/l*2),g.uniform(.1,1)**2))
    return fade(x,.3,1.)
@sfx
def flame(g): d=.9;return bp(nz(d,g),160,900)*ad(d,.12,5)*(.6+.6*slow(N(d),g,18))
@sfx
def snuff(g): d=.35;return hp(nz(d,g),2500)*ad(d,.01,14)
@sfx
def water(g): d=5.;x=sum(bp(nz(d,g),f,f*1.5)*slow(N(d),g,3)**2 for f in(300,520,900));return fade(x,.8,1.2)
@sfx
def whoosh(g):
    d=.7;n=N(d);x=nz(d,g);e=np.sin(np.pi*np.linspace(0,1,n)**.8)**2.2;return (bp(x,250,900)*(1-e*.5)+bp(x,900,2600)*e)*e
@sfx
def swish(g): d=.28;n=N(d);return bp(nz(d,g),900,4200)*np.sin(np.pi*np.linspace(0,1,n)**.7)**2
@sfx
def boom(g): d=2.4;t=t_(d);return np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*9))))*np.exp(-t*2.2)+.35*lp(nz(d,g),300)*np.exp(-t*8)
@sfx
def thud(g): d=.5;t=t_(d);return np.sin(2*np.pi*(62*t+3.5*(1-np.exp(-t*30))))*np.exp(-t*11)+.4*lp(nz(d,g),500)*np.exp(-t*28)
@sfx
def heart(g): b=S['thud'](3);return lp(mix(1.9,(0,b,1),(.27,b,.65),(.95,b,1),(1.22,b,.65)),180)
@sfx
def riser(g): d=2.;n=N(d);return bp(nz(d,g),300,2400)*np.linspace(0,1,n)**2.5+.5*np.sin(2*np.pi*np.cumsum(np.linspace(90,190,n))/R)*np.linspace(0,1,n)**2
@sfx
def rumble(g): d=4.;return fade(lp(nz(d,g),110,4)*(.5+slow(N(d),g,3)),.6,1.5)
# --- wood, metal, paper, stone
@sfx
def pop(g): d=.09;t=t_(d);return np.sin(2*np.pi*(420*t+g.uniform(1500,2500)*t*t))*ad(d,.003,48)
@sfx
def tick(g): d=.05;return (np.sin(2*np.pi*2100*t_(d))+.5*nz(d,g))*ad(d,.0008,130)
@sfx
def count(g): return mix(1.6,*[(i*.055,S['tick'](i),.8) for i in range(28)])
@sfx
def knock(g): d=.2;t=t_(d);return (np.sin(2*np.pi*210*t)+.6*np.sin(2*np.pi*430*t)+.4*bp(nz(d,g),400,1800))*ad(d,.002,32)
@sfx
def hammer(g): return room(mix(1.5,(0,S['knock'](1),1),(.45,S['knock'](2),.9),(.9,S['knock'](3),1)),.6,.2)
@sfx
def creak(g):
    d=1.5;n=N(d);f=np.interp(np.linspace(0,1,n),[0,.3,.6,1],[36,70,48,90])*(1+.3*slow(n,g,8));x=np.exp(-(np.cumsum(f)/R%1)*14);return sum(bp(x,c,c*1.12) for c in(420,760,1300,2100))*np.sin(np.pi*np.linspace(0,1,n))**.5
@sfx
def door(g): return mix(2.4,(0,S['creak'](4),.7),(1.45,S['thud'](2),1),(1.46,S['knock'](9),.6))
@sfx
def squeak(g): return mix(3.,*[(i*.72,(lambda n:np.sin(2*np.pi*np.cumsum(np.interp(np.linspace(0,1,n),[0,.4,1],[980,1420,1150]))/R)*np.sin(np.pi*np.linspace(0,1,n))**2*(1+.4*np.sin(2*np.pi*60*np.arange(n)/R)))(N(.26)),.5) for i in range(4)],(0,lp(nz(3.,g),240)*(.4+.5*slow(N(3),g,7)),.9))
@sfx
def cart(g): return squeak(g)*.5+mix(3.,*[(g.uniform(0,2.8),S['knock'](i),g.uniform(.2,.6)) for i in range(11)])
@sfx
def clang(g): d=1.3;t=t_(d);return sum(a*np.sin(2*np.pi*f*t+g.random()*6)*np.exp(-k*t) for f,a,k in((1180,1,5),(1930,.8,6),(2740,.7,8),(3820,.6,9),(5230,.5,12),(7100,.35,15)))+hp(nz(d,g),3000)*np.exp(-t*45)
@sfx
def snap(g): return mix(1.,(0,S['clang'](5),.8),(0,S['thud'](5),1),(.0,S['tick'](1),1))
@sfx
def coin(g): d=.6;t=t_(d);f=g.uniform(3300,4300);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-k*t) for r,a,k in((1,1,9),(1.47,.7,11),(2.09,.5,15)))
@sfx
def coins(g): return mix(1.6,*[(a,S['coin'](i),.9-.08*i) for i,a in enumerate((0,.11,.19,.34,.42,.6,.85))])
@sfx
def paper(g): d=.5;n=N(d);return hp(nz(d,g),1500)*slow(n,g,70)**3*np.sin(np.pi*np.linspace(0,1,n))**.6
@sfx
def page(g): d=.7;n=N(d);return bp(nz(d,g),700,6500)*(.35+slow(n,g,50)**2)*np.interp(np.linspace(0,1,n),[0,.25,.6,.75,1],[0,.5,1,.25,0])
@sfx
def tear(g): d=1.1;n=N(d);return hp(nz(d,g),900)*(slow(n,g,240)**4+.08)*np.linspace(.4,1,n)*np.r_[np.ones(n-N(.05)),np.linspace(1,0,N(.05))]
@sfx
def quill(g):
    d=2.8;x=np.zeros(N(d));a=.02
    while a<d-.3: l=g.uniform(.05,.19);x+=mix(d,(a,hp(nz(l,g),2600)*np.sin(np.pi*np.linspace(0,1,N(l)))*(.4+slow(N(l),g,130)),g.uniform(.4,1)));a+=l+g.uniform(.02,.12)
    return x
@sfx
def brush(g): d=.55;n=N(d);return bp(nz(d,g),1100,5000)*np.sin(np.pi*np.linspace(0,1,n)**.6)**1.2*(.6+.5*slow(n,g,60))
@sfx
def stamp(g): return mix(.6,(0,S['thud'](7),1),(0,S['paper'](3),.4),(0,S['knock'](4),.5))
@sfx
def crack(g): return room(mix(1.2,(0,bp(nz(.12,g),700,6000)*ad(.12,.001,60),1),*[(g.uniform(.02,.7),bp(nz(.05,g),1200,8000)*ad(.05,.001,110),g.uniform(.2,.7)) for _ in range(14)]),.6,.2)
@sfx
def stones(g): return mix(1.6,*[(a,bp(nz(.09,g),500,3200)*ad(.09,.001,70)+.7*S['thud'](i)[:N(.09)],.9) for i,a in enumerate((0,.3,.52,.8,1.1))])
@sfx
def dig(g): return mix(2.4,*[(i*.4+g.uniform(0,.05),bp(nz(.24,g),300,2600)*slow(N(.24),g,120)**2*ad(.24,.04,9),1) for i in range(6)])
@sfx
def collapse(g): d=2.2;return room(lp(nz(d,g),900)*ad(d,.05,2.2)+mix(d,*[(g.uniform(0,1.2),S['knock'](i),g.uniform(.3,1)) for i in range(16)]),1.,.3)
@sfx
def arrow(g): return mix(1.1,(0,np.sin(2*np.pi*170*t_(.18))*ad(.18,.002,28),.8),(.05,S['swish'](2),.8),(.55,S['knock'](6),.7))
@sfx
def horn(g):
    d=2.6;t=t_(d);f=np.interp(t,[0,.12,.9,1.,d],[205,233,233,311,311]);p=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5*t)))/R;x=sum(np.sin(p*k)/k**1.1 for k in range(1,9));return room(lp(x,1500)*np.interp(t,[0,.08,2.1,d],[0,1,.9,0]),1.8,.5)
@sfx
def pipe(g):
    N=(587,659,698,784,698,659,587,523,587,659,784,880,784,698,659,587);o=[]
    for i,f in enumerate(N): d=.21;t=t_(d);o.append((i*.2,(np.sin(2*np.pi*f*t+.25*np.sin(2*np.pi*5.5*t))+.25*np.sin(4*np.pi*f*t)+.08*bp(nz(d,g),f,f*3))*np.interp(t,[0,.02,.16,d],[0,1,.7,0]),1))
    return room(mix(3.6,*o,*[(i*.4,S['thud'](i),.8) for i in range(8)]),.8,.25)
@sfx
def crow(g): d=.42;n=N(d);f=np.linspace(560,470,n)*(1+.08*slow(n,g,40));x=np.exp(-(np.cumsum(f)/R%1)*5)*(.6+.8*slow(n,g,90));c=bp(x,900,2700)*ad(d,.03,5);return room(mix(1.8,(0,c,1),(.6,c,.85),(1.15,c,.7)),1.,.35)
@sfx
def typing(g): return mix(2.6,*[(a,mix(.12,(0,S['tick'](i),.7),(.004,S['knock'](i),.45)),g.uniform(.6,1)) for i,a in enumerate(np.cumsum(g.uniform(.07,.2,17)))],(2.35,S['handbell'](1),.12))
@sfx
def click(g): return mix(.12,(0,S['tick'](1),.8),(.06,S['tick'](2),.5))
@sfx
def ping(g): d=.5;t=t_(d);return (np.sin(2*np.pi*1318*t)+.7*np.sin(2*np.pi*1760*np.maximum(t-.07,0))*(t>.07))*np.exp(-t*9)
@sfx
def drum(g): return mix(1.6,(0,S['thud'](1),1),(.4,S['thud'](2),.7),(.6,S['thud'](3),.7),(.8,S['thud'](4),1))
@sfx
def alarm(g): return mix(4.2,*[(i*.62,_bell(330,2.2,g,.8),1) for i in range(5)])
@sfx
def birds(g):
    x=np.zeros(N(4))
    for _ in range(13): d=g.uniform(.06,.16);t=t_(d);f=g.uniform(2600,4600);x+=mix(4.,(g.uniform(0,3.8),np.sin(2*np.pi*(f*t+g.uniform(-5000,5000)*t*t))*np.sin(np.pi*t/d),g.uniform(.2,1)))
    return x
if __name__=='__main__':
    import soundfile as sf,sys,time
    o=[];n=[]
    for k in(sys.argv[2:] or list(S)): q=time.time();x=S[k](0);n.append((k,round(len(x)/R,1),round(float(np.sqrt((x**2).mean())),2),round(time.time()-q,1)));o+=[x*.7,np.zeros(R//2)]
    print(n);sf.write(sys.argv[1],np.concatenate(o),R)

@sfx
def horsewalk(g): return cut('horse_walk',0,5.6,.1,.8)
@sfx
def whinny(g): return cut('whinny',0,2.4,.03,.6)
@sfx
def bigdoor(g): return mix(4.6,(0,S['creak'](4),.45),(.9,S['creak'](7),.4),(0,cut('wood_door',0,1.4,.02,.4)*3,.9),(2.6,lp(nz(1.6,g),300)*ad(1.6,.3,3.),.35))
