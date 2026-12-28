"""Tools for the second version of Thames Torso Killer, on the Paris Wolves engine: people painted in natural poses, painted walking steps, light, chalk and water."""
from stage import *
import birds,blink,puppet
from living import EYES_,JOINTS,CUTS_
blink.EYES.clear();blink.EYES.update(EYES_);show.CUTS.update(CUTS_)
for k_,L_ in JOINTS.items():
    puppet.J.pop(k_,None)
    for a_ in L_: puppet.j(k_,*a_[:3],a_[3],**a_[4])
INK=(.085,.07,.065)
class Dark:
    """Darkness with holes of light: lights = [(x,y,r,t_on,t_off,strength)] or a function of time."""
    def __init__(s,L,amt=.80,t0=0,t1=1e6,box=(1450,820),col=(.10,.07,.05),warm=(.55,.86,1.12)): s.L=L;s.a=amt;s.t0,s.t1=t0,t1;s.b=box;s.o=tuple(O);s.col=np.array(col,np.float32);s.w=np.array(warm,np.float32);s.sfx=[]
    def draw(s,c,f,cam):
        t=f/24;a=s.a*float(sm((t-s.t0)/.7))*(1-float(sm((t-s.t1)/.5)))
        if a<=0: return
        q=8;Y,X=np.mgrid[0:H//q,0:W//q].astype(np.float32);X=X*q+q/2;Y=Y*q+q/2;I=np.linalg.inv(cam);wx=I[0,0]*X+I[0,2]-s.o[0];wy=I[1,1]*Y+I[1,2]-s.o[1]
        e=np.clip((s.b[0]-np.abs(wx))/300,0,1)*np.clip((s.b[1]-np.abs(wy))/220,0,1);l=np.zeros_like(wx)
        for x,y,r,p in (s.L(t) if callable(s.L) else s.L): d=np.hypot(wx-x,(wy-y)*1.08)/max(r,1);l=np.maximum(l,p*np.clip(1.15-d,0,1)**.8)
        l=np.clip(l,0,1);k=a*e*(1-l);k=cv2.resize(k,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];g=cv2.resize(l*e*a*.38,(W,H),interpolation=cv2.INTER_LINEAR)[...,None];c*=1-k;c+=k*s.col;c*=1+g*(s.w-1)
class Cx:
    """Vector drawing in scene coordinates: g(cx, t)."""
    def __init__(s,g,t0,t1=1e6,sfx=(),op=1.): s.g=g;s.t0,s.t1=F(t0),t1*24;s.o=tuple(O);s.sfx=list(sfx);s.op=op
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1 or show.STUB: return
        a=np.zeros((H,W,4),np.uint8);sf=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,W,H);cx=cairo.Context(sf);T=cam@mv(*s.o);cx.set_matrix(cairo.Matrix(T[0,0],T[1,0],T[0,1],T[1,1],T[0,2],T[1,2]));s.g(cx,f/24);sf.flush();m=np.nonzero(a[...,3].any(1))[0]
        if not len(m): return
        y0,y1=m[0],m[-1]+1;v=a[y0:y1].astype(np.float32)/255;o=s.op(f/24) if callable(s.op) else s.op;c[y0:y1]*=1-v[...,3:]*o;c[y0:y1]+=v[...,:3]*o
def waves(y0,y1,x0=-1300,x1=1300,t0=0,col=(.30,.44,.50)):
    r=rng('wv'+str(y0));L=[(r.uniform(x0,x1),r.random()**.8,r.uniform(50,210),r.random()*6) for _ in range(95)]
    def g(cx,t):
        cx.set_line_cap(1)
        for x,v,l,p in L:
            y=y0+(y1-y0)*v;q=(x+(t-t0)*(12+34*v)-x0)%(x1-x0)+x0;e=min(1,(q-x0)/200,(x1-q)/200)*min(1,max(0,(t-t0)*2));s=.45+v;b=3*math.sin(t*2.2+p);cx.set_source_rgba(*col,.55*e);cx.set_line_width(3.5*s);cx.move_to(q-l*s/2,y+b);cx.curve_to(q-l*s*.2,y-9*s+b,q+l*s*.2,y+9*s+b,q+l*s/2,y+b);cx.stroke()
    return g
