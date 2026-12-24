"""World-canvas compositor in the krz-painted-history manner: parts with their own ink-blot mattes, one camera, no scene wipes.
Everything is a pure function of the frame number, so frames can be rendered in any order."""
import cv2, numpy as np, zlib
cv2.setNumThreads(1)
W,H=1920,1080
sm=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
def ramp(f,a,b): return float(sm((f-a)/max(b-a,1e-6)))
def rng(name): return np.random.default_rng(zlib.crc32(name.encode()))

def noise(h,w,cell,r,octaves=4):
    out=np.zeros((h,w),np.float32);a=1.;s=0
    for o in range(octaves):
        c=max(cell/2**o,2);g=r.random((int(h/c)+3,int(w/c)+3)).astype(np.float32)
        out+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);s+=a;a*=.55
    return out/s
def ranked(x,mask):
    """Spread values evenly over 0..1 inside the mask, so coverage grows at a steady rate."""
    v=x[mask];
    if v.size==0: return np.zeros_like(x)
    q=np.quantile(v[::max(1,v.size//40000)],np.linspace(0,1,129));q=np.maximum.accumulate(q+np.arange(129)*1e-7)
    return np.interp(x,q,np.linspace(0,1,129)).astype(np.float32)

def birth(name,lum,alpha,seeds=5,late=(),early=(),bias=(0,0)):
    """0..1 time at which each pixel is painted: several specks spread, dark ink leads, `late`/`early` spots (u,v,r) move the key part."""
    h,w=alpha.shape;r=rng(name);n=noise(h,w,max(h,w)/7,r);n2=noise(h,w,max(h,w)/40,r,3)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);D=np.full((h,w),9.,np.float32);ys,xs=np.nonzero(alpha>.5)
    for i in range(seeds):
        j=r.integers(len(ys));D=np.minimum(D,np.hypot((xx-xs[j])/w,(yy-ys[j])/h)+.10*i/seeds)
    b=D+.55*(n-.5)+.35*(n2-.5)+.10*lum+bias[0]*xx/w+bias[1]*yy/h
    for u,v,q in late: b+=.55*np.exp(-(((xx/w-u)/q)**2+((yy/h-v)/q)**2))
    for u,v,q in early: b-=.9*np.exp(-(((xx/w-u)/q)**2+((yy/h-v)/q)**2))
    return ranked(b,alpha>.05)

class Sprite:
    """One painted part. x,y = world position of the anchor; w = world width; t0..t1 = frames in which it is painted."""
    def __init__(s,name,rgba,x,y,w,t0,t1,anchor=(.5,1.),twos=False,end=None,then=(),fx=None,tie=1.,mult=False,**kw):
        s.name,s.x,s.y,s.w,s.t0,s.t1,s.anchor,s.twos,s.end,s.fx,s.tie=name,x,y,w,t0,t1,anchor,twos,end,fx,tie
        s.then=[(0,s.prep(rgba))]+[(f,s.prep(i)) for f,i in then]
        a=rgba[...,3];b=birth(name,rgba[...,:3].mean(2),a,**kw);s.birth=s.pyr(b)
    def pyr(s,i):
        L=[i]
        while min(L[-1].shape[:2])>48 and len(L)<4: L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
        return L
    def prep(s,i):
        p=i.astype(np.float32).copy();p[...,:3]*=p[...,3:];return s.pyr(p)
    def draw(s,c,f,cam):
        if f<s.t0 or (s.end and f>=s.end): return
        P=[p for k,p in s.then if f>=k][-1];h0,w0=P[0].shape[:2];k=s.w/w0
        A=np.array([[k,0,s.x-s.anchor[0]*s.w],[0,k,s.y-s.anchor[1]*h0*k],[0,0,1.]])
        if s.fx: A=s.fx(f)@A
        C=cam.copy()
        if s.tie!=1: C[0,2]=W/2+(C[0,2]-W/2)*s.tie
        T=C@A;z=np.hypot(T[0,0],T[1,0]);l=min(int(max(0,np.floor(-np.log2(max(z,1e-6))))),len(P)-1)
        T=T@np.diag([w0/P[l].shape[1],h0/P[l].shape[0],1.]);h,w=P[l].shape[:2]
        q=T@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1.]]);x0,y0=np.floor(q[:2].min(1)).astype(int)-1;x1,y1=np.ceil(q[:2].max(1)).astype(int)+1
        x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
        if x1<=x0 or y1<=y0: return
        T=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@T;fl=cv2.INTER_LINEAR
        v=cv2.warpAffine(P[l],T[:2],(x1-x0,y1-y0),flags=fl)
        g=f-(f%2) if s.twos else f
        if g<s.t1:
            b=cv2.warpAffine(s.birth[l],T[:2],(x1-x0,y1-y0),flags=fl,borderValue=1.);p=(g-s.t0+1)/(s.t1-s.t0);p=.15*p+.85*p**1.15
            v=v*np.clip((p*1.16-b)/.14,0,1)[...,None]
        R=c[y0:y1,x0:x1];R*=1-v[...,3:];R+=v[...,:3]

class Cam:
    """Keys (frame, cx, cy, zoom). Eased with zero speed at every key, so equal neighbours are a true lock."""
    def __init__(s,*K): s.K=K
    def at(s,f):
        K=s.K
        if f<=K[0][0]: c=K[0][1:]
        elif f>=K[-1][0]: c=K[-1][1:]
        else:
            i=max(j for j in range(len(K)-1) if K[j][0]<=f);a,b=K[i],K[i+1];u=ramp(f,a[0],b[0])
            z=np.exp(np.log(a[3])*(1-u)+np.log(b[3])*u);c=(a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u,z)
        x,y,z=c;return np.array([[z,0,W/2-x*z],[0,z,H/2-y*z],[0,0,1.]])

def paper(seed='paper',base=(0.905,0.955,0.988)):          # BGR, warm off-white sheet
    r=rng(seed);n=noise(1024,1024,420,r,3);g=noise(1024,1024,60,r,4);fib=r.normal(0,1,(1024,1024)).astype(np.float32)
    fib=cv2.GaussianBlur(fib,(0,0),1.1)*.9;t=np.ones((1024,1024,3),np.float32)*np.array(base,np.float32)
    m=np.clip((n-.5)*3,-1,1)[...,None];t=t+m*np.array([-.075,-.03,-.006],np.float32)+((g-.5)*.02+fib*.008)[...,None]
    t=np.hstack([t,t[:,::-1]]);return np.clip(np.vstack([t,t[::-1]]),0,1)
def lay_paper(P,cam):
    Mi=cam@np.diag([1.6,1.6,1.]);return cv2.warpAffine(P,Mi[:2],(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
