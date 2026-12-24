"""Drawn effects and lettering: ribbons, title, lightning, rain, snow, fireworks, wind, leaves, trail, matting, portrait build."""
import cv2, numpy as np, os, functools
from PIL import Image, ImageDraw, ImageFont
from engine import *
HERE=os.path.dirname(os.path.abspath(__file__)); RAW=os.environ.get('KRZ_RAW','/root/film/raw')
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],np.float32)/255
def font(n,s): return ImageFont.truetype(f'{HERE}/fonts/{n}.ttf',s)

# ---------------------------------------------------------------- mattes
def load(k): return cv2.imread(f'{RAW}/{k}.png').astype(np.float32)/255
def border_fill(solid):
    """Everything not reachable from the picture edge without crossing `solid`."""
    h,w=solid.shape;p=np.pad((~solid).astype(np.uint8),1,constant_values=1);n,l=cv2.connectedComponents(p,connectivity=4)
    return (l!=l[0,0])[1:-1,1:-1]
def ink(k,gap=7,thr=.045,fade=None,cut=()):
    """Cut an ink-and-wash part off white. Pale unpainted areas inside the contour stay solid; line gaps up to `gap` px are bridged."""
    i=load(k);h,w=i.shape[:2];bg=np.median(np.concatenate([i[:6].reshape(-1,3),i[:,:6].reshape(-1,3),i[:,-6:].reshape(-1,3)]),0);bg=np.maximum(bg,.9)
    d=np.abs(i-bg).max(2);s=d>thr;s=cv2.morphologyEx(s.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8))>0
    K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(gap,gap));c=cv2.dilate(s.astype(np.uint8),K)>0;m=cv2.erode(border_fill(c).astype(np.uint8),K)>0;m|=s
    n,l,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));keep=np.zeros(n,bool);keep[1:]=st[1:,4]>max(60,.0004*h*w);m=keep[l]
    if cut:                                                # enclosed background (between limbs and props), given by a point inside it
        n,l=cv2.connectedComponents((d<.10).astype(np.uint8),connectivity=4)
        for u,v in cut:
            j=l[int(v*h),int(u*w)]
            if j: m&=~(l==j)
    e=cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0
    a=np.where(e,1,np.where(m,np.clip(d/.35,0,1),0)).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),.6)
    c=np.clip((i-bg*(1-a[...,None]))/np.maximum(a[...,None],.08),0,1);c=np.where(a[...,None]>.98,i,c)
    if fade: a=a*fade(h,w)
    return np.dstack([c,a])
def wash(k,lo=.03,hi=.30,fade=None,soft=9):
    """Watercolour area: ragged pale edges become transparent, solid paint stays."""
    i=load(k);h,w=i.shape[:2];d=1-i.min(2);d2=cv2.GaussianBlur(d,(0,0),soft);a=np.clip((np.maximum(d,d2)-lo)/(hi-lo),0,1)
    c=np.clip((i-(1-a[...,None]))/np.maximum(a[...,None],.08),0,1)
    if fade: a=a*fade(h,w)
    return np.dstack([c,a.astype(np.float32)])
def sil(k,tint=(.05,.03,.04),holes=0,glow=None):
    """Black silhouette off white. Enclosed white spots smaller than `holes` (share of the picture) stay white: eyes, grins."""
    i=load(k);y=i.mean(2);h,w=y.shape;a=np.clip((.93-y)/.6,0,1);c=np.ones((h,w,3),np.float32)*np.array(tint,np.float32)
    col=i.max(2)-i.min(2)>.25;c[col]=i[col]
    if holes:
        n,l,st,_=cv2.connectedComponentsWithStats((y>.5).astype(np.uint8))
        for j in range(1,n):
            x0,y0,ww,hh,ar=st[j]
            if 25<ar<holes*h*w and x0>0 and y0>0 and x0+ww<w and y0+hh<h:
                m=cv2.GaussianBlur((l==j).astype(np.float32),(0,0),.8)
                a=np.maximum(a,np.minimum(1,m*2));c=c*(1-m[...,None])+m[...,None]*np.array((.94,.97,.98))
    return np.dstack([c,a]).astype(np.float32)
