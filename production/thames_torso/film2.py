"""Thames Torso Killer, 0:00 - 2:07, in the Paris Wolves manner: ink and wash people on beige paper, a colour wash behind each idea, a few full painted places.
film2.py still OUT COLS WIDTH frames... | part OUT.mp4 a b"""
from kit import *
TEND=127.0;P=Pic
NIGHT=tone((.80,.70,.62),(.03,.015,.0));FAR=tone((.55,.44,.36),(.07,.04,.02));CELL=tone((.62,.72,.84),(.01,.01,.02))
def flame(x,y,h,t0,t1=None): return MG(Flame(x,y,h,F(t0),F(t1) if t1 else None))
class Flick:
    """A flame's glow that breathes."""
    def __init__(s,x,y,r,t0,t1): s.x,s.y,s.r,s.t0,s.t1=O[0]+x,O[1]+y,r,t0,t1;s.sfx=[]
    def draw(s,c,f,cam):
        t=f/24
        if s.t0<=t<s.t1: Glow(s.x,s.y,s.r*(1+.05*math.sin(t*11)+.03*math.sin(t*17)),0,(.12,.50,.95),.42*min(1,(t-s.t0)/.5)).draw(c,f,cam,(0,0))
class Follow:
    """Candle light that travels with a walker."""
    def __init__(s,w,dx,dy,r=300): s.w,s.dx,s.dy,s.r=w,dx,dy,r;s.o=tuple(O);s.sfx=[]
    def draw(s,c,f,cam):
        if s.w.t0<=f<s.w.t1: Glow(s.w.x+s.w.v*(f-s.w.t0)+s.dx,s.o[1]+s.dy,s.r,0,(.12,.50,.95),.34).draw(c,f,cam,(0,0))
# ================================================================ 1. London hunts one man
@scene(0.0,sfx=[('wind',0,.35),('steps',.3,.4),('bellfar',.2,.5),('steps',2.6,.4)],cam=(-120,20,1.10,150,0,1.02))
def s1():
    return [Full('street',-.6,w=2700,y=-60),*[Walk('ms',-1080-i*330+[0,20,-10,10,0][i],425+34*(i%2),560+30*(i%2),-1.0,7,ph=i*.29,shade=NIGHT) for i in (0,2,4,1,3)],Walk('ms',1150,330,330,-.5,7,dir=-1,ph=.4,shade=FAR),Walk('ms',1420,338,335,-.5,7,dir=-1,ph=.8,shade=FAR),
        MG(Text('1888',0,-335,185,F(.35),F(4.5),col=(.80,.93,.98),edge=(.10,.08,.09)))]
@scene(4.6,sfx=[('heart',6.0,.45),('boom',6.05,.35),('steps',5.0,.3)],cam=(0,0,1.0,50,0,1.06))
def s2():
    return [BG('#7E2327','#B9493F',1500,420,-10,4.6,1050),BG('#B9C4CC','#DAD9CF',1150,-620,120,4.7,700),Walk('ms',-1300,430,520,4.6,9,ph=.1),Walk('ms',-1560,455,540,4.6,9,ph=.6),
        Man([(5.75,'ripst')],430,470,860,kind='sil'),Tag('JACK THE RIPPER',430,-430,560,6.15,'red'),Birds(5,8.5,5,-330,1,17,CROW)]
@scene(7.7,sfx=[('wind',7.7,.3),('steps',8.4,.3),('steps',11.0,.25),('boom',13.0,.3),('bellfar',11.6,.3)],cam=(-120,20,1.0,60,10,1.12))
def s3():
    return [BG('#46606A','#93A7A8',2550,0,-40,7.6,1100),P('archway',250,318,1250,7.7,dur=.7,live=0),Ground(300,7.6,(.44,.50,.54),h=420,kind='stone'),Walk('ms',1180,345,300,8.4,16,dir=-1,rate=.8),Walk('ms',1330,350,304,8.4,16,dir=-1,ph=.35,rate=.8),Walk('mw',-1060,475,680,7.6,16.2,rate=.62),Birds(8.4,14.,6,-400,1,17,CROW)]
