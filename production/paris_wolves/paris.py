"""Paris Wolves, opening minute: 1500 frames (62.5 s) at 24 fps, cut to the original voiceover.
One persistent painted world, no hard cuts. Fifteen ideas, fifteen different places. Frame numbers follow vo/words.json."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('KRZ_RAW',f'{D}/art');sys.path.insert(1,f'{D}/../gevaudan_sample')
from fx import *
from film import ov,flipx,pm,tint
import fx,film,blink,wolfrig,puppet
import mg
from birds import Birds,CROW,DUSK,WHITE
N=1500;Pp=paper('paris',(.885,.945,.975))
rot=lambda a,x,y:np.array([[np.cos(a),-np.sin(a),x-x*np.cos(a)+y*np.sin(a)],[np.sin(a),np.cos(a),y-x*np.sin(a)-y*np.cos(a)],[0,0,1.]])
mv=lambda x,y:np.array([[1,0,x],[0,1,y],[0,0,1.]])
def bump(f,a,b,c,d): return ramp(f,a,b)*(1-ramp(f,c,d))
def key(k):
    """Cut a subject off the flat green board."""
    i=load(k);b,g,r=i[...,0],i[...,1],i[...,2];d=g-np.maximum(r,b);a=1-np.clip((d-.06)/max(.35*np.median(d[:30]),.05),0,1);a=np.clip((cv2.GaussianBlur(a,(0,0),.8)-.25)/.6,0,1);i=i.copy();i[...,1]=np.minimum(i[...,1],np.maximum(r,b)+.02);return np.dstack([i,a.astype(np.float32)])
def nostone(a,u,v,q):
    """Same drawing after the throw: the stone has left the hand."""
    b=a.copy();h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w];g=a[...,:3];gray=(g.max(2)-g.min(2)<.10);d=np.hypot(xx-u*w,yy-v*h)<q*w;b[...,3]*=1-(d&(gray|(np.hypot(xx-u*w,yy-v*h)<q*w*.8)));return b
def sit(a):
    ys=np.nonzero(a[...,3].max(1)>.5)[0];return a[:ys[-1]+2]
def moon(ph,s=300):
    """Painted moon; ph 0 full .. 1 thin crescent."""
    yy,xx=np.mgrid[0:s,0:s].astype(np.float32);u,v=(xx/s-.5)*2.3,(yy/s-.5)*2.3;n=noise(s,s,60,rng(f'm{ph}'),4)-.5;R=np.hypot(u,v)
    a=np.clip((1-R+n*.02)/.03,0,1);b=np.clip((np.hypot(u+ph*1.0 if ph else 9,v)-(1.0-.0*ph)+n*.04)/.05,0,1);a=a*(b if ph else 1);c=np.ones((s,s,3),np.float32)*np.array((.80,.93,.97),np.float32)*(1+n[...,None]*.25);return np.dstack([np.clip(c,0,1),a]).astype(np.float32)
# ---------------------------------------------------------------- living figures: breath, sway, blinking
def alive(s,key=None,amp=1.):
    """Breath, blinking and moving joints. The picture as a whole never leans or slides."""
    old=s.fx;ph=rng('al'+s.name).random()*6;y0=s.y;base=s.draw;R={}
    def m(f): g=ramp(f,s.t1,s.t1+16);by=1+.006*amp*g*np.sin(f/12+ph);A=np.array([[1,0,0],[0,by,y0*(1-by)],[0,0,1.]]);return A if old is None else old(f)@A
    s.fx=m;h,w=load(key).shape[:2] if key else (0,0)
    def draw(c,f,cam):
        if not key or f<s.t1+2: return base(c,f,cam)
        if s.end and f>=s.end: return
        x=cam[0,0]*s.x+cam[0,2]
        if abs(x-W/2)>W/2+s.w*cam[0,0]: return
        n=max(i for i,(k_,_) in enumerate(s.then) if f>=k_)
        if n not in R: R[n]=puppet.Rig(key,s.then[n][1][0],(0,0,w),h)
        E=[(x,y,p) for j,(x,y,p) in enumerate(blink.patches(key)) if blink.shut(s.name+str(j),f)];p=R[n].frame((f-s.t1-2)/24,[(q-s.t1-2)/24 for q in CUES.get(s.name,())],seed=s.name,eyes=E);k=s.w/w;put(c,p,cam@m(f)@np.array([[k,0,s.x-s.anchor[0]*s.w],[0,k,s.y-s.anchor[1]*h*k],[0,0,1.]])@mv(-R[n].pad,-R[n].pad))
    s.draw=draw
# stone throwers: three drawings on one canvas (wind-up, release, follow-through); h = the hand in each, as share of the canvas
THROW=dict(woman=dict(t=(1081,1107),k=('w0','w1','w2'),h=((.165,.165),(.30,.045),(.66,.03),(.93,.27)),src='woman',s=34,v=((46,-4),(47,-7))),boy=dict(t=(1090,1117),k=('b0','b1','b1'),h=((.43,.08),(.68,.05),(.91,.21),(.97,.33)),rel=2,cap=2.),src='boy2',s=26,v=((44,-13),(45,-11))))
def hand(n,i):
    """World position of the throwing hand in drawing i (fractions between drawings allowed)."""
    s=next(s for s in WORLD if s.name==n);K=THROW[n];q=K['h'];h,w=load(K['src']).shape[:2];j=min(int(i),len(q)-2);u=i-j;x=q[j][0]*(1-u)+q[j+1][0]*u;y=q[j][1]*(1-u)+q[j+1][1]*u;return np.array([s.x+(x-.5)*s.w,s.y-(1-y)*s.w*h/w])
def thrower(s):
    """After the figure is painted it really throws: weight back, arm whips over, the stone leaves the hand, the arm swings through, next stone."""
    K=THROW[s.name];base=s.draw;I=[pm(ink(k)) for k in K['k']];x0,y0=s.x,s.y
    def draw(c,f,cam):
        if f<s.t1: return base(c,f,cam)
        if s.end and f>=s.end: return
        n,lean,sq=0,0.,0.
        for t in K['t']:
            a=f-t
            if a<-18: continue
            if a<-1: g=ramp(a,-15,-4)*(1-.5*ramp(a,-3,-1));lean=-.075*g;n=0;sq=-.022*g
            elif a<3: n=1;lean=-.01+.02*(a+1);sq=.022*(1-(a+1)/5)
            elif a<15: n=2;lean=.075*np.exp(-(a-3)/6.)*np.cos((a-3)*.42);sq=-.026*np.exp(-(a-3)/3.)
            else: n=0;lean=-.025*np.exp(-(a-15)/4.);sq=.02*np.exp(-(a-15)/2.5)*np.cos((a-15)*.9)
        p=I[n];h,w=p.shape[:2];k=s.w/w;by=1+sq+.004*np.sin(f/10+x0);L=np.array([[1,-lean,lean*y0],[0,by,y0*(1-by)],[0,0,1.]])
        for t in K['t']:                                    # the arm's path: three quick brush streaks
            a=f-t
            if -1<=a<=(5 if K.get('cap',3)>2 else 2):
                u0,u1=max(0,(a-1.5)*.75),min(K.get('cap',3),(a+1.6)*(.95 if K.get('cap',3)>2 else 3.4))
                if u1>u0+.1:
                    for j,o in enumerate((0,20,42)): P=np.stack([hand(s.name,v) for v in np.linspace(u0,u1,14)]);C=np.array([x0,y0-.62*h*k]);P=C+(P-C)*(1.05-o/900 if K.get('cap',3)>2 else 1-o/700);d=np.arange(-3,4);P=np.stack([np.convolve(np.pad(P[:,q],3,'edge'),np.ones(7)/7,'valid') for q in(0,1)],1);poly(c,(cam[:2,:2]@P.T).T+cam[:2,2],(9-2.5*j)*cam[0,0],(.38,.36,.38),.60*(1-max(0,a)/7))
        put(c,p,cam@L@np.array([[k,0,x0-s.w/2],[0,k,y0-h*k],[0,0,1.]]))
    s.draw=draw
CUES=dict(woman=(1078,1092,1106),boy=(1086,1098))
@functools.lru_cache(4)
def gait(kind):
    from show import cycle
    return cycle(kind)[0]
LIVE=dict(crowd=('crowd',.35),slip=('slip',.6),pack=('pack',1.2),snap=('snap',1.),gossip=('gossip',1.),ringL=(None,1.),ringR=(None,1.))
# ---------------------------------------------------------------- forty candles
CN=[(x,y,s) for r,(y,s) in enumerate(((330,.62),(500,.76),(700,.92),(930,1.10))) for x in [ (i-4.5)*150*s+(18 if r%2 else -18) for i in range(10)]]
assert len(CN)==40
CX,CY=15740,60                                              # world origin of the candle hall: x centre, y top
def candles():
    a=ink('candle',gap=5);ys,xs=np.nonzero(a[...,3]>.5);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];o=np.zeros((1100,1800,4),np.float32)
    for x,y,s in CN:
        w=88*s;h=w*a.shape[0]/a.shape[1];b=a.copy();b[...,:3]*=.62+.25*s;ov(o,b,900+x,y-h/2,w)
    return o,88*a.shape[0]/a.shape[1]
ORDER=rng('snuff').permutation(40)
def flames(c,cam,f,h):
    if f<858: return
    z=cam[0,0]
    for k,j in enumerate(ORDER):
        x,y,s=CN[j];on=861+int(rng(f'c{j}').integers(0,16));off=884+k*1.0
        if f<on: continue
        X,Y=(cam@np.array([CX+x,CY+y-h*s-4,1.]))[:2];r=rng(f'fl{j}').random()
        if not -200<X<W+200: continue
        if f<off:
            g=min(1,(f-on+1)/4);fl=1+.10*np.sin(f*.9+r*20)+.06*np.sin(f*2.1+r*9);q=np.linspace(0,1,14);L=52*s*z*g*fl;w=11*s*z*g
            lean=np.sin(f*.35+r*30)*5*s*z;px=np.r_[w*np.sin(np.pi*q)**.8*(1-q*.55),(-w*np.sin(np.pi*q)**.8*(1-q*.55))[::-1]]+np.r_[lean*q**2,(lean*q**2)[::-1]];py=np.r_[-L*q,(-L*q)[::-1]]
            R=int(120*s*z);x0,y0,x1,y1=max(int(X)-R,0),max(int(Y)-R,0),min(int(X)+R,W),min(int(Y)+R,H)
            if x1>x0 and y1>y0:
                yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32);m=np.exp(-((xx-X)**2+(yy-Y+L*.5)**2)/(2*(R*.36)**2))[...,None]*.34*g*fl;Q=c[y0:y1,x0:x1];Q+=m*np.array((.12,.50,.95),np.float32)*(1-Q*.5)
            blobpoly(c,np.stack([X+px,Y+2+py],1),(.30,.72,1.),1);blobpoly(c,np.stack([X+px*.5,Y+2+py*.62],1),(.82,.97,1.),1)
        elif f<off+34:
            u=(f-off)/34;q=np.linspace(0,1,10);p=[(X+np.sin(q_*5+r*9+f*.12)*9*s*z*q_,Y-q_*95*s*z*min(1,.25+u*1.4)) for q_ in q];poly(c,p,2.6*s*z,(.62,.60,.62),.55*(1-u),1.5)
def blobpoly(c,P,col,a):
    x0,y0=np.maximum(P.min(0).astype(int)-2,0);x1,y1=np.minimum(P.max(0).astype(int)+3,(W,H))
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillPoly(m,[np.round((P-(x0,y0))*16).astype(np.int32)],255,cv2.LINE_AA,4);m=(m.astype(np.float32)/255*a)[...,None];R=c[y0:y1,x0:x1];R*=1-m;R+=m*np.array(col,np.float32)
# ---------------------------------------------------------------- crowd ring from above
RX,RY=23420,1060
class Ring:
    """What the wolf sees from the ground: faces, spears and stones leaning in on every side against a cold sky."""
    name='ring'
    def __init__(s):
        s.p=[s.prep(k) for k in('topA','topB','topC','topD','topE')];s.b=[s.prep(k,True) for k in('topA','topB','topC','topD','topE')];r=rng('ring');s.n=15;s.snow=pm(blob('trample',1200,380,hexc('#EDF2F5'),hexc('#C9D6E0'),rough=.45))
        s.j=[(r.uniform(-.07,.07),r.uniform(-20,50),r.uniform(-.12,.12),r.uniform(.92,1.12)) for _ in range(s.n)]
    def prep(s,k,shut=False):
        a=ink(k,gap=5,cut={'topC':((.44,.26),(.61,.25)),'topD':((.41,.24),(.61,.24))}.get(k,()));ys,xs=np.nonzero(a[...,3]>.5)
        if shut:
            a=a.copy()
            for x,y,p in blink.patches(k): h,w=p.shape[:2];R=a[y:y+h,x:x+w];R[...,:3]=R[...,:3]*(1-p[...,3:])+p[...,:3]
        return pm(a[ys.min():ys.max()+1,xs.min():xs.max()+1])
    def draw(s,c,f,cam):
        if f<1160: return
        T=lambda x,y,q,k,h,w,ay=.5:cam@mv(RX+x,RY+y)@rot(q,0,0)@np.diag([k,k,1.])@mv(-w/2,-h*ay)
        g=ramp(f,1166,1180)
        if g>0:                                              # trampled snow, and one wolf racing round inside the ring, looking for a way out
            put(c,s.snow,cam@mv(RX,RY+95)@mv(-600,-190),g)
            L=gait('rg')
            for t0,t1,x0,d,y,w in((1176,1201,-330,1,170,600),(1201,1229,330,-1,235,660),(1229,1254,-330,1,180,620),(1254,1284,300,-1,215,600)):
                if t0<=f<t1:
                    u=(f-t0)/(t1-t0);p=L[int(((f-1176)/16*len(L))%len(L))];h,q=p.shape[:2];k=w/q;x=RX+x0+d*(x0*-d*2)*u*1.0;tk=max(0,1-(f-t0)/4)*.5+max(0,1-(t1-1-f)/4)*.5;kx=max(.25,1-tk);A=cam@np.array([[k*d*kx,0,x-d*kx*w/2],[0,k,RY+y-h*k*.9],[0,0,1.]]);put(c,p,A,g)
            r=rng('kick')
            for i in range(46):
                t=1178+i*2.2;a=f-t;e=(t-1176)%26/26
                if 0<=a<13: d=1 if int((t-1176)//26)%2==0 else -1;X=RX+d*(-330+660*e)-d*a*5+r.uniform(-30,30);P=(cam@np.array([X,RY+165-a*7+.7*a*a+r.uniform(-14,14),1.]))[:2];q=np.linspace(0,6.28,8)[:-1];z=(4+i%6)*(1-a/16);blobpoly(c,np.stack([P[0]+z*np.cos(q),P[1]+z*np.sin(q)],1),(1,.99,.97),1-a/13)
        close=ramp(f,1240,1286)
        for n in sorted(range(s.n),key=lambda n:(n*7)%s.n):
            dq,dr,tq,z=s.j[n];on=1162+((n*7)%s.n)*1.5;e=ramp(f,on,on+12)
            if e<=0: continue
            q=2*np.pi*n/s.n+dq;a=(s.b if blink.shut(f'ring{n}',f) else s.p)[(n*2+n//5)%5];h,w=a.shape[:2];k=(560 if h>w*.9 else 520)*z/max(h,w);jab=34*max(0,np.sin(f*.42+n*2.1))**3*(f>1180)
            R=1.0-.20*close;X,Y=(760*R+dr-jab+260*(1-e))*np.cos(q),(500*R+dr*.6-jab+240*(1-e))*np.sin(q);put(c,a,T(X,Y,np.arctan2(-Y/500,-X/760)+np.pi/2+tq,k,h,w,.36),min(1,e*3))
# ---------------------------------------------------------------- the world
def world():
    L=[];ad=L.append;S=lambda *a,**k:ad(Sprite(*a,**k))
    C=dict(anchor=(.5,.5))
    # 1 cathedral square
    S('ndw',blob('ndw',1500,1100,hexc('#A9C3D6'),hexc('#DCE6EA'),rough=.6),930,430,1900,-30,6,**C)
    S('nd',ink('nd'),930,900,900,-14,34,bias=(0,-1.2));S('crowd',ink('crowd',fade=edge_fade(b=.10,l=.035,r=.05,name='cr')),930,1190,2000,40,66,late=((.5,.2,.2),))
    # 2 winter 1450
    S('seine',wash('seine',soft=1.5,fade=edge_fade(l=.05,r=.05,b=.07,name='se')),2620,770,1700,72,104,bias=(1.,0))
    # 3 cobbles
    S('cobbles',wash('cobbles',soft=1.5,fade=edge_fade(l=.05,r=.05,t=.10,b=.04,name='co')),3700,1900,1900,140,172,bias=(.4,-.3))
    S('slip',ink('slip'),3700,1770,690,158,176,bias=(0,.5),fx=lambda f:mv(70*ramp(f,185,193),0)@rot(-.16*(1-ramp(f,176,190))+.05*bump(f,190,195,199,212),3700,1770))
    # 4 the pack
    S('och',blob('och',1500,1000,hexc('#E3A53A'),hexc('#C9772E'),rough=.6),5330,1330,1750,236,262,**C);S('pack',ink('pack'),5330,1640,1080,262,292,seeds=5)
    S('ringL',sil('ringmen',tint=(.09,.07,.10)),4630,2010,740,286,308,bias=(0,-.8));S('ringR',flipx(sil('ringmen',tint=(.09,.07,.10))),6060,2010,740,294,316,bias=(0,-.8))
    # 5 thin wolf
    S('ice',blob('ice',1500,900,hexc('#8FB2B8'),hexc('#D3E1DF'),rough=.6),7020,1130,1750,332,362,**C)
    # 6 Courtaud
    S('grn',blob('grn',1700,1000,hexc('#4E7F6A'),hexc('#9DBFA2'),rough=.55),8950,900,2300,446,484,**C)
    # 7 gossip
    S('ros',blob('ros',1400,950,hexc('#E7A79B'),hexc('#F3D3C2'),rough=.6),10880,900,1500,606,630,**C);S('gossip',ink('gossip',fade=edge_fade(b=.10,name='go')),10880,1300,1180,612,640,late=((.35,.3,.15),(.6,.3,.15)))
    # 8 face out of the dark
    S('dark',blob('dark',1800,1300,(.10,.07,.06),(.17,.12,.09),rough=.45),12520,680,3000,640,672,bias=(-.4,0),**C)
    F=key('face');S('face',F,12500,1220,1080,668,704,early=((FEYE[0][0],FEYE[0][1],.05),(FEYE[1][0],FEYE[1][1],.05)),then=((722,key('face_blink')),(725,F)),bias=(0,.2))
    # 9 wall at night
    S('wall',edged('wall',dict(l=.06,r=.05,b=.05,t=.0),1.),14240,590,2380,716,752,bias=(1.2,0),**C)
    for i,p in enumerate((0,1.25,.80,.45)): S(f'moon{i}',moon(p),13560+i*350,170+(30,-15,0,45)[i],170,738+i*13,752+i*13,**C)
    # 10 candles
    S('hall',blob('hall',1800,1300,(.07,.045,.05),(.12,.075,.10),rough=.32),CX,620,3300,830,858,bias=(1.,0),**C);S('cand',CB[0],CX,CY+1100,1800,844,866)
    # 11 bell
    S('red',blob('red',1700,1200,hexc('#C62A1E'),hexc('#EE7A3A'),rough=.36),17560,40,2900,918,946,bias=(1.,0),**C)
    S('bell',ink('bell',cut=((.48,.26),(.42,.30),(.55,.30))),17560,-330,640,926,948,anchor=(.5,.0),fx=lambda f:rot(.30*np.sin((f-945)/24*2*np.pi/1.25)*ramp(f,945,956)*(1-.5*ramp(f,985,1010)),17560,-330));S('belfry',edged(None,dict(l=.05,r=.05,t=.02,b=.05),1.,sil('belfry',tint=(.08,.05,.09))),17560,40,2150,930,952,bias=(0,-1.4),**C)
    # 12 spears
    step=lambda f:mv(70*ramp(f,1024,1032)+45*ramp(f,1044,1051),-10*bump(f,1024,1028,1028,1032)-8*bump(f,1044,1047,1048,1051))
    S('blu',blob('blu',1500,900,hexc('#6F8FBF'),hexc('#B9C9DE'),rough=.6),19180,820,1700,990,1012,**C);
    # 13 stones
    S('lim',blob('lim',1500,900,hexc('#C9CF5E'),hexc('#E8E3A0'),rough=.6),20780,820,1750,1046,1068,**C)
    wo,bo=ink('w0'),ink('b0');S('woman',wo,20420,1270,760,1052,1072);S('boy',bo,21020,1290,520,1060,1078)
    # 14 snap
    S('ult',blob('ult',1500,1050,hexc('#2B3FB0'),hexc('#6C8BE0'),rough=.65),22180,860,1500,1108,1130,**C);sn=ink('snap',cut=((.29,.58),(.46,.43),(.35,.52)))
    S('snap',sn,22180,1290,1000,1114,1134)
    # 15 ring from above
    S('coldsky',blob('coldsky',1800,1200,hexc('#9FB6C6'),hexc('#D9E3E6'),rough=.4),RX,RY,2900,1152,1178,**C);ad(RING)
    # 16 under the towers
    S('tow',edged('towers',dict(l=.06,r=.0,t=.0,b=.12),1.),TX,TY,2500,1282,1314,bias=(1.2,0),**C)
    st,li=sit(sil('stand',tint=(.10,.05,.10))),sit(sil('lie',tint=(.10,.05,.10)))
    for i,(x,y,w,t,fl) in enumerate(FALL): S(f'fall{i}',flipx(st) if fl else st,TX+x,TY+y,w,1296,1306,then=((t,flipx(li) if fl else li),))
    return L
FEYE=((.391,.425),(.613,.423));TX,TY=25450,640
FALL=[(-640,575,270,1312,0),(560,550,240,1326,1),(-300,590,300,1340,0),(270,600,310,1354,1),(-10,655,400,1370,0)]
def edged(k,e,g,a=None):
    if a is None: i=load(k);a=np.dstack([i**g,np.ones(i.shape[:2],np.float32)])
    a=a.copy();a[...,3]*=edge_fade(name=str(k),**e)(*a.shape[:2]);return a.astype(np.float32)
K=((0,930,470,.90),(58,930,520,.90),(72,930,520,.90),(110,2620,360,1.0),(134,2620,360,1.0),(168,3700,1500,1.0),(236,3760,1500,1.10),(272,5340,1370,.98),(326,5340,1370,1.10),(368,7020,1180,1.02),(384,7020,1180,1.02),(444,7080,1170,1.18),(490,8800,815,.92),(524,8800,815,.92),(560,9270,900,1.18),(600,9270,900,1.18),(632,10880,880,1.03),(650,10880,880,1.03),(684,12500,680,1.0),(700,12500,680,1.0),(726,12500,690,1.12),(758,14150,560,.93),(836,14330,600,1.0),(866,CX,620,.96),(908,CX,640,1.05),(944,17560,60,.95),(984,17560,60,.95),(1016,19130,780,1.0),(1036,19130,780,1.0),(1068,20760,800,1.0),(1100,20780,800,1.0),(1132,22180,860,1.02),(1160,22180,860,1.06),(1184,RX,RY,.92),(1236,RX,RY,.92),(1284,RX,RY,1.02),(1318,TX,TY+100,.90),(1408,TX,TY+130,.97))
CAM=Cam(*K)
def stones(c,cam,f):
    for t,n,vx,vy,s in((K['t'][i],n,*K['v'][i],K['s']) for n,K in THROW.items() for i in(0,1)):
        x,y=hand(n,THROW[n].get('rel',1)) if f>=t else (0,0)
        a=f-t
        if 0<=a<34:
            X,Y=x+vx*a,y+vy*a+.75*a*a;r=rng(f'st{t}');q=np.linspace(0,2*np.pi,9)[:-1]+a*.35;P=np.stack([X+s*np.cos(q)*(1+.18*np.sin(q*2+t)),Y+s*.8*np.sin(q)],1);T=lambda P:(cam[:2,:2]@P.T).T+cam[:2,2]
            for k in range(3): poly(c,T(np.array([[X-vx*(.7+k*.5),Y-(vy+1.5*a)*(.7+k*.5)+(k-1)*12],[X-vx*(1.5+k*.6),Y-(vy+1.5*a)*(1.5+k*.6)+(k-1)*12]])),3,(.25,.28,.28),.5)
            blobpoly(c,T(P),(.12,.11,.12),1);blobpoly(c,T((P-(X,Y))*.80+(X-2,Y-2)),(.64,.66,.68),1)
def prowl(c,cam,f):
    """Wolves walk out through the breach one after another on a true four-beat gait."""
    if not 752<=f<900: return
    L=gait('nw')
    for i,(t,dx,dy,s) in enumerate(PROWL):
        a=f-t
        if a<=0: continue
        d=1 if dx>0 else -1;w=230+s*.60+a*1.6;x=GAP[0]+d*a*w*.0155+dx*.06;y=GAP[1]+dy*min(a/40,1.);p=L[int((a/22+i*.3)%1*len(L))];h,q=p.shape[:2];k=w/q;put(c,p,cam@np.array([[k*d,0,x-d*w/2],[0,k,y-h*k*.9],[0,0,1.]]),min(1,a/6))
GAP=(14240,905);PROWL=[(756,560,165,300),(772,-600,150,280),(790,330,205,380),(806,-300,215,400),(822,660,135,260)]
def spray(c,cam,f):
    """Snow kicked up by the twisting wolves."""
    r=rng('spray')
    for i in range(60):
        t=1132+r.integers(0,42);a=f-t;x,vx,vy,s=22180+r.uniform(-420,420),r.uniform(-14,14),r.uniform(-24,-9),r.uniform(4,15)
        if 0<=a<24: P=(cam@np.array([x+vx*a,1250+vy*a+.95*a*a,1.]))[:2];q=np.linspace(0,6.28,8)[:-1];blobpoly(c,np.stack([P[0]+s*np.cos(q),P[1]+s*.8*np.sin(q)],1),(1,.98,.95),1-a/24)
def walker(c,cam,f,kind,x,y,w,t0,t1,d=1,ph=0.,rate=1.,hue=None,tm=None):
    """Somebody crossing on the painted walk cycle; at x on frame tm (default t0)."""
    if not t0<=f<t1: return
    import show
    L=show.cycle(kind)[0];st,per=dict(mw=(.445,24),ww=(.445,25),mr=(.96,15),cw=(.30,28),rg=(1.32,16),rw=(.30,26),tw=(.30,26))[kind];u=(f-t0)/per*rate;p=L[int((u+ph)%1*len(L))];p=p if hue is None else show.retint(kind,int(id(p)),p,hue);h,q=p.shape[:2];k=w/q;X=x+d*(f-(t0 if tm is None else tm))/per*rate*st*w
    put(c,p,cam@np.array([[k*d,0,X-d*w/2],[0,k,y-h*k*.9],[0,0,1.]]),min(1,(f-t0+1)/5,(t1-f)/5))
COURT=(9000,1335,1830)
def stander(c,cam,f,kind,x,y,w,t0,t1,d=1):
    """A wolf standing and slowly turning its head."""
    if not t0<=f<t1: return
    L=gait(kind);p=L[int((f-t0)/2.6)%len(L)];h,q=p.shape[:2];k=w/q;put(c,p,cam@np.array([[k*d,0,x-d*w/2],[0,k,y-h*k*.9],[0,0,1.]]),min(1,(f-t0+1)/5))
def howler(c,cam,f):
    """One wolf on the snow before the wall lifts its head and howls at the moons."""
    if not 742<=f<900: return
    L=gait('hn');h0=756;a=f-h0;i=0 if a<0 else a if a<12 else 12+(a-12)//3%16 if a<78 else max(0,11-int((a-78)*.85));p=L[int(i)];h,q=p.shape[:2];w=560;k=w/q;x,y=13640,1010;put(c,p,cam@np.array([[k,0,x-w/2],[0,k,y-h*k*.923],[0,0,1.]]),min(1,(f-741)/8))
    for j in range(8):                                      # its breath
        b=f-h0-14-j*8
        if 0<=b<34: u=b/34;P=(cam@np.array([x+w*(.265+.05*u),y-w*(.555+.16*u),1.]))[:2];z=w*(.012+.035*u)*cam[0,0];t=np.linspace(0,6.28,14)[:-1];blobpoly(c,np.stack([P[0]+z*np.cos(t),P[1]+z*.8*np.sin(t)],1),(.97,.95,.93),.30*(1-u)*min(1,b/4))
def square(c,cam,f):
    for a in(('ww',560,962,270,20,125,1,.2,.9),('mw',1300,972,280,14,125,-1,.6,.9,(.85,1.05,.85)),('mw',330,985,300,34,125,1,.1,1.),('ww',1500,990,300,40,125,-1,.5,.95),('mr',150,1000,310,60,125,1,.0,1.,(1.25,.75,.9))): walker(c,cam,f,*a)
def cobble(c,cam,f):
    for a in(('mw',2950,1560,430,142,250,1,.3,1.,(.9,.9,1.1)),('ww',4420,1570,430,146,250,-1,.0,1.)): walker(c,cam,f,*a)
def advance(c,cam,f):
    """Spearmen tramp in from the left on real steps and keep pressing forward."""
    if not 996<=f<1130: return
    import walkers as wk
    L,u,*_=wk.group('spears2');k=1350/wk.art('spears2').shape[1];v=100*u*k/24;x=19130-v*max(0,1050-f)+2.2*max(0,f-1050);r_=(f-996)/24 if f<1050 else 54/24+(f-1050)/52;p=L[int(r_%1*len(L))];h,w=p.shape[:2];put(c,p,cam@np.array([[k,0,x-w*k/2],[0,k,1240-(h-int(.06*752))*k],[0,0,1.]]),min(1,(f-995)/5))
def flakes(c,cam,f,x0,x1,seed='fk',amt=.6):
    """Light snow that belongs to one region of the world."""
    a=(cam@np.array([x0,0,1.]))[0];b=(cam@np.array([x1,0,1.]))[0]
    if b<0 or a>W: return
    t=c.copy();snow(t,f,amt,seed=seed);m=np.clip((np.arange(W)-a)/200,0,1)*np.clip((b-np.arange(W))/200,0,1);c+=(t-c)*m[None,:,None].astype(np.float32)
def mark(c,cam,f):
    """Red brush ring round the missing tail, drawn on 'stump'."""
    if f<556: return
    u=min(1,(f-555)/13);q=np.linspace(-2.2,-2.2+6.7*u,60);P=np.stack([STUMP[0]+STUMP[2]*np.cos(q)*(1+.05*np.sin(q*1.5)),STUMP[1]+STUMP[2]*.86*np.sin(q)],1);T=(cam[:2,:2]@P.T).T+cam[:2,2]
    for i in range(len(T)-1): poly(c,T[i:i+2],(9+7*np.sin(i/59*np.pi))*cam[0,0],(.12,.10,.84),1)
STUMP=(9514,780,138)
FLOCKS=None
def flocks(c,cam,f):
    """Birds over the opening: they follow the camera's own path, so each flock is laid out around where the camera looks at that moment."""
    global FLOCKS
    if FLOCKS is None:
        FLOCKS=[]
        for t0,t1,n,y,d,z,col,ink_ in((3,120,8,-350,1,20,CROW,None),(150,262,6,-395,-1,17,DUSK,None),(330,440,7,-370,1,17,CROW,None),(700,770,6,-330,-1,18,CROW,None),(990,1075,8,-400,1,18,CROW,None)):
            q=np.linalg.inv(CAM.at((t0+t1)//2));k=q[0,0];o=q@np.array([W/2,H/2,1.]);b=Birds(t0/24,t1/24,n,y*k,d,z*k,col,ink_,x=-820*k*d,spread=(420*k,110*k),org=(o[0],o[1]));FLOCKS.append(b)
    for b in FLOCKS: b.draw(c,f,cam)
def scene(f,cam):
    c=lay_paper(Pp,cam).copy()
    for s in WORLD:
        if s.name!='ring':                                  # skip parts that are far outside the picture
            x=cam[0,0]*s.x+cam[0,2]
            if abs(x-W/2)>W/2+s.w*cam[0,0]*1.1+200: continue
        s.draw(c,f,cam)
        if s.name=='nd': square(c,cam,f)
        if s.name=='cobbles': cobble(c,cam,f)
        if s.name=='ice': walker(c,cam,f,'tw',7010,1500,1180,336,500,1,tm=412,rate=.85)
        if s.name=='grn': walker(c,cam,f,'cw',COURT[0],COURT[1],COURT[2],450,549,-1,tm=544,rate=1.05);stander(c,cam,f,'lc',COURT[0],COURT[1],COURT[2],544,680,-1);mark(c,cam,f)
        if s.name=='blu': advance(c,cam,f)
        if s.name=='seine': flakes(c,cam,f,1650,3500)
        if s.name=='moon3': prowl(c,cam,f);howler(c,cam,f)
        if s.name=='cand': flames(c,cam,f,CB[1])
        if s.name=='fall4': flakes(c,cam,f,TX-1200,TX+1300,'tw',.35)
        if s.name=='boy': stones(c,cam,f)
        if s.name=='snap': spray(c,cam,f)
    flocks(c,cam,f)
    if 868<f<950: FORTY.draw(c,f,cam,(0.,0.))
    ribbon(c,cam,f,'1450',2700,60,430,112,1e6,(38,110,176),(20,66,118),(250,246,236))
    ribbon(c,cam,f,'COURTAUD',12500,1050,700,704,1e6,(240,168,24),(170,104,12))
    return c
FORTY=mg.Count(0,40,CX,CY+178,190,872,894,col=(.86,.94,.98),edge=(.06,.05,.07))
WORLD=RING=SL=CB=PH=None
def setup():
    global WORLD,RING,SL,CB,PH
    CB=candles();RING=Ring();SL=[pm(sil(k,tint=(.05,.03,.03))) for k in('slinkA','slinkC')];WORLD=world();PH=phone()
    for s in WORLD:
        if s.name in LIVE: alive(s,*LIVE[s.name])
        if s.name in THROW and all(os.path.exists(f'{fx.RAW}/{k}.png') for k in THROW[s.name]['k']): thrower(s)
# ---------------------------------------------------------------- 17 the phone
def phone():
    a=ink('phone',gap=5);h,w=a.shape[:2];i=load('phone');m=(i.min(2)>.90).astype(np.uint8);n,l,st,ce=cv2.connectedComponentsWithStats(m,connectivity=4)
    j=l[h//2,w//2];x,y,ww,hh,_=st[j];s=cv2.dilate((l==j).astype(np.uint8),np.ones((3,3)));a[...,3]=a[...,3]*(1-cv2.GaussianBlur(s.astype(np.float32),(0,0),.8));return pm(a),(x,y,ww,hh)
def heart(c,X,Y,s,a,col=(.24,.18,.90)):
    q=np.linspace(0,2*np.pi,40);P=np.stack([X+s*16*np.sin(q)**3/16,Y-s*(13*np.cos(q)-5*np.cos(2*q)-2*np.cos(3*q)-np.cos(4*q))/16],1);blobpoly(c,P,col,a)
def bubble(c,X,Y,s,a,col):
    q=np.linspace(0,2*np.pi,30);blobpoly(c,np.stack([X+s*1.25*np.cos(q),Y+s*.8*np.sin(q)],1),col,a);blobpoly(c,np.array([[X-s*.7,Y+s*.4],[X-s*.9,Y+s*1.25],[X,Y+s*.7]]),col,a)
    for i in(-1,0,1): blobpoly(c,np.stack([X+i*s*.5+s*.13*np.cos(q),Y+s*.13*np.sin(q)],1),(1,1,1),a)
WALLP=blob('wallp',1500,1000,hexc('#F2C14B'),hexc('#F7DD93'),rough=.55)
def finale(c,f):
    """The painted world turns out to be a vertical clip on somebody's phone."""
    a,(x,y,w,h)=PH;u=ramp(f,1409,1444);k=np.exp(np.log(2300/w)*(1-u)+np.log((900+16*ramp(f,1444,1476))/h)*u);z=1.0-.17*u;cx,cy=W/2,H/2-6*u
    o=lay_paper(paper2(),np.eye(3)).copy();bl=pm(WALLP);q=2300/bl.shape[1]*(1.25-.25*u);put(o,bl,mv(W/2,H/2)@np.diag([q,q,1.])@mv(-bl.shape[1]/2,-bl.shape[0]/2))
    sw,sh=w*k,h*k;v=cv2.warpAffine(c,np.array([[z,0,cx-W/2*z],[0,z,cy-H/2*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=np.zeros((H,W),np.float32)
    m[max(0,int(cy-sh/2-4)):int(cy+sh/2+4),max(0,int(cx-sw/2-4)):int(cx+sw/2+4)]=1;o=o*(1-m[...,None])+v*m[...,None]
    g=ramp(f,1426,1438)
    if g>0:
        Y=cy+sh*.455;X0,X1=cx-sw*.44,cx+sw*.44;poly(o,[(X0,Y),(X1,Y)],6,(.85,.85,.85),.6*g);e=X0+(X1-X0)*(.36+.10*(f-1426)/50);poly(o,[(X0,Y),(e,Y)],6,(.16,.12,.88),g);t=np.linspace(0,6.28,20);blobpoly(o,np.stack([e+10*np.cos(t),Y+10*np.sin(t)],1),(.16,.12,.88),g)
        heart(o,cx+sw*.38,cy+sh*.12,24*(1+.35*bump(f,1448,1451,1451,1456)),g,(.24,.18,.90) if f>=1449 else (.96,.96,.96));bubble(o,cx+sw*.38,cy+sh*.23,20,g,(.80,.55,.20))
    put(o,a,np.array([[k,0,cx-(x+w/2)*k],[0,k,cy-(y+h/2)*k],[0,0,1.]]))
    r=rng('like')
    for i in range(14):
        t=1447+i*2.0;b=(f-t)/26;px,sd=cx+sw*.38+r.uniform(-30,330),r.random()
        if b>0: (heart if i%3 else lambda *A:bubble(*A,col=(.78,.52,.16)))(o,px+26*np.sin(b*5+sd*6),cy+sh*.06-b*420,(24+18*sd)*min(1,b*6),float(np.clip(1.5-b*.9,0,1)))
    return o
@functools.lru_cache(1)
def paper2(): return paper('desk',(.90,.95,.985))
def frame(f):
    if WORLD is None: setup()
    cam,nx=CAM.at(f),CAM.at(min(f+1,N));q=np.linalg.inv(cam)@np.array([W/2,H/2,1.]);dx,dy=(nx@q)[:2]-(cam@q)[:2];d=np.hypot(dx,dy);c=np.clip(scene(f,cam),0,1)
    if d>8:                                                 # half-frame shutter blur along the travel direction
        L=int(d*.45)|1;k=np.zeros((L,L),np.float32);m=L//2;cv2.line(k,(int(round(m-dx/d*m)),int(round(m-dy/d*m))),(int(round(m+dx/d*m)),int(round(m+dy/d*m))),1.,1,cv2.LINE_AA);k=k[np.ix_(k.any(1),k.any(0))];c=cv2.filter2D(c,-1,k/k.sum(),borderType=cv2.BORDER_REPLICATE)
    if f>=1409: c=finale(c,f)
    return (np.clip(c,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__': film.frame=frame;film.main(sys.argv)