def paper_(cx,x,y,a,s,head=None):
    cx.save();cx.translate(x,y);cx.rotate(a);cx.scale(s,s);lines(cx,[(-60,-80),(60,-80),(60,80),(-60,80)],5,INK,True,(.95,.92,.82));cx.set_source_rgb(.25,.22,.2);cx.rectangle(-48,-70,96,16);cx.fill();cx.rectangle(-48,-44,42,46);cx.fill();cx.set_line_width(3)
    for i in range(6): cx.move_to(6,-42+i*9);cx.line_to(48,-42+i*9)
    for i in range(7): cx.move_to(-48,14+i*9);cx.line_to(48,14+i*9)
    cx.stroke();cx.restore()
def smoke(P_,t0,col=(.55,.55,.56)):
    def g(cx,t):
        for j,(x,y) in enumerate(P_):
            for i in range(9):
                u=((t-t0)*.22+i/9+j*.05)%1
                if (t-t0)*.22<u-.02 and t-t0<4.5 and u>(t-t0)*.22: continue
                cx.arc(x+90*u*u+14*math.sin(u*9+i),y-190*u,9+34*u,0,7);cx.set_source_rgba(*col,.42*(1-u)*min(1,u*8));cx.fill()
    return g
def drips(P_):
    def g(cx,t):
        cx.set_line_cap(1)
        for i,(x,y0,y1) in enumerate(P_):
            u=(t*.55+i*.37)%1
            if u<.42: y=y0+(y1-y0)*(u/.42)**2;cx.set_source_rgba(.72,.88,.90,.75);cx.set_line_width(5);cx.move_to(x,y-22*u-4);cx.line_to(x,y);cx.stroke()
            elif u<.9:
                v=(u-.42)/.48;cx.set_line_width(4);cx.set_source_rgba(.62,.82,.84,.7*(1-v))
                for r in(1,.55): cx.save();cx.translate(x,y1);cx.scale(1,.26);cx.arc(0,0,8+80*v*r,0,7);cx.restore();cx.stroke()
    return g
class Chalk:
    """White chalk figure on the dark: the woman; head, arms and legs are wiped away on the words."""
    def __init__(s,x,y,h,t0,wipes): s.v=(O[0]+x,O[1]+y,h,t0,wipes);s.sfx=[('swish',t,.45) for t in wipes.values()]
    def draw(s,c,f,cam):
        t=f/24;x,y,h,t0,wp=s.v
        if t<t0 or show.STUB: return
        p=pup('wom');k=h/(p.ground-p.j['top']);A=cam@np.array([[k,0,x-k*p.mid[0]],[0,k,y-k*p.ground],[0,0,1.]])
        if not hasattr(s,'m'):
            a=np.zeros((1080,1080,4),np.uint8);S_=1080/1200;out={}
            def lay(fn):
                a=np.zeros((1080,1080,4),np.uint8);sf=cairo.ImageSurface.create_for_data(a,cairo.FORMAT_ARGB32,1080,1080);cx=cairo.Context(sf);cx.scale(S_,S_);fn(cx);sf.flush();return a[...,3].astype(np.float32)/255
            z=dict(armN=(-32,-24,-20),armF=(32,24,20));p.draw_only=None;full=lay(lambda cx:p.draw(cx,z,(1,1,1)));G=p.G;arm=lay(lambda cx:p.draw(cx,z,(1,1,1)))
            keep=dict(G);p.G={q:v for q,v in G.items() if q=='body'};bod=lay(lambda cx:p.draw(cx,z,(1,1,1)));p.G=keep;Y=np.arange(1080)[:,None]/S_;ny=p.p['neck'][1]+6;hd=(Y<ny)*np.maximum(full,arm);bod=bod*(Y>=ny);bod=cv2.morphologyEx(bod,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(75,75)))*(Y<s.hipY(p))+bod*(Y>=s.hipY(p));lg=(Y>s.hipY(p))*bod;to=bod-lg;ar=np.clip(full-bod,0,1)*(Y>=ny);s.m=dict(torso=to,head=hd,legs=lg,arms=ar);s.S=S_;r=rng('chalk');n=noise(1080,1080,9,r,3);n2=noise(1080,1080,120,r,3);s.n=n;s.n2=ranked(n2,np.ones_like(n2,bool));s.u=full;X_=np.arange(1080)[None];Y_=np.arange(1080)[:,None];s.hat=np.clip((np.sin((X_+Y_*.8)*.33+5*s.n2)+.1)*1.6,0,1)*(.45+.55*(s.n>.42))
        tot=np.zeros((1080,1080),np.float32);fa=float(sm((t-t0)/.9))
        for q,m in s.m.items():
            g=1.
            if q in wp: g=1-np.clip(((t-wp[q])/.55*1.25-s.n2)/.2,0,1)
            tot+=m*g
        tot*=np.clip((fa*1.2-s.n2)/.14,0,1);ed=np.clip(tot-cv2.erode(tot,np.ones((9,9))),0,1);v=np.clip(tot*(.13+.30*s.hat)+ed,0,1)*(.72+.5*(s.n-.4));v=np.clip(v,0,1);put(c,np.dstack([v*.93,v*.97,v*1.,v]).astype(np.float32),A@np.diag([1/s.S,1/s.S,1.]))
    def hipY(s,p): return p.p['pel'][1]+(p.ground-p.p['pel'][1])*.18

