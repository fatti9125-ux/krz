"""7:39 - 14:43."""
from scenes1 import *
from scenes1 import _inkn
class Hounds:
    """Two hounds straining ahead of the huntsmen."""
    def __init__(s,D,t0,t1,tm): s.L=[Cyc('hd',x,y,w,t0,t1,1,phase=p,stay=True,rate=.8) for x,y,w,p in D];s.X=[q.x for q in s.L];s.tm=tm;s.sfx=[];Hounds.now=s
    def v(s): return 100*group('hunters')[1]*1200/art('hunters').shape[1]*1.15*.62/24
    def draw(s,c,f,cam):
        for q,x in zip(s.L,s.X): q.x=x+(f-s.tm)*s.v();q.draw(c,f,cam)
def leash(c,f,cam,o):
    s=Hounds.now;q=s.L[0]
    if not q.t0+4<=f<q.t1-4: return
    h=np.array([o[0]-420+(f-s.tm)*s.v()+1200*.085,o[1]+450-1200*.36])
    for i,q in enumerate(s.L): e=np.array([q.x+q.w*.20,q.y-q.w*.36+q.w*.03*np.sin(f*.5+i)]);m=(h+e)/2+(0,22+8*np.sin(f*.7+i));u=np.linspace(0,1,14)[:,None];P=h*(1-u)**2+2*m*u*(1-u)+e*u**2;poly(c,tr(cam,P),7*cam[0,0],(.08,.08,.10),1);poly(c,tr(cam,P),3.5*cam[0,0],(.25,.34,.46),1)
class Plough:
    """Farmer and ox: both on real steps, the beam between them."""
    def __init__(s,t0,t1): s.m=Walk('ploughman',-330,450,-820,t0,t1,tm=t0+1.6,rate=.8,go=.8);s.o=Cyc('ox',300,440,1050,t0,t1,1,rate=.9,stay=True);s.x=s.o.x;s.sfx=[]
    def draw(s,c,f,cam):
        dx=s.m.dx(f);s.o.x=s.x+dx;s.o.draw(c,f,cam);a=min(1,(f-s.m.t0+1)/5,(s.m.t1-f)/5)
        if s.m.t0<=f<s.m.t1:
            x,y=s.x+dx,s.o.y
            I=(.07,.07,.09);WD=(.30,.44,.60);IR=(.46,.47,.49);Q=lambda P:tr(cam,[(x+p,y+q) for p,q in P])
            fill(c,Q([(-1500,14),(-1000,2),(-560,6),(-430,16),(-560,30),(-1000,34),(-1500,30)]),(.22,.34,.46),.75*a)      # the furrow behind the share
            for P,z in(([(-868,-326),(-770,-262),(-640,-205),(-540,-219),(196,-374)],0),([(-640,-205),(-600,-100),(-580,-8)],6)):
                for col,w in((I,28+z),(WD,18+z)): poly(c,Q(P),w*cam[0,0],col,a)
            for g_,col in((0,I),(7,WD)): fill(c,Q([(-700+g_,-26+g_),(-520-g_,-34+g_),(-500-g_,14-g_),(-690+g_,18-g_)]),col,a)
            for g_,col in((0,I),(7,IR)): fill(c,Q([(-560+g_,-50+g_*1.6),(-420-g_*2.4,14-g_),(-560+g_,20-g_)]),col,a)
            for g_,col in((0,I),(6,(.24,.33,.44))): fill(c,Q([(176+g_,-440+g_),(214-g_,-436+g_),(226-g_,-318-g_),(186+g_,-314-g_)]),col,a)      # yoke at the neck
            r=rng('clod')
            for i in range(9): u=(f/15+i/9)%1;p,q=-430+r.uniform(-60,30)-150*u,10-r.uniform(40,95)*np.sin(np.pi*u);z=r.uniform(7,15);fill(c,Q([(p+z*np.cos(e),q+z*.8*np.sin(e)) for e in np.linspace(0,5.6,7)]),(.18,.29,.40),a*min(1,4*(1-u)))
        s.m.draw(c,f,cam)
def ctrun(kind='gallop'): return _ctr(kind)
@functools.lru_cache(3)
def _ctr(kind): return [wolfrig.wolf(i/16,kind,'sil',tail=0.) for i in range(16)]
class CtRun(Cyc):
    """Courtaud: painted, no tail."""
    def __init__(s,kind,*a,**k): super().__init__('cg' if kind[-1]=='g' else 'cw',*a,**k)
@scene(459.7,[('dogs',462.0,.6),('steps',462.2,.5),('steps',464.6,.45),('dogs',465.2,.4),('arrow',466.3,.4),('snap',467.7,.6)],cam=(-80,0,1.0,80,0,1.04),go=(1,1))
def _():
    lash=Fn(lambda c,f,cam,o:leash(c,f,cam,o));return [BG('#8CA7B4','#DCE7E8',t=459.7,w=2600),Birds(460.6,470,7,-270,-1,17),Hounds(((-20,390,560,.0),(170,440,620,.4)),461.9,469,F(465.0)),lash,Walk('hunters',-420,450,1200,461.9,469.0,tm=465.0,rate=1.15,go=.62),P('trap',720,440,360,467.4,live=0),MG(Text('PARIS WANTS HIM DEAD',0,-400,110,F(460.2),col=RED))]