# ================================================================ 2. Westminster
@scene(15.7,sfx=[('bell',16.4,.6),('water',16,.4),('bell',18.2,.45),('birds',19.5,.2),('water',20.5,.35)],cam=(-60,-20,1.0,90,10,1.08))
def s4():
    pth=lambda t:(42*(t-16),5*math.sin(t*2.1));r=Man([(17.0,'rower')],-330,505,560,path=pth,gr=False)
    return [BG('#BFD6DA','#DDE6E0',2500,0,350,15.7,560),Cx(waves(190,590,t0=15.8),15.8),P('parl',110,195,1900,15.8,fade=(('b',.05),),live=0),r,Cx(sea(-330,505,pth),17.0),Cx(ripple(-330,440,pth),17.6),
        Birds(17.0,24.,9,-300,1,20,WHITE,ink=(.25,.22,.2)),Birds(20.,26,5,-190,-1,15,WHITE,ink=(.25,.22,.2),seed='g2'),Tag('2 OCTOBER 1888',-560,-380,470,16.8,'red'),Tag('WESTMINSTER, LONDON',-420,-250,620,20.3,'blue')]
def sea(x,y,pth):                                             # the hull sits in the water, not on it
    import cairo
    def g(cx,t):
        dx,_=pth(t);a=min(1,(t-17.0)/.5);cx.push_group();q=cairo.LinearGradient(0,y-108,0,y+70)
        for o,v in((0,0),(.16,.62),(.6,.80),(1,0)): q.add_color_stop_rgba(o,.76,.85,.87,v*a)
        cx.set_source(q);cx.rectangle(x+dx-900,y-120,1800,200);cx.fill();p=cx.pop_group();m=cairo.LinearGradient(x+dx-820,0,x+dx+820,0)
        for o,v in((0,0),(.2,1),(.8,1),(1,0)): m.add_color_stop_rgba(o,0,0,0,v)
        cx.set_source(p);cx.mask(m)
    return g
def ripple(x,y,pth):
    def g(cx,t):
        dx,_=pth(t)
        for i in range(5): u=((t*.5+i/5)%1);cx.set_source_rgba(.95,.98,.98,.55*(1-u));cx.set_line_width(5);cx.move_to(x+dx-330-60*u,y+8+26*u);cx.curve_to(x+dx-120,y+22+30*u,x+dx+120,y+22+30*u,x+dx+330+60*u,y+8+26*u);cx.stroke()
    return g
# ================================================================ 3. a grand new building rises out of the mud
HB=.92                                                        # seconds per hammer blow
@scene(22.6,sfx=[('cart',24.2,.4)]+[('knock',24.9+HB*i,.3,.4) for i in range(6)]+[('brush',26.4,.2,-.1),('brush',28.4,.2,-.1)],cam=(-110,40,1.03,130,-10,.98))
def s5():
    up=lambda t:float(sm((t-25.2)/3.6))
    def load_(cx,t):
        y=80-330*up(t);x=569+7*math.sin(t*2);lines(cx,[(569,-408),(x,y-46)],6,(.35,.25,.15));lines(cx,[(x-62,y),(x,y-46),(x+62,y)],5,(.35,.25,.15))
        for i in range(3):
            for j in range(3-i): X=x-60+j*42+i*21;Y=y-i*24;lines(cx,[(X,Y),(X+38,Y),(X+38,Y+21),(X,Y+21)],4,INK,True,(.72,.32,.22))
        lines(cx,[(x-74,y+24),(x+74,y+24)],10,(.45,.30,.16))
    w=Walk('ww',-1400,500,600,22.7,31,rate=.54)
    return [BG('#E8C99A','#C99A66',2500,0,330,22.6,520),P('scaff',120,300,1500,23.0,live=0),Ground(330,22.8,(.42,.58,.74),h=380),Cx(load_,24.4),Barrow(w),w,
        Man([(24.0,'layer')]+[(24.9+1.9*i+(.95 if j else 0),'layer_b' if not j else 'layer') for i in range(3) for j in(0,1)],385,470,400),
        Man([(24.2,'hamm')]+[(24.9+HB*i+(.42 if j else 0),'hamm' if j else 'hamm_c') for i in range(6) for j in(0,1)],715,490,560),Birds(24.,31,6,-420,-1,18,CROW)]