def edge_fade(l=0,t=0,r=0,b=0,name='e'):
    """Ragged dry-brush fade at chosen sides (share of width/height)."""
    def f(h,w):
        q=rng(name+str(w));n=noise(h,w,w/9,q,5)-.5;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx/=w;yy/=h;m=np.ones((h,w),np.float32)
        for v,s in((xx,l),(yy,t),(1-xx,r),(1-yy,b)):
            if s: m*=np.clip((v+n*s*1.7-s*.35)/(s*.35),0,1)
        return m
    return f
def blob(name,w,h,color,color2=None,rough=.55,mist=.0):
    """Free watercolour cloud."""
    r=rng(name);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot((xx/w-.5)*2,(yy/h-.5)*2);n=noise(h,w,w/5,r,6);n2=noise(h,w,w/28,r,4)
    a=np.clip((1-d+(n-.5)*rough*2+(n2-.5)*.35-.12)/.16,0,1)*np.clip((1-np.maximum(abs(xx/w-.5),abs(yy/h-.5))*2+(n-.5)*.5-.26)/.08,0,1);t=np.clip((noise(h,w,w/3,r,4)-.3)*2.2,0,1)[...,None]
    c=np.array(color,np.float32)*(1-t)+np.array(color2 if color2 is not None else color,np.float32)*t;c=c*(1+(n2[...,None]-.5)*.22)
    return np.dstack([np.clip(c,0,1),a*(1-mist*n)]).astype(np.float32)

# ---------------------------------------------------------------- lettering
@functools.lru_cache(None)
def ribbon_art(text,col,tail,ink):
    f=font('permanent-marker',92);x0,y0,x1,y1=f.getbbox(text);tw=x1-x0;bw=tw+110;bh=150;W2=bw+190;H2=bh+70
    im=Image.new('RGBA',(W2*2,H2*2));d=ImageDraw.Draw(im);S=2;p=lambda *q:[(a*S,b*S) for a,b in q];L=95
    dk=tuple(int(v*.55) for v in tail)
    for s in(0,1):
        X=(lambda a:W2-a) if s else (lambda a:a)
        d.polygon(p((X(4),44),(X(L+45),44),(X(L+45),bh+42),(X(10),bh+40),(X(38),bh/2+44)),fill=tail+(255,))
        d.polygon(p((X(L),bh+6),(X(L+45),bh+6),(X(L+45),bh+42)),fill=dk+(255,))
    d.polygon(p((L,10),(W2-L,4),(W2-L+3,bh+3),(L-3,bh+8)),fill=col+(255,))
    t=Image.new('RGBA',im.size);d=ImageDraw.Draw(t);d.text((W2,(bh+14)),text,font=font('permanent-marker',184),fill=ink+(255,),anchor='mm')
    q=lambda i:np.asarray(i.resize((W2,H2),Image.LANCZOS)).astype(np.float32)[...,[2,1,0,3]]/255
    return q(im),q(t),(L,W2-L)
def ribbon(c,cam,f,text,x,y,w,on,off,col,tail,ink=(24,14,20)):
    """Grow 10 f from a point below, open on frame `on`; collapse 8 f from `off` along the same path."""
    if f<on-10 or f>=off+8: return
    u=ramp(f,on-11,on) if f<off else 1-ramp(f,off,off+8)
    if u<=.02: return
    b,t,(l,r)=ribbon_art(text,col,tail,ink);h0,w0=b.shape[:2];k=w/w0
    j=b.copy();j[...,:3]*=j[...,3:];a=t[...,3:]
    s=.12+.88*u                                           # band scales; lettering keeps its size and is masked by the band
    tt=t.copy();tt[...,:3]*=a;M=np.array([[s/ (.55+.45*u)*0+ (.55+.45*u)/s,0,0],[0,(.55+.45*u)/s,0],[0,0,1.]])
    M[0,2]=w0/2*(1-M[0,0]);M[1,2]=h0/2*(1-M[1,1]);tt=cv2.warpAffine(tt,M[:2],(w0,h0),flags=cv2.INTER_LINEAR);tt[:,:l+4]=0;tt[:,r-4:]=0
    j=j*(1-tt[...,3:])+tt
    A=cam@np.array([[k*s,0,x-w*s/2],[0,k*s,y+(1-u)*h0*k*1.5-h0*k*s/2],[0,0,1.]]);put(c,j,A)
