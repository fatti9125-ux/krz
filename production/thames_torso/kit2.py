"""More tools for 2:07 - 15:53: the Thames map, pins, jigsaw, stamps, sheets of paper, floating things, spoken-word times."""
import json,os
from kit import *
import kit
_W=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/vo/words.json'));P=Pic
def at(word,after):
    """Second at which a word is spoken (first time after `after`)."""
    n=lambda s:''.join(ch for ch in s.lower() if ch.isalnum())
    r=[(abs(a-after),a) for w,a,b in _W if abs(a-after)<6 and n(w).startswith(n(word))]
    if not r: raise KeyError(word,after)
    return min(r)[1]
# ---------------------------------------------------------------- the river
RIV=[(-.262,51.488),(-.245,51.484),(-.228,51.488),(-.222,51.474),(-.205,51.466),(-.188,51.461),(-.177,51.473),(-.170,51.481),(-.150,51.4845),(-.133,51.4845),(-.1245,51.489),(-.1225,51.501),(-.1185,51.5075),(-.104,51.5105),(-.088,51.5075),(-.075,51.505),(-.062,51.503),(-.052,51.507),(-.036,51.5075),(-.028,51.501),(-.027,51.490),(-.016,51.4835),(-.004,51.4865),(.0025,51.496),(-.002,51.504),(.007,51.5075),(.018,51.500),(.032,51.494),(.050,51.4945),(.068,51.499),(.082,51.507),(.105,51.5125),(.128,51.512),(.150,51.507),(.170,51.499),(.182,51.490),(.200,51.483),(.222,51.478),(.250,51.470),(.268,51.462)]
KX=4700.;KY=KX/.6225;C0=(.0,51.4965)
def ll2(lon,lat): return ((lon-C0[0])*KX,-(lat-C0[1])*KY)
PL=dict(rainham=(.176,51.4955),pimlico=(-.1335,51.4865),whitehall=(-.1235,51.502),horsley=(-.0745,51.5035),battersea=(-.160,51.481),chelsea=(-.168,51.4850),pinchin=(-.066,51.5125),whitechapel=(-.060,51.5185),westminster=(-.126,51.4995),towerbr=(-.075,51.5055),limehouse=(-.036,51.509),wapping=(-.058,51.505))
def pl(k): return ll2(*PL[k])
@functools.lru_cache(1)
def riverpts(): return np.array([ll2(*p) for p in RIV]) if False else spline([ll2(*p) for p in RIV],420)
@functools.lru_cache(1)
def tmap():
    w,h=2560,1300;n=noise(h,w,280,rng('tm'),5)[...,None];n2=noise(h,w,900,rng('tm2'),3)[...,None];im=np.ones((h,w,3),np.float32)*hexc('#E6DDB9')*(1+(n-.5)*.26);o=np.array([w/2,h/2]);r=rng('tmap')
    x=np.linspace(0,1,w)[None,:,None];im=im*(1-.35*np.clip((x-.62)*3,0,1)*np.clip(n2*1.6-.4,0,1))+hexc('#C4CFA0')*.35*np.clip((x-.62)*3,0,1)*np.clip(n2*1.6-.4,0,1)
    def area(P_,col,line=4,lc=(.16,.17,.22),a=1.):
        nonlocal im
        q=np.round(np.asarray(P_)*16).astype(np.int32);m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[q],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255*a)[...,None];im=im*(1-m)+hexc(col)*(1+(n-.5)*.3)*m
        if line: l=np.zeros((h,w),np.uint8);cv2.polylines(l,[q],True,255,line,cv2.LINE_AA,4);l=(l/255.*a)[...,None].astype(np.float32);im=im*(1-l)+np.array(lc,np.float32)*l
    R=riverpts()+o;d=np.gradient(R,axis=0);N=np.stack([-d[:,1],d[:,0]],1)/np.hypot(*d.T)[:,None];s=np.linspace(0,1,len(R));wd=(15+34*np.clip(s*1.15,0,1)**1.7)[:,None]
    q=np.linspace(0,6.283,26)[:-1];c=np.array(ll2(-.09,51.507))+o
    for i in range(900):                                          # the built-up city
        a,b=r.uniform(0,6.28),r.random()**.6;x_,y_=c[0]+900*b*np.cos(a),c[1]+430*b*np.sin(a);d_=np.hypot(R[:,0]-x_,R[:,1]-y_).min()
        if d_<48 or not(60<x_<w-60 and 60<y_<h-60): continue
        z=r.uniform(8,17);area([(x_-z,y_+z*.6),(x_-z,y_-z*.5),(x_,y_-z*1.2),(x_+z,y_-z*.5),(x_+z,y_+z*.6)],['#B9674A','#C98A5E','#97938F','#A9705A'][r.integers(4)],2,a=.75*(1-.5*b))
    for lon,lat,a,b in((-.165,51.507,120,62),(-.155,51.529,80,60),(-.152,51.478,62,26),(-.038,51.536,60,46),(-.002,51.4765,70,34)): g=np.array(ll2(lon,lat))+o;area(np.stack([g[0]+a*np.cos(q)*(1+.08*np.sin(3*q)),g[1]+b*np.sin(q)*(1+.08*np.cos(4*q))],1),'#9DB878',3)
    area(np.vstack([R+N*wd,(R-N*wd)[::-1]]),'#86B0C0',5)
    return np.dstack([np.clip(im,0,1),edge_fade(l=.05,r=.05,t=.08,b=.08,name='tmp')(h,w)]).astype(np.float32)