class Barrow:
    def __init__(s,w): s.w=w;s.sfx=[]
    def draw(s,c,f,cam):
        w=s.w
        if not w.t0<=f<w.t1 or show.STUB: return
        a=pm(art('barrow'));W_=w.h*.86;k=W_/a.shape[1];x=w.x+w.v*(f-w.t0)+w.h*BX;y=w.y-3*abs(math.sin(f*.46));put(c,a,cam@mv(x+.82*W_,y)@M(0,0,1,BT+.010*math.sin(f*.46))@mv(-.82*W_,0)@np.array([[k,0,0],[0,k,-a.shape[0]*k],[0,0,1.]]))
BX,BT=.10,.17                                            # where the handles meet his fists, and how far they are lifted
@scene(30.3,sfx=[('brush',30.5,.25),('brush',32.6,.25),('stamp',33.0,.3),('stamp',34.2,.3),('birds',33.5,.18)],cam=(0,120,1.14,0,-120,.97))
def s6():
    return [BG('#C9DADC','#E3E8E0',2300,0,-40,30.3,1080),P('yard',90,450,1300,30.45,dur=2.0,seeds=5,live=0),Cx(smoke([(-330,-440),(350,-455)],34.0),34.0),Ground(440,30.5,(.60,.68,.72),h=260,kind='stone'),Man([(31.4,'gentpt'),(34.9,'gentpt_b')],-640,480,600),
        MG(Stroke([(-430,-170),(-215,-200)],F(33.0),8,9,head=True),Text('turrets',-590,-190,64,F(32.9),col=RED),Stroke([(590,-420),(440,-400)],F(34.1),8,9,head=True),Text('chimneys',730,-430,64,F(34.0),col=RED)),Birds(32,37,7,-470,1,17,CROW)]
@scene(36.5,sfx=[('march',37.0,.4),('march',38.6,.35),('stamp',40.3,.35),('drum',40.2,.2)],cam=(-40,0,1.0,50,0,1.08))
def s7():
    H_=620;I=[]
    for i in(2,1,0): w=Walk('ms',-1230+i*270,470+(i%2)*14,H_,36.6,40.0+.10*i,ph=.02*i);I+=[w,Man([(40.0+.10*i,'sal')],w.at(40.0+.10*i)+10,470+(i%2)*14,H_,cut=True)]
    return [BG('#9FB4CC','#CFD9E6',2400,0,60,36.5,1000),P('gate',420,430,860,36.6,dur=1.,live=0),Ground(420,36.6,(.66,.64,.62),h=300,kind='stone'),*I,Tag('NEW SCOTLAND YARD',-330,-370,700,41.0,'blue')]
# ================================================================ 4. down in the cellars
@scene(43.0,sfx=[('wind',43.2,.3),('steps',44.4,.25)],cam=(0,-60,1.0,0,90,1.22),go=(0,1))
def s8a(): return [BG('#3E5A66','#8CA3A6',2300,0,0,42.9,1080),P('stairsink',0,455,1000,43.0,dur=.6,live=0),Cx(drips([(330,-430,330),(-260,-470,250)]),43.4),MG(Text('half-built',620,-330,84,F(45.0),F(46.9),col=INKC))]
@scene(46.7,sfx=[('flame',46.9,.35),('steps',47.0,.3),('steps',49.6,.3),('water',48,.10)],cam=(-160,0,1.0,170,10,1.12),go=(1,0))
def s8():
    w=Walk('lg',-900,470,660,46.4,54,rate=.60)
    return [Full('vault',46.6,w=2800),Cx(drips([(-60,-470,250),(620,-420,430)]),46.8),w,Follow(w,125,-155,330),Dark(lambda t:[(w.at(t)+110,60,560*(1+.03*math.sin(t*13)),1.)],.80,46.6),Tag('FREDERICK WILDBORN',330,-350,620,48.4,'gold')]