@scene(468.6,[('howl',468.9,.5),('gallop',469.0,.8),('water',469,.4),('dogs',471.6,.3)],cam=(-40,0,1.0,40,0,1.05),go=(1,0))
def _(): return [Full('marsh',468.7),Birds(469.3,475,11,at=(200,150),spread=(620,40),size=22,col=(.20,.17,.15)),CtRun('sg',-1050,165,420,469.0,470.7,1),CtRun('sg',1150,300,620,471.9,474.6,-1),MG(Mist(330,380,F(468.7),(.85,.90,.90),.7,2800,'mr'),Dust(-300,380,F(469.2),F(473.8),70,(.90,.88,.80),(-8,8),(-20,-6),1.3,(4,11),20,1700))]
@scene(474.0,[('stamp',475.4,.5),('bellfar',478.4,.4),('dogs',481,.45),('gallop',481.2,.6),('snap',483.5,.8),('thud',483.6,.6)],cam=(0,0,1.0,0,0,1.05),go=(1,-1))
def _():
    def cage(c,f,cam,o):
        a=f-F(483.5)
        if a<0: return
        y=-900+min(1,a/5)*900
        for i in range(9): poly(c,tr(cam,[(o[0]-420+i*105,o[1]+y-280),(o[0]-420+i*105,o[1]+y+410)]),20*cam[0,0],(.10,.10,.13),1)
        for yy in(-280,410): poly(c,tr(cam,[(o[0]-440,o[1]+y+yy),(o[0]+440,o[1]+y+yy)]),28*cam[0,0],(.10,.10,.13),1)
    return [BG('#7A5E7C','#CDB6CB',t=474.0,w=2500),MG(Leaves([card(440,480,RED,((str(d),290,200,INKC),('NOV 1439',50,54,(1,1,1)))) for d in(8,9,10)],-700,-190,360,fr(474.4,474.9,475.3))),Tag("SAINT MARTIN'S EVE",330,-390,860,478.6,'gold'),CtRun('sg',-1200,120,300,476.8,480.6,1),CtRun('sg',-1300,400,760,481.43,482.25,1,cut=True),Fn(lambda c,f,cam,o:caught(c,f,cam,o)),Fn(cage)]
def caught(c,f,cam,o):
    if f>=F(482.25): a=f-F(482.25);L=cycle('lc')[0];p=L[int(a/(1.2 if f>F(483.5) else 2.6))%len(L)];h,w=p.shape[:2];k=760/w;x=o[0]-60;put(c,p,cam@np.array([[k,0,x-380],[0,k,o[1]+400-h*k*.9],[0,0,1.]]))
@scene(484.7,[('gasp',487.8,.5),('murmur',486,.3)],cam=(0,0,1.0,0,0,1.10),go=(1,0))
def _(): return [BG('#5F7F6E','#B9D0BC',t=484.7),P('fearface',0,560,940,485.6,act=shiver(1.5)),MG(Text('HOW TERRIFIED?',0,-420,110,F(487.6)))]
@scene(490.7,[('brush',493.9,.5),('squeak',496.0,.55),('cart',499.6,.5),('drum',502.4,.55),('cheer',497.5,.4),('cheer',502.6,.45),('murmur',501,.3)],cam=(-120,0,1.0,180,0,1.03),go=(1,1))
def _(): return [BG('#C59A4C','#EFDDA8',t=490.7,w=2600),Birds(496.5,506,7,-420,1,17,WHITE,INKC),MG(Text('A DITCH?',-300,-160,130,F(493.2),F(495.0)),Stroke([(-610,-140),(-300,-168),(20,-148)],F(493.9),7,26,RED,off=F(495.0))),Cyc('ww',1250,310,400,496.5,505.6,-1,rate=.8),Cyc('mw',1500,300,400,498.0,505.6,-1,phase=.5,rate=.8,hue=(.9,.9,1.1)),*crowd_joy(-820,1050,300,480,9,497.0,505.6,'jc'),Walk('barrow',60,450,1250,495.2,505.6,tm=501.0,rate=.8,go=.55),MG(Text('LIKE A CAPTURED GENERAL',60,-400,96,F(502.0)))]
@scene(505.0,[('cheer',505.6,.4),('runcrowd',509.6,.6),('clang',510.4,.4),('runcrowd',512.4,.6)],cam=(-60,0,1.0,120,0,1.04),go=(1,0))
def _(): return [BG('#87A7C0','#DCE8EE',t=505.0,w=2600),Birds(506.4,512,10,at=(520,300),spread=(560,40),size=20),P('tools',250,440,900,509.9,live=0)]+[Cyc('mr',-1100-i*330,300+(i%3)*70,470+(i%3)*50,506.0+(i%2)*.1,515.4,1,phase=i*.29,rate=1+.05*(i%3),hue=[None,(1.25,.75,.9),(.8,.95,1.3),(1.1,1.1,.8),(1.3,1.,.7)][i%5]) for i in range(9)]+[Cyc('mc',-1300-i*420,455-(i%2)*30,620,509.6,515.4,1,phase=i*.37,rate=.97+.04*(i%2)) for i in range(6)]
@scene(515.2,[('growl',517.2,.5),('gasp',518.7,.5),('boom',519.5,.4)],cam=(0,0,1.0,0,0,1.14),go=(1,-1))
def _(): return [BG('#7B2E3A','#C8705E',t=515.2),P('courthead',-370,470,960,515.6,live=0),MG(Text('FAMOUS',500,-280,130,F(517.2)),Text('TERRIBLE',500,-100,130,F(518.0)),Text('HORRIBLE',500,90,122,F(519.1),col=RED))]
@scene(520.4,[('creak',522.4,.4),('thud',523.8,.6)],go=(1,1))
def _():
    q=lambda f:.03*np.sin((f-F(520.8))*.12)*(f<F(522.8))-.15*ramp(f,F(522.8),F(523.6))+.05*ramp(f,F(524.6),F(525.4))-.035*np.sin((f-F(523.6))*.33)*np.exp(-max(0,f-F(523.6))*.055)*(f>F(523.6))
    def sc(c,f,cam,o):
        u=ramp(f,F(520.6),F(521.2))
        if u<=0: return
        W=1080;(post,beam,lp,rp),at=_scale();h,w=post.shape[:2];k=W/w;B=cam@mv(o[0]-W/2,o[1]+450-h*k)@np.diag([k,k,1.]);a=q(f);C=at(.5,.19);J=[at(.227,.207),at(.772,.207)];R=mv(*C)@rot(a,0,0)@mv(-C[0],-C[1]);D=[(R@np.array([*x,1.]))[:2]-x for x in J]
        put(c,post,B,u)
        for n,(p,d,uv) in enumerate(((lp,D[0],(.227,.655)),(rp,D[1],(.772,.648)))):
            Z=B@mv(*d);X=at(*uv)
            if n==0: L=ctrun('walk')[4];g=ramp(f,F(521.5),F(521.9));hh,ww=L.shape[:2];z=330/ww/k;fallin=(1-g)*-140;put(c,L,Z@np.array([[z,0,X[0]-ww*z/2],[0,z,X[1]-hh*z*.9+fallin],[0,0,1.]]),g*u)
            else:
                s=cycle('sw')[0][6];hh,ww=s.shape[:2];z=150/ww/k
                for i,(x,y) in enumerate(((-75,0),(0,0),(75,0),(-38,-50),(38,-50))): g=ramp(f,F(524.3)+i*4,F(524.3)+i*4+6);put(c,s,Z@np.array([[z,0,X[0]+x/k-ww*z/2],[0,z,X[1]+(y-(1-g)*120)/k-hh*z*.9],[0,0,1.]]),g*u)
            put(c,p,Z,u)
        put(c,beam,B@R,u)
    return [BG('#B9C08A','#E8EBC9',t=520.4),Fn(sc),MG(Text('COURTAUD',-640,-330,84,F(521.8)),Text('ALL THE',650,-360,76,F(524.4)),Text('OTHERS',650,-265,76,F(524.8)))]