class Map:
    def __init__(s,t): s.sp=Sprite('tmap'+str(t),tmap(),O[0],O[1],2560,F(t)-18,F(t)+10,anchor=(.5,.5),seeds=5);s.sfx=[('page',t,.18)]
    def draw(s,c,f,cam): s.sp.draw(c,f,cam)
class Pin:
    """Red map pin that drops in, with a hand-lettered name."""
    def __init__(s,q,t,label=None,dx=0,dy=-130,size=46,off=None): x,y=pl(q) if isinstance(q,str) else q;s.x,s.y,s.t=x+O[0],y+O[1],F(t);s.tx=Text(label,x+dx,y+dy,size,F(t)+4,col=INKC) if label else None;s.o=np.array(O,float);s.sfx=[('pop',t,.18)]
    def draw(s,c,f,cam):
        a=f-s.t
        if a<0: return
        u=min(1,a/7);y=s.y-(1-u)**2*160;k=cam[0,0];q=np.linspace(-.62,np.pi+.62,20);r=20.
        shadow(c,cam,s.x,s.y+2,18*u);b=np.vstack([[(s.x,y)],np.stack([s.x+r*np.cos(q),y-46-r*np.sin(q)],1)]);T=tr(cam,b);fill(c,T,(.16,.13,.78),min(1,a/3));poly(c,np.vstack([T,T[:2]]),4.2*k,INKC,min(1,a/3));q=np.linspace(0,6.283,12);fill(c,tr(cam,np.stack([s.x+7.5*np.cos(q),y-47+7.5*np.sin(q)],1)),(.90,.95,.97),min(1,a/3))
        if s.tx: s.tx.draw(c,f,cam,s.o)
def along(a,b,t0,dur,w=10,col=RED,dash=26,head=True):
    """Route on the river from one place to another."""
    R=riverpts();i,j=[int(np.hypot(*(R-np.array(pl(k))).T).argmin()) for k in(a,b)];Q=R[i:j+1] if i<j else R[j:i+1][::-1];s=Stroke([tuple(Q[0]),tuple(Q[-1])],F(t0),int(dur*24),w,col,dash=dash,head=head);s.P=np.asarray(Q);return s