@scene(51.9,sfx=[('pop',53.7,.35),('clang',54.1,.18),('creak',55.6,.18)],cam=(-40,0,1.02,50,0,1.08))
def s9():
    def bub(cx,t):
        for i,(x,y,r) in enumerate(((-205,-190,17),(-130,-235,29))):
            e=float(sm((t-53.5-.1*i)/.2))
            if e>0: cx.arc(x,y,r*e,0,7);cx.set_source_rgb(.96,.94,.87);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(5);cx.stroke()
        e=back((t-53.7)/.4) if t>53.7 else 0
        if e>0:
            cx.save();cx.translate(300,-165);cx.scale(e,e);n=14
            for i in range(n+1): a=i/n*2*math.pi;x,y=370*math.cos(a),225*math.sin(a);cx.line_to(x,y) if i==0 else cx.curve_to(410*math.cos(a-.33)*1.06,250*math.sin(a-.33)*1.10,410*math.cos(a-.12)*1.06,250*math.sin(a-.12)*1.10,x,y)
            cx.close_path();cx.set_source_rgb(.96,.94,.87);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(7);cx.stroke();cx.restore()
    return [BG('#3F6A70','#7FA3A2',2200,0,30,51.9,1050),Ground(452,52.0,(.40,.48,.52),h=230),Man([(52.2,'seek'),(54.9,'seek_b'),(56.5,'seek')],-470,480,860),Cx(bub,53.4),P('tools',300,-10,430,53.95,dur=.4,seeds=2,live=0)]
@scene(57.9,sfx=[('heart',58.6,.4),('heart',60.2,.35),('heart',63.6,.4),('heart',65.2,.4)],cam=(0,0,1.0,30,0,1.06))
def s10():
    K=np.array([(1040,470),(800,250),(600,190),(400,-60),(190,-330),(-10,-270),(-150,-115)],float)          # the smell drifts out of the dark, over the candle and up his nose
    def wisps(cx,t):
        for j in range(4):
            a=(t-61.0-j*.75)*.27
            if a<=0: continue
            h=a%1.25;n=46;S=np.linspace(max(0,h-.42),min(1,h),n)
            if S[-1]<=S[0]: continue
            P_=np.stack([np.polyval(np.polyfit(np.linspace(0,1,len(K)),K[:,z],4),S) for z in(0,1)],1);w=np.sin(np.pi*np.clip(S,0,1))**.7*(62+16*j)*(1-.5*S);P_=P_+np.stack([w*.35*np.sin(S*17+t*2.1+j*2),w*np.sin(S*13-t*2.6+j*1.7)],1)
            for m in range(n-1):
                e=math.sin(math.pi*(m+.5)/n)
                for W_,A in((80,.05),(50,.07),(28,.10),(12,.13)): cx.new_path();cx.move_to(*P_[m]);cx.line_to(*P_[m+1]);cx.set_source_rgba(.42+.07*j,.70,.36,A*e);cx.set_line_width(W_*(1.15-.6*S[m]));cx.set_line_cap(0);cx.stroke()
    return [BG('#17120F','#3A2C24',2420,0,0,57.8,1120,rough=.45),Man([(58.3,'smell')],-240,545,1010,shade=CELL,gr=False),Flick(35,-235,300,58.6,67.6),Cx(wisps,61.0),
        MG(Text('wet earth',600,-330,86,F(61.8),F(64.2),col=(.62,.82,.80),edge=(.08,.07,.07)),Text('sweet...',560,-330,92,F(65.0),F(66.3),col=(.55,.85,.72),edge=(.08,.07,.07)),Text('rotten',600,-210,120,F(66.3),col=(.40,.72,.55),edge=(.08,.07,.07)))]