class Man:
    """A person painted in one or more natural poses. poses = [(second, picture)], the first is painted in; later ones take over with a small wind-up and settle, as in Paris Wolves.
    Head and arms move at puppet.py joints, eyes blink. path(t) -> (dx,dy) carries the whole person. cut=True: is simply there (takes over from a walk)."""
    def __init__(s,poses,x,y,h,t1=None,flip=False,dur=.8,path=None,shade=None,cut=False,cues=(),kind='ink',seeds=4):
        s.P=[(F(t),k) for t,k in poses];s.k0=poses[0][1];s.x,s.y,s.h=O[0]+x,O[1]+y,h;s.t1=F(t1) if t1 else 10**9;s.fl=flip;s.path=path;s.sh=shade;s.cut=cut;s.cues=cues;s.kind=kind;s.R={};s.sfx=[] if cut else [('brush',poses[0][0]-.12,.10)]
        a=art(s.k0,kind);s.b0=art(s.k0,kind,box=True);s.q=h/a.shape[0];s.a0=a;s.t0=s.P[0][0]-(0 if cut else 7);s.on=s.t0+(0 if cut else int(dur*24)+4)
        if not cut:
            b=a if shade is None else shade(a);s.sp=Sprite(s.k0+str(poses[0][0]),b[:,::-1] if flip else b,s.x,s.y,a.shape[1]*s.q,s.t0,s.on,seeds=seeds)
    def rig(s,k):
        if k not in s.R: a=art(k,s.kind);a=a if s.sh is None else s.sh(a);b=art(k,s.kind,box=True);s.R[k]=(puppet.Rig(k,a,b,load(k).shape[0],premult=False),b)
        return s.R[k]
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1 or show.STUB: return
        t=f/24;dx,dy=s.path(t) if s.path else (0,0)
        if f<s.on: s.sp.draw(c,f,cam@mv(dx,dy));return
        T=[p for p in s.P if p[0]<=f] or [s.P[0]];tk,k=T[-1];nx=[p[0] for p in s.P if p[0]>f];z=f-tk if len(T)>1 else 99;y_=nx[0]-f if nx else 99
        sy=(1+.0065*np.sin(t*1.9+s.x))*(1+(.020*np.exp(-z/2.6)*np.cos(z*1.05) if z<14 else 0)-(.014*(4-y_)/4 if y_<4 else 0))
        r,b=s.rig(k);u=(f-max(tk,s.on))/24;E=[(x-b[0],y-b[1],p) for j,(x,y,p) in enumerate(blink.patches(k)) if blink.shut(s.k0+str(s.t0)+str(j),f)]
        if s.sh is not None: E=[(x,y,np.dstack([s.sh(np.dstack([p[...,:3]/np.maximum(p[...,3:],.01),p[...,3]]))[...,:3]*p[...,3:],p[...,3]])) for x,y,p in E]
        p=r.frame(u,[q-max(tk,s.on)/24 for q in s.cues],seed=k,eyes=E);w0=s.a0.shape[1];q=s.q;fx=np.diag([-1,1,1.])@mv(-w0,0) if s.fl else np.eye(3)
        g=load(s.k0).shape[1]/load(k).shape[1]
        put(c,p,cam@mv(s.x+dx-w0*q/2,s.y+dy)@np.diag([1,sy,1.])@np.diag([q,q,1.])@mv(0,-s.a0.shape[0])@fx@mv(b[0]*g-s.b0[0],b[1]*g-s.b0[1])@np.diag([g,g,1.])@mv(-r.pad,-r.pad))
def tone(m,add=(0,0,0)):
    m=np.array(m,np.float32);add=np.array(add,np.float32);return lambda a:np.dstack([np.clip(a[...,:3]*m+add,0,1),a[...,3]]).astype(np.float32)
