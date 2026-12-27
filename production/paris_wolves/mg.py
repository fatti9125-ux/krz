"""Motion graphics in the film's own ink: lettering, counters, crosses-out, circles, routes, timelines, charts, figure grids, maps.
Each item has draw(c,f,cam,O): O = world origin of its scene. Times are frames."""
import json,functools
from fx import *
INKC=(.10,.08,.09);RED=(.14,.11,.80);CREAM=(.90,.96,.985);BLU=(.60,.40,.16);GOLD=(.13,.62,.93)
def back(u,s=1.7): u=np.clip(u,0,1)-1;return 1+(s+1)*u**3+s*u**2
@functools.lru_cache(400)
def txt(s,size,col,fnt='permanent-marker',edge=None):
    """Lettering as premultiplied BGRA at 1.5x, plus x-centres of letters."""
    f=font(fnt,int(size*1.5));w=int(f.getlength(s))+80;h=int(size*2.4);im=Image.new('L',(w,h));d=ImageDraw.Draw(im);x=40;cx=[]
    for ch in s: l=f.getlength(ch);d.text((x,h/2),ch,font=f,fill=255,anchor='lm');cx.append(x+l/2);x+=l
    m=np.asarray(im).astype(np.float32)/255;n=noise(h,w,14,rng(s),3);a=np.clip((m-.5+(n-.5)*.35)/.3+.5,0,1);o=np.dstack([np.ones((h,w,3),np.float32)*np.array(col,np.float32)*a[...,None],a])
    if edge is not None:
        e=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(size*.16)|1,)*2));e=cv2.GaussianBlur(e,(0,0),1.);b=np.dstack([np.ones((h,w,3),np.float32)*np.array(edge,np.float32)*e[...,None],e]);o=b*(1-o[...,3:])+o
    return o.astype(np.float32),cx
def M(x,y,k=1.,q=0.): c,s=np.cos(q)*k,np.sin(q)*k;return np.array([[c,-s,x],[s,c,y],[0,0,1.]])
def tr(cam,P): return (cam[:2,:2]@np.asarray(P,float).T).T+cam[:2,2]
class Text:
    """Letters land one by one with a small overshoot, then breathe with the paper."""
    def __init__(s,t,x,y,size,on,off=None,col=INKC,edge=CREAM,fnt='permanent-marker',per=1.3,rot=0.,mode='pop'): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        if f<s.on or (s.off and f>=s.off+8): return
        p,cx=txt(s.t,s.size,s.col,s.fnt,s.edge);h,w=p.shape[:2];B=cam@M(O[0]+s.x,O[1]+s.y,1/1.5,s.rot);g=1. if not s.off or f<s.off else 1-(f-s.off)/8
        if f>=s.on+len(cx)*s.per+9: put(c,p,B@M(-w/2,-h/2),g);return
        for i,x in enumerate(cx):
            a=f-s.on-i*s.per
            if a<=0: continue
            l=int((cx[i-1]+x)/2) if i else 0;r=int((x+cx[i+1])/2) if i+1<len(cx) else w;u=min(1,a/8);k=back(u) if s.mode=='pop' else 1+1.6*(1-sm(u));put(c,p[:,l:r],B@M(x-w/2,0,max(k,.05))@M(l-x,-h/2),min(1,u*2.2)*g)
class Count:
    """Rolling number."""
    def __init__(s,a,b,x,y,size,on,end,col=RED,fmt='{:,}',edge=CREAM,off=None): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        if f<s.on or (s.off and f>=s.off): return
        u=np.clip((f-s.on)/max(s.end-s.on,1),0,1);v=int(round(s.a+(s.b-s.a)*(1-(1-u)**2.2)));p,_=txt(s.fmt.format(v),s.size,s.col,'permanent-marker',s.edge);h,w=p.shape[:2];k=1+.22*np.exp(-max(f-s.end,0)/3.)*(f>=s.end);put(c,p,cam@M(O[0]+s.x,O[1]+s.y,k/1.5)@M(-w/2,-h/2),min(1,(f-s.on+1)/5))