@scene(67.4,sfx=[('steps',67.8,.25),('flame',69.7,.35),('boom',70.7,.35),('heart',72.0,.4)],cam=(-60,0,1.0,60,40,1.12))
def s11():
    e=lambda t:float(sm((t-68.6)/1.8));pth=lambda t:(-700*(1-e(t))+7*math.sin(t*1.7),60*(1-e(t))+6*math.sin(t*2.3))
    return [BG('#1C1A1F','#4A3F3C',2450,40,10,67.3,1120,rough=.45),Ground(330,67.4,(.20,.22,.26),x=140,w=1900,h=300),Flick(-300,-60,330,70.0,76),Flick(380,200,330,70.4,76),P('bundle',400,430,600,70.3,dur=.7,live=0),Man([(67.6,'candle')],-560,430,640,path=pth,dur=.1,gr=False)]
@scene(73.6,sfx=[('pop',75.1,.3),('swish',77.1,.3)],cam=(-60,0,1.02,90,0,1.06))
def s12():
    return [BG('#C9AE7E','#E3D2AE',1500,-480,60,73.6,1080),Ground(450,73.7,(.55,.70,.80),x=-480,w=1300,h=240),Man([(73.8,'think'),(75.5,'think_b'),(77.3,'think')],-620,480,800),P('bundle',-190,480,360,74.0,live=0),MG(Text('?',-260,-300,190,F(75.1),F(77),col=RED)),
        BG('#8FA6A0','#C6D2C8',1050,570,-20,76.4,900),Man([(76.7,'rags')],440,330,620),MG(Text('just rags?',560,-420,90,F(76.9),col=INKC))]
@scene(79.4,sfx=[('creak',80.2,.15),('paper',80.7,.4),('heart',81.2,.4)],cam=(0,0,1.0,0,20,1.10))
def s13(): return [BG('#3A2C3E','#6C5468',2300,0,20,79.3,1080),Man([(79.6,'untie'),(80.75,'untie_b')],0,690,1420,dur=.45,gr=False)]
# ================================================================ 5. the body: told with chalk, never shown
@scene(81.7,sfx=[('boom',83.1,.4),('swish',84.8,.3),('swish',85.9,.3),('swish',86.9,.3)],cam=(30,0,1.0,50,0,1.08))
def s14():
    C=(.45,.50,.95);E=(.08,.07,.08)
    return [BG('#2A2230','#17131C',2350,60,0,81.6,1080,rough=.45),Man([(81.95,'recoil')],-560,490,840,dur=.5),Chalk(230,455,860,83.1,dict(head=84.7,arms=85.8,legs=86.8)),MG(Text('no head',700,-330,78,F(84.8),col=C,edge=E),Text('no arms',705,-60,78,F(85.8),col=C,edge=E),Text('no legs',700,230,78,F(86.8),col=C,edge=E))]
@scene(88.0,sfx=[('boom',88.6,.3),('swish',89.7,.3),('page',90.4,.3)],cam=(-60,0,1.0,60,-10,1.10))
def s15():
    return [BG('#B79AA8','#DCCBD0',2100,0,20,87.9,1050),Man([(88.1,'form'),(89.75,'form_b')],0,480,900,dur=.6),MG(Text('a piece of',500,-400,74,F(89.75),col=INKC),Text('an old dress',520,-310,74,F(90.2),col=INKC),Stroke([(430,-250),(235,-120)],F(90.6),8,9,head=True))]