# ---------------------------------------------------------------- paper, stamps
def sheet(x,y,w,h,t,rot_=0.,col=(.95,.90,.78),bar=None,lines_=0,title=None,pic=None,drop=True):
    """A sheet of paper with ink edge. lines_ = rows of small print."""
    r=rng(f'sh{x}{y}');J=[r.uniform(.55,1) for _ in range(60)]
    def g(cx,tt):
        u=back(min(1,max(0,(tt-t)/.4)))
        if tt<t: return
        cx.save();cx.translate(x,y);cx.rotate(rot_);cx.scale(u,u);a,b=w/2,h/2;cx.set_source_rgba(.1,.08,.08,.22);cx.rectangle(-a+12,-b+14,w,h);cx.fill();lines(cx,[(-a,-b),(a,-b+5),(a-4,b),(-a+3,b-5)],6,INK,True,col)
        if bar: cx.set_source_rgb(*bar[1]);cx.rectangle(-a+4,-b+6,w-9,bar[0]);cx.fill()
        cx.set_source_rgba(.24,.21,.20,.75);cx.set_line_width(4);top=-b+(bar[0] if bar else 0)+(title[1]*1.9 if title else 40)
        for i in range(lines_): yy=top+i*21;cx.move_to(-a+34,yy);cx.line_to(-a+34+(w-68)*J[i%60],yy)
        cx.stroke();cx.restore()
    c_=Cx(g,t,sfx=[('paper',t,.22)])
    if not title: return c_
    return Group([c_,MG(Text(title[0],x,y-h/2+(bar[0] if bar else 0)+title[1]*.95,title[1],F(t+.3),col=INKC,edge=None,rot=rot_))])
class Group:
    """Several drawn things that belong together."""
    def __init__(s,L): s.L=L;s.sfx=[e for i in L for e in getattr(i,'sfx',())]
    def draw(s,c,f,cam):
        for i in s.L: i.draw(c,f,cam)
class Stamp:
    """Rubber stamp: comes down big, lands with a small shake."""
    def __init__(s,text,x,y,size,t,rot_=-.12,col=RED): s.a=(text,size,col);s.x,s.y,s.t,s.r=O[0]+x,O[1]+y,F(t),rot_;s.sfx=[('stamp',t+.12,.42)]
    def draw(s,c,f,cam):
        a=f-s.t
        if a<0 or show.STUB: return
        if not hasattr(s,'p'):
            p,_=txt(s.a[0],s.a[1],s.a[2],'permanent-marker',None);h,w=p.shape[:2];e=int(s.a[1]*.10);n=noise(h,w,16,rng(s.a[0]),3);m=np.zeros((h,w),np.uint8);cv2.rectangle(m,(2*e,2*e),(w-2*e,h-2*e),255,e);v=np.maximum(p[...,3],m/255.)*np.clip((n-.18)*7,.25,1);s.p=np.dstack([v[...,None]*np.array(s.a[2],np.float32),v]).astype(np.float32)
        h,w=s.p.shape[:2];u=min(1,(a+1)/5);k=1+1.5*(1-u)**2;put(c,s.p,cam@M(s.x,s.y,k/1.5,s.r)@M(-w/2,-h/2),u)
def Leaf(cards,x,y,w,times,h=560):
    """Calendar leaves: cards = [(month, day)], torn at the given seconds."""
    L=[card(470,h,lines=((m,58,54,(.92,.96,.98)),(d,h*.60,200 if len(d)<3 else 130,INKC))) for m,d in cards];return MG(Leaves([l.astype(np.float32) for l in L],x,y,w,[F(t) for t in times]),sfx=[('page',t,.28) for t in times])
# ---------------------------------------------------------------- water
def water(y0,y1,t0,col=(.30,.44,.50),x0=-1250,x1=1250): return Cx(waves(y0,y1,x0,x1,t0=t0,col=col),t0)
class Float:
    """Something floating: drifts, bobs, and the lower part is under water."""
    def __init__(s,k,x,y,w,t,v=18.,amp=7.,sink=.22,t1=None,water=(.86,.84,.75),ph=0.): s.k=k;s.x,s.y,s.w=O[0]+x,O[1]+y,w;s.t=t;s.v,s.a,s.s=v,amp,sink;s.t1=t1;s.c=np.array(water,np.float32);s.ph=ph+x*.01;s.sfx=[]
    def draw(s,c,f,cam):
        t=f/24
        if t<s.t or show.STUB or (s.t1 and t>s.t1): return
        if not hasattr(s,'p'):
            a=pm(art(s.k));h,w=a.shape[:2];y=np.arange(h)[:,None]/h;wl=1-s.s+.012*np.sin(np.arange(w)[None]/w*21);g=np.clip((wl-y)/.012,0,1);v=g+(1-g)*.32*np.clip((1.02-y)/max(s.s,.01),0,1);s.p=(a*v[...,None]).astype(np.float32);s.n=ranked(noise(h,w,90,rng(s.k),4),np.ones((h,w),bool))
        h,w=s.p.shape[:2];u=t-s.t;p=s.p if u>.8 else s.p*np.clip((u/.7*1.2-s.n)/.15,0,1)[...,None].astype(np.float32);k=s.w/w;x=s.x+s.v*u;y=s.y+s.a*math.sin(t*2+s.ph);q=.035*math.sin(t*1.45+s.ph);put(c,p,cam@M(x,y,k,q)@M(-w/2,-h*(1-s.s)))
        Q=np.linspace(-1,1,26)
        for i in range(3): z=((t*.45+i/3)%1);poly(c,tr(cam,np.stack([x+Q*s.w*(.52+.22*z),y+6+(1-Q*Q)*(8+26*z)],1)),3.4*cam[0,0],tuple(s.c),.75*(1-z)*min(1,u))