def cloth(b,g,r):
    """Another coat for the same runner: clothes change colour, face and hands do not."""
    def f(p):
        c=p[...,:3];h=p.shape[0];skin=np.clip((c[...,2]-c[...,0]-.03)/.05,0,1)*np.clip((c[...,2]-.80)/.1,0,1);w=np.clip((np.arange(h)/h-.35)/.03,0,1)[:,None]*(1-skin);return np.dstack([np.clip(c*(1+w[...,None]*(np.array([b,g,r])-1)),0,1),p[...,3]]).astype(np.float32)
    return f
class Walk:
    """A walk or run in painted steps (guides.py). Ground speed follows the stride, so the feet do not slide. x = where he is at t0; h = height of the person."""
    def __init__(s,kind,x,y,h,t0,t1,dir=1,ph=0.,rate=1.,shade=None,flame=False):
        run=kind in('mr','mc');s.k=kind;s.x,s.y,s.h=O[0]+x,O[1]+y,h;s.t0,s.t1=F(t0),F(t1);s.d=dir;s.ph=ph;s.w=h/.80;s.per=(15 if run else 25)/rate;s.v=dir*(.825 if run else .383)*s.w/s.per;s.sh=shade;s.fl=flame;s.sfx=[]
    def at(s,t): return s.x-O[0]+s.v*(t*24-s.t0)
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1 or show.STUB: return
        L=steps(s.k);a=f-s.t0;p=L[int(((a/s.per+s.ph)%1)*len(L))]
        if s.sh is not None: p=s.sh(np.dstack([p[...,:3]/np.maximum(p[...,3:],.01),p[...,3]]));p=np.dstack([p[...,:3]*p[...,3:],p[...,3]]).astype(np.float32)
        h,w=p.shape[:2];k=s.w/w;x=s.x+s.v*a;put(c,p,cam@np.array([[k*s.d,0,x-s.d*s.w/2],[0,k,s.y-h*k*.912],[0,0,1.]]))