class Stroke:
    """Brush line drawn along points (cross-outs, rings, arrows, routes)."""
    def __init__(s,P,on,dur=9,w=14,col=RED,off=None,dash=0,head=False,curve=True): s.P=spline(P,140) if curve and len(P)>2 else np.linspace(P[0],P[-1],60) if len(P)==2 else np.array(P,float);s.on,s.dur,s.w,s.col,s.off,s.dash,s.head=on,dur,w,col,off,dash,head
    def draw(s,c,f,cam,O):
        if f<s.on or (s.off and f>=s.off): return
        u=float(np.clip((f-s.on+1)/s.dur,0,1));u=u*(2-u);n=len(s.P);m=max(2,int(n*u));Q=tr(cam,s.P[:m]+O);z=cam[0,0]
        if s.dash:
            L=np.r_[0,np.cumsum(np.hypot(*np.diff(s.P,axis=0).T))];
            for i in range(m-1):
                if (L[i]//s.dash)%2==0: poly(c,Q[i:i+2],s.w*z,s.col,1)
        else:
            wd=s.w*z*(.55+.6*np.sin(np.pi*np.linspace(.08,.95,n)))
            for i in range(0,m-1,2): poly(c,Q[i:i+3],wd[i],s.col,1)
        if s.head and m>4: d=Q[-1]-Q[-4];d/=max(np.hypot(*d),1e-6);e=np.array([-d[1],d[0]]);L=s.w*2.6*z;fill(c,np.array([Q[-1]+d*L,Q[-1]+e*L*.75-d*L*.3,Q[-1]-e*L*.75-d*L*.3]),s.col,1)
def fill(c,P,col,a):
    x0,y0=np.maximum(P.min(0).astype(int)-2,0);x1,y1=np.minimum(P.max(0).astype(int)+3,(W,H))
    if x1<=x0 or y1<=y0 or a<=0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.round((P-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255*a)[...,None];R=c[y0:y1,x0:x1];R*=1-m;R+=m*np.array(col,np.float32)
def Cross(x,y,r,on,w=26,col=RED): return [Stroke([(x-r,y-r*.8),(x+r*.1,y+r*.05),(x+r,y+r*.85)],on,6,w,col),Stroke([(x+r*.95,y-r*.9),(x,y),(x-r*.95,y+r*.8)],on+6,6,w,col)]
def Ring(x,y,rx,ry,on,w=13,col=RED,dur=13): q=np.linspace(-2.2,4.5,40);return [Stroke([(x+rx*np.cos(a)*(1+.05*np.sin(a*1.5)),y+ry*np.sin(a)) for a in q],on,dur,w,col)]
class Grid:
    """n drawn figures appear one after another; `out` = [(index, frame)] struck through."""
    def __init__(s,icon,pts,h,on,per=1.,out=(),op=1.,fly=0): s.a=icon;s.pts,s.h,s.on,s.per,s.out,s.op,s.fly=pts,h,on,per,dict(out),op,fly
    def draw(s,c,f,cam,O):
        h,w=s.a.shape[:2];k=s.h/h
        for i,(x,y) in enumerate(s.pts):
            a=f-s.on-i*s.per
            if a<=0: break
            u=min(1,a/7);g=s.op;o=s.out.get(i);dy=0
            if o is not None and f>=o: v=min(1,(f-o)/12);g*=1-.86*v;dy=0
            put(c,s.a,cam@M(O[0]+x,O[1]+y+dy,k*max(.05,back(u)))@M(-w/2,-h),g)
            if o is not None and f>=o:
                for q in Cross(x,y-s.h*.5,s.h*.30,o,s.h*.06): q.draw(c,f,cam,O)
class Timeline:
    def __init__(s,x,y,w,y0,y1,on,end,marks=(),step=1,col=INKC): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        if f<s.on: return
        u=ramp(f,s.on,s.on+14);X=lambda v:s.x-s.w/2+s.w*(v-s.y0)/(s.y1-s.y0);z=cam[0,0];L=lambda a,b,w_,col,g=1.:poly(c,tr(cam,np.array([a,b],float)+O),w_*z,col,g)
        L((X(s.y0),s.y),(X(s.y0)+s.w*u,s.y),9,s.col)
        for v in range(s.y0,s.y1+1,s.step):
            if (v-s.y0)/(s.y1-s.y0)<=u: L((X(v),s.y-16),(X(v),s.y+16),6,s.col)
        p=ramp(f,s.on+8,s.end);L((X(s.y0),s.y),(X(s.y0)+s.w*p,s.y),20,RED)
        q=np.linspace(0,6.29,24);fill(c,tr(cam,np.stack([X(s.y0)+s.w*p+22*np.cos(q),s.y+22*np.sin(q)],1)+O),RED,min(1,(f-s.on)/8))
        for v,t,dy in s.marks:
            on=s.on+8+(s.end-s.on-8)*np.interp((v-s.y0)/(s.y1-s.y0),sm(np.linspace(0,1,50)),np.linspace(0,1,50))
            Text(t,X(v),s.y+dy,58,on-2).draw(c,f,cam,O)
class Graph:
    """Hand-drawn chart line inside two axes."""
    def __init__(s,x,y,w,h,V,on,end,col=RED): s.x,s.y,s.w,s.h=x,y,w,h;s.on=on;s.ax=Stroke([(x-w/2,y-h),(x-w/2,y),(x+w/2,y)],on,10,10,INKC,curve=False);s.ax.P=np.vstack([np.linspace((x-w/2,y-h),(x-w/2,y),50),np.linspace((x-w/2,y),(x+w/2,y),70)]);s.l=Stroke([(x-w/2+w*i/(len(V)-1),y-h*v) for i,v in enumerate(V)],on+6,end-on-6,17,col,head=True)
    def draw(s,c,f,cam,O): s.ax.draw(c,f,cam,O);s.l.draw(c,f,cam,O)
class Script:
    """Lines of medieval-looking handwriting that write themselves (illegible on purpose)."""
    def __init__(s,x,y,w,n,gap,on,end,skew=0.,col=(.16,.14,.22),amp=11):
        r=rng(f'scr{x}{y}');s.L=[];s.on,s.end,s.col=on,end,col
        for i in range(n):
            q=0;l=w*(1 if i<n-1 else .55)
            while q<l:                                      # one word: joined letters with small loops, tall strokes and tails
                N_=int(r.integers(2,7));lw=amp*1.15;t=np.linspace(0,1,9)[:-1];X=[];Y=[];px_=q
                for j in range(N_):
                    k=r.random();W_=lw*r.uniform(.8,1.25);h=amp*(2.5 if k<.16 else 1.15)*r.uniform(.85,1.1);d=amp*1.5 if .16<=k<.27 else 0.;lp=.42 if k<.62 else -.10
                    X.append(px_+W_*t+lp*W_*np.sin(2*np.pi*t));Y.append(-h*(1-np.cos(2*np.pi*t))/2+d*np.clip(np.sin(2*np.pi*t-2.2),0,1));px_+=W_
                X=np.r_[np.concatenate(X),px_+lw*.4];Y=np.r_[np.concatenate(Y),-amp*.35]+y+i*gap+amp*.5;X=x-w/2+X+.22*(y+i*gap-Y);s.L.append(np.stack([X+skew*(Y-y),Y],1));q=px_+amp*1.5
    def draw(s,c,f,cam,O):
        u=np.clip((f-s.on)/(s.end-s.on),0,1)*len(s.L)
        for i,P in enumerate(s.L):
            if i>=u: break
            m=max(2,int(len(P)*min(1,u-i)));poly(c,tr(cam,P[:m]+O),3.4*cam[0,0],s.col,.85)
class Fly:
    """Many small copies of a picture spreading out (multiplying wolves, crosses, windows)."""
    def __init__(s,a,pts,h,on,per=2.,frm=None): s.a,s.pts,s.h,s.on,s.per,s.frm=a,pts,h,on,per,frm
    def draw(s,c,f,cam,O):
        h,w=s.a.shape[:2]
        for i,(x,y) in enumerate(s.pts):
            a=(f-s.on-i*s.per)/12
            if a<=0: break
            u=sm(min(1,a));X,Y=(x,y) if s.frm is None else (s.frm[0]+(x-s.frm[0])*u,s.frm[1]+(y-s.frm[1])*u-90*np.sin(np.pi*u));put(c,s.a,cam@M(O[0]+X,O[1]+Y,s.h/h*(.2+.8*u))@M(-w/2,-h),min(1,a*3))
class Glow:
    def __init__(s,x,y,r,on,col=(.25,.62,1.),amp=.4,off=None,fl=1.): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        g=s.amp*ramp(f,s.on,s.on+8)*(1 if not s.off else 1-ramp(f,s.off,s.off+6))*(1+s.fl*(.10*np.sin(f*.9)+.07*np.sin(f*2.3)));
        if g<=0: return
        X,Y=tr(cam,[(O[0]+s.x,O[1]+s.y)])[0];Rr=s.r*cam[0,0];x0,y0,x1,y1=max(int(X-Rr*2.6),0),max(int(Y-Rr*2.6),0),min(int(X+Rr*2.6),W),min(int(Y+Rr*2.6),H)
        if x1<=x0 or y1<=y0: return
        yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);m=np.exp(-((xx-X)**2+(yy-Y)**2)/(2*(Rr*.62)**2))[...,None]*g;Q=c[y0:y1,x0:x1];Q+=m*np.array(s.col,np.float32)*(1-Q*.45)
class Flame:
    def __init__(s,x,y,h,on,off=None): s.__dict__.update(locals());s.g=Glow(x,y-h*.4,h*3.2,on,(.12,.50,.95),.36,off)
    def draw(s,c,f,cam,O):
        if f<s.on or (s.off and f>=s.off): return
        s.g.draw(c,f,cam,O);X,Y=tr(cam,[(O[0]+s.x,O[1]+s.y)])[0];z=cam[0,0];g=min(1,(f-s.on+1)/4)*(1+.10*np.sin(f*.9+s.x)+.06*np.sin(f*2.1));L=s.h*z*g;w=s.h*.21*z*g;q=np.linspace(0,1,14);ln=np.sin(f*.35+s.y)*s.h*.1*z;b=np.sin(np.pi*q)**.8*(1-q*.55);px=np.r_[w*b,(-w*b)[::-1]]+np.r_[ln*q**2,(ln*q**2)[::-1]];py=np.r_[-L*q,(-L*q)[::-1]];fill(c,np.stack([X+px,Y+py],1),(.30,.72,1.),1);fill(c,np.stack([X+px*.5,Y+py*.62],1),(.82,.97,1.),1)
class Dust:
    """Thrown particles: dirt, snow, sparks, ash. mode up|fall."""
    def __init__(s,x,y,on,end,n=50,col=(.18,.27,.38),vx=(-16,-4),vy=(-22,-8),g=1.1,sz=(4,14),life=22,spread=60): s.__dict__.update(locals());s.r=rng(f'dust{x}{y}{on}').random((n,6))
    def draw(s,c,f,cam,O):
        z=cam[0,0]
        for a in s.r:
            t=s.on+a[0]*max(1,s.end-s.on);b=f-t
            if not 0<=b<s.life: continue
            vx=s.vx[0]+a[1]*(s.vx[1]-s.vx[0]);vy=s.vy[0]+a[2]*(s.vy[1]-s.vy[0]);X,Y=tr(cam,[(O[0]+s.x+(a[3]-.5)*s.spread+vx*b,O[1]+s.y+vy*b+s.g*b*b/2)])[0];r=(s.sz[0]+a[4]*(s.sz[1]-s.sz[0]))*z;q=np.linspace(0,6.28,7)[:-1]+a[5]*6+b*.2;fill(c,np.stack([X+r*np.cos(q),Y+r*.75*np.sin(q)],1),s.col,1-(b/s.life)**2)
class Mist:
    """Two slow drifting fog bands."""
    def __init__(s,y,h,on,col=(.86,.88,.86),amp=.6,w=3000,name='mist',end=None):
        s.y,s.on,s.amp,s.w,s.end=y,on,amp,w,end;n=noise(300,1000,260,rng(name),4);yy=np.linspace(-1,1,300)[:,None];xx=np.linspace(-1,1,1000)[None];a=np.clip((n-.30)*2.6,0,1)*np.clip(1-yy**2,0,1)*np.clip((1-abs(xx))*4,0,1);s.p=np.dstack([np.ones((300,1000,3))*np.array(col)*a[...,None],a]).astype(np.float32);s.h=h
    def draw(s,c,f,cam,O):
        g=s.amp*ramp(f,s.on,s.on+60)
        for i in(0,1): dx=(f-s.on)*(.9 if i else -.7);put(c,s.p if i else s.p[:,::-1],cam@np.array([[s.w/1000,0,O[0]+dx-s.w/2],[0,s.h/300,O[1]+s.y+(i*50)-s.h/2],[0,0,1.]]),g)
class Flash:
    """Whole-picture colour hit (used once or twice)."""
    def __init__(s,on,col,amp=.6,dur=10,hold=0): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        a=f-s.on
        if a<0: return
        g=s.amp*(1 if a<s.hold else max(0,1-(a-s.hold)/s.dur))
        if g>0: c*=1-g;c+=g*np.array(s.col,np.float32)
class Snow:
    def __init__(s,x0,x1,on,amt=.5,seed='s'): s.__dict__.update(locals())
    def draw(s,c,f,cam,O):
        if f<s.on: return
        a=tr(cam,[(O[0]+s.x0,0)])[0,0];b=tr(cam,[(O[0]+s.x1,0)])[0,0]
        if b<0 or a>W: return
        t=c.copy();snow(t,f,s.amt,seed=s.seed);m=np.clip((np.arange(W)-a)/200,0,1)*np.clip((b-np.arange(W))/200,0,1);c+=(t-c)*m[None,:,None].astype(np.float32)
# ---------------------------------------------------------------- icons cut from ink
def shape(P,w,h,col=(.08,.06,.07),name='i'):
    m=np.zeros((h*2,w*2),np.uint8)
    for q in P: cv2.fillPoly(m,[np.round(spline_closed(q)*2*16).astype(np.int32)] if len(q)>4 else [np.round(np.array(q,float)*2*16).astype(np.int32)],255,cv2.LINE_AA,4)
    a=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255;return np.dstack([np.ones((h,w,3),np.float32)*np.array(col,np.float32)*a[...,None],a]).astype(np.float32)
def spline_closed(P,n=8):
    P=np.asarray(P,float);o=[];N=len(P)
    for i in range(N):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N];t=np.linspace(0,1,n,endpoint=False)[:,None];o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return np.vstack(o)
