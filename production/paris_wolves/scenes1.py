"""1:01 - 7:18. Times are seconds in the voiceover."""
from show import *
from walkers import *
class Rider(Cyc):
    """Galloping in place while the ground rushes by: comes in from dx0 and gains or loses a little ground."""
    def __init__(s,x,y,w,t0,t1,dx0,drift=80,kind='kg',**k): super().__init__(kind,x,y,w,t0,t1,1,stay=True,**k);s.x0=s.x;s.dx0=dx0;s.dr=drift
    def draw(s,c,f,cam): u=ramp(f,s.t0-2,s.t0+24);s.x=s.x0+s.dx0*(1-u)+s.dr*np.clip((f-s.t0-20)/80,0,1.5);super().draw(c,f,cam)
P=Pic
def G(n,x,y,w,cols,dy): return [(x+(i%cols-(min(cols,n)-1)/2)*w,y+(i//cols)*dy) for i in range(n)]
def fr(*t): return [F(q) for q in t]
class Feather:
    """The quill he lets go of: it drops, sways from side to side and settles on the floor."""
    def __init__(s,a,b,w,t0,t1): s.a,s.b,s.t0,s.t1=np.array(a,float),np.array(b,float),F(t0),F(t1);s.o=tuple(show.O);s.sfx=[];s.p=pm(art('quillfall','ink'));s.k=w/s.p.shape[1]
    def draw(s,c,f,cam):
        if f<s.t0: return
        u=min(1,(f-s.t0)/(s.t1-s.t0));g=1-u;q=np.sin(u*9.4);x,y=s.a+(s.b-s.a)*np.array([u,u**1.25]);x+=q*110*g*min(1,u*5);y-=abs(np.cos(u*9.4))*26*g*min(1,u*5);th=.15+.75*q*g+.95*u*u;h,w=s.p.shape[:2];put(c,s.p,cam@mv(x+s.o[0],y+s.o[1])@rot(th,0,0)@np.diag([s.k,s.k,1.])@mv(-w/2,-h/2))
class Scribe(Pic):
    """Chronicler at his desk: the forearm, hand and quill travel along the line, hop back and start the next one."""
    PG=((.205,.55),(.30,.545),(.335,.565),(.40,.545),(.445,.535),(.425,.435),(.445,.435),(.49,.485),(.512,.545),(.555,.562),(.565,.612),(.535,.632),(.44,.638),(.39,.640),(.355,.648),(.29,.664),(.20,.672),(.17,.61))
    def swing(s,f):
        t=(f-s.t_on)/24-.5
        if t<0: return 0.,0.
        T=2.1;u=t%T;w=1.72;j=1 if u<w else 0
        if u<w: x=-.030+.072*u/w;y=.0022*np.sin(t*21)+.0012*np.sin(t*34)
        else: z=(u-w)/(T-w);z=z*z*(3-2*z);x=.042-.072*z;y=-.012*np.sin(np.pi*z)
        g=min(1,t/.3);return x*g+(.0016*np.sin(t*27)*j),y*g
    def draw(s,c,f,cam):
        if s.rg is not None and not hasattr(s,'sw'):
            s.sw=1;R=s.rg;fr_=R.frame;P=R.pad;x0,y0,W0=s.bx;H0=load(s.key).shape[0];h,w=R.b.shape[:2];poly_=np.array([(u*W0-x0+P,v*H0-y0+P) for u,v in s.PG]);m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[poly_.astype(np.int32)],255);e=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),1.2).astype(np.float32)[...,None]/255
            b=R.b;rgb=(np.clip(b[...,:3]/np.maximum(b[...,3:],.02),0,1)*255).astype(np.uint8);big=cv2.dilate(m,np.ones((13,13)));X,Y,A,B=cv2.boundingRect(big);X-=30;Y-=30;A+=110;B+=60;sl=np.s_[Y:Y+B,X:X+A];fil=(cv2.inpaint(rgb[sl],big[sl],7,cv2.INPAINT_TELEA)/255.).astype(np.float32);fil=np.dstack([fil,np.ones(fil.shape[:2],np.float32)]);e=e[sl]
            yy,xx=np.mgrid[0:B,0:A].astype(np.float32);u=np.clip(((xx+X-P+x0)/W0-.22)/.13,0,1);wt=u*u*(3-2*u);fil=fil*R.b[sl][...,3:]
            def frame_(*a,**k):
                o=fr_(*a,**k);dx,dy=s.now;S=o[sl];part=cv2.remap(S*e,(xx-wt*float(dx*W0)).astype(np.float32),(yy-wt*float(dy*W0)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0);o=o.copy();o[sl]=(S*(1-e)+fil*e)*(1-part[...,3:])+part;return o
            R.frame=frame_
        s.now=s.swing(f);super().draw(c,f,cam)
# ---- the witness -------------------------------------------------------------------------------
@scene(61.75,[('page',63,.3),('quill',63.9,.4),('quill',66.1,.45)],cam=(0,0,1.0,30,-20,1.06),go=(1,1))
def _():
    return [BG('#8A6A4E','#D9B98A',t=62.2),Scribe('scw',0,480,1130,62.6)]
@scene(68.0,[('quill',68.8,.5),('quill',71,.45)],cam=(0,30,1.0,40,10,1.12))
def _(): return [BG('#5E7E86','#BFD0C8',t=68),P('diary',0,430,1150,68.2,live=0),*[Page(Script(500,150,760,9,86,F(a),F(b),amp=20),*[spot('diary',0,430,1150,*q) for q in Q]) for a,b,Q in((69.0,71.4,((.13,.34),(.37,.235),(.41,.79))),(71.3,73.4,((.395,.215),(.58,.095),(.66,.65))))]]
@scene(75.6,[('stones',76.4,.5),('brush',78.0,.5),('brush',78.3,.5)])
def _(): return [BG('#B9A58E','#E6DAC4',t=75.6),P('stonepile',0,330,1000,76.3,live=0),MG(*Cross(0,40,330,F(78.0),44)),Tag('NOTRE-DAME',0,-330,720,78.5,'plum')]
@scene(79.6,[('stamp',79.95,.5),('brush',80.6,.5),('boom',82.9,.55)],go=(1,-1))
def _(): return [BG('#E0C26E','#F2E4B4',t=79.6),MG(Text('1450',0,-20,430,F(79.9)),*Cross(0,0,420,F(80.6),40)),Fn(lambda c,f,cam,o:fill_ink(c,f))]
def fill_ink(c,f):
    """Black ink runs over the page on 'far darker' and drains as the camera leaves."""
    u=ramp(f,F(82.1),F(83.5))*(1-ramp(f,F(84.6),F(85.1)))
    if u<=0: return
    n=_inkn();m=np.clip((u*1.35-n)/.10,0,1)[...,None];c*=1-m;c+=m*np.array((.09,.06,.06),np.float32)
@functools.lru_cache(1)
def _inkn(): n=noise(H,W,520,rng('flood'),6);y=np.linspace(0,.55,H)[:,None];n=n*.8+y;return ((n-n.min())/(n.max()-n.min())).astype(np.float32)
@scene(85.0,[('wind',85,.35),('prowl',85.6,.55),('prowl',88,.45),('howl',86.2,.5),('howls',91.0,.5),('bigdoor',89.95,.95),('steps',91.6,.35),('prowl',91.8,.5),('murmur',91.4,.45)],cam=(0,40,1.0,0,0,1.0),keys=((89.6,0,60,1.06),(91.0,0,118,1.22),(93.9,0,95,3.3)),go=(1,0))
def _():
    D=Door(85.0,89.95,93.75);ox,oy=O
    def folk(c,f,cam,I):
        vx,vy,hw,hh,by=I;y=by-oy
        if not hasattr(D,'L'): O[0],O[1]=ox,oy;D.L=[Cyc('ww',250,y-hh*.17,185,89.9,95,-1,rate=.8),Cyc('mw',-330,y-hh*.145,200,90.2,95,1,rate=.8),Cyc('mw',330,y-hh*.11,225,91.6,95,-1,rate=.75,hue=(.85,1.05,.85))]
        for q in D.L: q.draw(c,f,cam)
    D.inside=[folk];y=150
    return [D,Cyc('rw',-1010,545,470,85.4,94.4,1,y1=300,w1=150,rate=.95,bend=90.6),Cyc('rw',1080,556,560,85.9,94.6,-1,y1=310,w1=170,phase=.4,rate=.9,bend=90.6),Cyc('rw',-1400,566,520,87.0,94.8,1,y1=330,w1=190,phase=.6,rate=1.1,bend=91.8),MG(Snow(-1200,1200,F(85),.4))]
@scene(94.4,[('bellfar',95.4,.35),('birds',95.4,.10)],cam=(0,60,.98,0,-10,1.18),go=(1,0))
def _(): return [Full('cityview',94.5),Birds(94.6,103,6,-250,-1,13,WHITE,INKC,seed='far'),Birds(94.6,103,9,-60,1,21,WHITE,INKC,spread=(620,260)),Tag('PARIS',0,-290,460,96.0,'red'),Tag('LARGEST CITY IN WESTERN EUROPE',0,380,1080,99.0,'blue')]
@scene(101.3,[('rumble',103.4,.6),('wind',102,.3)])
def _(): return [Full('smokecity',101.4),Birds(101.6,107,8,-70,-1,21,spread=(520,150),x=560),MG(Mist(-330,420,F(102.4),(.30,.27,.27),.85,2600,'smoke'),*Ring(0,70,520,360,F(104.6),16))]
# ---- France torn ---------------------------------------------------------------------------------
def half(side):
    a=landmap().copy();h,w=a.shape[:2];r=rng('tear');y=np.arange(h);z=1180+np.cumsum(r.normal(0,5,h))*.6+22*np.sin(y/37.)+9*np.sin(y/11.);x=np.arange(w)[None];m=np.clip((x-z[:,None])*(1 if side else -1),0,1);b=a.copy();b[...,3]*=m;e=np.clip(1-abs(x-z[:,None])/7,0,1)*m;b[...,:3]=b[...,:3]*(1-e[...,None])+np.array((.93,.96,.98))*e[...,None];return b.astype(np.float32)
@scene(106.0,[('drum',107.2,.4),('tear',109.5,.85)],cam=(-60,60,.92,0,0,.98),go=(1,1))
def _():
    T=F(109.6);L=[]
    for k in(0,1):
        def dr(c,f,cam,o,p=pm(half(k)),s=(1 if k else -1)):
            u=ramp(f,T,T+22);q=ramp(f,F(106.0)-10,F(106.6))
            if q>0: put(c,p,cam@M(o[0]+s*105*u,o[1]+60+abs(s)*20*u,1.,s*.05*u)@M(-1200,-900),q)
        L.append(Fn(dr))
    return L+[Tag('EARLY 1400s',-560,-360,560,107.1,'red'),MG(Text('FRANCE',-60,60,150,F(108.7),T+4))]
@scene(111.6,[('arrow',113.4,.55),('arrow',114.5,.55),('arrow',115.6,.5),('arrow',116.6,.45)])
def _():
    A=[]
    for i,t in enumerate((113.4,114.5,115.6,116.6)):
        def dr(c,f,cam,o,t0=F(t),y=-170+i*30):
            a=f-t0
            if 0<=a<26:
                x=100+48*a;yy=y-14*a+.42*a*a;q=np.arctan2(-14+.84*a,48);d=np.array([np.cos(q),np.sin(q)]);p=np.array([x,yy])+o
                poly(c,tr(cam,[p-d*110,p]),7*cam[0,0],INKC,1);e=np.array([-d[1],d[0]]);fill(c,tr(cam,[p+d*34,p+e*13,p-e*13]),INKC,1)
                for s in(-1,1): fill(c,tr(cam,[p-d*110,p-d*140+e*15*s,p-d*108+e*15*s,p-d*78]),(.30,.28,.75),1)
        A.append(Fn(dr))
    return [BG('#7FA06A','#D3DDB0',t=111.6),Birds(113.5,118,9,at=(330,260),spread=(620,60),size=20),P('archers',-260,460,1060,112.2,act=nod(113.4,114.5,115.6,116.6,amp=-.025,dur=.25))]+A+[Tag("HUNDRED YEARS' WAR",440,330,880,114.3,'green')]
@scene(117.6,[('clang',125.9,.55),('clang',126.7,.6),('clang',127.5,.65)],cam=(0,0,1.0,0,0,1.10),go=(1,-1))
def _(): return [BG('#4F6FA8','#A9BBDB',w=1300,x=-560,t=117.6),BG('#A03A3A','#DE8C74',w=1300,x=560,t=118.4),P('armagnac',-500,500,700,119.2,act=both(nod(121,125.9,amp=.05),lambda f,s:mv(150*ramp(f,F(125.6),F(125.95)),0))),P('burgund',500,500,700,120.2,act=both(nod(122,126.2,amp=-.05),lambda f,s:mv(-150*ramp(f,F(125.6),F(125.95)),0))),Tag('ARMAGNACS',-520,400,620,123.1,'blue'),Tag('BURGUNDIANS',520,400,680,124.5,'red'),Lines(0,-100,125.9),Lines(0,-100,126.7),Lines(0,-100,127.5)]
@scene(129.0,[('creak',129.9,.5),('thud',130.4,.6)])
def _(): return [BG('#C8B26A','#EADFAE',t=129.0),P('citytoy',0,330,620,129.2,quiet=True,act=lambda f,s:rot(0,0,0)@grow(130.1,130.9,.86)(f,s)),P('gauntlet',-900,330,900,129.6,move=((130.0,130.8,230,0),)),P('gauntlet',900,330,900,129.6,flip=True,move=((130.0,130.8,-230,0),)),Tag('PARIS',0,-360,440,129.4,'gold')]
@scene(131.5,[('fire',133,.3),('march',133.0,.55),('march',135.2,.55)],go=(1,1))
def _(): return [BG('#28324E','#5B6A8E',t=131.5,w=2600)]+[TorchMan('ms',x,y,w,132.6,138.2,1,phase=p,rate=.95) for x,y,w,p in((-900,330,430,.0),(-560,345,440,.45),(-1260,335,430,.7))]+[TorchMan('ms',x,y,w,132.7,138.2,1,phase=p,rate=.8) for x,y,w,p in((-1500,480,660,.2),(-1050,470,640,.6),(-620,490,670,.9))]+[Tag('1418',-560,-400,460,131.9,'red')]
@scene(137.5,[('alarm',137.7,.55),('shout',138.3,.3),('shout',139.2,.25),('collapse',139.4,.35)],cam=(0,0,1.0,0,-20,1.12))
def _(): return [Full('shutters',137.5),MG(Flash(F(138.9),(.10,.05,.55),.45,30,6))]
@scene(140.4,[('count',140.9,.4),('count',142.2,.4),('boom',143.1,.5)],cam=(0,0,1.0,0,0,1.04))
def _():
    p=[(-860+(i%50)*35.,60+(i//50)*60) for i in range(400)]
    return [BG('#8D2F2C','#C9695A',t=140.4,w=2600),MG(Grid(person_tint((.09,.06,.10)),p,54,F(140.7),.16),Count(1000,2000,0,-190,300,F(140.9),F(143.0),col=(.90,.96,.98),edge=(.12,.08,.10)))]
@scene(146.0,[('march',146.6,.5),('horsewalk',146.8,.7),('thud',148.7,.5),('stamp',150.95,.4)],cam=(-40,0,1.0,60,0,1.03),go=(1,0))
def _():
    m=[(1420,'1420',-75),(1436,'1436',-75)]
    return [BG('#6C93B8','#CBDCE6',t=146.0,w=2600),Birds(146.4,154,6,-150,-1,15,DUSK)]+[Cyc('ms',-1210-i*250,300-(i%2)*18,460,146.4,153.4,1,phase=i*.31,rate=.95) for i in range(6)]+[Flag(-710,-330,300,146.4,153.4,vx=8.9,pole=560),Cyc('kw',-750,330,900,146.4,153.4,1,rate=1.0),MG(Timeline(0,440,1500,1420,1436,F(149.7),F(151.4),m,1)),MG(Text('16 YEARS',-330,-370,120,F(150.9),col=RED))]
# ---- horsemen --------------------------------------------------------------------------------------
@scene(152.7,[('horses',152.6,1.),('whinny',153.6,.4),('riser',152.6,.25)],cam=(-60,0,1.0,60,0,1.05),go=(1,1))
def _(): return [BG('#E08A2E','#F4C770',t=152.7,w=2600),Birds(152.8,156,7,-400,1,18,x=-900),Cyc('kg',-90,250,620,152.8,155.7,1,phase=.35,stay=True),Cyc('kg',930,270,660,152.9,155.7,1,phase=.8,stay=True,rate=1.04),Track(152.7,155.2,300,40,'grass',14,(.14,.18,.24),2900,(30,60),'far'),Rider(-640,450,1000,153.0,155.7,-1100,60),Rider(500,460,1040,152.8,155.7,-960,60,phase=.55),MG(Dust(-300,430,F(152.9),F(155.4),80,(.25,.45,.70),(-44,-16),(-12,-2),.3,(8,34),20,1100)),Track(152.7,155.2,520,74,'grass',16,(.10,.07,.12),3000,(60,150),'near')]
@scene(155.1,[('riser',156.4,.35),('coins',157.2,.3)])
def _(): return [BG('#E9D7A0','#F6ECCB',t=155.1),P('hungry',-480,450,850,155.3),MG(Graph(420,300,800,520,[.08,.12,.10,.17,.2,.32,.55,.98],F(156.4),F(157.9)),Text('BREAD',420,380,80,F(156.7)))]
@scene(158.6,[('knock',158.9,.6),('knock',159.7,.6),('knock',160.4,.6),('bellfar',159,.4)],go=(1,-1))
def _(): return [BG('#77835A','#C4C99A',t=158.6)]+[P('plaguedoor',x,430,520,t,live=0,quiet=i>0) for i,(x,t) in enumerate(((-600,158.8),(0,159.6),(600,160.3)))]
@scene(161.2,[('wind',161.2,.7)])
def _(): return [BG('#A7C6DA','#E4EFF2',t=161.2),P('freeze',0,430,860,161.6,act=shiver(3.2)),MG(Snow(-1300,1300,F(161.2),1.,'cold'))]
@scene(163.7,[('cart',164.0,.6),('steps',164.2,.45),('steps',165.4,.4)],cam=(-60,0,1.0,120,0,1.04),go=(1,1))
def _(): return [BG('#C58F56','#EBD0A2',t=163.7,w=2600),Birds(163.8,167.5,7,-380,-1,18,x=700),Cyc('ww',560,330,430,163.8,167,1,phase=.2),Cyc('mw',250,320,430,163.8,167,1,phase=.6,hue=(.9,.9,1.05)),Walk('refugees',-60,440,1150,163.8,167.0,tm=165.4),Cyc('mw',-1150,450,600,163.9,167,1),Cyc('ww',-1480,460,600,163.9,167,1,phase=.4)]
@scene(166.4,[('door',166.7,.4),('wind',166.5,.4),('creak',168,.3)],cam=(-60,0,1.02,60,0,1.10))
def _(): return [Full('emptystreet',166.4),Birds(166.4,170,5,-330,1,20,x=-500),MG(Dust(-300,320,F(166.6),F(169.3),26,(.35,.55,.62),(10,24),(-6,2),.12,(6,14),36,1600))]
@scene(169.3,[('crow',170.2,.45),('wind',170,.45)],go=(1,0))
def _(): return [BG('#A9A08E','#DCD3BF',t=169.3),Birds(170.6,176,10,at=(-60,-110),spread=(520,90),size=21),P('ruinfarm',0,400,1450,169.8,live=0),MG(Mist(180,300,F(170),(.75,.80,.82),.5,2600,'m1'))]
@scene(175.0,[('dig',176.0,.6),('dig',177.7,.5)],cam=(0,0,1.02,0,0,.92),go=(1,1))
def _():
    r=rng('cr');p=sorted([(x+r.uniform(-14,14),y+r.uniform(-12,12)) for y in(-60,60,190,330) for x in range(-1020,1030,120) if abs(x+20)>260 or y<0],key=lambda q:abs(q[0])+q[1]*.2)
    return [BG('#93805F','#D8C9A2',t=175.0,w=2700),Birds(175.3,180,6,-420,-1,19,x=800),MG(Grid(CROSSI,p,120,F(175.9),.55)),Digger(0,440,470,175.2,179.6)]
@scene(178.7,[('quill',179.4,.6),('quill',181.6,.6)],go=(1,0))
def _():
    sc=Script(-60,-170,1100,4,120,F(179.5),F(182.9),amp=26);return [BG('#EFE3C4','#F7EFD9',t=178.7),MG(sc),Pen('qh',sc,1130,179.0,183.2,(.1915,.652),(.545,.52),(1.4,.56),(.3,.5),ext=.45)]
@scene(183.0,[('count',183.4,.4),('page',184.3,.4),('page',186.9,.35)],go=(1,-1))
def _():
    C=[card(400,460,(.55,.36,.18),((str(y),285,150,INKC),('ANNO',52,56,(1,1,1)))) for y in(1405,1412,1419,1426,1433,1441,1449)];return [BG('#6F9A93','#CADFD4',t=183.0),MG(Leaves(C,-380,-10,470,fr(183.3,183.9,184.4,184.9,185.5,186.1,186.9)),Count(1,40,380,-120,330,F(183.5),F(184.6),col=RED),Text('YEARS',380,110,130,F(184.5)),Text('+',690,-150,220,F(184.8),col=RED))]
@scene(189.0,[('pop',190.0,.3),('pop',191.0,.3),('pop',192.4,.3),('coins',190,.2),('whisper',193.9,.6)])
def _(): return [BG('#D9A7A0','#F3DCD0',t=189.0),P('loaf',-640,20,500,189.9),Walk('procession',40,30,470,190.6,195.6,tm=192.6,rate=.8,go=.55),P('gallows',620,90,420,192.2,live=0),P('twowhisper',0,520,470,193.7),MG(Text('PRICES',-640,110,62,F(190.2)),Text('PROCESSIONS',-20,80,58,F(191.3)),Text('EXECUTIONS',640,160,62,F(192.6)),Text('GOSSIP',-440,330,66,F(194.0)))]
@scene(195.3,[('thud',196.6,.5),('page',197.3,.3)],go=(1,1))
def _(): return [BG('#48362E','#8C6A50',t=195.3),P('closedbook',0,440,700,195.9,live=0),MG(Text('JOURNAL',45,-190,84,F(197.0),col=(.45,.80,.93),edge=(.12,.10,.25)),Text('of a',45,-85,54,F(197.7),col=(.45,.80,.93),edge=(.12,.10,.25)),Text('BOURGEOIS',45,20,72,F(198.2),col=(.45,.80,.93),edge=(.12,.10,.25)),Text('of PARIS',45,130,72,F(198.7),col=(.45,.80,.93),edge=(.12,.10,.25)))]
@scene(199.7,[('bellfar',200.6,.35)])
def _(): return [BG('#7D6FA3','#CBC2DE',t=199.7),P('churchman',0,520,800,200.3,act=nod(201.7,amp=.025)),MG(Text('?',480,-190,330,F(201.4),col=RED))]
@scene(203.6,[('creak',203.9,.3),('heart',204.6,.35)],cam=(-330,0,.86,620,0,.90),go=(1,0))
def _(): return [Full('keyhole',203.6)]
# ---- the wolves learn ------------------------------------------------------------------------------
def trunk():
    """The mossy trunk at the left edge of the forest, cut loose so that the wolves come out from behind it."""
    i=load('jungle');h,w=i.shape[:2];m=np.zeros((h,w),np.uint8);P=np.array([(-.02,-.02),(.215,-.02),(.192,.10),(.186,.30),(.186,.48),(.196,.62),(.222,.73),(.262,.80),(.20,.815),(-.02,.83)])*(w,h);cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],255,cv2.LINE_AA,4);a=cv2.GaussianBlur(m,(0,0),1.6).astype(np.float32)[...,None]/255;f=art('jungle','full')[...,3:];return np.dstack([i[...,:3]*a*f,a*f]).astype(np.float32)
@functools.lru_cache(1)
def _trunk(): return trunk()
@scene(206.8,[('birds',207,.2),('wind',207,.3),('prowl',208.0,.4),('prowl',210.8,.55),('howls',209.4,.62),('prowl',213.2,.6),('growl',215.6,.4)],cam=(-150,20,1.02,150,-10,1.12),go=(1,1))
def _():
    def front(c,f,cam,o):
        p=_trunk();h,w=p.shape[:2];k=2900/w;u=ramp(f,F(206.8)-14,F(206.8)+4)
        if u>0: put(c,p,cam@mv(o[0]-1450,o[1]-190-h*k/2)@np.diag([k,k,1.]),u)
    far=[Cyc('rw',x,y,w,t,218.2,1,phase=p,rate=r_) for x,y,w,t,p,r_ in((-1000,262,330,207.3,0,.95),(-1010,300,400,208.6,.4,1.),(-1040,330,470,210.0,.75,.95))]
    near=[Cyc('tw',x,y,w,t,218.2,1,phase=p,rate=r_) for x,y,w,t,p,r_ in((-1250,440,820,210.3,.2,.95),(-1500,500,1050,212.6,.6,.98))]
    return [Full('jungle',206.9,w=2900,y=-190),Birds(208.5,214,9,at=(260,230),spread=(560,60),size=17,col=DUSK),*far,Howl('hw',560,300,430,209.4,218.2,[211.6,215.0],dir=-1,vol=.5),Fn(front),MG(Mist(200,330,F(207.2),(.80,.86,.84),.45,2800,'wood')),*near,Tag('JULY 1421',330,-370,560,207.9,'green')]
@scene(217.5,[('sheep',217.7,.55)])
def _(): return [BG('#A8C878','#E0EBB9',t=217.5),Birds(217.5,220.5,6,-370,1,17,WHITE,INKC,x=-300),P('sheepcalm',120,380,1150,217.7,act=nod(218.3,amp=.012)),Cyc('rw',-1050,470,620,217.6,220.2,1,rate=1.5)]
@scene(219.3,[('dig',219.6,.8),('dig',221.4,.75),('dig',223.4,.7),('growl',222.6,.4),('howlfar',220.2,.5)],go=(1,-1))
def _(): return [BG('#7C6A8E','#C9B9CF',t=219.3),Birds(219.6,227,7,-350,-1,22,x=900),P('grave',250,440,1250,219.5,live=0),*DigWolf(-400,425,900,219.7,226.1,rate=.9),*DigWolf(720,300,560,220.6,226.1,dir=-1,rate=1.05)]
@scene(225.7,[('heart',226,.5),('heart',228.4,.6),('boom',229.7,.5)],cam=(0,0,1.0,0,0,1.55))
def _(): return [Full('eyebig',225.7),MG(Text('HUMANS = FOOD',0,250,130,F(228.8),col=(.35,.80,.97),edge=(.06,.05,.05)))]
@scene(231.0,[('shout',234.9,.55),('shout',236.4,.5),('howl',231.9,.45),('gallop',234.7,.7),('gallop',236.8,.6),('fire',234,.25)],cam=(0,0,1.0,30,0,1.04),go=(1,1))
def _(): return [BG('#D8A24A','#F3DDA2',t=231.0),Cyc('rw',-415,440,520,230.6,234.6,1,rate=.8,cut=True),P('loudman',-560,490,620,234.0,act=shake(234.9,236.9,5)),Lines(-520,-330,234.9,12,220,420),Lines(-520,-330,236.4,12,220,420),Cyc('rg',46,440,520,234.6,236.4,1,cut=True),Cyc('rg',-1300,470,640,236.5,240,1,rate=.9),MG(Text('TALL',380,-370,100,F(234.9)),Text('LOUD',380,-250,120,F(235.8)),Text('DANGEROUS',380,-120,120,F(236.5),col=RED))]
@scene(240.7,[('thud',242,.4),('howl',241.6,.5),('growl',243.9,.45)])
def _(): return [BG('#54607A','#A9B4C6',t=240.7),MG(Text('NORMAL TIMES',0,-300,130,F(241.0)),Stroke([(-420,-290),(0,-312),(430,-288)],F(242.0),7,24,RED),Text('NORMAL WOLVES',0,-120,130,F(243.4)),Stroke([(-460,-108),(0,-130),(470,-106)],F(244.3),7,24,RED)),Cyc('rw',-700,470,700,241.0,246.5,1,rate=.8)]
@scene(245.6,[('pop',246.6,.3),('whoosh',248.1,.35),('whoosh',248.7,.35),('whoosh',249.2,.35)],go=(1,0))
def _():
    def van(k,x,y,w,t,o,fl=False): return P(k,x,y,w,t,flip=fl,then=(),until=o+.5,act=lambda f,s:mv(0,-60*ramp(f,F(o),F(o+.45)))@grow(o,o+.45,.55)(f,s))
    return [BG('#B7BF6A','#E9E6B0',t=245.6),van('deer',-620,360,480,246.0,248.2),van('cow',20,360,640,246.4,248.9),van('goat',640,360,440,246.8,249.3),MG(Dust(-620,150,F(248.4),F(248.8),22,(.5,.6,.65),(-10,10),(-12,-2),.4,(8,26),20,200),Dust(20,150,F(249.1),F(249.5),22,(.5,.6,.65),(-10,10),(-12,-2),.4,(8,26),20,200),Dust(640,150,F(249.5),F(249.9),22,(.5,.6,.65),(-10,10),(-12,-2),.4,(8,26),20,200))]
@scene(250.5,[('clang',250.8,.45),('knock',251.2,.4),('thud',251.8,.5),('crow',253.2,.4)],go=(1,1))
def _(): return [BG('#A5655A','#E1B6A2',t=250.5),P('helmet',-620,250,520,250.75,live=0),P('bowl',0,250,500,251.05,live=0),P('coffin',620,250,620,251.7,live=0),MG(Text('BATTLES',-620,350,84,F(250.8)),Text('FAMINE',0,350,84,F(251.1)),Text('PLAGUE',620,350,84,F(251.8)))]
@scene(255.4,[('growl',257,.3),('howlfar',255.8,.5)])
def _(): return [BG('#5F8A78','#BBD6C2',t=255.4),P('teachers',0,430,1150,255.8,act=nod(256.7,257.6,amp=.012))]
@scene(258.2,[('howlfar',259.4,.45),('riser',263.4,.35),('whoosh',266.3,.5)],cam=(0,0,1.0,0,0,1.06),go=(1,-1))
def _():
    def blur(c,f,cam,o):
        X=tr(cam,[(o[0],o[1])])[0,0];w=int(330*ramp(f,F(265.8),F(266.8)));a,b=max(int(X-w),0),min(int(X+w),W)
        if w>8 and b-a>8: Q=c[:,a:b].copy();B=cv2.GaussianBlur(Q,(0,0),32);m=np.clip((1-abs(np.linspace(-1,1,b-a)))*3,0,1)[None,:,None].astype(np.float32);c[:,a:b]=Q*(1-m)+B*m
    return [BG('#C7B9A0','#EDE4D0',w=1500,x=-600,t=258.2),BG('#A8322F','#D9715C',w=1500,x=600,t=262.8),MG(Stroke([(0,-440),(14,-100),(-10,180),(4,460)],F(263.0),14,16,INKC)),MG(Text('SCAVENGING',-500,-290,110,F(263.9)),Text('HUNTING',500,-290,130,F(265.2),col=(.92,.97,.99),edge=INKC)),Cyc('rw',-950,400,620,258.9,268.6,1,rate=1.05),Fn(blur)]
# ---- into Paris --------------------------------------------------------------------------------------
@scene(267.6,[('pack',271.8,.7),('howls',268.4,.6),('wind',268,.25)],cam=(0,20,1.0,0,-10,1.08),go=(1,0))
def _(): return [Full('nightroofs',267.7),Birds(268.3,276,5,-230,1,16,(.14,.07,.05)),Tag('1423',0,-360,440,267.95,'red')]+[Cyc('ng',x,y,w,t,275.4,d,phase=p) for x,y,w,t,d,p in((-900,330,420,271.7,1,0),(-1000,400,560,272.3,1,.3),(-1150,470,760,273.1,1,.6))]
@scene(275.0,[('whoosh',275.7,.5),('snarl',276.3,.6),('snarl',277.4,.6),('shout',276.9,.3)])
def _(): return [BG('#31405F','#7C8DB0',t=275.0),P('netmen',0,460,1250,275.4,act=shake(275.8,278.8,7)),MG(Glow(-380,-220,330,F(275.6),amp=.35))]
@scene(279.7,[('steps',280.0,.45),('murmur',283.2,.45),('steps',282.4,.45)],cam=(-60,0,1.0,160,0,1.03),go=(1,1))
def _(): return [BG('#CDA25A','#F0DCA8',t=279.7,w=2600),Birds(279.9,287,7,-410,1,17),Cyc('ww',900,300,400,280.0,286,-1,phase=.3),Cyc('mw',1250,310,410,281.5,286,-1,phase=.7,hue=(.85,1.05,.85)),Walk('polecarry',-40,450,1150,279.9,286.0,tm=283.2,rate=.85),Cyc('mr',-1500,470,520,283.0,286,1,hue=(1.25,.75,.9)),Cyc('mr',-1900,460,500,283.0,286,1,phase=.5)]
@scene(285.6,[('cheer',286.4,.45),('coins',287.4,.6),('coin',288.3,.4),('cheer',290.2,.5)])
def _():
    C=[]
    for i,t in enumerate((287.0,287.4,287.8,288.3,288.7)):
        def dr(c,f,cam,o,t0=F(t),x=-420+rng(f'c{i}').uniform(-50,50)):
            a=f-t0
            if 0<=a<15: put(c,COIN,cam@M(o[0]+x,o[1]-560+2.6*a*a,.62,a*.5)@M(-80,-30))
        C.append(Fn(dr))
    return [BG('#7DAA9C','#D3E6D8',t=285.6),*crowd_joy(-10,1010,330,430,6,286.2,293.2,'jb'),*crowd_joy(130,960,500,600,4,286.4,293.2,'ja'),P('coinhand',-420,500,620,286.0),*C]
@scene(292.8,[('boom',293.3,.5)],go=(1,-1))
def _(): return [BG('#1E1C26','#3A3645',t=292.8,w=2600),MG(Text('then it stopped.',0,0,130,F(293.4),col=(.80,.86,.90),edge=(.10,.08,.09)))]
# ---- December 1438 -----------------------------------------------------------------------------------
@scene(295.5,[('wind',295.5,.6),('water',300.5,.4),('prowl',300.7,.5),('howlfar',297.6,.6),('howl',301.2,.5)],cam=(0,0,1.0,60,20,1.08),go=(1,0))
def _(): return [Full('quay',295.6),Birds(295.8,305,6,-215,-1,17,(.86,.78,.72),(.22,.15,.12)),Tag('DECEMBER 1438',0,-380,760,296.5,'blue'),MG(Snow(-1300,1300,F(295.6),.6,'q'))]+[BridgeWalk('nw',-1080-i*150,-42,215,297.0,304.7,1,phase=i*.27,rate=2.4) for i in range(5)]+[Howl('hn',-740,175,430,297.0,304.7,[297.7,301.1],hold=1.8,vol=0.)]
@scene(304.2,[('prowl',304.4,.6),('growl',305.2,.4)],cam=(0,30,1.0,0,-20,1.08),go=(0,1))
def _(): return [Full('alley',304.3),Cyc('nw',330,-150,210,304.1,309,-1,y1=480,w1=600,rate=.72)]
@scene(306.6,[('pop',308.7,.35),('swish',307.4,.3)],cam=(0,0,.95,60,30,1.25),go=(1,0))
def _(): return [Fn(lambda c,f,cam,o:put(c,pm(parismap()),cam@M(o[0],o[1])@M(-1200,-750),ramp(f,F(306.3),F(306.9)))),MG(Stroke([PM(620,1090),PM(850,960),PM(1050,860),PM(1190,770)],F(307.0),36,11,RED,dash=34),*Ring(*PM(1200,745),58,42,F(308.6),9)),Tag('PLACE AUX CHATS',20,-150,620,308.8,'red')]
@scene(310.0,[('bellfar',310.6,.45),('wind',311,.4),('crow',314,.4)],cam=(-50,0,1.0,60,0,1.09),go=(1,1))
def _(): return [Full('cemetery',310.1),Birds(310.4,319,5,-300,-1,17,CROW),Birds(313.9,320,9,at=(260,250),spread=(560,60),size=20),Tag('HOLY INNOCENTS',0,-400,720,312.2,'plum'),MG(Grid(CROSSI,[(-880+i*98+(i%3)*14,430+(i%2)*60) for i in range(19)],150,F(316.6),2.2),Mist(220,420,F(318.4),(.45,.75,.62),.75,2700,'stench'),Mist(60,360,F(319.4),(.40,.70,.58),.6,2700,'st2'))]
@scene(323.0,[('wind',323,.5),('heart',324.4,.55),('boom',326.3,.45)],cam=(0,0,1.0,0,0,1.10),go=(1,0))
def _(): return [BG('#5C7690','#C5D3DE',t=323.0),P('toy',0,360,1250,324.3,live=0),MG(Snow(-1300,1300,F(323),.8,'toy'))]
@scene(327.6,[('growl',328.2,.6),('howls',328.4,.55)],cam=(-40,0,1.0,40,0,1.05),go=(1,-1))
def _():
    def shadow(c,f,cam,o):
        L,_,_2=cycle('sw');a=f-F(327.9)
        if a>=0: p=L[int((a/34)%1*len(L))].copy();p*=.62;h,w=p.shape[:2];k=1500/w;put(c,p,cam@np.array([[k,0,o[0]-1350+9.*a],[0,k*1.05,o[1]+330-h*k*1.0],[0,0,1.]]),min(1,a/8))
    return [Full('shadowwall',327.7),Fn(shadow)]
@scene(332.0,[('page',332.8,.4),('page',333.3,.4),('boom',333.8,.6)],go=(1,0))
def _(): return [BG('#B5463C','#E39A7C',t=332.0),MG(Leaves([card(460,520,(.10,.08,.09),((str(y),310,190,RED if y==1439 else INKC),('ANNO',58,62,(1,1,1)))) for y in(1436,1437,1438,1439)],0,-20,560,fr(332.3,332.8,333.3,333.8)),Text('THE WORST YET',0,420,120,F(335.6),col=(.92,.97,.99),edge=INKC))]
@scene(337.6,[('gallop',341,.0),('creak',338.6,.4),('steps',341.6,.4)],go=(1,1))
def _(): return [BG('#9FB36A','#E2E7B8',t=337.6),Tower(-100,470,210,760,338.2),MG(Text('INSIDE',-560,-340,100,F(338.6)),Text('OUTSIDE',430,-340,110,F(342.3),col=RED)),Cyc('mw',-900,440,560,338.2,344.8,1),Cyc('ww',-1180,440,560,338.2,344.8,1,phase=.5),Cyc('mw',-1500,440,560,338.2,344.8,1,phase=.2,hue=(1.15,.95,.85))]
@scene(344.1,[('pop',344.4,.3),('pop',345.5,.3),('pop',347,.3),('sheep',349.3,.4)],cam=(0,0,1.0,0,0,1.03),go=(1,0))
def _(): return [BG('#DDB36B','#F5E2B4',t=344.1,w=2500),P('farmer',-690,450,-800,344.2),P('vintner',-230,450,-800,345.3),P('washer',230,450,-800,346.8),P('shepherd',690,450,-820,348.6,act=nod(349.3)),MG(*Ring(690,40,215,440,F(349.4),14))]
@scene(350.8,[('wind',351,.25)],cam=(0,0,1.0,0,0,1.07),go=(1,-1))
def _(): return [BG('#8FA0B8','#D9E0E6',t=350.8),P('shepboy',-360,480,640,351.9),P('shepold',360,480,640,355.4),Tag('12?',-690,-250,300,354.6,'gold'),Tag('60?',740,-35,300,356.0,'gold'),MG(Text('_ _ _ _ _ _ _',0,420,130,F(357.9),col=RED))]
# ---- the shepherd -------------------------------------------------------------------------------------
@scene(359.4,[('sheep',360.5,.5),('birds',361,.2),('bellfar',363,.25)],cam=(0,30,1.0,0,-30,1.08),go=(1,0))
def _(): return [Full('montmartre',359.5),Birds(359.7,368,8,-330,1,15,DUSK),P('shepherd',-560,470,330,360.0,quiet=True),Tag('MONTMARTRE',330,-370,660,362.8,'plum')]
@scene(367.0,[('wind',367.2,.35),('sheep',369.5,.3),('birds',367.2,.12)],cam=(0,0,1.0,0,-20,1.07),go=(1,-1))
def _(): return [Full('vineflock',367.1),Birds(367.0,373,7,-390,-1,15,DUSK,x=700),MG(Mist(330,420,F(368.4),(.88,.90,.88),.85,2800,'marsh'),Mist(420,330,F(369.4),(.90,.90,.86),.9,2800,'marsh2'))]
@scene(371.7,[('sheep',372.5,.7),('heart',373,.4)],go=(1,1))
def _(): return [BG('#7F9A92','#CEDDD2',t=371.7),P('sheepalert',0,410,1200,372.1,act=nod(372.9))]
@scene(374.6,[('prowl',376.6,.8),('heart',375.4,.45)],cam=(0,0,1.0,0,0,1.12),go=(1,0))
def _(): return [BG('#3F5561','#8FA7AC',t=374.6),P('hear',0,540,860,374.9,act=nod(375.6,376.9,amp=-.045,dur=1.1))]
@scene(377.3,[('prowl',377.3,.9),('growl',379.4,.5),('howl',377.8,.4)],cam=(-60,0,1.05,60,0,1.10),go=(1,1))
def _(): return [Full('grass',377.4),Birds(378.3,382.5,10,at=(330,240),spread=(620,60),size=21,col=(.20,.18,.12)),Cyc('rc',-900,520,900,377.5,381.6,1),Cyc('rc',-1500,450,700,378.6,381.6,1,phase=.4,rate=1.5),Cyc('rc',1300,480,760,378.9,381.6,-1,phase=.2,rate=1.3),Track(377.4,381.6,560,3.2,'grass',34,(.10,.13,.10),3000,(150,330))]
@scene(381.3,[('sheep',382.8,.5),('howls',384.0,.5),('pack',384.6,.8),('snarl',385.4,.4)],cam=(0,0,1.0,0,0,1.02),go=(1,0))
def _(): return [BG('#BFA0B8','#EADAE4',t=381.3,w=2500),P('flockbaffled',420,270,720,381.7,act=nod(385.4,386.6,amp=.03)),MG(Stroke([(-800,150),(-480,20),(-120,80)],F(382.6),14,18,INKC,head=True),*Cross(-420,60,120,F(384.0),22))]+[Cyc('rg',x,y,w,t,388.4,1,phase=p) for x,y,w,t,p in((-1150,510,700,384.5,0),(-1350,545,800,385.1,.35),(-1250,525,740,386.2,.7))]
@scene(387.7,[('quill',388.6,.35),('gasp',389.8,.6)],go=(1,-1))
def _(): return [BG('#4B3A4E','#9C829C',t=387.7),P('scribefear',0,540,900,388.0,act=nod(389.8,amp=-.04)),MG(Glow(-420,120,420,F(388.2),amp=.25)),Feather(spot('scribefear',0,540,900,.27,.14),(-330,505),150,389.95,391.35)]
@scene(391.6,[('quill',392.4,.4),('quill',395.2,.4),('snarl',399.2,.6),('sheep',401.4,.45)],cam=(0,0,1.0,0,0,1.05),go=(1,0))
def _():
    c_=(.16,.12,.20);e=None
    return [BG('#EADFC2','#F6F0DF',t=391.6,w=2500),MG(Text('"So eager for human flesh...',0,-330,92,F(393.6),col=c_,edge=e,per=1.6),Text('they attack the SHEPHERD',0,-190,92,F(399.0),col=RED,edge=e,per=1.),Text('and leave the animals alone."',0,-60,92,F(400.6),col=c_,edge=e,per=1.)),P('crook',-330,440,900,399.6,live=0),P('lamb',600,440,540,401.2)]
@scene(403.2,[('tick',404.0+i*.28,.35) for i in range(7)]+[('stamp',409.9,.6),('gallop',405.5,.6),('howl',404.6,.45)],cam=(0,0,1.0,0,0,1.05),go=(1,1))
def _():
    L=[]
    for i,d in enumerate(range(24,31)): L.append(card(230,250,RED,((str(d),160,110,INKC),('SEPT',28,32,(1,1,1)))))
    def dr(c,f,cam,o):
        for i,p in enumerate(L):
            a=f-F(404.0+i*.28)
            if a>0: put(c,p,cam@M(o[0]-780+i*260,o[1]-300,max(.05,back(min(1,a/8))))@M(-115,-125))
    return [BG('#8E9FB5','#DCE3EA',t=403.2,w=2500),Fn(dr),Cyc('rg',-1300,330,560,405.4,408.0,1),MG(Grid(PERSON,[(-810+i*125,400) for i in range(14)],[210][0],F(408.4),2.4,[(i,F(410.2)+i*4) for i in range(14)]),Count(1,14,0,60,190,F(408.4),F(409.9)))]
@scene(413.0,[('swish',414.6,.3),('pop',416,.35),('pop',418,.35),('howl',418.8,.3)],cam=(-80,-40,.98,110,-50,1.05),go=(1,0))
def _(): return [Fn(lambda c,f,cam,o:put(c,pm(parismap()),cam@M(o[0],o[1])@M(-1200,-750),ramp(f,F(412.7),F(413.3)))),MG(Stroke([PM(900,300),PM(1250,330),PM(1600,430),PM(1800,640),PM(1800,850)],F(415.6),58,13,RED,dash=38,head=True),*Ring(*PM(900,300),120,86,F(416.0),10),*Ring(*PM(1790,870),62,52,F(418.0),10)),Tag('MONTMARTRE',-300,-262,520,416.1,'plum'),Tag('PORTE SAINT-ANTOINE',560,260,760,418.1,'red')]
# ---- Courtaud -----------------------------------------------------------------------------------------
@scene(421.6,[('howl',422.2,.6),('prowl',426.6,.5)],cam=(-50,0,1.0,60,-10,1.10),go=(1,-1))
def _():
    o_=(-1000+(F(426.25)-F(421.9))/28*.62*.30*1000,);return [Full('ridge',421.7),Birds(421.9,432,7,-190,-1,25,(.05,.04,.08)),Cyc('cw',-1000,335,1000,421.9,426.25,1,rate=.62,cut=True),Howl('hc',o_[0],335,1000,426.25,431.2,[426.6],hold=2.6,vol=.65,cut=True),MG(Text('BIG',-560,-400,96,F(426.8),col=(.90,.96,.98),edge=INKC),Text('BOLD',-80,-400,96,F(427.6),col=(.90,.96,.98),edge=INKC),Text('CUNNING',480,-400,96,F(429.4),col=(.90,.96,.98),edge=INKC))]
@functools.lru_cache(2)
def ctcycle(tail=0.): return [wolfrig.wolf(i/16,'walk','sil',tail=tail) for i in range(16)]
@scene(430.5,[('swish',431.4,.35),('stamp',431.7,.45)],go=(1,1))
def _():
    def two(c,f,cam,o):
        for x,L,t in((-480,cycle('rw')[0],430.8),(470,cycle('cw')[0],431.1)):
            a=f-F(t)
            if a>0: p=L[int((a/36)%1*len(L))];h,w=p.shape[:2];k=900/w;put(c,p,cam@np.array([[k,0,o[0]+x-450],[0,k,o[1]+320-h*k*.9],[0,0,1.]]),min(1,a/7))
    return [BG('#7C9CAE','#D2E0E2',t=430.5,w=2600),Fn(two),MG(Stroke([(300+0*i,0) for i in range(0)] or [(165+95*np.cos(q),75+85*np.sin(q)) for q in np.linspace(-2.2,4.4,22)],F(431.6),13,14,RED),Text('any wolf',-520,-330,100,F(431.0)),Text('tail gone!',470,-330,120,F(431.8),col=RED))]
@scene(435.3,[('growl',436.4,.5),('howlfar',435.4,.5),('stamp',436.5,.4),('stamp',437.7,.35)],cam=(0,0,1.0,0,0,1.12),go=(1,0))
def _(): return [BG('#5B4A5E','#A893A8',t=435.3),P('courtfront',0,470,800,435.7,act=lambda f,s:grow(435.9,439.4,1.22)(f,s)@mv(0,-7*abs(np.sin((f-F(436))/24*np.pi/.7)))),Tag('COURTAUD',-600,-330,560,436.5,'gold'),Tag('"bobtail"',620,-330,440,437.7,'red')]
@scene(439.2,[('creak',440.6,.45),('growl',441,.6),('heart',442.4,.4)],cam=(0,0,1.0,0,40,1.10),go=(1,0))
def _():
    def eyes(c,f,cam,o):
        a=f-F(441.0)
        if a<0: return
        g=min(1,a/8)*(0 if (a%52) in range(38,43) else 1);q=np.linspace(0,6.28,20)
        for x in(-60,60): fill(c,tr(cam,np.stack([o[0]+x+34*np.cos(q),o[1]+318+15*np.sin(q)-np.sign(x)*4*np.cos(q)],1)),(.12,.70,.98),g);fill(c,tr(cam,np.stack([o[0]+x+7*np.cos(q),o[1]+318+13*np.sin(q)],1)),(.03,.03,.05),g)
    return [BG('#36405F','#7F8CB2',t=439.2),P('bed',0,440,1150,439.6,act=shiver(1.4)),MG(Glow(0,318,150,F(441),(.05,.35,.8),.3)),Fn(eyes)]
@scene(443.4,[('door',445.0,.45)])
def _(): return [BG('#D39A84','#F2D3C0',t=443.4),P('mother',0,520,820,443.7,act=nod(444.3,444.9,445.5,amp=.035,dur=.35))]
@scene(447.0,[('murmur',448,.18),('bellfar',455.6,.3)],cam=(0,0,1.0,0,0,1.08),go=(1,-1))
def _(): return [BG('#7D94B4','#D3DEEA',t=447.0,w=2500),P('goodbye',-420,470,980,447.3,act=nod(449.3,451.8,453.2,amp=.018)),Cyc('mw',-62,460,640,446.8,455.5,1,rate=.62)]
@scene(456.7,[('boom',457.3,.45),('stamp',457.35,.5),('stamp',458.5,.6),('howl',458.6,.35)],go=(1,0))
def _(): return [BG('#D6A92F','#F3DC8A',t=456.7),MG(Text('BEWARE OF',0,-120,190,F(457.2)),Text('COURTAUD!',0,130,270,F(458.4),col=RED))]