def put(c,p,A,op=1.):
    h,w=p.shape[:2];q=A@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1.]]);x0,y0=np.maximum(np.floor(q[:2].min(1)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(q[:2].max(1)).astype(int)+1,(W,H))
    if x1<=x0 or y1<=y0: return
    z=np.hypot(A[0,0],A[1,0])
    while z<.6 and min(p.shape[:2])>8: p=cv2.resize(p,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);A=A@np.diag([w/p.shape[1],h/p.shape[0],1.]);h,w=p.shape[:2];z*=2
    v=cv2.warpAffine(p,(np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]])@A)[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*op
    R=c[y0:y1,x0:x1];R*=1-v[...,3:];R+=v[...,:3]
@functools.lru_cache(None)
def title_art():
    S=2;im=Image.new('L',(W*S,H*S));
    def arch(t,cy,size,bend,gap):
        f=font('caesar-dressing',size*S);ws=[f.getlength(ch)+gap*S for ch in t];x=W*S/2-sum(ws)/2;r=rng(t)
        for ch,w in zip(t,ws):
            u=(x+w/2)/(W*S)*2-1;L=Image.new('L',(int(w+size*S),int(size*2.2*S)));ImageDraw.Draw(L).text((L.width/2,L.height/2),ch,font=f,fill=255,anchor='mm')
            L=L.rotate(-u*bend*55+r.uniform(-3,3),Image.BICUBIC);im.paste(255,(int(x+w/2-L.width/2),int((cy+u*u*bend*260+r.uniform(-9,9))*S-L.height/2)),L);x+=w
    arch('THE BEAST OF',330,190,.32,6);arch('GÉVAUDAN',660,350,.30,4)
    m=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255;r=rng('tt');n=noise(H,W,26,r,4)
    m=np.clip((m-.5+(n-.5)*.5)/.12+.5,0,1);return m,birth('title',n*0,m,seeds=26)

# ---------------------------------------------------------------- weather
def poly(c,pts,th,col,a,blur=0):
    """Antialiased line on its own strip."""
    pts=np.asarray(pts,np.float32);p=int(th*3+blur*4+4);x0,y0=np.maximum(pts.min(0).astype(int)-p,0);x1,y1=np.minimum(pts.max(0).astype(int)+p,(W,H))
    if x1<=x0 or y1<=y0 or a<=0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.polylines(m,[np.round((pts-(x0,y0))*16).astype(np.int32)],False,255,max(1,int(round(th))),cv2.LINE_AA,4)
    m=m.astype(np.float32)/255
    if blur: m=cv2.GaussianBlur(m,(0,0),blur)
    m=(m*a)[...,None];R=c[y0:y1,x0:x1];R*=1-m;R+=m*np.array(col,np.float32)
def bolt(c,cam,f,t0,name,p0,p1,lit=None):
    if not t0<=f<t0+13: return
    g=min(1,(f-t0+1)/8);a=1. if f<t0+9 else 1-(f-t0-8)/4.5;r=rng(name)
    def path(a0,a1,n,j):
        P=np.linspace(a0,a1,n).astype(np.float64);d=np.hypot(*(np.array(a1)-a0));P[1:-1]+=r.normal(0,d*j,(n-2,2));return P
    M=path(p0,p1,13,.045);B=[(M,9.)];
    for i in(4,6,8): e=M[i]+np.array([r.choice([-1,1])*r.uniform(110,230),r.uniform(120,230)]);B.append((path(M[i],e,6,.06),5.))
    if a>0: c+= (0.10*a*g)*(1-c)*np.array((1,1,.85))
    for k,(P,th) in enumerate(B):
        n=max(2,int(np.ceil(len(P)*min(1,g*1.0 if k==0 else max(0,(g-.4)/.6)))))
        if k and g<=.4: continue
        Q=(cam[:2,:2]@P[:n].T).T+cam[:2,2];z=cam[0,0];poly(c,Q,th*z*2.6,(1,1,.75),.35*a,9);poly(c,Q,th*z,(1,1,1),a)
def rain(c,f,amt,mask=None,seed='rain'):
    r=rng(seed)
    for i in range(int(150*amt)):
        x,y,z=r.random()*1.3,r.random(),r.uniform(.4,1);per=14/z;v=((f/per+y)%1.25)-.15;k=int(f/per+y);x=(x+.377*k)%1.3
        L=150*z;px,py=x*W-v*230,v*(H+300)-100;poly(c,[(px,py),(px-L*.24,py+L)],1.4+2.2*z,(1,.98,.93),.55*z*min(1,amt*1.3))
def snow(c,f,amt,seed='snow'):
    r=rng(seed)
    for i in range(int(170*amt)):
        x,y=r.random()*1.2,r.random();z=r.random()**2.2;per=(75-48*z);v=((f/per+y)%1.2)-.1;k=int(f/per+y);x=(x+.29*k)%1.2
        s=3+21*z;px=x*W-v*320+18*np.sin(f/11+i);py=v*H;a=(.9-.35*z)
        if not(-40<px<W+40): continue
        th=.5+i;pts=[(px+s*(.62*np.cos(q)*np.cos(.5)-1.1*np.sin(q)*np.sin(-.5))*(1+.18*np.sin(3*q+th)),py+s*(1.1*np.sin(q)*np.cos(.5)+.62*np.cos(q)*np.sin(-.5))*(1+.18*np.cos(2*q+th))) for q in np.linspace(0,6.28,11)[:-1]]
        P=np.array(pts);x0,y0=np.maximum(P.min(0).astype(int)-6,0);x1,y1=np.minimum(P.max(0).astype(int)+7,(W,H))
        if x1<=x0 or y1<=y0: continue
        m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.round((P-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4);m=m.astype(np.float32)/255
        if z>.55: m=cv2.GaussianBlur(m,(0,0),1+3*(z-.55))
        m=(m*a)[...,None];R=c[y0:y1,x0:x1];R*=1-m;R+=m*np.array((1,.99,.96))

# ---------------------------------------------------------------- fireworks: exact 96 f loop, four bursts
BURSTS=[(8,1240,250,150,'#D81BA0','#2C9C9C'),(33,1010,330,110,'#FF5340','#D9C21E'),(55,1330,470,95,'#FFB070','#B89A16'),(77,900,520,95,'#F4F08A','#C2503C')]
def burst_level(f,i):
    """Light thrown by burst i at local frame f."""
    a=(f-BURSTS[i][0])%96; return float(min(1,a/3)*np.exp(-max(0,a-6)/6)) if a<34 else 0.
def fireworks(c,cam,f):
    for i,(t,x,y,R0,dash,glow) in enumerate(BURSTS):
        a=(f-t)%96;r=rng(f'fw{i}');z=cam[0,0];X,Y=(cam@np.array([x,y,1.]))[:2];d,g=hexc(dash),hexc(glow)
        if a>=89:                                            # rocket trail, 7 f
            u=(a-88)/7;p=[(X+(1-v)*60*z*np.sin(v*1.4),Y+(1-v)*330*z) for v in np.linspace(max(0,u-.45),u,8)];poly(c,p,5*z,d*.6+.4,.9)
        if a<26:
            e=1-np.exp(-(a+1)/3.4);fa=float(np.clip((22-a)/14,0,1));RR=R0*z*(.35+.75*e)
            s=int(RR*2.2);x0,y0,x1,y1=max(int(X)-s,0),max(int(Y)-s,0),min(int(X)+s,W),min(int(Y)+s,H)
            if x1>x0 and y1>y0 and a>1:
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);m=np.exp(-((xx-X)**2+(yy-Y)**2)/(2*(RR*.45)**2))[...,None]*.75*fa*min(1,(a-1)/3);Q=c[y0:y1,x0:x1];Q*=1-m;Q+=m*g
            n=20
            for j in range(n):
                q=j/n*6.283+r.uniform(-.1,.1);k=r.uniform(.8,1.15);o=RR*k*1.5;l=RR*(.75 if a<5 else .28*max(.15,1-a/20))
                p=np.array([np.cos(q),np.sin(q)]);dr=np.array([0,a*a*.05*z]);poly(c,[np.array([X,Y])+p*(o-l)+dr,np.array([X,Y])+p*o+dr],(6 if a<5 else 4.5)*z,d,min(1,fa*1.25))

# ---------------------------------------------------------------- wind, leaves, red trail (all world space)
def spline(P,n=160):
    from scipy.interpolate import CubicSpline
    P=np.asarray(P,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return CubicSpline(t/t[-1],P)(np.linspace(0,1,n))
def stripe(name,P,w,h,width,color,soft=0,rough=.0,op=1.):
    """Tapered painted band along a spline as RGBA art of w x h."""
    S=spline(P,260);d=np.gradient(S,axis=0);N=np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None];u=np.linspace(0,1,260);wd=np.array([width(v) for v in u])[:,None]/2
    r=rng(name);wob=1+rough*(cv2.resize(r.random((1,24)).astype(np.float32),(260,1),interpolation=cv2.INTER_CUBIC)[0]-.5)[:,None]*2
    G=np.vstack([S+N*wd*wob,(S-N*wd*wob)[::-1]]);m=np.zeros((h,w),np.uint8);
    for i in range(259): cv2.fillConvexPoly(m,np.round(np.array([G[i],G[i+1],G[519-i-1],G[519-i]])*16).astype(np.int32),255,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),soft+.7);n=noise(h,w,40,r,4);c=np.array(color,np.float32)*(1+(n[...,None]-.5)*.16);return np.dstack([np.clip(c,0,1),m*op]).astype(np.float32)
