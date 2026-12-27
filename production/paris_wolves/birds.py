"""Flocks that cross the sky: every bird is drawn anew each frame, with two jointed wings that beat, fold and glide."""
import numpy as np
from fx import *
from mg import *
def sm(P,n=4):
    """Closed Catmull-Rom outline."""
    P=np.asarray(P,float);m=len(P);t=np.linspace(0,1,n,endpoint=False)[:,None];o=[]
    for i in range(m): a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o)
BODY=np.array([(1.0,.02),(.74,-.13),(.52,-.17),(.1,-.2),(-.4,-.13),(-.72,-.07),(-1.12,-.16),(-1.18,.0),(-1.10,.13),(-.7,.08),(-.3,.2),(.15,.23),(.55,.12),(.75,.07)])
def wing(th,side):
    """One wing at beat angle th (radians, up positive); side 1 = towards us, -1 = away. The hand part lags behind the arm."""
    lag=th-.55*np.cos(th*1.2)*(1 if th<.2 else .35);up=lambda a,l:np.array([-.10*l*np.cos(a),-np.sin(a)*l+side*np.cos(a)*l*.34])
    e=np.array([.16,-.04])+up(th,.78)+(.10,0);t=e+up(lag,.95)+(-.38,0);e,t=(e+(.12,.03),t+(.24,.10)) if side<0 else (e,t);r=np.array([.34,-.06]);b=np.array([-.34,-.02]);m=(e+t)/2
    return np.array([r,(r+e)/2+(.07,0),e+(.03,0),m+(.02,0),t+(.05,0),t+(-.12,.03),m+(-.30,.05),m+(-.42,.02),e+(-.46,.04),(e+b)/2+(-.22,.04),b])
def bird(c,T,x,y,s,d,th,col,ink=None,a=1.,tilt=0.):
    """T = world to screen matrix; s = half body length; d = +1 flies right."""
    R=np.array([[np.cos(tilt),-np.sin(tilt)],[np.sin(tilt),np.cos(tilt)]]);far=np.array(col)*.82;S=lambda P:tr(T,(np.asarray(P)@R.T)*(s*d,s)+(x,y))
    w=[S(sm(wing(th,-1),3)),S(sm(BODY,3)),S(sm(wing(th,1),3))]
    if ink is not None:
        for P in w: poly(c,np.vstack([P,P[:2]]),max(1.6,s*.10*T[0,0]),ink,a,.8)
    fill(c,w[0],tuple(far),a);fill(c,w[1],col,a)
    if ink is not None: q=np.linspace(0,6.28,7)[:-1];fill(c,S(np.stack([.72+.05*np.cos(q),-.05+.05*np.sin(q)],1)),ink,a)
    fill(c,w[2],col,a)
def beat(u,ph,per):
    """Wing angle: a few strong beats, then a short glide."""
    k=(u/24+ph*7)%3.1;g=np.clip((k-1.9)/.25,0,1)*np.clip((3.1-k)/.25,0,1);w=2*np.pi*(u/per+ph);return (1-g)*(.18+.95*np.sin(w+.35*np.sin(w)))+g*(.30+.05*np.sin(u*.3))
CROW,DUSK,WHITE=(.13,.11,.12),(.30,.24,.25),(.95,.97,.985)
class Birds:
    """n birds from the side dir comes from, crossing at height y (scene coordinates) between t0 and t1 seconds; rise = climb per frame; `at` = they take off from this spot instead."""
    def __init__(s,t0,t1,n=7,y=-330,dir=1,size=20,col=CROW,ink=None,rise=-.25,spread=(420,110),seed='b',at=None,v=.37,x=None,org=None):
        import show
        o=show.O if org is None else org;s.o=tuple(o);s.t0,s.t1=int(t0*24),int(t1*24);s.sfx=[] if at is None else [('birds',t0,.22)]+([('crow',t0+.35,.22)] if col is CROW else []);r=rng(f'birds{seed}{t0}');s.d=dir;s.col,s.ink=col,ink;s.at=at;s.rise=rise;s.B=[];size=size*1.62
        for i in range(n):
            z=r.uniform(.72,1.22);lag=i/max(n-1,1)
            if at is None: X=(-820 if x is None else x)*(dir if x is None else 1)-dir*(lag*spread[0]+r.uniform(-30,30));Y=y+(abs(lag-.35)*1.1-.3)*spread[1]*(1 if i%2 else -1)+r.uniform(-.3,.3)*spread[1]
            else: X=at[0]+r.uniform(-.5,.5)*spread[0];Y=at[1]+r.uniform(-.5,.5)*spread[1]
            s.B.append((X,Y,size*z,r.random(),r.uniform(8.5,11.5)*(size/20)**.35,v*size*z*r.uniform(.94,1.06)*(1.+.12*(z-1)),r.uniform(0,16),r.random()*6,dir if at is None or r.random()<.72 else -dir))
        s.B.sort(key=lambda b:b[2])
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1: return
        for X,Y,z,ph,per,v,dl,q,d in s.B:
            a=f-s.t0
            if s.at is None: x=X+d*v*a;y=Y+s.rise*a+z*.8*np.sin(a*.055+q);tl=s.rise*.06;al=1.
            else:
                a=a-dl
                if a<0: continue
                e=1-np.exp(-a/20);x=X+d*v*.8*(a-20*e*.8);y=Y-(4.3+q*.35)*z/30*(a-8*e)+z*.4*np.sin(a*.06+q);tl=-.55*np.exp(-a/50)-.12;al=min(1,(a+1)/4)
            p=tr(cam,[(x+s.o[0],y+s.o[1])])[0]
            if not(-90<p[0]<W+90 and -90<p[1]<H+90): continue
            th=beat(a if s.at is None else a*1.0,ph,per*(1 if s.at is None else (.72+.28*min(1,a/60))));bird(c,cam,x+s.o[0],y+s.o[1],z,d,th,s.col,s.ink,al,tl)