@scene(91.8,sfx=[('thud',92.4,.4),('rumble',93.0,.3),('drum',96.8,.2)],cam=(0,-250,1.0,0,230,1.14),go=(1,1))
def s16():
    def fallb(cx,t): u=np.clip((t-91.9)/.75,0,1);y=-260+520*u*u;blit(cx,'bundle',.5,1.,170,(10,y+36),.9*(1-u))
    def pulse(cx,t):
        for i in range(3):
            u=((t-93)*.7+i/3)%1
            if t>93: cx.arc(10,205,90+230*u,0,7);cx.set_source_rgba(.82,.12,.10,.6*(1-u));cx.set_line_width(9);cx.stroke()
    return [BG('#B4C6CE','#D9E0DD',2300,0,-560,91.7,900),BG('#A98A62','#D4BB90',2400,0,300,91.7,700),P('yard',0,-140,900,91.8,dur=.35,live=0),P('found',0,362,1750,91.9,dur=.5,live=0),Cx(fallb,91.9),Cx(pulse,93),Walk('ms',-970,-168,185,91.9,100.4,rate=1.1),Walk('ms',-1095,-166,188,91.9,100.4,ph=.4,rate=1.1),Birds(92,95,6,-900,1,17,CROW)]
# ================================================================ 6. two days earlier
@scene(99.6,sfx=[('stamp',100.6,.3),('page',102.9,.4),('page',103.3,.4),('stamp',103.5,.3)],cam=(-30,0,1.0,50,0,1.07))
def s17():
    def cal(cx,t):
        def leaf(a=0):
            cx.save();cx.translate(420,-250);cx.transform(cairo.Matrix(1,0,a*.35,1-abs(a),0,0));lines(cx,[(-190,0),(190,0),(190,400),(-190,400)],7,INK,True,(.97,.95,.88));cx.rectangle(-187,4,374,86);cx.set_source_rgb(.72,.16,.14);cx.fill();cx.restore()
        leaf()
        for tt in(102.7,103.2):
            u=(t-tt)/.4
            if 0<=u<1: leaf(float(u)*.96)
        lines(cx,[(320,-275),(320,-225)],16,INK);lines(cx,[(520,-275),(520,-225)],16,INK)
    T=[]
    for d,m,a,b in (('2','OCTOBER',100.3,102.62),('1','OCTOBER',102.9,103.14),('30','SEPTEMBER',103.4,None)): T+=[Text(d,420,15,250,F(a),F(b) if b else None,col=INKC),Text(m,420,-204,62,F(a),F(b) if b else None,col=(.88,.95,.97),edge=None)]
    return [BG('#5F7F78','#A9BFB4',2300,0,40,99.6,1050),Man([(99.9,'worry'),(101.9,'worry_b'),(103.6,'worry')],-450,480,830),Cx(cal,100.0),MG(*T)]
@scene(104.8,sfx=[('wind',104.8,.35),('snuff',106.3,.5),('snuff',107.3,.5),('heart',106.2,.4),('boom',107.7,.3)],cam=(-60,0,1.0,70,0,1.10))
def s18():
    L=lambda x,t0,off:[P('gaslamp',x,440,-900,t0,dur=.3,live=0,quiet=True,free=True)]+[MG(Glow(x,-330,230,F(t0+.3),(.35,.80,1.),.55,off and F(off)))]
    return [BG('#1D2C40','#5B7388',2550,0,-20,104.7,1100),P('housetop',0,330,1900,104.75,dur=.4,live=0,op=.55),Ground(430,104.7,(.46,.44,.42),h=300,kind='stone'),*L(-760,104.8,106.3),*L(-20,104.8,107.3),*L(640,104.8,None),Man([(104.9,'womlamp'),(105.75,'womlamp_b')],-560,470,560,t1=106.8,fade=True,dur=.3),Man([(104.95,'maidlamp')],190,475,550,t1=107.8,fade=True,dur=.3),Man([(107.5,'ripst')],800,480,760,kind='sil',dur=.35)]
