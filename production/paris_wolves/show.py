"""Engine for 1:01 - 14:43: scenes along one long painted world, living characters, gait cycles, sound cues."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('KRZ_RAW',f'{D}/art');sys.path[:0]=[D,f'{D}/../gevaudan_sample']
import fx,json,collections
from fx import *
from mg import *
from film import flipx,pm
import wolfrig,manrig,skin
import blink,puppet
from birds import Birds,CROW,DUSK,WHITE
WORDS=json.load(open(f'{D}/vo/words.json'))
F=lambda t:int(round(t*24))
rot=lambda a,x,y:np.array([[np.cos(a),-np.sin(a),x-x*np.cos(a)+y*np.sin(a)],[np.sin(a),np.cos(a),y-x*np.sin(a)-y*np.cos(a)],[0,0,1.]])
mv=lambda x,y:np.array([[1,0,x],[0,1,y],[0,0,1.]])
O=[0.,0.]                                                   # origin of the scene being built
CUTS=json.load(open(f'{D}/cuts.json'))                    # paper showing between limbs, chosen by hand per drawing
MISSING=set();STUB=False                                    # STUB: tiny placeholder art, used when only the sound cues are wanted
COATS={**{k:(.90,.965,1.02) for k in('wolfreal','thinface','teachers','pups','hydra','flockbaffled','wolfbread')},**{k:(.84,.89,.92) for k in('courthead','courtfront','barrow')}}
def coated(a,t):
    """Older grey wolf drawings take the coat colour of the walking wolves."""
    c=a[...,:3];m=np.clip((.16-np.ptp(c,axis=2))/.06,0,1)*np.clip((.97-c.max(2))/.12,0,1);m=m[...,None];a=a.copy();a[...,:3]=c*(1-m)+np.clip(c*np.array(t,np.float32),0,1)*m;return a
@functools.lru_cache(60)
def art(k,kind='ink',cut=(),tint=(.08,.05,.07),fade=None,box=False):
    if STUB: a=np.ones((40,50,4),np.float32);return (0,0,50) if box else a
    if not os.path.exists(f'{fx.RAW}/{k}.png'): MISSING.add(k);a=np.zeros((400,500,4),np.float32);a[20:380,20:480]=(.7,.6,.75,1);return a
    fd=edge_fade(name=k,**dict(fade)) if fade else None
    if kind=='full': i=load(k);a=np.dstack([i,edge_fade(name=k,**(dict(fade) if fade else dict(l=.05,r=.05,t=.04,b=.05)))(*i.shape[:2])]).astype(np.float32);return a
    a=sil(k,tint=tint) if kind=='sil' else ink(k,fade=fd,cut=tuple(cut)+tuple(CUTS.get(k,())))
    if kind=='ink' and k in COATS: a=coated(a,COATS[k])
    if kind=='ink': n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>.25).astype(np.uint8));ok=st[:,4]>.012*st[1:,4].max();ok[0]=True;a=a.copy();a[...,3]*=ok[l]
    ys,xs=np.nonzero(a[...,3]>.4);p=6;y0,x0=max(ys.min()-p,0),max(xs.min()-p,0);return (x0,y0,a.shape[1]) if box else a[y0:ys.max()+p,x0:xs.max()+p]
def autocut(k,cut=(),fade=None,small=.0012):
    """ink() plus removal of enclosed pure-paper windows (between limbs); given points are always cut, `cut=0` keeps all."""
    if cut==0: return ink(k,fade=fade)
    i=load(k);h,w=i.shape[:2];bg=np.median(np.concatenate([i[:6].reshape(-1,3),i[:,:6].reshape(-1,3)]),0);d=np.abs(i-bg).max(2);n,l,st,ce=cv2.connectedComponentsWithStats((cv2.GaussianBlur(d,(0,0),1.2)<.018).astype(np.uint8),connectivity=4);pts=list(cut)
    for j in range(1,n):
        x,y,ww,hh,ar=st[j]
        if ar>small*h*w and x>2 and y>2 and x+ww<w-2 and y+hh<h-2:
            v=d[l==j]
            if v.std()<.0075: ys,xs=np.nonzero(l==j);m=len(ys)//2;pts.append(((xs[m]+.5)/w,(ys[m]+.5)/h))
    return ink(k,cut=tuple(pts),fade=fade)
# ---------------------------------------------------------------- living pictures
def fit(k,y,w,kind='ink',a=None):
    """Width that keeps a standing drawing inside the picture; a negative width asks for a height."""
    a=art(k,kind) if a is None else a;r=a.shape[0]/a.shape[1];w=-w/r if w<0 else w
    return min(w,(y+475)/r) if kind=='ink' and y>0 else w
# second drawn pose (k_b): seconds after the drawing is finished, how long it is held, how long until it comes again (None = it stays)
POSE2=dict(burgund=(1.3,2.2,1.6),churchman=(.5,1.9,.9),farmer=(1.6,1.5,2.0),vintner=(1.2,2.4,1.6),washer=(1.0,1.6,1.4),shepherd=(1.6,3.0,1.6),shepold=(.7,1.6,1.),shepboy=(.9,2.0,1.2),chartier=(3.6,9,None),hungry=(.6,9,None),mirror=(2.2,2.6,1.),plaguedoor=(.5,1.2,.7),burial=(.9,9,None),bed=(1.2,9,None),scribefear=(.95,9,None),hear=(.6,9,None),freeze=(.7,9,None),armagnac=(1.7,2.0,1.4))
SAMEHEAD={'vintner','plaguedoor','shepold','shepherd','shepboy','freeze'}                                       # second poses whose head is drawn exactly as in the first: keep turning and blinking
class Pic(Sprite):
    """A drawing that is painted in, then lives: breathing, joints that move (puppet.py), blinking on its own clock, optional travel and action."""
    def __init__(s,k,x,y,w,t,dur=.85,flip=False,kind='ink',cut=(),live=1.,move=(),act=None,fade=None,tint=(.08,.05,.07),until=None,blink_on=True,anchor=(.5,1.),then=(),quiet=False,op=1.,free=False,**kw):
        a=art(k,kind,cut,tint,fade);w=fit(k,y,w,kind,a) if not free else (-w*a.shape[1]/a.shape[0] if w<0 else w);f0=F(t)-7;s.key=k;s.live=live;s.act=act;s.move=[(F(a_),F(b_),dx,dy) for a_,b_,dx,dy in move];s.quiet=quiet;r=rng(k+str(t));s.ph=r.random()*6
        fl=(lambda q:q[:,::-1]) if flip else (lambda q:q)
        kw.setdefault('seeds',4);super().__init__(k+str(t),fl(a),O[0]+x,O[1]+y,w,f0,f0+int(dur*24)+4,anchor=anchor,end=F(until) if until else None,then=[(F(tt),fl(art(kk,kind,cut,tint,fade))) for tt,kk in then],**kw)
        s.sfx=[] if quiet else [('brush',t-.12,.10)];s.fl=flip;s.eyes=blink_on and kind=='ink' and k in blink.EYES and os.path.exists(f'{fx.RAW}/{k}.png');s.bt=k+str(t);s.t_on=f0+int(dur*24)+4
        s.rg=None;s.jt=kind=='ink' and k in puppet.J and not then and os.path.exists(f'{fx.RAW}/{k}.png');s.cues=[t_*24 for t_ in getattr(act,'cues',())];s.p2=POSE2.get(k) if s.jt and os.path.exists(f'{fx.RAW}/{k}_b.png') else None;s.rb=None
        if s.eyes or s.jt: s.bx=art(k,kind,cut,tint,fade,box=True);s.aw=a.shape[1];s.ah=a.shape[0]
    def matrix(s,f):
        A=np.eye(3)
        if s.live:
            u=f/24;q=np.sin(u*1.9+s.ph);by=1+.0065*s.live*q;y0=s.y;A=np.array([[1,0,0],[0,by,y0*(1-by)],[0,0,1.]])   # breath only: a picture never leans from side to side
        for a,b,dx,dy in s.move: e=ramp(f,a,b);A=mv(dx*e,dy*e)@A
        if s.act: A=s.act(f,s)@A
        return A
    def draw(s,c,f,cam):
        s.fx=s.matrix
        if s.jt and f>=s.t_on and not (s.end and f>=s.end) and not STUB:
            if s.p2:                                        # change of pose: a small wind-up, the new drawing, a short settle
                d0,ho,gap=s.p2;t=(f-s.t_on)/24-d0;n=ho+(gap or 1e6);v=t%n if t>=0 else t;on=t>=0 and (gap is None or v<ho);z=(v if on else v-ho if t>=0 else 99)*24;y_=(-v if t<0 else (ho-v if on and gap else n-v if gap else 99))*24
                sy=1+(.022*np.exp(-z/2.6)*np.cos(z*1.05) if z<14 else 0)-(.014*(4-y_)/4 if 0<y_<4 else 0);T2=np.array([[1,0,0],[0,sy,s.y*(1-sy)],[0,0,1.]])
                if on:
                    kb=s.key+'_b'
                    if s.rb is None: s.bb=art(kb,box=True);s.q2=s.bx[2]/s.bb[2];kb in puppet.J or (s.key in SAMEHEAD and puppet.J.__setitem__(kb,puppet.J[s.key][:1]));s.rb=puppet.Rig(kb,art(kb),s.bb,load(kb).shape[0],premult=False)
                    p=s.rb.frame(max(0,v),seed=s.bt,eyes=[(x-s.bb[0],y-s.bb[1],p_) for j_,(x,y,p_) in enumerate(blink.patches(s.key)) if blink.shut(s.bt+str(j_),f)] if s.key in SAMEHEAD and s.eyes else ());k=s.w/s.aw;A=cam@s.matrix(f)@T2@np.array([[k,0,s.x-s.anchor[0]*s.w],[0,k,s.y-s.anchor[1]*s.ah*k],[0,0,1.]])@(np.array([[-1,0,s.aw],[0,1,0],[0,0,1.]]) if s.fl else np.eye(3))@mv(s.bb[0]*s.q2-s.bx[0],s.bb[1]*s.q2-s.bx[1])@np.diag([s.q2,s.q2,1.])@mv(-s.rb.pad,-s.rb.pad);put(c,p,A);return
                cam=cam@T2
            if s.rg is None: s.rg=puppet.Rig(s.key,art(s.key),s.bx,load(s.key).shape[0],premult=False)
            E=[(x-s.bx[0],y-s.bx[1],p) for j,(x,y,p) in enumerate(blink.patches(s.key)) if s.eyes and blink.shut(s.bt+str(j),f)];p=s.rg.frame((f-s.t_on)/24,[(q-s.t_on)/24 for q in s.cues],seed=s.bt,eyes=E);k=s.w/s.aw;A=cam@s.matrix(f)@np.array([[k,0,s.x-s.anchor[0]*s.w],[0,k,s.y-s.anchor[1]*s.ah*k],[0,0,1.]])@(np.array([[-1,0,s.aw],[0,1,0],[0,0,1.]]) if s.fl else np.eye(3))@mv(-s.rg.pad,-s.rg.pad);put(c,p,A);return
        super().draw(c,f,cam)
        if s.eyes and f>=s.t_on and not (s.end and f>=s.end) and not any(f>=k for k,_ in s.then[1:]):
            for j,(x,y,p) in enumerate(blink.patches(s.key)):
                if blink.shut(s.bt+str(j),f): k=s.w/s.aw;A=cam@s.matrix(f)@np.array([[k,0,s.x-s.anchor[0]*s.w],[0,k,s.y-s.anchor[1]*s.ah*k],[0,0,1.]]);A=A@(np.array([[-1,0,s.aw],[0,1,0],[0,0,1.]]) if s.fl else np.eye(3))@mv(x-s.bx[0],y-s.bx[1]);put(c,p,A)
def spot(k,x,y,w,u,v,flip=False,kind='ink'):
    """Scene position of point (u,v) of the raw picture k when it is placed with P(k,x,y,w)."""
    if STUB or not os.path.exists(f'{fx.RAW}/{k}.png'): return x,y-w/3
    a=art(k,kind);w=fit(k,y,w,kind,a);x0,y0,W0=art(k,kind,box=True);i=load(k);h0,w0=i.shape[:2];q=w/a.shape[1];X=(u*w0-x0)*q
    return x-w/2+(w-X if flip else X),y-a.shape[0]*q+(v*h0-y0)*q
class Pen:
    """A writing arm: the nib follows the Script letter by letter, the fingers push the quill, the wrist bends and the forearm turns about an elbow outside the picture."""
    def __init__(s,k,sc,w,t0,t1,nib,wrist,elbow,knuckle,arm=1.,ext=0.):
        s.t0,s.t1=F(t0),F(t1);s.o=tuple(O);s.sfx=[];a=art(k,'ink');x0,y0,W0=art(k,'ink',box=True);h0=load(k).shape[0];s.q=w/a.shape[1];Z=lambda p:np.array([p[0]*W0-x0,p[1]*h0-y0]);s.n,s.wr,s.el,s.kn=Z(nib),Z(wrist),Z(elbow),Z(knuckle);P=s.P=60;a=pm(a);e_=int(a.shape[1]*ext);a=np.concatenate([a[:,:-3],a[:,-4-e_:-3][:,::-1]],1) if ext else a;R=int(a.shape[1]*arm)
        s.a=np.zeros((a.shape[0]+2*P+520,R+2*P,4),np.float32);s.a[P:P+a.shape[0],P:P+min(R,a.shape[1])]=a[:,:R]
        for v in(s.n,s.wr,s.el,s.kn): v+=P
        T=[];Y=[]
        for f in range(s.t0-24,s.t1+60):
            u=np.clip((f-sc.on)/(sc.end-sc.on),0,.99999)*len(sc.L);i=int(u);L=sc.L[i];T.append(L[min(int(len(L)*(u-i)),len(L)-1)]);Y.append(np.median(L[:,1]))
        s.p=np.array(T,float);d=np.arange(-2,3);g=np.exp(-d*d/2.);g/=g.sum();s.p=np.stack([np.convolve(np.pad(s.p[:,j],2,'edge'),g,'valid') for j in(0,1)],1);d=np.arange(-9,10);g=np.exp(-d*d/30.);g/=g.sum();b=np.stack([s.p[:,0],np.array(Y)],1);s.m=np.stack([np.convolve(np.pad(b[:,j],9,'edge'),g,'valid') for j in(0,1)],1)
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1+40: return
        i=min(f-s.t0+24,len(s.p)-1);tip,rest=s.p[i],s.m[i];e=1-ramp(f,s.t0,s.t0+13);far=np.hypot(*(tip-rest));lift=min(1,max(0,far-60)/140)*26;o=np.array(s.o);tip=tip+o+(e*900,e*420-lift);rest=rest+o+(e*900,e*420-lift)
        q=s.q;E=o+s.Eh
        # forearm: from the elbow towards the hand's resting place; hand: nib exactly on the letter
        v0=(s.wr-s.el);w0=rest+(s.wr-s.n)*q;v1=w0-(E+(e*900,e*420));a1=np.clip(np.arctan2(v1[1],v1[0])-np.arctan2(v0[1],v0[0]),-.6,.6);a1=(a1+np.pi)%(2*np.pi)-np.pi;a2=a1*.45+np.clip((tip-rest)[1]/900.,-.08,.08)-np.clip((tip-rest)[0]/1500.,-.05,.05)+((.030*np.sin(f*1.25)+.018*np.sin(f*2.3)) if e<.05 and lift<4 else 0.)   # the hand rocks on the nib
        Rm=lambda t:np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
        wp=tip+Rm(a2)@((s.wr-s.n)*q)                          # wrist in the scene
        h,w=s.a.shape[:2];ax=v0/np.hypot(*v0)
        if not hasattr(s,'yx'): yy,xx=np.mgrid[0:h,0:w].astype(np.float32);s.yx=(xx,yy)
        # one picture, bent smoothly at the wrist: turn = a2 on the hand, a1 on the sleeve
        T=cam@np.vstack([np.c_[Rm(a2)*q,wp-Rm(a2)@s.wr*q],[0,0,1]]);xx,yy=s.yx;dx,dy=xx-s.wr[0],yy-s.wr[1];al=-(dx*ax[0]+dy*ax[1]);L_=.16*np.hypot(*v0);u=np.clip(al/L_+.5,0,1);u=u*u*(3-2*u);th=(u*(a1-a2)).astype(np.float32);cs,sn=np.cos(th),np.sin(th)
        X=(cs*dx+sn*dy+s.wr[0]).astype(np.float32);Y=(-sn*dx+cs*dy+s.wr[1]).astype(np.float32);put(c,cv2.remap(s.a,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0),T)
    Eh=np.array([1500.,900.])
class Page:
    """Draws a motion graphic made for a 1000x1000 square onto a tilted page: corners top-left, top-right, bottom-left."""
    def __init__(s,it,tl,trr,bl): s.i=it;s.A=np.array([[ (trr[0]-tl[0])/1000,(bl[0]-tl[0])/1000,O[0]+tl[0]],[(trr[1]-tl[1])/1000,(bl[1]-tl[1])/1000,O[1]+tl[1]],[0,0,1.]]);s.sfx=[]
    def draw(s,c,f,cam):
        T=cam@s.A;z=np.sqrt(abs(np.linalg.det(T[:2,:2])));L=s.i.L;n=np.clip((f-s.i.on)/(s.i.end-s.i.on),0,1)*len(L)
        for j,P_ in enumerate(L):
            if j>=n: break
            m=max(2,int(len(P_)*min(1,n-j)));poly(c,tr(T,P_[:m]),max(1.6,3.2*np.hypot(cam[0,0],cam[1,0])),s.i.col,.85)
# actions (matrix as a function of frame)
def swing(t,amp=.2,per=1.2,dy=-1.,decay=0.):              # hang from the top edge
    return lambda f,s:rot(amp*np.sin((f/24-t)*2*np.pi/per)*min(1,max(0,(f/24-t)*2))*np.exp(-decay*max(0,f/24-t)),s.x,s.y+dy)
def nod(*T,amp=-.05,dur=.5):
    """Moments at which the figure acts (its joints answer); the picture itself does not tilt."""
    g=lambda f,s:np.eye(3)
    g.cues=T;return g
def stepw(t0,t1,dx,bob=9,per=.5,tilt=.02):                  # walking figure group: real steps with body rise and roll, travelling dx
    def g(f,s): u=f/24;e=np.clip((u-t0)/(t1-t0),0,1);on=t0<u<t1;return mv(dx*e,-bob*abs(np.sin(np.pi*(u-t0)/per)) if on else 0)@rot(tilt*np.sin(np.pi*(u-t0)/per) if on else 0,s.x,s.y)
    return g
def hop(t,h=60,dur=.4): return lambda f,s:mv(0,-h*np.sin(np.pi*np.clip((f/24-t)/dur,0,1)))
def shake(t0,t1,a=8): return lambda f,s:np.eye(3) if s.jt else mv(a*np.sin(f*2.3),a*.6*np.sin(f*3.1)) if t0<f/24<t1 else np.eye(3)
def shiver(a=3.): return lambda f,s:np.eye(3) if s.jt else mv(a*np.sin(f*2.9),0)
def grow(t0,t1,k,about=(0,0)):
    def g(f,s): z=1+(k-1)*ramp(f,F(t0),F(t1));x,y=s.x+about[0],s.y+about[1];return np.array([[z,0,x*(1-z)],[0,z,y*(1-z)],[0,0,1.]])
    return g
def fall(t,ang=1.45,dur=.7): return lambda f,s:rot(ang*np.clip((f/24-t)/dur,0,1)**2.2,s.x,s.y)
def both(*A):
    def g(f,s):
        m=np.eye(3)
        for a in A: m=a(f,s)@m
        return m
    g.cues=[t for a in A for t in getattr(a,'cues',())];return g
class BG:
    """Watercolour ground of a scene."""
    n=0
    def __init__(s,c1,c2,w=2250,x=0,y=0,t=0,h=1200,rough=.55): BG.n+=1;s.a=(f'bg{c1}{c2}{w}{x}',h,c1,c2,rough,x,y,w,O[0],O[1]);f0=F(t);s.sp=Sprite('bg'+str(t)+str(x),blobc(f'{c1}{c2}{int(x)}',h,c1,c2,rough),O[0]+x,O[1]+y,w,f0-20,f0+10,anchor=(.5,.5));s.sfx=[]
    def draw(s,c,f,cam): s.sp.draw(c,f,cam)
@functools.lru_cache(12)
def blobc(n,h,c1,c2,rough): return np.ones((40,50,4),np.float32) if STUB else blob(n,900,int(900*h/2000)+120,hexc(c1),hexc(c2),rough=rough)
class Full:
    """Painted place, larger than the view."""
    def __init__(s,k,t,w=2700,y=0,x=0,rec=None,img=None): f0=F(t);s.sp=Sprite('full'+str(k)+str(t),art(k,'full') if img is None else img,O[0]+x,O[1]+y,w,f0-22,f0+12,anchor=(.5,.5),seeds=7);s.sfx=[]
    def draw(s,c,f,cam): s.sp.draw(c,f,cam)
class MG:
    """Wraps a motion graphic (mg.py) into the scene."""
    def __init__(s,*I,sfx=()): s.I=[j for i in I for j in(i if isinstance(i,list) else [i])];s.o=np.array(O,float);s.sfx=list(sfx)
    def draw(s,c,f,cam):
        for i in s.I: i.draw(c,f,cam,s.o)
class Tag:
    def __init__(s,text,x,y,w,t,col='blue'): s.v=(text,O[0]+x,O[1]+y,w,F(t),1e6,*dict(blue=((38,110,176),(20,66,118),(250,246,236)),gold=((240,168,24),(170,104,12),(24,14,20)),red=((192,36,44),(122,16,28),(252,244,232)),green=((58,124,78),(28,74,46),(250,246,236)),plum=((116,58,122),(70,28,78),(250,244,236)))[col]);s.sfx=[('swish',t-.35,.22),('pop',t-.05,.16)]
    def draw(s,c,f,cam): t,x,y,w,on,off,*k=s.v;ribbon(c,cam,f,t,x,y,w,on,off,*k)
# ---------------------------------------------------------------- walk / run cycles
def biggest(a): n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>.25).astype(np.uint8));a=a.copy();a[...,3]*=(l==1+np.argmax(st[1:,4]))|(l==0);return a
def near_guide(k,p):
    """Keep only what lies on the drawn pose: painted ground shadows and stray lines would flicker from step to step."""
    g=cv2.imread(f'{fx.RAW}/guide/{k}.png')
    if k[:2] not in('mr','mw','cw','kg','ms','ww','lg','hg','kw','mc','ox') or g is None: return p
    m=(cv2.medianBlur(g.min(2),5)<252).astype(np.uint8);r=12 if k[:2]=='cw' else 13;K=np.zeros((2*r+1,)*2,np.uint8);cv2.circle(K,(r,r),r,1,-1);K[:r-3]*=k[:2]=='cw'   # reaches less far below the feet
    if p.shape[:2]!=m.shape: m=cv2.resize(m,(p.shape[1],p.shape[0]),interpolation=cv2.INTER_NEAREST)
    i=cv2.imread(f'{fx.RAW}/{k}.png').astype(np.float32)/255;o_=cv2.erode((i.min(2)>.9).astype(np.uint8),np.ones((9,9)));o_[0]=o_[-1]=1;o_[:,0]=o_[:,-1]=1;o_=cv2.connectedComponents(o_,connectivity=4)[1];o_=cv2.dilate((o_==o_[0,0]).astype(np.uint8),np.ones((13,13)));C_=cv2.erode(m,np.ones((19,19)))*(1-o_) if o_.shape==m.shape else 0*m
    if k in('mr3','mr7'): y_=int(.145*m.shape[0]);d_=i[:y_].min(2)<.45;C_[:y_]=np.maximum(C_[:y_],np.maximum.accumulate(d_,0))   # the hood's ink line is open: solid below its crown
    s_=cv2.GaussianBlur((C_).astype(np.float32),(0,0),1.)[...,None]   # white cloth is not paper
    if i.shape[:2]==p.shape[:2]:
        p=p*(1-s_)+np.dstack([i,np.ones(i.shape[:2],np.float32)])*s_;n,l,st,_=cv2.connectedComponentsWithStats((p[...,3]<.6).astype(np.uint8),connectivity=4);h_=np.zeros(n,np.uint8);H_,W_=l.shape
        for j in range(1,n):
            x,y,w,h,q=st[j]
            if x>0 and y>0 and x+w<W_ and y+h<H_ and (q<40 or m[l==j].mean()>.6): h_[j]=1
        s_=cv2.GaussianBlur(cv2.dilate(h_[l],np.ones((5,5))).astype(np.float32),(0,0),.7)[...,None];p=p*(1-s_)+np.dstack([i,np.ones(i.shape[:2],np.float32)])*s_
    if i.shape[:2]==p.shape[:2]:                                                # paper seen through a gap (between legs, face and spear) goes
        n,l,st,_=cv2.connectedComponentsWithStats((i.min(2)>.93).astype(np.uint8),connectivity=4);cov=np.bincount(l.ravel(),m.ravel().astype(float),n)/np.maximum(st[:,4],1);g_=((cov<.5)&(st[:,4]>12)) if k[:2]!='cw' else np.array([st[j,4]>12 and np.median(i.min(2)[l==j])>.978 and st[j,1]>.6*l.shape[0] for j in range(n)]);g_[0]=False
        o_=cv2.dilate(g_[l].astype(np.uint8),np.ones((3,3)));lum=np.clip((i.min(2)-.45)/.4,0,1);p=p*(1-cv2.GaussianBlur(o_.astype(np.float32),(0,0),.6)*np.maximum(lum,g_[l]))[...,None]
    if k[:2]=='cw':                                                            # Courtaud has no tail: cut on the pose outline, then ink the cut
        q=cv2.dilate(m,K);h_=int(q.shape[0]*(0 if k[2]=='0' else .64));q[h_:]=cv2.dilate(m,np.ones((75,75)))[h_:];V=int(q.shape[1]*.21);q[:,V:]=cv2.dilate(m,np.ones((75,75)))[:,V:];m=q;K=np.ones((1,1),np.uint8);e=cv2.GaussianBlur((q-cv2.erode(q,np.ones((7,7)))).astype(np.float32),(0,0),.8);x=np.arange(q.shape[1]);e=e*(x<q.shape[1]*.22)*(k[2]!='0')*(np.arange(q.shape[0])<h_)[:,None]*np.clip(p[...,3]*2-1,0,1);p=p.copy();p[...,:3]*=(1-.88*np.clip(e,0,1))[...,None]
    return p*cv2.GaussianBlur(cv2.dilate(m,K).astype(np.float32),(0,0),1.2)[...,None]
@functools.lru_cache(16)
def cycle(kind):
    if kind[0]=='s':
        if kind=='smw' or kind=='smr': wolfrig.S=3.55;L=[manrig.man(i/12,kind=='smr') for i in range(12)];wolfrig.S=4.4;o=[]
        elif kind=='sw':                                    # shadow of the painted walker, with a clean edge
            L=[];S_=skin.Frames('rw')
            for i in range(16): a=cv2.GaussianBlur(np.asarray(S_[int(i*len(S_)/16)],np.float32)[...,3],(0,0),4.5);a=np.clip((a-.5)*7+.5,0,1);L.append(np.dstack([a[...,None]*np.array((.09,.06,.07),np.float32),a]).astype(np.float32))
        else: L=[wolfrig.wolf(i/16,dict(sg='gallop',sw='walk',st='trot',sc='creep')[kind],'sil') for i in range(16)]
        if kind[1]=='m': L=[np.dstack([np.ones(p.shape[:2]+(3,),np.float32)*np.array((.09,.06,.07),np.float32)*p[...,3:],p[...,3]]) for p in L]
        return L,1300,1
    if kind in skin.KIND: return skin.Frames(kind),1300,1                       # every wolf: one painted coat on the skeleton
    n=[f'{kind}{i}' for i in range(8)]
    if not all(os.path.exists(f'{fx.RAW}/{k}.png') for k in n) and os.path.exists(f'{fx.RAW}/guide/{n[0]}.png'): n=[f'guide/{k}' for k in n];MISSING.add(kind)
    if not all(os.path.exists(f'{fx.RAW}/{k}.png') for k in n):
        MISSING.add(kind);return (cycle({'rg':'sg','rw':'sw','cg':'sg','mw':'smw','mr':'smr'}[kind]))
    L=[near_guide(k,pm(biggest(autocut(k,small=.0002)))) for k in n];return L,(800 if kind in('mw','mr','ms','mc','ww','lg') else 1300),2
_RT={}
def retint(kind,key,p,hue):
    """Another colour for the tunic only; faces, hoods and legs keep theirs."""
    if (key,hue) not in _RT:
        if kind=='mw': hue_=1+(np.array(hue,np.float32)-1)*.5
        else: hue_=np.array(hue,np.float32)
        b,g,r=p[...,0],p[...,1],p[...,2];m=np.clip((g-np.maximum(r,b))*22-.35,0,1) if kind[-1]=='r' else np.clip((r-b)*9-1.15,0,1)*np.clip((g-r*.74)*20,0,1)*(r>.3)
        m=cv2.GaussianBlur(cv2.morphologyEx(m.astype(np.float32),cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.8)[...,None];q=p.copy();q[...,:3]=np.clip(p[...,:3]*(1-m)+p[...,:3]*hue_*m,0,p[...,3:]);_RT[key,hue]=q
    return _RT[key,hue]
class Cyc:
    """A wolf or person crossing on a real gait: ground speed is tied to the stride so feet do not skate.
    w = width of the whole drawing cell in world px; from x0 at t0; dir -1 = to the left; speed 0 = running on the spot while the world passes."""
    STR=dict(g=(1.32,16),w=(.30,26),t=(.50,15),c=(.30,30))
    def __init__(s,kind,x0,y,w,t0,t1,dir=1,phase=0.,y1=None,w1=None,tint=None,rate=1.,stay=False,op=1.,hue=None,bend=None,cut=False,exit=True):
        s.k=kind;s.x,s.y,s.w=O[0]+x0,O[1]+y,w;s.t0,s.t1=F(t0),F(t1);s.d=dir;s.ph=phase;s.y1=None if y1 is None else O[1]+y1;s.w1=w1 or w;s.r=rate;s.stay=stay;s.op=op;s.hue=hue;g=kind[-1]
        s.str=dict(mw=(.445,24),smw=(.445,24),ms=(.445,22),ww=(.445,25),mr=(.96,15),smr=(.96,15),mc=(.96,15),kg=(1.27,14),hg=(1.27,14),kw=(.274,28),ox=(.31,32),hd=(1.32,14),cw=(.30,28),cg=(1.32,16),dg=(0.,12),lk=(0.,90),lc=(0.,90),ln=(0.,90)).get(kind) or s.STR[g];s.sfx=[]
        # nobody fades in or out in plain view: whoever comes from the side is already walking outside the picture, and walks on until gone
        v=s.str[1] and dir*s.str[0]*w/s.str[1]*s.r;s.bend=None if bend is None else F(bend);s.i=s.o=5
        if v and not stay and y1 is None:
            if x0*dir<=-450: n=int(max(0,1030+w/2-abs(x0))/abs(v))+1;s.t0-=n;s.x-=v*n;s.i=0
            xe=s.x-O[0]+v*(s.t1-s.t0)
            if exit and not cut and xe*dir>-200: s.t1+=int(max(0,1030+w/2-xe*dir)/abs(v))+1;s.o=0
        if cut: s.i=s.i if s.i==0 else 0;s.o=0
        if y1 is not None or bend is not None: s.i=0
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1: return
        L,cw,_=cycle(s.k);a=f-s.t0;per=s.str[1]/s.r;u=a/max(s.t1-s.t0,1);p=L[int(((a/per+s.ph)%1)*len(L))];h,w=p.shape[:2];ab=0 if s.bend is None else min(a,s.bend-s.t0);u=u if s.bend is None else max(0,(a-ab)/max(s.t1-s.bend,1));W_=s.w+(s.w1-s.w)*u;x=s.x+(0 if s.stay else s.d/per*s.str[0]*(ab*s.w+(a-ab)*(s.w+(s.w1 if s.bend is None else W_))/2));y=s.y if s.y1 is None else s.y+(s.y1-s.y)*u
        k=W_/w;gy=.9 if h!=1040 else .923;A=cam@np.array([[k*s.d,0,x-s.d*W_/2],[0,k,y-h*k*gy],[0,0,1.]])
        if s.hue is not None: p=retint(s.k,int(id(p)),p,s.hue)
        put(c,p,A,s.op*min(1,(a+1)/s.i if s.i else 1,(s.t1-f)/s.o if s.o else 1))
class BridgeWalk(Cyc):
    """Crossing the arched stone bridge: the feet follow the deck."""
    def draw(s,c,f,cam):
        if not hasattr(s,'yb'): s.yb=s.y
        x=s.x+s.d*(f-s.t0)/s.str[1]*s.r*s.str[0]*s.w-O[0];s.y=s.yb+56*min(1,(x/540)**2);super().draw(c,f,cam)
class Howl:
    """A wolf that stands, throws its head back, howls and lowers it again. H = times of the howls, each `hold` seconds long."""
    def __init__(s,kind,x,y,w,t0,t1,H,dir=1,hold=2.,vol=.6,breath=True,cut=False): s.k=kind;s.cut=cut;s.x,s.y,s.w,s.d=O[0]+x,O[1]+y,w,dir;s.t0,s.t1=F(t0),F(t1);s.H=[F(h) for h in H];s.hold=int(hold*24);s.b=breath;s.sfx=[('howl',h+.35,vol) for h in H]
    def pose(s,f):
        for h in s.H:
            a=f-h
            if 0<=a<12: return a
            if 12<=a<12+s.hold: return 12+(a-12)//3%16
            if 0<=a-12-s.hold<14: return max(0,11-int((a-12-s.hold)*.85))
        return 0
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1: return
        p=cycle(s.k)[0][int(s.pose(f))];h,w=p.shape[:2];k=s.w/w;by=1+.006*np.sin(f*.09+s.x);put(c,p,cam@np.array([[k*s.d,0,s.x-s.d*s.w/2],[0,k*by,s.y-h*k*by*.923],[0,0,1.]]),1. if s.cut else min(1,(f-s.t0+1)/6,(s.t1-f)/5))
        if s.b:                                             # warm breath in cold air
            for h0 in s.H:
                for i in range(9):
                    a=f-h0-12-i*max(3,s.hold//9)
                    if 0<=a<34: u=a/34;X,Y=s.x+s.d*s.w*(.265+.05*u),s.y-s.w*(.555+.16*u);q=np.linspace(0,6.28,14)[:-1];z=s.w*(.012+.035*u);fill(c,tr(cam,np.stack([X+z*np.cos(q),Y+z*.8*np.sin(q)],1)),(.97,.95,.93),.30*(1-u)*min(1,a/4))
class Earth:
    """Clods thrown in time with digging: bursts every `per` frames from (x,y), velocity (vx,vy) per frame."""
    def __init__(s,x,y,t0,t1,per,vx,vy,n=9,spread=4.,size=(5,15),g=1.1,floor=None,off=0): s.v=(O[0]+x,O[1]+y,F(t0)+off,F(t1),per,vx,vy,n,spread,size,g,None if floor is None else O[1]+floor);s.sfx=[]
    def draw(s,c,f,cam):
        x,y,t0,t1,per,vx,vy,n,sp,sz,g,fl=s.v
        for b in range(max(0,int((f-t0)/per)-5),int(max(0,f-t0)/per)+1):
            r=rng(f'earth{x:.0f}{b}')
            for i in range(n):
                t=t0+b*per+r.integers(0,4);a=f-t;ux,uy,z,q0=vx+r.normal(0,sp),vy+r.normal(0,sp),r.uniform(*sz),r.random()*6;col=((.10,.16,.24),(.16,.25,.36),(.22,.33,.46))[r.integers(0,3)]
                if t>=t1 or not 0<=a<34: continue
                X,Y=x+ux*a,y+uy*a+.5*g*a*a
                if fl is not None and Y>fl+z*.3: continue
                q=np.linspace(0,6.28,8)[:-1]+q0+a*.3;fill(c,tr(cam,np.stack([X+z*np.cos(q)*(1+.25*np.sin(q*2)),Y+z*.75*np.sin(q)],1)),(.06,.08,.10),min(1,(34-a)/6));fill(c,tr(cam,np.stack([X-1+z*.72*np.cos(q)*(1+.25*np.sin(q*2)),Y-1+z*.54*np.sin(q)],1)),col,min(1,(34-a)/6))
def DigWolf(x,y,w,t0,t1,dir=1,rate=1.):
    """Wolf scraping with its front paws in turn; the earth flies back between its legs."""
    return [Earth(x+dir*w*.13,y+w*.01,t0+.15,t1,6/rate,-dir*w*.018,-w*.017,8,w*.004,(w*.006,w*.018),w*.0016,floor=y+w*.03),Cyc('dg',x,y,w,t0,t1,dir,rate=rate)]
class Digger(Pic):
    """Gravedigger: spade in, lift, throw. The loaded blade is the second drawing of the same pose."""
    def __init__(s,x,y,w,t,t1): super().__init__('gd0',x,y,w,t,live=0);s.t1_=F(t1);T=1.9*24;s.er=Earth(x+w*.46,y-w*.52,t,t1,T,w*.024,-w*.030,18,w*.0045,(w*.009,w*.026),w*.0034,floor=y+w*.02,off=s.t_on-F(t)+int(T*.62));s.r2=None
    def draw(s,c,f,cam):
        if f<s.t_on: return super().draw(c,f,cam)
        if s.r2 is None: s.r2=[puppet.Rig(k,art(k),art(k,box=True),load(k).shape[0],premult=False) for k in('gd0','gd1')]
        u=(f-s.t_on)/24;w=(u/1.9)%1;R_=s.r2[1 if .14<w<.64 else 0];p=R_.frame(u);k=s.w/s.aw;bx=art(R_.k,box=True);put(c,p,cam@np.array([[k,0,s.x-s.w/2+(bx[0]-s.bx[0])*k],[0,k,s.y-s.ah*k+(bx[1]-s.bx[1])*k],[0,0,1.]])@mv(-R_.pad,-R_.pad));s.er.draw(c,f,cam)
@functools.lru_cache(20)
def _joy(k):
    """Three drawings of one cheering person on a common canvas, premultiplied, feet on the lower edge."""
    L=[]
    for i in range(3):
        n=f'{k}{i}'
        if not os.path.exists(f'{fx.RAW}/{n}.png'): MISSING.add(n);n=f'{k}0' if os.path.exists(f'{fx.RAW}/{k}0.png') else None
        if n is None: L.append(np.zeros((832,512,4),np.float32));continue
        L.append(pm(biggest(autocut(n,0))))
    b=[np.nonzero(p[...,3].max(1)>.5)[0] for p in L];b=[v[-1] if len(v) else 831 for v in b];m=max(b);return [np.vstack([np.zeros((m-e,p.shape[1],4),np.float32),p[:e+1]]) for p,e in zip(L,b)]
class Cheer:
    """Townsperson cheering: crouch, jump with the arms up, clap."""
    def __init__(s,k,x,y,h,t0,t1,ph=0.,flip=False,rate=1.,jump=.09): s.k=k;s.x,s.y,s.h=O[0]+x,O[1]+y,h;s.t0,s.t1=F(t0),F(t1);s.ph=ph;s.fl=flip;s.r=rate;s.j=jump;s.sfx=[]
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1: return
        u=((f-s.t0)/24*s.r/2.3+s.ph)%1;y=0.;sq=1.                                                    # one round: two jumps, then three claps
        if u<.56: v=(u/.28)%1;i=1 if v<.24 or v>.86 else 0;e=np.clip((v-.24)/.62,0,1);y=np.sin(np.pi*e)*s.h*s.j;sq=1-.05*np.sin(np.pi*np.clip(v/.24,0,1)) if v<.24 else 1.
        else: v=((u-.56)/.44*3)%1;i=2 if v<.55 else 1;sq=1-.015*np.sin(np.pi*v)
        p=_joy(s.k)[i];h,w=p.shape[:2];k=s.h/h;d=-1 if s.fl else 1;put(c,p,cam@np.array([[k*d,0,s.x-d*w*k/2],[0,k*sq,s.y-y-h*k*sq],[0,0,1.]]),min(1,(f-s.t0+1)/6,(s.t1-f)/5))
def crowd_joy(x0,x1,y,h,n,t0,t1,seed='joy',step=.12):
    r=rng(seed);K=('ca','cb','cc','cd','ce');return [Cheer(K[(i*2+int(r.integers(0,2)))%5],x0+(x1-x0)*i/max(n-1,1),y+r.uniform(-8,8),h*(.78 if K[(i*2)%5]=='cd' else 1)*r.uniform(.94,1.05),t0+i*step,t1,r.random(),r.random()<.5,r.uniform(.9,1.15)) for i in range(n)]
class Track:
    """Things rushing past while the camera runs alongside: tufts, stones, trunks as ink silhouettes on two depths."""
    def __init__(s,t0,t1,y,speed,kind='grass',n=16,col=(.10,.13,.12),span=2600,h=(60,170),seed='t'): s.t0,s.t1=F(t0),F(t1);s.o=tuple(O);s.y,s.v,s.kind,s.col,s.sp,s.h=y,speed,kind,col,span,h;r=rng(seed+str(t0));s.R=[(r.random()*span,r.uniform(*h),r.uniform(-14,18),r.random()) for _ in range(n)];s.sfx=[]
    def draw(s,c,f,cam):
        if not s.t0-20<=f<s.t1+30: return
        g=ramp(f,s.t0-10,s.t0+8)
        for x,h,dy,q in s.R:
            X=s.o[0]-s.sp/2+(x-s.v*(f-s.t0))%s.sp;Y=s.o[1]+s.y+dy;e=min(1,(s.sp/2-abs(X-s.o[0]))/220)*g
            if e<=0: continue
            if s.kind=='grass':
                for j in range(-3,4): a=j*.23+q*.2-.15;fill(c,tr(cam,[(X+j*7-6,Y),(X+j*7+6,Y),(X+j*7+np.sin(a)*h*(1-abs(j)*.1),Y-np.cos(a)*h*(1-abs(j)*.12))]),s.col,e)
            elif s.kind=='trunk': fill(c,tr(cam,[(X-h*.16,Y),(X-h*.10,Y-h*3),(X-h*.13,Y-h*9),(X+h*.10,Y-h*9),(X+h*.09,Y-h*3),(X+h*.19,Y)]),s.col,e)
            else: t=np.linspace(0,6.28,9)[:-1];fill(c,tr(cam,np.stack([X+h*.6*np.cos(t)*(1+.2*np.sin(t*3+q*9)),Y-h*.2+h*.28*np.sin(t)],1)),s.col,e)
class Tower:
    """City wall seen end-on: a crenellated tower that rises between inside and outside."""
    def __init__(s,x,y,w,h,t): s.v=(O[0]+x,O[1]+y,w,h,F(t));s.sfx=[('rumble',t,.3)];r=rng('tw');s.B=[(r.uniform(-.44,.3),r.random(),r.uniform(.08,.2)) for _ in range(60)]
    def draw(s,c,f,cam):
        x,y,w,h,t=s.v;u=ramp(f,t,t+16)
        if u<=0: return
        h=h*u;q=w/5;P=[(x-w*.55,y),(x-w*.5,y-h)]
        for i in range(5): X=x-w*.5+i*q;b=0 if i%2 else 46;P+=[(X,y-h-b),(X+q,y-h-b)]
        P+=[(x+w*.5,y-h),(x+w*.55,y)];T=tr(cam,P);fill(c,T,(.70,.76,.80),1)
        for a,b,l in s.B:
            if b*h<h-30: poly(c,tr(cam,[(x+a*w,y-b*h),(x+min(.46,a+l)*w,y-b*h)]),4*cam[0,0],(.45,.50,.55),.8)
        fill(c,tr(cam,[(x+w*.22,y),(x+w*.2,y-h),(x+w*.5,y-h),(x+w*.55,y)]),(.35,.30,.35),.28);poly(c,np.vstack([T,T[:1]]),9*cam[0,0],(.10,.09,.11),1)
class Fn:
    def __init__(s,g,sfx=()): s.g=g;s.o=tuple(O);s.sfx=list(sfx)
    def draw(s,c,f,cam): s.g(c,f,cam,s.o)
class Lines:
    """Dry-brush speed or impact lines."""
    def __init__(s,x,y,t,n=11,r0=150,r1=290,col=(.12,.10,.12),dur=.35,w=9): s.v=(O[0]+x,O[1]+y,F(t),n,r0,r1,col,dur*24,w);s.sfx=[]
    def draw(s,c,f,cam):
        x,y,t,n,r0,r1,col,d,w=s.v;a=(f-t)/d
        if not 0<=a<1: return
        for i in range(n): q=i/n*6.283+.2;e=np.array([np.cos(q),np.sin(q)]);u,v=r0+(r1-r0)*max(0,a*1.5-.5),r0+(r1-r0)*min(1,a*1.8);poly(c,tr(cam,[np.array([x,y])+e*u,np.array([x,y])+e*v]),w*cam[0,0],col,1)
def person_tint(col): p=PERSON.copy();p[...,:3]=np.array(col,np.float32)*p[...,3:];return p
# ---------------------------------------------------------------- scenes
class Scene:
    def __init__(s,t,build,sfx=(),cam=(0,0,1.0,0,0,1.05),keys=(),go=(1,0)): s.t=t;s.build=build;s.sfx=list(sfx);s.cam=cam;s.keys=keys;s.go=go;s.I=None
    def items(s):
        global O
        if s.I is None: O[0],O[1]=s.o;s.I=s.build();s.auto=[e for i in s.I for e in getattr(i,'sfx',())]
        return s.I
SC=[]
def scene(t,sfx=(),cam=(0,0,1.0,0,0,1.05),keys=(),go=(1,0)):
    def w(fn): SC.append(Scene(t,fn,sfx,cam,keys,go));return fn
    return w
STEP={(1,0):(2650,60),(1,1):(2300,1150),(1,-1):(2300,-1150),(0,1):(1500,1500),(0,-1):(1500,-1500)}
def layout(x0,y0,tend):
    x,y=x0,y0;K=[]
    for i,s in enumerate(SC):
        if i: dx,dy=STEP[s.go];x+=dx;y+=dy+(37 if i%2 else -37)
        s.o=(x,y);s.end=SC[i+1].t if i+1<len(SC) else tend
        a,b=F(s.t),F(s.end);tv=min(13,int((b-a)*.18));cx,cy,z0,dx,dy,z1=s.cam;P=[(a+tv if i else a,x+cx,y+cy,z0)]
        for t,kx,ky,kz in s.keys: P.append((F(t),x+kx,y+ky,kz))
        P.append((b-max(4,min(12,int((b-a)*.15))),x+(s.keys[-1][1] if s.keys else cx)+dx,y+(s.keys[-1][2] if s.keys else cy)+dy,z1 if not s.keys else s.keys[-1][3]*1.02));K+=P
    return K
class Film:
    def __init__(s,x0,y0,tend): K=layout(x0,y0,tend);s.cam=Cam(*K);s.K=K;s.N=F(tend);s.P=paper('paris',(.885,.945,.975));s.live=collections.OrderedDict()
    def frame(s,f):
        cam,nx=s.cam.at(f),s.cam.at(f+1);c=lay_paper(s.P,cam).copy()
        for i,sc in enumerate(SC):
            if not F(sc.t)-24<=f<=F(sc.end)+34: continue
            if abs(tr(cam,[sc.o])[0]-(W/2,H/2)).max()>3300: continue
            for it in sc.items(): it.draw(c,f,cam)
            s.live[i]=1;s.live.move_to_end(i)
        while len(s.live)>3: j,_=s.live.popitem(last=False);SC[j].I=None
        c=np.clip(c,0,1);q=np.linalg.inv(cam)@np.array([W/2,H/2,1.]);dx,dy=(nx@q)[:2]-(cam@q)[:2];d=np.hypot(dx,dy)
        if d>8:
            L=int(d*.42)|1;k=np.zeros((L,L),np.float32);m=L//2;cv2.line(k,(int(round(m-dx/d*m)),int(round(m-dy/d*m))),(int(round(m+dx/d*m)),int(round(m+dy/d*m))),1.,1,cv2.LINE_AA);k=k[np.ix_(k.any(1),k.any(0))];c=cv2.filter2D(c,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
        return (np.clip(c,0,1)*255+.5).astype(np.uint8)