PERSON=shape([[(50,4),(66,12),(70,30),(64,46),(82,60),(90,110),(80,112),(84,168),(16,168),(20,112),(10,110),(18,60),(36,46),(30,30),(34,12)],[(28,160),(46,160),(44,206),(24,206)],[(54,160),(72,160),(76,206),(56,206)]],100,210)
CROSSI=shape([[(42,4),(56,4),(56,150),(42,150)],[(14,40),(86,38),(86,52),(14,54)]],100,152,(.10,.12,.16))
COIN=np.dstack([np.zeros((60,160,3),np.float32),np.zeros((60,160),np.float32)])
_y,_x=np.mgrid[0:60,0:160].astype(np.float32)
for cy,cc in((36,(.08,.32,.50)),(24,(.25,.70,.92))): _a=np.clip((1-np.hypot((_x-80)/74,(_y-cy)/20))*18,0,1);COIN[...,:3]=COIN[...,:3]*(1-_a[...,None])+np.array(cc,np.float32)*_a[...,None];COIN[...,3]=np.maximum(COIN[...,3],_a)
_a=np.clip(1-abs(np.hypot((_x-80)/60,(_y-24)/14)-1)*9,0,1)*.6;COIN[...,:3]=COIN[...,:3]*(1-_a[...,None])+np.array((.08,.32,.50),np.float32)*_a[...,None]
def card(w,h,bar=(.20,.17,.70),lines=()):
    """Calendar leaf."""
    o=np.zeros((h,w,4),np.float32);cv2.rectangle(o,(6,6),(w-7,h-7),(.93,.97,.99,1),-1);n=noise(h,w,60,rng('card'),4);o[...,:3]*=(1+(n[...,None]-.5)*.12);cv2.rectangle(o,(6,6),(w-7,int(h*.2)),bar+(1,),-1);cv2.rectangle(o,(6,6),(w-7,h-7),(.1,.08,.09,1),7,cv2.LINE_AA)
    for t,y,s,col in lines:
        p,_=txt(t,s,col,'permanent-marker',None);p=cv2.resize(p,None,fx=1/1.5,fy=1/1.5,interpolation=cv2.INTER_AREA);hh,ww=p.shape[:2];x0,y0=(w-ww)//2,int(y-hh/2);a0,b0=max(0,-x0),max(0,-y0);q=p[b0:min(hh,h-y0),a0:min(ww,w-x0)];R=o[max(y0,0):max(y0,0)+q.shape[0],max(x0,0):max(x0,0)+q.shape[1]];R*=1-q[...,3:];R+=q
    return np.clip(o,0,1)