@scene(109.0,sfx=[('runcrowd',109.3,.35),('knock',110.3,.25),('bellfar',110.0,.35)],cam=(-60,0,1.02,90,0,1.08))
def s19():
    return [BG('#8F9C88','#C6CDB8',2500,0,40,108.9,1000),P('doors',60,300,2000,109.0,dur=.6,live=0),Ground(330,109.0,(.52,.58,.56),h=360,kind='stone'),Walk('mc',-1150,470,560,109.0,114),Walk('mr',-1560,480,620,109.0,114,ph=.3),Walk('mr',1350,430,560,109.4,114,dir=-1,ph=.6,shade=cloth(1.10,.95,.88)),Walk('mc',-2150,455,540,109.0,114,ph=.5,shade=cloth(.70,1.02,1.04)),MG(Text('TERROR',0,-400,170,F(110.7),col=RED)),Birds(110,113,8,-330,1,18,CROW)]
@scene(111.9,sfx=[('shout',112.3,.22,-.2),('page',112.5,.35),('murmur',112,.3),('bell',113.8,.18)],cam=(-40,0,1.0,60,0,1.07))
def s20():
    def fly(cx,t):
        r=rng('fly')
        for i in range(10): x,y,v,p,s=r.uniform(-1100,900),r.uniform(-420,200),r.uniform(130,330),r.random()*6,r.uniform(.5,1.0);q=t-112.3;e=min(1,max(0,q*2));u=(x+v*q+1200)%2400-1200;cx.save();cx.translate(u,y+50*math.sin(t*2+p)-40*q);cx.scale(1,.55+.45*math.sin(t*4+p));paper_(cx,0,0,p+t*1.2,s*e+1e-3);cx.restore()
    return [BG('#D08D56','#E9C08A',2400,0,30,111.8,1050),Cx(fly,112.2),Ground(445,111.9,(.40,.56,.70),h=240,kind='stone'),Man([(112.0,'crier'),(113.0,'crier_b'),(113.7,'crier'),(114.5,'crier_b'),(115.3,'crier')],-400,480,820),Man([(112.4,'gentread')],470,480,800,flip=True),MG(Text('WHITECHAPEL!',70,-405,125,F(114.55),col=RED))]
@scene(116.1,sfx=[('steps',116.7,.35),('thud',118.4,.25),('stamp',120.8,.35)],cam=(-70,0,1.0,100,0,1.09))
def s21():
    w=Walk('ms',-1250,470,680,116.0,118.1,rate=1.2)
    return [BG('#54806A','#A9C2AC',2500,0,-20,115.9,1100),Ground(430,116.0,(.42,.52,.62),h=260,kind='stone'),Man([(116.25,'atdesk'),(118.9,'atdesk_b')],470,500,760),w,Man([(118.1,'report'),(119.7,'report_b'),(120.7,'report')],w.at(118.1)+40,470,680,cut=True),Tag('POLICE HEADQUARTERS',-60,-430,680,120.1,'blue')]
# ================================================================ 7. it isn't
def poster(cx,t):
    q=.012*math.sin(t*1.7);cx.save();cx.translate(-20,-430);cx.rotate(q);lines(cx,[(-270,0),(270,8),(262,800),(-276,790)],8,INK,True,(.93,.86,.68));cx.arc(0,26,10,0,7);cx.set_source_rgb(*INK);cx.fill();cx.restore()
@scene(122.3,sfx=[('stamp',122.9,.35),('murmur',122.6,.25),('swish',125.75,.4),('boom',126.1,.5)],cam=(0,0,1.0,30,0,1.05))
def s22():
    return [BG('#857B77','#B9B0A6',2500,0,0,122.2,1100),Cx(poster,122.3),MG(Text('JACK THE RIPPER',-20,-355,50,F(122.6),col=INKC,edge=None),Text('GUILTY?',-20,310,92,F(124.2),col=RED,edge=None)),Man([(122.5,'ripst')],-20,255,520,dur=.4),
        Man([(122.6,'whisper'),(124.4,'whisper_b')],-650,540,640,gr=False),Man([(125.5,'dark')],620,490,900,dur=.55),MG(*Cross(-20,0,270,F(125.75),34))]