@functools.lru_cache(None)
def leaf_art():
    m=np.zeros((120,240,4),np.float32);o=[(20+200*u,60-34*np.sin(np.pi*u)**.8) for u in np.linspace(0,1,30)]+[(20+200*u,60+30*np.sin(np.pi*u)) for u in np.linspace(1,0,30)]
    a=np.zeros((120,240),np.uint8);cv2.fillPoly(a,[np.round(np.array(o)*16).astype(np.int32)],255,cv2.LINE_AA,4);l=np.zeros_like(a);cv2.polylines(l,[np.round(np.array(o)*16).astype(np.int32)],True,255,4,cv2.LINE_AA,4)
    cv2.polylines(l,[np.array([(4,66),(90,58),(214,60)],np.int32)],False,255,4,cv2.LINE_AA);a=np.maximum(a,l).astype(np.float32)/255;l=(l/255.)[...,None]
    c=hexc('#8C9440')*(1-l)+hexc('#23261A')*l;return np.dstack([c*a[...,None],a]).astype(np.float32)
def leaves(c,cam,f,P,t0,size=70,per=85,n=4):
    S=spline(P,400)
    for i in range(n):
        g=(f-t0-i*per/n)
        if g<0: continue
        u=(g/per)%1;j=int(u*399);x,y=S[j];y+=26*np.sin(u*9+i*2)-20;q=np.sin(u*11+i*1.7)*1.1+.3;fl=.45+.55*abs(np.cos(u*8+i));k=size/240*(1+.25*(i%2));a=min(1,u*10,(1-u)*10)
        R=np.array([[np.cos(q),-np.sin(q),x],[np.sin(q),np.cos(q),y],[0,0,1.]])@np.diag([k,k*fl,1])@np.array([[1,0,-120],[0,1,-60],[0,0,1.]]);put(c,leaf_art(),cam@R,a)