def moving(k,x,y,w,t,pth,t1=None,**o):
    """A picture carried along a path, never rocked."""
    return Pic(k,x,y,w,t,act=lambda f,s:mv(*pth(f/24)),live=0,until=t1,**o)
# ---------------------------------------------------------------- jigsaw of the unknown woman
class Jigsaw:
    """Silhouette of a woman cut into jigsaw pieces that fly together. times: {(col,row): second}; pieces without a time stay away."""
    def __init__(s,x,y,h,times,key='matchwoman',nx=3,ny=5,col=(.40,.28,.40)): s.x,s.y,s.h=O[0]+x,O[1]+y,h;s.T={k:F(v) for k,v in times.items()};s.k,s.nx,s.ny,s.c=key,nx,ny,col;s.sfx=[('pop',v,.14) for v in sorted(set(times.values()))]
    def make(s):
        H_=1000;W_=int(H_*.6);a=art(s.k)[...,3];h,w=a.shape;k=H_*.92/h;a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=a.shape;im=np.ones((H_,W_,3),np.float32)*np.array((.72,.86,.92),np.float32);n=noise(H_,W_,70,rng('jig'),4)[...,None];im*=1+(n-.5)*.16;x0=max(0,(W_-w)//2);b=a[:,max(0,(w-W_)//2):][:,:W_];m=np.zeros((H_,W_),np.float32);m[40:40+h,x0:x0+b.shape[1]]=b;m=m[...,None];im=im*(1-m)+np.array(s.c,np.float32)*(1+(n-.5)*.5)*m
        pad=60;big=np.zeros((H_+2*pad,W_+2*pad,3),np.float32);big[pad:-pad,pad:-pad]=im;cw,ch=W_/s.nx,H_/s.ny;r=rng('jigs');V={(i,j):r.choice((-1,1)) for i in range(s.nx+1) for j in range(s.ny+1)};Z={(i,j):r.choice((-1,1)) for i in range(s.nx+1) for j in range(s.ny+1)};s.S=(cw,ch,pad,H_,W_);s.pc={}
        def edge(p,q,sg):
            p,q=np.array(p,float),np.array(q,float);d=q-p;l=np.hypot(*d);d/=l;e=np.array([d[1],-d[0]])*sg;R=[p]
            if sg:
                m_=(p+q)/2;rr=.115*l;R+=[p+d*l*.40]+[m_+e*rr*.95-d*rr*math.cos(a_)+e*rr*math.sin(a_) for a_ in np.linspace(-.7,math.pi+.7,12)]+[p+d*l*.60]
            return R
        for i in range(s.nx):
            for j in range(s.ny):
                A_,B_,C_,D_=(i*cw,j*ch),((i+1)*cw,j*ch),((i+1)*cw,(j+1)*ch),(i*cw,(j+1)*ch);E_=edge(A_,B_,V[i,j]*(j>0))+edge(B_,C_,Z[i+1,j]*(i<s.nx-1))+edge(D_,C_,V[i,j+1]*(j<s.ny-1))[::-1]+[np.array(C_)][:0]+edge(A_,D_,Z[i,j]*(i>0))[::-1]
                E_=edge(A_,B_,V[i,j]*(j>0))+edge(B_,C_,Z[i+1,j]*(i<s.nx-1))+[np.array(C_)]+edge(D_,C_,V[i,j+1]*(j<s.ny-1))[::-1]+[np.array(D_)]+edge(A_,D_,Z[i,j]*(i>0))[::-1]
                Q=np.round((np.array(E_)+pad)*16).astype(np.int32);m=np.zeros(big.shape[:2],np.uint8);cv2.fillPoly(m,[Q],255,cv2.LINE_AA,4);l=np.zeros_like(m);cv2.polylines(l,[Q],True,255,5,cv2.LINE_AA,4);a=np.maximum(m,l)/255.;l=l[...,None]/255.;c=big*(1-l)+np.array((.10,.09,.10))*l;ys,xs=np.nonzero(a>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;s.pc[i,j]=(np.dstack([c*a[...,None],a])[y0:y1,x0:x1].astype(np.float32),x0-pad,y0-pad)
    def draw(s,c,f,cam):
        if show.STUB: return
        if not hasattr(s,'pc'): s.make()
        cw,ch,pad,H_,W_=s.S;k=s.h/H_;B=cam@np.array([[k,0,s.x-W_*k/2],[0,k,s.y-H_*k],[0,0,1.]])
        for (i,j),(p,x,y) in s.pc.items():
            t=s.T.get((i,j))
            if t is None or f<t-13: continue
            u=float(sm(np.clip((f-t+13)/13,0,1)));a=rng(f'{i}{j}').uniform(-1,1);dx=(i-1)*520+a*260;dy=(j-2)*160-340*(1-abs(a));h,w=p.shape[:2];z=1-u;put(c,p,B@mv(x+w/2+dx*z,y+h/2+dy*z)@M(0,0,1+.25*z,a*1.6*z)@mv(-w/2,-h/2),min(1,u*3))
def dashring(x,y,rx,ry,t,col=RED,w=9): return Ring(x,y,rx,ry,F(t),w,col)
# ---------------------------------------------------------------- candles that stay lit or go out
def candle1(x,y,h,t,off=None,quiet=True):
    """A painted candle; the flame goes out at `off` and leaves a thread of smoke."""
    I=[Pic('wax',x,y,-h,t,dur=.4,live=0,quiet=quiet,free=True)];top=y-h*.985
    I.append(MG(Flame(x,top+4,h*.24,F(t+.45),F(off) if off else None),sfx=[('snuff',off,.28)] if off else []))
    if off:
        def g(cx,tt):
            u=tt-off
            if not 0<u<3: return
            cx.set_line_width(7);cx.set_line_cap(1)
            for i in range(24):
                v=i/24;yy=top-170*v*min(1,u*1.2);xx=x+16*math.sin(v*7+tt*2.4)*v;cx.move_to(xx,yy);v=(i+1)/24;cx.line_to(x+16*math.sin(v*7+tt*2.4)*v,top-170*v*min(1,u*1.2));cx.set_source_rgba(.45,.44,.44,.5*(1-v)*max(0,1-u/3));cx.stroke()
        I.append(Cx(g,off))
    return I
def lamp(x,y,h,t,off=None,g=.5): return [Pic('gaslamp',x,y,-h,t,dur=.35,live=0,quiet=True,free=True),MG(Glow(x,y-h*.86,h*.28,F(t+.3),(.30,.78,1.),g,F(off) if off else None))]
def cone(x,y,x1,y1,x2,y2,t,a=.30):
    """Beam of a lantern."""
    def g(cx,tt):
        u=min(1,(tt-t)/.35)*(1+.05*math.sin(tt*15));q=cairo.LinearGradient(x,y,(x1+x2)/2,(y1+y2)/2);q.add_color_stop_rgba(0,1,.88,.45,a*1.9*u);q.add_color_stop_rgba(1,1,.86,.45,a*.25*u);cx.move_to(x,y-14);cx.line_to(x1,y1);cx.curve_to(x1+70,(y1+y2)/2,x1+70,(y1+y2)/2,x2,y2);cx.line_to(x,y+14);cx.close_path();cx.set_source(q);cx.fill()
    return Cx(g,t,sfx=[('click',t,.3)])
def silfig(k,h,col=(.09,.06,.07)): a=art(k)[...,3:];z=h/a.shape[0];a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA);return np.dstack([a[...,None]*np.array(col,np.float32),a]).astype(np.float32)
def tick(x,y,s,t,col=(.30,.55,.25)): return Stroke([(x-s,y),(x-s*.3,y+s*.7),(x+s,y-s*.9)],F(t),7,s*.24,col,curve=False)