@functools.lru_cache(1)
def _scale():
    """The painted balance taken apart: post, beam, left pan, right pan."""
    a=art('scales','ink');x0,y0,_=art('scales','ink',box=True);h0,w0=load('scales').shape[:2];h,w=a.shape[:2];U=(np.arange(w)+x0)/w0;V=((np.arange(h)+y0)/h0)[:,None];U=U[None]
    side=(np.abs(U-.5)>.085)&(V>.222)&(V<.76);bm=(np.abs(U-.5)>.035)&(V>.13)&(V<=.222)|(np.abs(U-.5)<=.045)&(V>.135)&(V<.245)
    f=lambda m:a*m[...,None].astype(np.float32);return (f(~side&~bm|(np.abs(U-.5)<.03)&(V>.13)&(V<.3)),f(bm),f(side&(U<.5)),f(side&(U>.5))),lambda u,v:np.array([u*w0-x0,v*h0-y0])
@scene(526.7,[('coins',530.6,.6),('murmur',532.2,.4),('coins',532.8,.6),('coins',534,.5)],go=(1,0))
def _():
    def rain_(c,f,cam,o):
        for i in range(26):
            a=f-F(530.4)-i*4;r=rng(f'rc{i}')
            if 0<=a<17: put(c,COIN,cam@M(o[0]-330+r.uniform(-90,90),o[1]-560+2.3*a*a,.5,a*.4+i)@M(-80,-30))
    return [BG('#5B8C86','#BFDDD0',t=526.7),Fn(rain_),P('showman',0,520,1000,527.4,act=nod(530.3,532.6,amp=.04))]
@scene(535.2,[('coin',537.6+i*.14,.4) for i in range(11)],go=(1,1))
def _(): return [BG('#93622F','#DDB06A',t=535.2),MG(Grid(COIN,[(0,390-i*46) for i in range(11)],130,F(537.5),3.4),Text('10+',-520,-60,280,F(538.3),col=(.92,.97,.99),edge=INKC),Text('FRANCS',-520,170,130,F(538.9),col=(.92,.97,.99),edge=INKC))]
@scene(541.4,[('pipe',541.6,.45),('cheer',542,.45),('fire',541.6,.4)],cam=(0,0,1.0,0,0,1.06),go=(1,-1))
def _(): return [BG('#33305A','#7D6FA6',t=541.4,w=2500),*crowd_joy(-1020,1020,330,400,9,541.6,547.2,'jd',.04),Walk('dance',0,470,1150,541.6,547.0,rate=1.7,go=0),*crowd_joy(-880,-640,520,640,2,541.8,547.2,'je',.1),*crowd_joy(650,890,520,640,2,541.9,547.2,'jf',.1),MG(Glow(0,140,460,F(541.8),amp=.42),Dust(0,120,F(542),F(546.2),70,(.25,.65,1.),(-5,5),(-20,-8),-.1,(3,8),30,160)),MG(Text('THE MONSTER IS DEAD',0,-420,100,F(543.2),col=(.92,.97,.99),edge=INKC))]
@scene(546.4,[('snuff',546.8,.5),('growl',547.6,.8),('heart',547.2,.5)],go=(1,0))
def _():
    def eyes(c,f,cam,o):
        q=np.linspace(0,6.28,20);r=rng('eyes')
        for i in range(13):
            x,y,s=r.uniform(-800,800),r.uniform(-330,330),r.uniform(.7,1.6);a=f-F(547.2)-i*1.8
            if a<0 or (f+i*17)%61<4: continue
            for d in(-1,1): fill(c,tr(cam,np.stack([o[0]+x+d*38*s+20*s*np.cos(q),o[1]+y+8*s*np.sin(q)-d*5*s*np.cos(q)],1)),(.15,.72,.98),min(1,a/6));fill(c,tr(cam,np.stack([o[0]+x+d*38*s+4*s*np.cos(q),o[1]+y+7*s*np.sin(q)],1)),(.03,.03,.05),1)
    return [BG('#0E0D14','#1E1C28',t=546.4,w=3000,rough=.35),Fn(eyes)]