class Leaves:
    """Calendar leaves torn off one after another; the last one stays."""
    def __init__(s,cards,x,y,w,times): s.c,s.x,s.y,s.w,s.t=cards,x,y,w,times
    def draw(s,c,f,cam,O):
        if f<s.t[0]: return
        n=max(i for i,t in enumerate(s.t) if t<=f);h0,w0=s.c[0].shape[:2];k=s.w/w0;u=back(min(1,(f-s.t[0]+1)/9)) if n==0 else 1;put(c,s.c[n],cam@M(O[0]+s.x,O[1]+s.y,k*u)@M(-w0/2,-h0/2))
        for i in range(max(1,n-1),n+1):
            a=(f-s.t[i])/16
            if 0<=a<1: put(c,s.c[i-1],cam@M(O[0]+s.x+520*a*(1 if i%2 else -1),O[1]+s.y-260*a+760*a*a,k,a*(1.4 if i%2 else -1.3))@M(-w0/2,-h0/2),1-a**3)
# ---------------------------------------------------------------- maps
@functools.lru_cache(2)
def geo():
    t=json.load(open(f'{HERE}/../sankara/geo/countries-10m.json'));s,tr_=t['transform']['scale'],t['transform']['translate'];A=[]
    for a in t['arcs']: A.append(np.cumsum(np.array(a,float),0)*s+tr_)
    out={}
    for g in t['objects']['countries']['geometries']:
        P=[]
        for poly_ in(g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']] if g['type']=='Polygon' else []):
            r=poly_[0];P.append(np.vstack([A[i] if i>=0 else A[~i][::-1] for i in r]))
        out[g['properties']['name']]=P
    return out
LON0,LON1,LAT0,LAT1=-10.5,12.5,41.0,56.0
def ll(lon,lat,w=2400): k=w/(LON1-LON0);my=lambda a:np.degrees(np.log(np.tan(np.pi/4+np.radians(a)/2)));return ((lon-LON0)*k-w/2,(my(48.7)-my(lat))*k)
@functools.lru_cache(2)
def landmap(sea='#A9C4CB',land='#EAD9AE',fr='#D9B978'):
    """Parchment map of France and its neighbours from Natural Earth outlines, painted."""
    w,h=2400,1800;im=np.ones((h,w,3),np.float32)*hexc(sea);n=noise(h,w,300,rng('sea'),5)[...,None];im*=1+(n-.5)*.22;S_=lambda P:np.array([ll(*p) for p in P])+(w/2,h/2)
    def lay(P,col,line):
        nonlocal im
        m=np.zeros((h,w),np.uint8)
        for p in P: q=S_(p); cv2.fillPoly(m,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
        m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1)[...,None];im=im*(1-m)+np.array(hexc(col),np.float32)*(1+(n-.5)*.3)*m;l=np.zeros((h,w),np.uint8)
        for p in P: cv2.polylines(l,[np.round(S_(p)*16).astype(np.int32)],True,255,line,cv2.LINE_AA,4)
        l=(l.astype(np.float32)/255)[...,None];im=im*(1-l)+np.array((.16,.18,.25),np.float32)*l
    G=geo();big=lambda P:[p for p in P if np.ptp(p[:,0])>.12 and p[:,0].max()>-12 and p[:,1].min()>35]
    for k in('United Kingdom','Ireland','Spain','Portugal','Italy','Switzerland','Germany','Belgium','Luxembourg','Netherlands','Austria','Denmark','Czechia'):
        if k in G: lay(big(G[k]),land,1)
    lay(big(G['France']),fr,6);a=edge_fade(l=.05,r=.05,t=.06,b=.06,name='map')(h,w);return np.dstack([np.clip(im,0,1),a]).astype(np.float32)
@functools.lru_cache(1)
def francemask():
    m=np.zeros((1800,2400),np.uint8)
    for p in geo()['France']:
        if p[:,1].min()>35 and p[:,0].max()>-12: cv2.fillPoly(m,[np.round((np.array([ll(*q) for q in p])+(1200,900))*16).astype(np.int32)],255,cv2.LINE_AA,4)
    return m.astype(np.float32)/255
@functools.lru_cache(1)
def parismap():
    """Paris around 1439, drawn by hand from the known layout: Seine with the island, wall ring, the hill of Montmartre to the north, gates."""
    w,h=2400,1500;n=noise(h,w,260,rng('pm'),5)[...,None];im=np.ones((h,w,3),np.float32)*hexc('#DDE0B4')*(1+(n-.5)*.35);r=rng('pmap')
    def area(P,col,line=5,lc=(.14,.15,.2)):
        nonlocal im
        m=np.zeros((h,w),np.uint8);q=np.round(np.asarray(P)*16).astype(np.int32);cv2.fillPoly(m,[q],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255)[...,None];im=im*(1-m)+hexc(col)*(1+(n-.5)*.25)*m
        if line: l=np.zeros((h,w),np.uint8);cv2.polylines(l,[q],True,255,line,cv2.LINE_AA,4);l=(l/255.)[...,None].astype(np.float32);im=im*(1-l)+np.array(lc,np.float32)*l
    q=np.linspace(0,2*np.pi,60)[:-1];area(np.stack([1230+560*np.cos(q)*(1+.05*np.sin(3*q)),860+420*np.sin(q)*(1+.04*np.cos(5*q))],1),'#E9D3A6',16,(.33,.36,.42))
    for a in np.linspace(0,2*np.pi,26)[:-1]: x,y=1230+560*np.cos(a)*(1+.05*np.sin(3*a)),860+420*np.sin(a)*(1+.04*np.cos(5*a));area(np.stack([x+17*np.cos(q),y+17*np.sin(q)],1),'#B9B4AA',5)
    R=spline([(2400,1240),(1950,1130),(1650,1010),(1350,935),(1050,900),(760,960),(480,1130),(200,1180),(0,1090)],200);d=np.gradient(R,axis=0);N=np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None];area(np.vstack([R+N*42,(R-N*42)[::-1]]),'#8FBCCB',5)
    area(np.stack([1290+105*np.cos(q),925+27*np.sin(q)],1),'#E9D3A6',4)
    for _ in range(330):
        a,b=r.uniform(0,6.28),np.sqrt(r.random())*.86;x,y=1230+540*b*np.cos(a),860+400*b*np.sin(a)
        if np.hypot(R[:,0]-x,R[:,1]-y).min()<64: continue
        s=r.uniform(9,16);area([(x-s,y),(x-s,y-s),(x,y-s*2),(x+s,y-s),(x+s,y)],['#B5563C','#C97B4A','#8D8F9C'][r.integers(3)],2)
    area(spline([(620,470),(740,330),(900,270),(1060,330),(1180,470),(900,500),(620,470)],60),'#A9BE78',5)
    for i in range(7): x=700+i*66;poly_=[(x,455),(x+22,385+abs(i-3)*13)];cv2.line(im,poly_[0],poly_[1],(.25,.42,.33),4,cv2.LINE_AA)
    area([(885,275),(885,225),(905,190),(925,225),(925,275)],'#CFC8BC',4)
    for x,y in((300,300),(420,420),(1900,320),(2080,460),(1700,240),(2150,900),(180,700),(500,1330),(1500,1400),(2000,1350),(1050,1400)):
        for _ in range(9): X,Y=x+r.uniform(-90,90),y+r.uniform(-45,45);s=r.uniform(18,34);area(np.stack([X+s*.75*np.cos(q),Y+s*np.sin(q)],1),'#6E8F5F',3)
    return np.dstack([np.clip(im,0,1),edge_fade(l=.05,r=.05,t=.07,b=.07,name='pmp')(h,w)]).astype(np.float32)
PM=lambda x,y:(x-1200,y-750)
