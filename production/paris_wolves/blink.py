"""Blinking: small painted eyelid patches laid over a drawing."""
import numpy as np,cv2,functools
from fx import load
from engine import rng
try: from eyes import EYES
except ImportError: EYES={}
def snap(i,x,y,R):
    """Centre an approximate mark on the drawn eye: the balance point of what is brighter or darker than the skin around it."""
    h,w=i.shape[:2];q=int(R*1.5);x0,y0=max(int(x)-q,0),max(int(y)-q,0);c=i[y0:y0+2*q,x0:x0+2*q];g=c.mean(2);sk=np.median(np.concatenate([c[0],c[-1]]),0)
    yy,xx=np.mgrid[y0:y0+c.shape[0],x0:x0+c.shape[1]];am=np.clip(c[...,2]-c[...,0]-(sk[2]-sk[0])-.13,0,1)*(c[...,2]>.45)*(np.hypot(xx-x,yy-y)<R*1.45)
    if am.sum()>R*R*.012 and sk[2]-sk[0]<.17: return (am*xx).sum()/am.sum(),(am*yy).sum()/am.sum()
    d=np.hypot((xx-x)/1.2,yy-y)<R*1.0;m=np.clip(.16-c.max(2),0,1)*d
    if m.sum()<1e-3: return x,y
    return best(c,x,y,x0,y0,xx,yy,R)
def best(c,x,y,x0,y0,xx,yy,R):
    """Slide an eye-shaped window: inside should hold white, black or amber (not skin), the rim just outside should be plain skin."""
    sk=np.median(c[(np.hypot(xx-x,yy-y)>R*1.0)].reshape(-1,3),0);hs=c-sk;off=np.clip(np.abs(hs).max(2)*3,0,1);dark_line=(c.max(2)<.25)
    b=(-9,x,y)
    for dy in np.arange(-.3,.35,.15):
        for dx in np.arange(-.3,.35,.15):
            X,Y=x+dx*R,y+dy*R;e=np.hypot(xx-X,(yy-Y)*1.35)/R;i=e<.8;o=(e>1.05)&(e<1.45)
            if i.sum()<6: continue
            up=i&(yy<Y);wh=np.clip((c.min(2)-sk.min()-.03)*5,0,1)*(np.ptp(c,axis=2)<.10);am=np.clip((c[...,2]-c[...,0]-.30)*4,0,1)*(sk[2]-sk[0]<.2)
            v=1.2*wh[i].mean()+1.5*am[i].mean()+.5*off[i].mean()-.5*off[o].mean()-.8*dark_line[up].mean()-.35*np.hypot(dx,dy)
            if v>b[0]: b=(v,X,Y)
    return b[1],b[2]
@functools.lru_cache(200)
def patches(k):
    """[(x0,y0,premultiplied BGRA)] in raw picture pixels, one per face."""
    if k not in EYES: return []
    i=load(k).astype(np.float32);h,w=i.shape[:2];out=[]
    for face in EYES[k]:
        xs=[u*w for u,v,r in face];ys=[v*h for u,v,r in face];R=max(abs(r)*w for u,v,r in face);x0,y0=int(max(min(xs)-R*2,0)),int(max(min(ys)-R*2,0));x1,y1=int(min(max(xs)+R*2,w)),int(min(max(ys)+R*2,h));p=np.zeros((y1-y0,x1-x0,4),np.float32)
        for u,v,r in face:
            ex=r<0;r=abs(r)*w;x,y=(u*w,v*h) if ex else snap(i,u*w,v*h,r);yy,xx=np.mgrid[y0:y1,x0:x1];c=i[y0:y1,x0:x1];e=np.hypot(xx-x,(yy-y)*1.35)/r;ring=(e>.95)&(e<1.75)&(yy>y-r*.2)
            s=c[ring];l=s.mean(1);s=s[(l>np.quantile(l,.45))&(l<=np.quantile(l,.92))];col=np.median(s,0) if len(s) else np.array((.6,.75,.9))
            if k in('wolfreal','thinface','pups','starvewolf','demonwolf','courtfront'): col=np.array((.52,.51,.50),np.float32)
            q=np.linspace(0,2*np.pi,30);T=lambda X,Y:np.round(np.stack([X-x0,Y-y0],1)*16).astype(np.int32)
            m=np.zeros(p.shape[:2],np.uint8);cv2.fillPoly(m,[T(x+r*1.0*np.cos(q),y+r*.74*np.sin(q))],255,cv2.LINE_AA,4);m=cv2.GaussianBlur(m,(0,0),max(.7,r*.06)).astype(np.float32)[...,None]/255
            sh=1-.10*np.clip((yy-y)/(r*.74),0,1)[...,None];p[...,:3]=p[...,:3]*(1-m)+col*sh*m;p[...,3:]=np.maximum(p[...,3:],m)
            t=np.linspace(.02,np.pi-.02,20);z=np.zeros(p.shape[:2],np.uint8);cv2.polylines(z,[T(x+r*.98*np.cos(t),y+r*.10+r*.44*np.sin(t))],False,255,max(2,int(round(r*.17))),cv2.LINE_AA,4);z=z.astype(np.float32)[...,None]/255
            p[...,:3]=p[...,:3]*(1-z)+np.array((.09,.08,.10),np.float32)*z;p[...,3:]=np.maximum(p[...,3:],z)
        out.append((x0,y0,p))
    return out
@functools.lru_cache(4000)
def times(name,n=400):
    r=rng('blink'+name);t=int(r.integers(10,70));L=[]
    for _ in range(n): L.append(t);t+=9 if r.random()<.14 else int(r.integers(46,104))
    return tuple(L)
def shut(name,f):
    """closed for 4 frames, first and last at half strength of travel handled by the caller"""
    import bisect
    T=times(name);j=bisect.bisect_right(T,f%30000)-1;return j>=0 and f%30000-T[j]<4
def preview(k):
    i=load(k).copy()
    for x,y,p in patches(k): h,w=p.shape[:2];R=i[y:y+h,x:x+w];i[y:y+h,x:x+w]=R*(1-p[...,3:])+p[...,:3]
    return i