# ---- December 1439 --------------------------------------------------------------------------------------
@scene(549.1,[('page',550.2,.4),('page',551.2,.4),('stamp',552.4,.5)],go=(1,1))
def _(): return [BG('#A7B9C9','#E5ECF0',t=549.1),MG(Leaves([card(440,500,(.55,.36,.18) if m!='NOV' else RED,((d,300,200,INKC),(m+' 1439',52,54,(1,1,1)))) for m,d in(('NOV','10'),('NOV','28'),('DEC','5'),('DEC','16'))],0,-20,600,fr(549.4,550.2,551.0,551.9)),Snow(-1300,1300,F(549.1),.6,'dec'))]
@scene(554.4,[('howls',554.7,.8),('wind',554.4,.4)],cam=(0,20,1.0,0,-20,1.08),go=(1,0))
def _(): return [Full('snowhill',554.5),Birds(554.4,558.6,6,-310,1,20,(.30,.16,.12),x=-500)]+[Howl('hn',x,y,w,554.4,558.2,[t],dir=-1 if fl else 1,hold=1.9,vol=0.) for x,y,w,t,fl in((-640,350,560,554.7,0),(-190,285,430,555.1,0),(330,300,460,555.4,1),(740,390,620,554.9,1))]
@scene(557.5,[('wind',557.5,.6),('howlfar',557.8,.5),('tick',559.4,.4),('heart',559.4,.4)],cam=(0,0,1.0,0,0,1.08),go=(1,-1))
def _(): return [BG('#8BA0AF','#D7E0E4',t=557.5),P('veils',0,360,1400,558.4,live=2.6),MG(Snow(-1300,1300,F(557.5),.7,'v'),Text('4',640,-370,180,F(559.4),col=RED))]
@scene(561.2,[('tick',565.1+i*.06,.35) for i in range(17)]+[('howl',563.0,.45),('snarl',564.7,.6),('boom',568.7,.5)],cam=(0,0,1.0,0,0,1.04),go=(1,0))
def _(): return [BG('#C4B39A','#EDE4D2',t=561.2,w=2500),Cyc('rg',-1150,400,760,563.2,566,1),MG(Text('THE FOLLOWING FRIDAY',0,-410,96,F(562.4)),Grid(PERSON,[(-840+i*105,430) for i in range(17)],220,F(564.9),1.6,[(j,F(568.7)+i*3) for i,j in enumerate((1,2,4,5,7,8,10,11,13,14,16))]),Count(1,17,-300,60,210,F(564.9),F(566.0),col=INKC),Count(0,11,330,60,210,F(568.7),F(570.0)))]
@scene(571.4,[('wind',571.5,.6)],go=(1,1))
def _(): return [BG('#9AB0C4','#E3EBF0',t=571.4),Birds(571.6,577,5,-330,-1,20,x=800),P('barrowempty',0,390,1080,571.7,live=0),MG(Snow(-1300,1300,F(571.4),.9,'bw'))]
@scene(575.6,[('riser',579.6,.3),('growl',582.4,.45)],cam=(0,0,1.0,0,20,1.14),go=(1,0))
def _(): return [Full('handshadow',575.7),MG(Glow(0,480,520,F(575.8),amp=.22))]
@functools.lru_cache(1)
def _poster():
    a=card(560,700,(.10,.10,.12),(('WANTED',60,72,(1,1,1)),('COURTAUD',600,84,RED)));q=ctrun('walk')[2];q=cv2.resize(q,(520,320),interpolation=cv2.INTER_AREA);R=a[190:510,20:540];R*=1-q[...,3:];R+=q;return a
def poster(c,f,cam,o):
    u=ramp(f,F(585.0),F(585.5));q=.05*np.sin((f-F(585.3))/26.)*np.exp(-max(0,f-F(585.3))/160)+.02
    if u>0: put(c,_poster(),cam@mv(o[0]-450,o[1]-400-500*(1-u))@rot(q,0,0)@mv(-280,0),1)
@scene(584.7,[('page',585.6,.4),('stamp',586.4,.4),('stamp',587.2,.4),('stamp',588.2,.4)],go=(1,-1))
def _(): return [BG('#C66B45','#EFB588',t=584.7),Fn(poster),MG(Text('A VILLAIN',430,-230,120,F(586.0)),Text('WITH A NAME',430,-70,110,F(586.8)),Text('AND NO TAIL',430,90,110,F(587.9)),Text('= easy to understand',430,290,86,F(589.8),col=RED))]
@scene(594.0,[('rally',595.6,.4),('pop',597.4,.3),('pop',597.9,.3),('pop',598.4,.3),('pop',598.9,.3)],cam=(0,0,1.0,0,0,.94),go=(1,1))
def _():
    s=cycle('sw')[0][5];pts=[PM(x,y) for x,y in((560,520),(640,820),(700,1230),(980,380),(1010,1370),(1400,260),(1500,1380),(1880,560),(1960,840),(1860,1230),(380,980),(2100,1100),(1660,320),(420,620))]
    return [Fn(lambda c,f,cam,o:put(c,pm(parismap()),cam@M(o[0],o[1])@M(-1200,-750),ramp(f,F(593.6),F(594.3)))),MG(Fly(s,pts,150,F(596.9),4.,frm=PM(1230,860)),*[Ring(x,y-55,130,86,F(597.4)+i*5,8)[0] for i,(x,y) in enumerate(pts)]),Tag('20 YEARS OF WAR',-600,-470,640,600.8,'red'),Tag('FAMINE',10,-470,380,602.8,'red'),Tag('UNBURIED DEAD',610,-470,600,603.8,'red')]