def candle_(o,k):
    """One steady candle in his fist, drawn over the painted one."""
    h,w=o.shape[:2];g=cv2.imread(f'{fx.RAW}/guide/{k}.png').astype(int);e=g.shape[0]/h;c=(abs(g-np.array([178,222,236])).max(2)<26).astype(np.uint8);c[:, :int(.52*g.shape[1])]=0;c=cv2.morphologyEx(c,cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(c)
    q=max([j for j in range(1,n) if st[j][4]>200 and st[j][3]>1.7*st[j][2] and st[j][2]<.06*g.shape[1]],key=lambda j:st[j][0],default=0)
    if not q: return o
    x,y,W,H,_=st[q]/e;d=(o[int(y):int(y+H*.8),int(x-W):int(x+2.2*W)].min(2)<.55).any(0);X=np.nonzero(d)[0]
    if len(X): x=int(x-W)+(X[0]+X[-1])/2-W/2
    u=o.copy();cv2.rectangle(u,(int(x-W*.75),int(y-H*.75)),(int(x+W*1.75),int(y+H*.86)),(1,1,1),-1)
    b=lambda P,col:cv2.fillPoly(u,[(np.array(P)*16).round().astype(np.int32)],col,cv2.LINE_AA,4)
    a,z=x+W*.02,x+W*.98;P=[(a,y+H*.9),(a,y+H*.14),(a+W*.2,y+H*.05),(z-W*.25,y+H*.08),(z,y+H*.02),(z,y+H*.9)];b(P,(.80,.93,.97));b([(z-W*.3,y+H*.1),(z,y+H*.04),(z,y+H*.9),(z-W*.22,y+H*.9)],(.62,.80,.88));cv2.polylines(u,[(np.array(P)*16).round().astype(np.int32)],False,(.09,.10,.12),max(2,round(2.4*w/640)),cv2.LINE_AA,4)
    m=(a+z)/2;cv2.line(u,(int(m),int(y+H*.05)),(int(m),int(y-H*.07)),(.1,.1,.12),2,cv2.LINE_AA);b([(m-W*.30,y-H*.10),(m-W*.22,y-H*.28),(m+W*.05,y-H*.56),(m+W*.27,y-H*.26),(m+W*.28,y-H*.10),(m,y-H*.02)],(.20,.68,.99));b([(m-W*.14,y-H*.10),(m,y-H*.32),(m+W*.14,y-H*.10),(m,y-H*.04)],(.72,.95,1.))
    return u
def tidy(k):
    """Cut a painted step out along its own ink line. The jointed guide only says which enclosed white is a gap and which is a white shirt."""
    o=cv2.imread(f'{fx.RAW}/{k}.png').astype(np.float32)/255
    if k[:2]=='lg': o=candle_(o,k)
    h,w=o.shape[:2];q=max(1,round(w/640));E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n*q+1,)*2)
    g=(cv2.resize(cv2.imread(f'{fx.RAW}/guide/{k}.png'),(w,h),interpolation=cv2.INTER_AREA).min(2)<248).astype(np.uint8);far=1-cv2.dilate(g,E(7))
    lo,sat=o.min(2),o.max(2)-o.min(2);ink=(lo<.90).astype(np.uint8);ink[(far>0)&(lo>.45)&(sat<.16)]=0                # floor shadow and paper specks
    ink[(cv2.dilate(g,E(2))==0)&(lo>.80)&(sat<.09)]=0
    ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,E(3));f=np.pad(1-ink,1,constant_values=1);n,l=cv2.connectedComponents(f,connectivity=4);l=l[1:-1,1:-1];out=np.zeros((h,w),bool)
    c=np.bincount(l.ravel(),minlength=n);b=np.bincount(l.ravel(),weights=(cv2.erode(g,E(4))).ravel().astype(float),minlength=n);b2=np.bincount(l.ravel(),weights=cv2.dilate(g,E(2)).ravel().astype(float),minlength=n);yy=np.bincount(l.ravel(),weights=np.repeat(np.arange(h),w).astype(float),minlength=n)/np.maximum(c,1);j0=cv2.connectedComponents(f,connectivity=4)[1][0,0]
    for j in range(1,n):
        if j==j0 or (c[j]>120*q*q and (b[j]<.6*c[j] if yy[j]>.6*h else b2[j]<.3*c[j])): out|=(l==j)
    T7=cv2.dilate(g,E(9));T7[int(.6*h):]=cv2.dilate(g,E(3))[int(.6*h):];out|=cv2.dilate(cv2.morphologyEx(((T7==0)&(lo>.86)&(sat<.08)).astype(np.uint8),cv2.MORPH_OPEN,E(2)),E(3))*(lo>.80)>0       # paper that a narrow gap had sealed in
    z=cv2.morphologyEx(((lo>.95)&(sat<.04)).astype(np.uint8),cv2.MORPH_OPEN,E(2));z[:int((2. if k[:2] in('mr','mc') else .66)*h)]=0;out|=cv2.dilate(z,E(3))*(lo>.80)>0       # nobody wears white below the knee
    m=(~out).astype(np.uint8);nn,L,st,_=cv2.connectedComponentsWithStats(m)
    if nn>1: m=(L==1+st[1:,4].argmax()).astype(np.uint8)
    a=cv2.GaussianBlur(cv2.erode(m,E(1)).astype(np.float32),(0,0),.9*q)[...,None];return np.dstack([o*a,a]).astype(np.float32)
@functools.lru_cache(8)
def steps(kind):
    """The eight painted steps; on each one sits the same painted head, so the face never changes."""
    L=[]
    for i in range(8):
        p=tidy(dict(mr6='mr2').get(f'{kind}{i}',f'{kind}{i}'));q=cv2.imread(f'{fx.RAW}/guide/{dict(mr6="mr2").get(kind+str(i),kind+str(i))}_h.png',-1)
        if q is not None: q=cv2.resize(q,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255;p=p*(1-q[...,3:])+q
        L.append(p)
    def zone(p,top): a=p[...,3]>.9;a[(slice(int(.56*p.shape[0]),None) if top else slice(0,int(.30*p.shape[0])))]=False;a[(slice(0,0) if top else slice(0,int(.60*p.shape[0])))]=False;return a&(p[...,:3].max(2)>.30)
    for top in(1,0):                                      # one shirt colour, one trouser colour through the whole cycle
        M_=[p[zone(p,top)][:,:3].mean(0) for p in L];T=np.mean(M_,0)
        for n,p in enumerate(L):
            h=p.shape[0];y=np.arange(h)/h;w=(np.clip((y-.30)/.03,0,1)*np.clip((.58-y)/.04,0,1) if top else np.clip((y-.54)/.04,0,1))[:,None,None]*np.clip((p[...,:3].max(2)-.2)/.15,0,1)[...,None];L[n]=np.dstack([np.minimum(p[...,:3]*(1+w*(T/M_[n]-1)),p[...,3:]),p[...,3]]).astype(np.float32)
    return L
