"""Puts the SVG puppets on the painted sheet: Act (a person who acts), props held in the hand, reveals, gait placement."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('KRZ_RAW',f'{D}/art')
sys.path[:0]=[f'{D}/../paris_wolves',f'{D}/../gevaudan_sample'];sys.path.insert(0,D)
import show,fx,cairo,math
from show import *
import rig
from rig import walk
from art import A as ARTS
for k in list(show.CUTS): show.CUTS.pop(k)                      # this film has its own cut-out gaps
import json
if os.path.exists(f'{D}/cuts.json'): show.CUTS.update(json.load(open(f'{D}/cuts.json')))
show.COATS.clear();show.POSE2.clear()
_P={}
def pup(k):
    if k not in _P: _P[k]=rig.Puppet(k)
    return _P[k]
_N={}
def rnoise(): 
    if 'n' not in _N: n=noise(1080,1920,150,rng('rv'),5);n2=noise(1080,1920,26,rng('rv2'),3);_N['n']=ranked(n*.75+n2*.35,np.ones_like(n,bool))
    return _N['n']
def key(T,t):
    """T: [(time, value or tuple)], eased between keys."""
    if t<=T[0][0]: return T[0][1]
    for (a,u),(b,v) in zip(T[:-1],T[1:]):
        if t<b:
            q=float(sm((t-a)/(b-a)));mix=lambda x,y:None if x is None or y is None else x+(y-x)*q
            return tuple(mix(x,y) for x,y in zip(u,v)) if isinstance(u,(tuple,list)) else mix(u,v)
    return T[-1][1]
class Act:
    """x,y = world point under the feet; h = height hat to shoe; pose(t) -> dict (rig.py); path(t) -> (dx,dy,scale). dir -1 = faces left."""
    def __init__(s,k,x,y,h,pose,t0,t1=None,dir=1,path=None,flat=None,tint=None,held=None,dur=.7,on=None,op=1.,sfx=(),clip=None,shade=None):
        s.k=k;s.x,s.y,s.h=O[0]+x,O[1]+y,h;s.pose=pose;s.t0=F(t0);s.t1=F(t1) if t1 else 10**9;s.d=dir;s.path=path;s.flat=flat;s.tint=tint;s.held=held or {};s.dur=int(dur*24);s.op=op;s.sfx=list(sfx);s.clip=clip;s.shade=shade;s.seed=k+str(x)
    def M(s,f):
        p=pup(s.k);q=s.path(f/24) if s.path else (0,0,1);q=tuple(q)+(1,)*(3-len(q));k=s.h/(p.ground-p.j['top'])*q[2];return np.array([[k*s.d,0,s.x+q[0]-s.d*k*p.mid[0]],[0,k,s.y+q[1]-k*p.ground],[0,0,1.]])
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1 or show.STUB: return
        p=pup(s.k);T=cam@s.M(f);e=(420,380) if s.held else (0,60);b=tr(T,[(-e[0],-e[1]),(1152+e[0],-e[1]),(1152+e[0],1200+e[0]*.8),(-e[0],1200+e[0]*.8)]);m=.12*abs(b[1,0]-b[0,0]);x0,y0=np.floor(b.min(0)-m).astype(int);x1,y1=np.ceil(b.max(0)+m).astype(int);x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
        if x1-x0<2 or y1-y0<2: return
        w,h=x1-x0,y1-y0;a=np.zeros((h,w,4),np.uint8);sf=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,w,h);cx=cairo.Context(sf);cx.set_matrix(cairo.Matrix(T[0,0],T[1,0],T[0,1],T[1,1],T[0,2]-x0,T[1,2]-y0));z=s.pose(f/24)
        if 'lid' not in z: z['lid']=blinkat(s.seed,f)
        cx.set_tolerance(.2);s.hold=p.draw(cx,z,s.flat,s.tint,s.held);sf.flush();v=a.astype(np.float32)/255
        if s.shade: v=s.shade(v,f,x0,y0,cam)
        op=s.op(f/24) if callable(s.op) else s.op
        g=f-s.t0
        if g<s.dur: n=rnoise()[y0:y1,x0:x1];q=(g+1)/s.dur;v=v*np.clip((q*1.2-n)/.14,0,1)[...,None]
        if s.t1<10**9 and s.t1-f<8 and s.clip!='cut': n=rnoise()[y0:y1,x0:x1];v=v*np.clip(((s.t1-f)/8*1.2-n)/.14,0,1)[...,None]
        R=c[y0:y1,x0:x1];R*=1-v[...,3:]*op;R+=v[...,:3]*op
def blinkat(seed,f):
    r=zlib_(seed);per=70+r%50;a=(f+r)%per;return (0,.5,1,1,.6,.25)[a] if a<6 else 0
import zlib
zlib_=lambda s:zlib.crc32(s.encode())
# ---- things held in a hand (drawn in puppet units)
_S={}
def surf(k,h,flip=False,kind='ink'):
    key_=(k,h,flip)
    if key_ not in _S:
        a=pm(art(k,kind));w=int(a.shape[1]*h/a.shape[0]);a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);a=a[:,::-1] if flip else a;_S[key_]=(np.ascontiguousarray((np.clip(a,0,1)*255).astype(np.uint8)),w,h)
    return _S[key_]
def blit(cx,k,ax,ay,h,at,a=0.,flip=False):
    """Painted prop: anchor (ax,ay in 0..1) goes to `at`, turned by a."""
    p,w,h_=surf(k,int(h),flip);cx.save();cx.translate(*at);cx.rotate(a);sf=cairo.ImageSurface.create_for_data(p,cairo.FORMAT_ARGB32,w,h_);cx.set_source_surface(sf,-ax*w,-ay*h_);cx.paint();cx.restore()
def lines(cx,P,w,col,close=False,fillc=None):
    cx.move_to(*P[0]);[cx.line_to(*q) for q in P[1:]]
    if close: cx.close_path()
    if fillc: cx.set_source_rgb(*fillc);cx.fill_preserve()
    cx.set_source_rgb(*col);cx.set_line_width(w);cx.set_line_join(1);cx.set_line_cap(1);cx.stroke()
def candle(cx,wr,ti,t=None):
    x,y=(np.array(wr)*.25+np.array(ti)*.75);lines(cx,[(x-9,y+34),(x-9,y-58),(x+9,y-58),(x+9,y+34)],4,rig.INK,True,(.95,.90,.76));f=candle.f;z=1+.09*math.sin(f*1.3)+.06*math.sin(f*2.9);q=3*math.sin(f*.8)
    for r,cl in((1,(.98,.62,.14)),(.55,(1,.93,.55))): cx.move_to(x-12*r,y-66);cx.curve_to(x-14*r,y-88*1,x-3+q,y-92*1,x+q,y-66-54*r*z);cx.curve_to(x+4+q,y-92,x+14*r,y-88,x+12*r,y-66);cx.curve_to(x+8*r,y-58,x-8*r,y-58,x-12*r,y-66);cx.set_source_rgb(*cl);cx.fill()
    lines(cx,[(x-25,y+34),(x+25,y+34)],9,rig.INK)
candle.f=0
def gait(t0,v,h,stride=.92,run=0.,amp=1.,ph=0.,**over):
    """Walk pose whose step length matches ground speed v (world px/s) for a figure of height h, so feet do not skate."""
    per=stride*h*(1.55 if run else .82)/max(abs(v),1)
    def g(t): z=walk((t-t0)/per+ph,amp,run);z.update({k:(q(t) if callable(q) else q) for k,q in over.items()});return z
    return g

def hold(k,t,target,hand=None,bend=1,grip=.6):
    """Arm angles for a palm at a point of the drawing (see Puppet.reach); unknown joints fall back to a bent arm."""
    return pup(k).reach(t,target,hand,bend,grip)
def blend(a,b,e): 
    w=lambda x,y:x+((y-x+180)%360-180)*e
    return tuple(w(x,y) for x,y in zip(a,b))
def at(k,q): return tuple(pup(k).p[q])