@scene(606.0,[('howls',606.4,.45),('swish',608.6,.5),('snarl',609,.5),('snarl',609.6,.6),('growl',609.8,.7)],go=(1,0))
def _(): return [BG('#3E6B4A','#9DC08C',t=606.0),P('hydra',0,470,1200,606.4,act=nod(607.4,608.6,609.6)),MG(Stroke([(-700,-260),(-200,-190),(420,-330)],F(608.5),5,30,(.96,.98,1.),off=F(609.2))),Tag('HYDRA',-640,-300,420,609.6,'gold')]
@scene(610.9,[('count',619.1,.5),('boom',620.4,.4)],cam=(0,0,1.0,0,0,1.04),go=(1,-1))
def _(): return [BG('#DDE2D0','#F4F4E8',t=610.9,w=2500),MG(Timeline(0,-330,1400,1436,1440,F(612.4),F(615),((1436,'1436',-80),(1440,'1440',-80)),1),Grid(PERSON,[(-800+(i%20)*84,60+(i//20)*140) for i in range(80)],112,F(616.6),.95),Text('60 - 80',0,-165,170,F(619.2),col=RED,edge=(.96,.98,.99)))]
@scene(622.8,[('page',624,.4),('rally',628.6,.4),('gasp',631,.5)],cam=(0,0,1.0,0,0,1.06),go=(1,1))
def _():
    s=cycle('sw')[0][3];r=rng('many');pts=[(r.uniform(-1000,1000),r.uniform(-420,-40)) for _ in range(34)]
    return [BG('#A9803C','#E8CE92',t=622.8,w=2500),MG(Fly(s,pts,130,F(628.2),2.,frm=(180,250))),P('chartier',0,530,1060,623.4,act=nod(627.2,631.0,amp=-.04)),Tag('JEAN CHARTIER',0,430,700,625.8,'green')]
# ---- the war ends ---------------------------------------------------------------------------------------
@scene(635.4,[('thud',640.2,.4),('birds',640.6,.35)],go=(1,0))
def _(): return [BG('#8FBF9A','#DDEFD6',t=635.4),Birds(636.6,642.6,9,at=(330,250),spread=(700,60),size=24,col=WHITE,ink=INKC),P('swordplough',0,480,-800,636.0,live=0),MG(Text('THE WAR ENDS',0,-430,120,F(640.0)))]
@scene(642.2,[('march',643,.4),('whoosh',643.8,.4),('stamp',644.9,.4)],cam=(0,60,.95,-60,-20,1.05),go=(1,1))
def _():
    def eng(c,f,cam,o):
        if f<F(642.4): return
        u=.55*ramp(f,F(643.2),F(645.2))+.45*ramp(f,F(646.2),F(649.2));m=_eng();g=np.clip((m-u)*7,0,1);p=np.dstack([np.ones(m.shape+(3,),np.float32)*np.array((.25,.22,.80),np.float32)*(g*.62)[...,None],g*.62]).astype(np.float32);put(c,p,cam@M(o[0],o[1]+60,4.)@M(-300,-225),ramp(f,F(642.3),F(642.9)))
    x,y=ll(2.35,48.86);x2,y2=ll(1.85,50.95)
    return [Fn(lambda c,f,cam,o:put(c,pm(landmap()),cam@M(o[0],o[1]+60)@M(-1200,-900),ramp(f,F(641.9),F(642.4)))),Fn(eng),MG(*Ring(x,y+60,44,34,F(644.0),9),Stroke([(x-20,y+30),(x-60,(y+y2)/2+60),(x2-60,y2+40)],F(646.4),40,15,INKC,head=True)),Tag('PARIS',x+190,y+70,300,644.1,'gold'),Tag('1436',-560,-330,380,644.8,'red')]
@functools.lru_cache(1)
def _eng():
    """Northern France under English rule, shrinking toward Calais (schematic)."""
    m=cv2.resize(francemask(),(600,450),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:450,0:600].astype(np.float32);x,y=ll(1.85,50.95);cx,cy=x/4+300,y/4+225;d=np.hypot(xx-cx,(yy-cy)*1.05)/210+(noise(450,600,90,rng('en'),4)-.5)*.35;return m*np.clip(1.12-d,0,1)
@scene(651.6,[('birds',652,.4),('creak',652.8,.3),('steps',652,.4)],cam=(-60,0,1.0,120,0,1.04),go=(1,0))
def _(): return [BG('#D9C06A','#F4E8B4',t=651.6,w=2600),Birds(651.7,655.2,8,-330,1,19,WHITE,INKC,x=-300),Plough(651.7,655.0)]
@scene(654.3,[('hammer',655.05,.7)],go=(1,-1))
def _(): return [BG('#86B7C9','#DDEEF0',t=654.3),Birds(654.3,657,6,-400,-1,17,x=500),P('builders',0,470,1060,654.2,dur=.5,act=nod(655.05,655.5,655.95))]
@scene(656.3,[('bellfar',656.8,.6)],go=(1,0))
def _(): return [BG('#B9A7CC','#EAE2F0',t=656.3),Birds(656.6,661,5,-360,1,17,x=-700),P('burial',0,460,1200,656.7,act=nod(658,amp=.012,dur=1.4))]
@scene(660.0,[('steps',660.8,.45),('birds',662,.3),('steps',663.2,.4),('howlfar',663.6,.45)],cam=(-40,0,1.0,60,0,1.04),go=(1,1))
def _(): return [BG('#9CC27A','#E4F0C4',t=660.0,w=2600),Birds(660.2,667.4,8,-380,1,18,WHITE,INKC),Cyc('ww',760,300,400,660.4,667.4,-1,rate=.9),Walk('villagers',-120,460,1150,660.3,667.4,tm=664.0,rate=.85,go=.8),Cyc('rw',-1300,480,520,661.8,667.4,1,rate=1.3)]
@scene(666.6,[('horsewalk',666.9,.8),('drum',670.6,.5),('stamp',673.2,.4)],go=(1,0))
def _(): return [BG('#2F4C8C','#8FA8D6',t=666.6),*[Cyc('kw',x,y,w,666.8,670.0,1,phase=p,rate=1.1,exit=False) for x,y,w,p in((-900,400,760,0.),(-420,430,820,.4),(130,410,780,.75))],P('louis',0,540,-850,669.7,act=nod(672,674,amp=.02)),MG(Text('THE KINGS STRIKE BACK',0,-430,104,F(667.4))),Tag('LOUIS XI',-560,300,480,670.8,'gold'),Tag('1461',560,300,380,673.1,'red')]
@scene(674.3,[('horses',674.3,1.),('dogs',675.0,.55),('whinny',677.4,.35)],cam=(-60,0,1.0,60,0,1.05),go=(1,-1))
def _(): return [BG('#D8A25C','#F4DDB2',t=674.3,w=2600),Birds(674.6,679.4,9,at=(500,120),spread=(700,60),size=17),Rider(-560,250,560,674.4,679,-700,120,kind='hg',phase=.4),Track(674.2,678.8,290,40,'grass',14,(.24,.34,.32),2900,(26,56),'fr'),Rider(-660,440,980,674.4,679,-1000,190,kind='hg'),Rider(-60,455,1000,674.7,679,-1500,150,kind='hg',phase=.6)]+[Rider(x,y,w,t,679,-900,120,kind='hd',phase=p) for x,y,w,t,p in((230,430,420,674.5,.1),(480,480,460,674.8,.5),(40,500,440,675.1,.8))]+[Rider(850,440,520,674.4,679,-1200,60,kind='rg'),Track(674.2,678.8,530,72,'grass',18,(.16,.24,.20),3000,(60,140),'gr'),MG(Dust(-250,440,F(674.8),F(678.4),90,(.45,.65,.80),(-44,-14),(-12,-1),.3,(8,30),18,1200))]
@scene(678.6,[('count',680.2,.5),('count',681.6,.5),('boom',683.4,.4)],cam=(0,0,1.0,0,0,1.03),go=(1,1))
def _():
    s=cycle('sw')[0][5];return [BG('#C9CED8','#F0F1F3',t=678.6,w=2600),MG(Grid(s,[(-812+(i%29)*58,-40+(i//29)*68) for i in range(227)],42,F(679.8),.38),Count(0,227,-120,-270,270,F(679.8),F(683.3)),Text('WOLVES',480,-250,130,F(681.5)),Text('6 MONTHS',-640,-280,80,F(679.2)))]
@scene(686.3,[('growl',689.8,.4),('howlfar',687.0,.5),('pop',688.5,.25)],go=(1,0))
def _(): return [BG('#A67F86','#E3CBC8',t=686.3),P('pups',0,430,1150,686.6)]
@scene(691.7,[('wind',691.8,.5),('howl',692.4,.4)],cam=(0,0,1.0,0,-20,1.10),go=(1,-1))
def _(): return [Full('horizon',691.8),Birds(691.9,698.8,6,-240,1,12,(.42,.30,.36),x=-700),Cyc('sw',-120,330,420,691.9,697.6,1,y1=172,w1=60,rate=.8),Tag('THE LEGEND BEGINS',0,-370,900,695.4,'plum')]
# ---- the legend --------------------------------------------------------------------------------------------
@scene(698.1,[('stamp',702.9,.4),('stamp',704.5,.4),('stamp',708.4,.4)],go=(1,1))
def _(): return [BG('#E7C9B0','#F7E8DA',t=698.1),MG(Text('1450 ?',-480,-240,200,F(702.7),col=RED),Text('40 VICTIMS ?',450,-240,118,F(704.4),col=RED),Text('NOTRE-DAME ?',0,300,140,F(708.2),col=RED),Text('?',0,10,360,F(700.0))),MG(*Ring(-480,-240,375,135,F(703.4),12),*Ring(450,-240,450,130,F(705.2),12),*Ring(0,300,620,140,F(708.8),12))]
@scene(709.6,[('swish',711.6,.3),('page',712.8,.4)],go=(1,0))
def _():
    T=lambda f:(-520+1000*ramp(f,F(711.0),F(713.2))-760*ramp(f,F(713.6),F(715.8)),60*np.sin(f*.05))
    return [BG('#6E8FA0','#C9DADF',t=709.6),P('blankpage',0,470,1400,709.9,live=0),MG(Script(30,-200,680,10,58,F(710.0),F(711.2))),P('magnifier',0,250,520,710.8,live=0,act=lambda f,s:mv(*T(f))),MG(Text('NO TRACE',0,-420,140,F(713.2),col=RED))]
@scene(717.0,[('wind',717.4,.25),('creak',720.4,.35)],go=(1,-1))
def _(): return [BG('#8C8478','#CFC8BA',t=717.0),P('emptydesk',0,450,1080,717.6,live=0),Tag('1450',-560,-380,380,717.5,'red'),MG(Dust(200,-100,F(718),F(722.4),40,(.85,.90,.92),(-2,2),(-1.5,1.5),0,(2,5),60,1300))]
@scene(722.7,[('murmur',723.4,.35),('fire',723,.2),('gasp',726.8,.4)],go=(1,0))
def _(): return [BG('#B3602F','#EDB57A',t=722.7),P('teller',0,500,1200,723.2,act=nod(724.6,726.2,727.6,amp=.03)),MG(Fly(cycle('sw')[0][4],[(-780,-230),(-420,-360),(420,-360),(780,-220)],170,F(724.0),20.,frm=(0,50)))]
@scene(729.4,[('typing',731.6,.6),('typing',734.8,.55)],go=(1,1))
def _(): return [BG('#5E8C7E','#C3DDCB',t=729.4),P('writer',0,500,-790,730.8,act=nod(733.3,735.0,amp=.02)),Tag('1937',-600,-370,420,729.9,'gold'),Tag('ERNEST THOMPSON SETON',160,-420,980,733.4,'blue')]
@scene(739.6,[('typing',740,.55),('stamp',743.0,.7),('typing',745.6,.55),('brush',748.4,.4)],cam=(0,0,1.0,0,0,1.05),go=(1,0))
def _(): return [BG('#C9A24D','#F2E0AC',t=739.6),P('typewriter',0,510,-730,740.0,live=0,act=shake(740.2,743,2.)),MG(Text('historically correct',0,-370,110,F(742.3),F(744.6),col=(.35,.50,.15)),Text('embellished',-420,-420,100,F(745.4)),Text('+ expanded',330,-420,100,F(747.0)),Text('with the utmost freedom',0,-300,100,F(748.2),col=RED))]
@scene(750.5,[('thud',752.3,.5),('howl',753.6,.3)],go=(1,-1))
def _(): return [BG('#A9446A','#E6A5B4',t=750.5),P('novel',0,460,660,751.4,live=0),MG(Text('THE WOLVES',0,-245,82,F(753.4),col=(.55,.86,.96),edge=(.20,.10,.08)),Text('of PARIS',0,-150,82,F(753.9),col=(.55,.86,.96),edge=(.20,.10,.08)))]
@scene(754.8,[('click',756.6+i*.32,.4) for i in range(9)]+[('ping',759.2,.4),('ping',760.5,.35)],cam=(0,0,1.0,0,0,.96),go=(1,0))
def _():
    w=np.zeros((200,300,4),np.float32);w[4:196,4:296]=(.97,.98,.99,1);w[4:36,4:296]=(.80,.55,.25,1);cv2.rectangle(w,(4,4),(295,195),(.1,.08,.08,1),5)
    for i in range(3): cv2.circle(w,(22+i*22,20),7,(.95,.95,.98,1),-1,cv2.LINE_AA)
    s=cycle('sw')[0][5];q=cv2.resize(s,(190,117),interpolation=cv2.INTER_AREA);R=w[62:179,55:245];R*=1-q[...,3:];R+=q
    r=rng('win');pts=[(-760,-180),(-500,-370),(150,-360),(420,-250),(690,-360),(870,-120),(-860,60),(820,130),(-620,270),(650,340),(-900,330),(930,370)]
    return [BG('#4E7FB8','#BAD3EC',t=754.8,w=2500),P('laptop',0,520,1000,755.2),MG(Fly(pm(w),pts,185,F(756.6),7.,frm=(0,100)))]
@scene(763.1,[('tick',764.0+i*.1,.4) for i in range(8)]+[('count',765.2,.4),('whoosh',771.4,.5),('stones',773,.5)],cam=(0,0,1.0,0,0,1.04),go=(1,1))
def _(): return [BG('#D7D2C2','#F3F0E6',t=763.1,w=2600),MG(Count(1439,1450,-480,-300,220,F(763.6),F(764.8),fmt='{}',col=INKC),Count(14,40,480,-300,220,F(765.2),F(766.4)),Text('victims',480,-150,84,F(765.3))),P('barrow',-520,430,560,769.4,kind='sil',live=0,quiet=True),MG(Stroke([(-190,230),(20,150),(210,220)],F(770.6),14,20,RED,head=True)),MG(Grid(cycle('sw')[0][5],[(320,330),(470,285),(620,330),(745,275),(540,420)],170,F(771.7),3.)),MG(Text('?!',0,390,150,F(773.8),col=RED))]
@scene(778.2,[('cheer',779.2,.4),('swish',783.4,.5),('swish',784.0,.5),('swish',784.6,.5)],cam=(0,0,1.0,0,0,1.08),go=(1,-1))
def _():
    def erase(c,f,cam,o):
        for i,t in enumerate((783.4,784.0,784.6,785.2)):
            u=ramp(f,F(t),F(t)+11)
            if u>0: y=-330+i*220;n=np.linspace(-1150,-1150+2300*u,40);poly(c,tr(cam,np.stack([o[0]+n,o[1]+y+26*np.sin(n/70.)],1)),250*cam[0,0],(.90,.96,.985),1)
    return [Full('stage',778.3),P('cutouts',0,470,1300,779.2,act=nod(780.3,781.4,782.4,amp=.02)),Fn(erase)]
@scene(787.5,[('growl',788.4,.3),('gasp',790.6,.4)],cam=(0,0,1.0,0,0,1.08),go=(1,0))
def _(): return [BG('#4F6B7C','#A9C0C8',w=1500,x=-520,t=787.5),BG('#9C5B4C','#DDA78E',w=1500,x=520,t=789.6),P('wolfreal',-500,490,820,787.8),P('barricade',500,500,860,790.0,act=shake(790.8,791.6,5)),Tag('REAL',-500,430,360,789.0,'gold'),Tag('REAL',500,430,360,791.0,'gold')]
@scene(792.0,[('tick',792.4+i*.05,.3) for i in range(14)]+[('stamp',797.4,.5),('stamp',800,.5),('wind',803,.4)],cam=(0,0,1.0,0,0,1.05),go=(1,1))
def _(): return [BG('#3A4256','#75809A',t=792.0,w=3100),MG(Grid(person_tint((.80,.86,.90)),[(-830+(i%7)*86,-60+(i//7)*210) for i in range(14)],180,F(792.3),1.5),Text('14',-572,-330,170,F(792.4),col=(.35,.80,.97),edge=INKC),Text('4',90,-330,170,F(800.0),col=(.35,.80,.97),edge=INKC),Text('1',680,-330,170,F(803.2),col=(.35,.80,.97),edge=INKC)),MG(Grid(person_tint((.80,.86,.90)),[(-50+i*92,150) for i in range(4)],180,F(800.0),4.)),MG(Grid(person_tint((.80,.86,.90)),[(680,150)],120,F(803.3),4.))]
@scene(808.0,[('crack',812.2,.6),('thud',812.7,.5)],cam=(0,0,1.0,0,0,1.08),go=(1,0))
def _(): return [BG('#8FA58C','#D9E4D0',t=808.0),P('thinface',0,480,900,808.2),P('maskoff',0,470,760,808.4,quiet=True,act=both(lambda f,s:mv(0,2.2*max(0,f-F(812.1))**2),fall(812.1,-.8,.9)),until=813.4),MG(Text('NOT MONSTERS',0,-430,110,F(811.2)))]
@scene(813.8,[('howlfar',814,.5),('prowl',814,.4),('crack',817.9,.7)],go=(1,-1))
def _(): return [BG('#C2904E','#EBCB95',t=813.8),P('brokenglobe',0,450,860,815.9,act=both(shake(817.8,818.4,9),lambda f,s:np.eye(3))),Cyc('rw',-950,470,520,813.9,819.8,1,rate=1.)]
@scene(819.4,[('collapse',821,.5),('crow',822.2,.4),('bellfar',824.2,.5),('thud',826.3,.4)],cam=(0,0,1.0,0,0,.94),go=(1,0))
def _():
    r=rng('cr2');p=sorted([(x+r.uniform(-16,16),y+r.uniform(-10,10)) for y in(150,260,380,490) for x in range(-1080,1090,105)],key=lambda q:-q[0]*.3+q[1])
    return [Full('deadvillage',819.5,w=2300,y=-60),Birds(820.3,829,12,at=(-60,130),spread=(760,150),size=23),MG(Grid(CROSSI,p,120,F(823.2),1.1))]
@scene(829.3,[('riser',831,.35),('snarl',833.6,.5),('gasp',835.6,.6)],cam=(0,0,1.0,0,0,1.10),go=(1,1))
def _(): return [BG('#5E4B7A','#B6A4CC',t=829.3),P('mirror',0,480,1040,829.9,act=nod(835.6,amp=-.04))]
@scene(837.8,[('brush',840.4,.4),('brush',843.0,.5)],go=(1,0))
def _(): return [BG('#D9B04A','#F5E3A6',t=837.8),P('demonwolf',0,450,-740,839.0),MG(*Cross(0,60,370,F(843.0),44),Text('ONE EVIL WOLF',0,-400,130,F(840.0)))]
# ---- today ----------------------------------------------------------------------------------------------------
@scene(845.0,[('howlfar',846.6,.5),('birds',845.2,.5),('wind',846,.25)],cam=(-40,10,1.0,50,-20,1.08),go=(1,-1))
def _(): return [Full('alps',845.1),Birds(845.0,850.4,5,-230,-1,18,x=850),Cyc('rw',-880,440,460,846.0,850.2,1),Tag('TODAY',0,-380,440,845.4,'green')]
@scene(849.2,[('pop',849.8+i*.13,.22) for i in range(7)]+[('boom',851.2,.35),('pop',853.4,.2)],cam=(-60,120,1.05,40,180,1.12),go=(1,0))
def _():
    s=cycle('sw')[0][5];q=[(2.3,46.5),(5.,47.6),(-1.,47.6),(4.6,44.6),(.4,44.2),(6.2,45.2),(2.7,49.1),(6.,48.3),(6.8,44.2),(3.3,43.6)];pts=[(ll(*p)[0],ll(*p)[1]+60) for p in q]
    b=[(ll(*p)[0],ll(*p)[1]+60) for p in((6.8,44.2),(6.2,45.2),(6.5,43.9),(5.8,44.6))]
    return [Fn(lambda c,f,cam,o:put(c,pm(landmap(sea='#B8CFC4',fr='#C9D38F')),cam@M(o[0],o[1]+60)@M(-1200,-900),ramp(f,F(848.8),F(849.3)))),MG(Grid(s,pts,84,F(849.4),2.,[(i,F(850.8)+i*4) for i in range(10)])),MG(Grid(s,b,100,F(853.2),5.))]
@scene(854.0,[('ping',854.6,.3),('gasp',856.3,.4)],go=(1,1))
def _(): return [BG('#37424F','#7D8C9A',t=854.0),P('curtain',0,530,960,854.6,act=nod(856.4,amp=.03))]
@scene(858.0,[('howls',858.2,.55),('prowl',858.2,.6),('growl',859.5,.4),('wind',858,.4)],cam=(0,0,1.0,0,10,1.12),go=(1,0))
def _(): return [Full('doorsnow',858.1),MG(Text('WILL THEY COME FOR US AGAIN?',0,-400,94,F(858.4),col=(.92,.97,.99),edge=INKC))]
@scene(860.5,[('page',860.9,.5),('page',861.8,.4)],go=(1,-1))
def _(): return [BG('#B08A5A','#E9D3AA',t=860.5),P('books',0,430,620,860.9,live=0),MG(*Ring(0,60,430,420,F(862.4),16))]
@scene(864.0,[('birds',864.2,.4),('prowl',865,.4),('howlfar',864.8,.45)],cam=(0,0,1.0,0,0,1.05),go=(1,0))
def _(): return [BG('#9CC7A4','#E6F3DC',t=864.0,w=2500),Birds(864.0,868,7,-250,1,17,WHITE,INKC,x=-650),Walk('hiker',-420,470,-760,864.2,868.4,tm=866.6,rate=.9),Cyc('rw',5,460,620,863.8,869,1,rate=.95),MG(Text('ALMOST NEVER',200,-360,130,F(864.5)))]
@scene(867.0,[('rumble',868.4,.5),('growl',870.8,.5),('heart',869.6,.4)],cam=(0,0,1.0,0,0,1.14),go=(1,1))
def _(): return [BG('#6A2F2C','#B8654C',t=867.0),Cyc('tw',-1050,450,1150,867.2,869.6,1,rate=1.3,cut=True),Howl('ht',-1050+(F(869.6)-F(867.2))/26*1.3*.30*1150,450,1150,869.6,873.2,[869.9],hold=1.8,vol=.7,cut=True),MG(Text('UNLESS...',300,-350,130,F(867.2),col=(.92,.97,.99),edge=INKC))]
# ---- goodbye ----------------------------------------------------------------------------------------------------
@scene(872.6,[('bellfar',874.6,.4)],go=(1,0))
def _(): return [BG('#5B7BA0','#B9CCE0',t=872.6),P('gateguard',0,520,980,873.0,act=nod(874.6,876.0,amp=.03)),MG(Glow(-260,60,360,F(873.4),amp=.3))]
@scene(877.0,[('stamp',877.7,.5),('brush',878.9,.6),('boom',879.9,.6),('bell',882.6,.55),('howls',886.0,.4)],cam=(0,0,1.0,30,-10,1.02),keys=((879.6,0,0,1.0),(886.5,20,-20,1.07)),go=(1,0))
def _():
    d=dict(col=(.92,.97,.99),edge=INKC)
    return [Full('lastworld',877.1),Birds(877.4,889,8,-170,1,22),Birds(881.0,889,7,-60,-1,17),MG(Text('BEWARE OF COURTAUD',0,-330,130,F(877.5),F(879.5),**d),Stroke([(-700,-330),(0,-345),(700,-322)],F(878.8),9,30,RED,off=F(879.5)),Text('BEWARE OF THE WORLD',0,-370,135,F(879.85),**d),Text('THAT MADE HIM',0,-200,150,F(881.7),col=(.35,.80,.97),edge=INKC)),Howl('hc',-610,300,640,877.4,889,[878.2,883.2],hold=2.4,vol=.6),MG(Dust(-300,-400,F(877.4),F(889),90,(.80,.84,.88),(-3,3),(2,6),.02,(3,8),90,2600))]
def lastwolf(c,f,cam,o):
    if f<F(877.4): return
    q=1.4*np.sin(f*.06);p=ctrun('walk')[4];h,w=p.shape[:2];k=560/w;put(c,p,cam@np.array([[k,.004*q,o[0]-560-280],[0,k*(1+.004*np.sin(f*.09)),o[1]+300-h*k*.9],[0,0,1.]]),ramp(f,F(877.4),F(877.8)))
TEND=888.0
