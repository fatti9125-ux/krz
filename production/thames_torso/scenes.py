"""Thames Torso Killer, 0:00 - 2:07. Every scene hangs on the spoken word times."""
from stage import *
import birds
show.CUTS['pinch']=((0.7385,0.3616),)
INK=(.085,.07,.065);TEND=127.0
R_=lambda *a:tuple(a)
P=lambda k,x,y,w,t,**a:Pic(k,x,y,w,t,**a)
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
def beam(cx,x,y,a,L=620,sp=.17,al=.30):
    g=cairo.RadialGradient(x,y,10,x,y,L);g.add_color_stop_rgba(0,1,.90,.55,al*1.7);g.add_color_stop_rgba(1,1,.86,.5,0);cx.set_source(g);cx.move_to(x,y);cx.line_to(x+L*math.cos(a-sp),y+L*math.sin(a-sp));cx.line_to(x+L*math.cos(a+sp),y+L*math.sin(a+sp));cx.close_path();cx.fill()
def lamp(cx,wr,ti):
    x,y=np.array(wr)*.35+np.array(ti)*.65;beam(cx,x+40,y+62,.05);blit(cx,'lantern',.5,.06,150,(x,y),.04*math.sin(candle.f*.4))
def baton(cx,wr,ti): d=np.array(ti)-wr;a=math.atan2(d[1],d[0]);x,y=np.array(ti)*.7+np.array(wr)*.3;lines(cx,[(x-40*math.cos(a+1.3),y-40*math.sin(a+1.3)),(x+130*math.cos(a-1.2),y+130*math.sin(a-1.2))],22,INK);lines(cx,[(x-36*math.cos(a+1.3),y-36*math.sin(a+1.3)),(x+126*math.cos(a-1.2),y+126*math.sin(a-1.2))],13,(.42,.26,.15))
def black(v,f,x,y,cam): return v
def grade(m,add=(0,0,0)):
    m=np.array(m,np.float32);add=np.array(add,np.float32)
    return lambda v,f,x,y,cam:np.dstack([v[...,:3]*m+add*v[...,3:],v[...,3]])
NIGHT=grade((.62,.50,.42),(.05,.03,.01));DIM=grade((.70,.66,.66))
def runner(k,x0,y,h,v,t0,t1,dir=1,run=1.,held=None,ph=0.,shade=None,**over):
    L=Act(k,x0,y,h,gait(t0,v,h,run=run,ph=ph,**over),t0,t1,dir,path=lambda t:(dir*v*(t-t0),0,1),held=held,dur=0.01,shade=shade);L.clip='cut';return L
def shadowman(k,x,y,h,t0,t1,**kw): return Act(k,x,y,h,t0=t0,t1=t1,flat=(.045,.04,.05),**kw)
class Tick:
    """Keeps the flicker clock for candles and lamps."""
    sfx=[]
    def draw(s,c,f,cam): candle.f=f;lamp.f=f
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
# ================================================================ 1. the whole of London hunts one man
@scene(0.0,sfx=[('wind',0,.4),('runcrowd',.2,.55),('shout',1.0,.35,-.4),('bellfar',.2,.5),('shout',2.9,.3,.4),('heart',5.8,.5),('steps',5.5,.4)],cam=(-160,20,1.12,170,0,1.02))
def s1():
    st=grade((.86,.78,.70),(.035,.025,.01))
    return [Tick(),Full('street',-.5,w=2700,y=-60),*[runner('pc',-1250-i*340,400+45*(i%2),570+20*(i%2),480,-.6,7.4,held={'N':lamp} if i%2==0 else {'N':baton},ph=i*.27,shade=st,**({'armN':(lambda t,i=i:(38+7*math.sin(t*9+i),70+9*math.sin(t*9+i),75)) if i%2==0 else (lambda t,i=i:(150+12*math.sin(t*10+i),168,170))})) for i in range(5)],
        MG(Text('1888',0,-335,185,F(.35),F(4.4),col=(.80,.93,.98),edge=(.10,.08,.09))),
        ]
@scene(4.6,sfx=[('heart',6.0,.5),('boom',6.0,.4)],cam=(0,0,1.0,90,0,1.06),go=(1,0))
def s2():
    x=lambda t:-520+165*(t-5.0)
    return [Tick(),Full('wall',4.5,w=2700),shadowman('rip',-300,385,830,4.9,8.0,pose=gait(4.9,150,830,armF=(20,50,40),armN=(-6,10,8)),path=lambda t:(150*(t-4.9),0,1),op=.86),
        runner('pc',-1300,420,520,430,5.3,8.3,held={'F':lamp},shade=DIM,armF=lambda t:(70,88,90),look=(1,-.4)),
        Tag('JACK THE RIPPER',520,-330,560,6.1,'red')]
@scene(7.7,sfx=[('wind',7.7,.4),('thud',9.2,.4),('steps',8.4,.4),('steps',10.4,.4),('steps',12.2,.35),('boom',13.0,.4),('bellfar',11.4,.4)],cam=(-120,0,1.0,60,0,1.16))
def s3():
    def pose(t):
        z=walk((t-8)/1.35,.8);z.update(armN=(150,215,200),lean=9,look=(.9 if t<11.5 else -1,0),head=0 if t<11.4 else -7);return z
    def sack(cx,wr,ti): blit(cx,'bundle',.60,.62,215,((wr[0]+ti[0])/2-70,(wr[1]+ti[1])/2-10),-.35)
    w=lambda t:(118*(t-8.0),0,1-.02*(t-8))
    return [Tick(),Full('site',7.6,w=2700,y=-40),*[runner('pc',1450+i*240,392+14*(i%2),310,320,8.7,14.4,dir=-1,ph=i*.3,held={'N':lamp},shade=NIGHT,armN=(60,85,90)) for i in range(3)],
        Act('kil',-560,430,640,pose,7.8,15.6,path=w,held={'N0':sack},shade=grade((.90,.80,.74),(.03,.02,.01))),
        Birds(8.4,14.,6,-330,1,17,CROW)]
# ================================================================ 2. Westminster, 2 October 1888
@scene(15.7,sfx=[('bell',16.4,.7),('water',16,.5),('bell',18.2,.5),('birds',19.5,.3),('creak',19.2,.25),('creak',21.4,.25)],cam=(-100,-30,.98,130,20,1.08))
def s4():
    def row(t):
        u=(t*.62)%1;q=math.sin(2*math.pi*u);le=14*q+4;return dict(lean=le,armN=(58+20*q,72+30*max(0,q)-22*max(0,-q)*-1,82),armF=(62+20*q,76+26*q,84),legN=(80,10,80),legF=(74,6,80),look=(-.2,0),head=-le*.5)
    def oar(cx,wr,ti): u=(candle.f/24*.62)%1;a=.52+.20*math.cos(2*math.pi*u);x,y=np.array(wr)*.4+np.array(ti)*.6;lines(cx,[(x-70*math.cos(a),y-70*math.sin(a)),(x+560*math.cos(a),y+560*math.sin(a))],20,INK);lines(cx,[(x-68*math.cos(a),y-68*math.sin(a)),(x+558*math.cos(a),y+558*math.sin(a))],11,(.55,.37,.20))
    bob=lambda t:(46*(t-16),5*math.sin(t*2.1),1)
    return [Tick(),BG('#C9DDE0','#9DBFC6',2500,0,330,15.7,560),Cx(waves(210,560,t0=15.8),15.8),P('parl',90,195,1900,15.8,kind='ink',fade=(('b',.05),)),
        Act('row',-330,452,545,row,17.2,None,path=bob,held={'N':oar}),Fn(lambda c,f,cam,o:boat(c,f,cam,o)),
        Birds(17.0,24.,9,-360,1,20,WHITE,ink=(.25,.22,.2)),Birds(20.,26,5,-250,-1,15,WHITE,ink=(.25,.22,.2),seed='g2'),
        Tag('2 OCTOBER 1888',-560,-370,470,16.8,'red'),Tag('WESTMINSTER, LONDON',430,-455,560,20.3,'blue')]
def boat(c,f,cam,o):
    t=f/24
    if t<17.0 or show.STUB: return
    a=pm(art('boat'));w=690;k=w/a.shape[1];x,y=-330+46*(t-16),418+5*math.sin(t*2.1);put(c,a,cam@mv(o[0]+x,o[1]+y)@M(0,0,1,.018*math.sin(t*2.1+1))@np.array([[k,0,-w/2],[0,k,-a.shape[0]*k*.72],[0,0,1.]]),min(1,(t-17)*3))
# ================================================================ 3. a grand new building rises out of the mud
def bricks_(cx,wr,ti):
    x,y=np.array(wr)*.3+np.array(ti)*.7;lines(cx,[(x-42,y-28),(x+42,y-28),(x+42,y+8),(x-42,y+8)],6,INK,True,(.70,.30,.21))
def hammer_(cx,wr,ti):
    d=np.array(ti)-wr;a=math.atan2(d[1],d[0])-1.35;x,y=np.array(wr)*.35+np.array(ti)*.65;e=np.array([math.cos(a),math.sin(a)]);n=np.array([-e[1],e[0]]);p=np.array([x,y]);lines(cx,[p-e*34,p+e*120],17,INK);lines(cx,[p-e*32,p+e*118],9,(.62,.42,.22));q=p+e*122;lines(cx,[q-n*38-e*15,q+n*38-e*15,q+n*38+e*17,q-n*38+e*17],6,INK,True,(.42,.44,.48))
@scene(23.3,sfx=[('hammer',24.6,.4),('cart',25.0,.45),('hammer',27.0,.4),('creak',27.6,.3),('shout',26.2,.18),('hammer',29.0,.35)],cam=(-160,40,1.05,190,-20,.96))
def s5():
    vb=88;x0=-1130
    push=gait(23.6,vb,560,armN=(16,30,42),armF=(18,32,44),lean=20,head=-14)
    def ham(t):
        u=((t-24.6)/.62)%1;q=1-u/.72 if u<.0 else 0;e=math.sin(math.pi*min(1,u/.7))**2 if u<.7 else 0;return dict(armN=(60+95*e,85+110*e,95+105*e),armF=(48,80,90),lean=8-7*e,head=6,look=(.8,.6))
    def lay(t):
        u=((t-24)/2.4)%1;e=float(sm(u/.45)) if u<.5 else 1-float(sm((u-.55)/.4));return dict(lean=4+30*e,armN=(30+18*e,38+10*e,45),armF=(40+16*e,50,55),legN=(24*e*.7,-34*e*.8,70),legF=(26*e*.7+4,-26*e*.8,72),dy=16*e,look=(.7,.8*e))
    up=lambda t:float(sm((t-25.2)/3.6))
    def load(cx,t):
        y=80-330*up(t);x=569+7*math.sin(t*2);lines(cx,[(569,-408),(x,y-46)],6,(.35,.25,.15));lines(cx,[(x-62,y),(x,y-46),(x+62,y)],5,(.35,.25,.15))
        for i in range(3):
            for j in range(3-i): X=x-60+j*42+i*21;Y=y-i*24;lines(cx,[(X,Y),(X+38,Y),(X+38,Y+21),(X,Y+21)],4,INK,True,(.72,.32,.22))
        lines(cx,[(x-74,y+24),(x+74,y+24)],10,(.45,.30,.16))
    return [Tick(),BG('#E8C99A','#C99A66',2500,0,350,23.3,480),P('scaff',120,300,1500,23.5),Cx(load,24.6),
        Act('navvy',x0,455,560,push,23.6,None,path=lambda t:(vb*(t-23.6),0,1)),Fn(lambda c,f,cam,o:barrow(c,f,cam,o,x0,vb)),
        Act('brick',-35,372,430,lay,24.0,None,held={'N':bricks_}),Act('carp',760,392,470,ham,24.3,None,dir=-1,held={'N':hammer_}),
        Birds(24.5,31,6,-420,-1,18,CROW)]
def barrow(c,f,cam,o,x0,vb):
    t=f/24
    if t<23.6 or show.STUB: return
    a=pm(art('barrow'));w=480;k=w/a.shape[1];x=x0+vb*(t-23.6)+262;y=458-3*abs(math.sin(t*11));put(c,a,cam@mv(o[0]+x,o[1]+y)@M(0,0,1,.012*math.sin(t*11))@np.array([[k,0,-w/2],[0,k,-a.shape[0]*k],[0,0,1.]]),min(1,(t-23.6)*3))
@scene(30.3,sfx=[('brush',30.5,.3),('brush',32.6,.3),('stamp',33.0,.35),('stamp',34.2,.35),('birds',33.5,.25)],cam=(0,150,1.18,0,-150,.96))
def s6():
    def up(t): e=float(sm((t-32.8)/.6));return dict(armN=(6+78*e,12+98*e,20+92*e),armF=(8,16,20),head=-4-12*e,look=(.5,-.9*e),lean=-3*e)
    return [BG('#D9E3E0','#AFC4C6',2300,0,-60,30.3,1050),P('yard',60,440,1330,30.45,dur=2.2,seeds=5,anchor=(.5,1.)),Cx(smoke([(-350,-440),(330,-455)],34.0),34.0),
        Act('gent',-690,470,560,up,31.4,None),MG(Stroke([(-420,-120),(-230,-180)],F(33.0),8,9,head=True),Text('turrets',-560,-110,64,F(32.9),col=RED),Stroke([(560,-420),(400,-400)],F(34.1),8,9,head=True),Text('chimneys',700,-430,64,F(34.0),col=RED)),
        Birds(32,37,7,-470,1,17,CROW)]
def smoke(P_,t0,col=(.55,.55,.56)):
    def g(cx,t):
        for j,(x,y) in enumerate(P_):
            for i in range(9):
                u=((t-t0)*.22+i/9+j*.05)%1
                if (t-t0)*.22<u-.02 and t-t0<4.5 and u>(t-t0)*.22: continue
                cx.arc(x+90*u*u+14*math.sin(u*9+i),y-190*u,9+34*u,0,7);cx.set_source_rgba(*col,.42*(1-u)*min(1,u*8));cx.fill()
    return g
@scene(36.5,sfx=[('march',37.0,.5),('march',38.6,.45),('thud',39.9,.35),('stamp',41.3,.5),('drum',39.7,.3)],cam=(-60,0,1.0,60,0,1.10))
def s7():
    def sal(i):
        t0=37.0;v=150;ts=39.7+.12*i
        def g(t):
            if t<ts-.25: z=walk((t-t0)/(.75)+.0,.95);z.update(armN=(z['armN'][0],z['armN'][0]+6,None));return z
            e=float(sm((t-ts)/.28));b=1+.0*t;return dict(armN=blend((4,8,10),SAL(),e),armF=(4,6,8),legN=(2,1,90),legF=(-1,-2,90),head=-3*e,lean=-2*e+.6*math.sin(t*2+i),look=(.4,0),brow=.2)
        return g
    pth=lambda i:(lambda t:(150*(min(t,39.6+.12*i)-37.0),0,1))
    return [Tick(),BG('#CFD9E6','#9FB4CC',2400,0,60,36.5,1000),P('gate',330,430,860,36.6,dur=1.),*[Act('pc',-1120+i*265,455+(i%2)*14,590,sal(i),36.9,None,path=pth(i),dur=.05) for i in (2,1,0)],
        Tag('NEW SCOTLAND YARD',-330,-330,700,41.0,'blue')]
# ================================================================ 4. down in the cellars
def face(k,dx,dy,t,hand,bend=1): j=at(k,'jaw');return hold(k,t,(j[0]+dx,j[1]+dy),hand,bend)
SAL=lambda:face('pc',-5,-108,'N',110,-1)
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
def candl(x0,v,y,t0,r=520,xo=150): return lambda t:[(x0+v*(t-t0)+xo,y+14*math.sin(t*7),r*(1+.03*math.sin(t*13)+.02*math.sin(t*29)),1.)]
@scene(43.0,sfx=[('wind',43.2,.35),('flame',43.6,.4),('steps',44.4,.35),('steps',47.0,.35),('steps',49.6,.35),('water',46,.12),('creak',50.6,.2)],cam=(-260,0,1.0,300,10,1.14),go=(0,1))
def s8():
    vx=72
    def grope(t):
        z=walk((t-43.2)/1.7,.62);q=math.sin(t*2.1);z.update(armN=(62,96,95),armF=(72+16*q,88+20*math.sin(t*2.1+.8),95+18*q),lean=9,head=5*math.sin(t*1.1),look=(math.sin(t*1.3),.2),open=1.18,brow=.4);return z
    return [Tick(),Full('vault',42.9,w=2800),Cx(drips([(330,-430,330),(-60,-470,250),(620,-420,430)]),43.4),Act('carp',-640,420,640,grope,43.1,None,path=lambda t:(vx*(t-43.2),0,1),held={'N0':candle}),Dark(candl(-640,vx,-60,43.2,620,190),.90,42.9),
        MG(Text('half-built',-330,-400,70,F(45.0),F(47.4),col=(.72,.88,.95),edge=(.1,.08,.08))),Tag('FREDERICK WILDBORE',330,-350,600,48.4,'gold')]
@scene(51.9,sfx=[('pop',53.7,.4),('clang',54.1,.25),('creak',55.6,.25),('steps',52.6,.3)],cam=(-60,0,1.04,60,0,1.10))
def s9():
    def srch(t):
        e=float(sm((t-52.6)/.8));b=float(sm((t-55.3)/.7));q=math.sin((t-55.6)*7)*(t>55.8);return dict(lean=6+16*e*(1-b),armN=(58,95,95),armF=blend((30+40*e,60+30*e,70),face('carp',-20+5*q,-120+4*q,'F',-95),b),farfront=b>.02,head=(10*math.sin(t*2.2))*(1-b)-6*b,look=(math.sin(t*2.2) if b<.5 else .3,.5*(1-b)-.8*b),worry=1.,legN=(14,-6,84),legF=(-10,-18,76),brow=.3)
    def bub(cx,t):
        for i,(x,y,r) in enumerate(((-210,-150,17),(-130,-205,29))):
            e=float(sm((t-53.5-.1*i)/.2))
            if e>0: cx.arc(x,y,r*e,0,7);cx.set_source_rgb(.96,.94,.87);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(5);cx.stroke()
        e=back((t-53.7)/.4) if t>53.7 else 0
        if e>0:
            cx.save();cx.translate(270,-215);cx.scale(e,e);n=14
            for i in range(n+1): a=i/n*2*math.pi;x,y=370*math.cos(a),225*math.sin(a);cx.line_to(x,y) if i==0 else cx.curve_to(410*math.cos(a-.33)*1.06,250*math.sin(a-.33)*1.10,410*math.cos(a-.12)*1.06,250*math.sin(a-.12)*1.10,x,y)
            cx.close_path();cx.set_source_rgb(.96,.94,.87);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(7);cx.stroke();cx.restore()
    return [Tick(),Full('vault',51.8,w=4200,x=-1040,y=-90),Act('carp',-420,440,680,srch,52.0,None,held={'N0':candle}),Dark(lambda t:[(-250,-60,640+12*math.sin(t*13),1.),(270,-215,640*float(sm((t-53.6)/.4)),1.)],.88,51.8),Cx(bub,53.4),P('tools',270,-60,430,53.95,dur=.4,seeds=2)]
@scene(57.9,sfx=[('heart',58.6,.5),('heart',60.2,.45),('whisper',61.4,.4),('heart',63.6,.5),('heart',65.2,.5),('gasp',65.6,.25)],cam=(0,0,1.0,30,0,1.08))
def s10():
    def smell(t):
        s=max(0,math.sin((t-61)*5))*(60.9<t<64.2);c=float(sm((t-64.7)/.45));return dict(armN=(40,112,100),armF=blend((44,96,100),face('carp',12,-20,'F',-62),c),farfront=c>.02,head=-7*s+6*c+2*math.sin(t),lean=3-6*c,look=(.9*math.sin((t-58)*1.6) if t<61 else .9,.1),open=1.12+.18*c,worry=.6+.6*c,brow=.5*c+.3*s,lid=0 if not s>.93 else .35)
    def wisps(cx,t):
        for j in range(5):
            u0=t-61.2-j*.35
            if u0<0: continue
            cx.move_to(960,250+j*56)
            pts=[(960-i*42,260+j*56-i*13*(1+.12*j)+34*math.sin(i*.55+t*2.2+j*1.7)*(.4+i/22)) for i in range(int(min(21,u0*9)))]
            for a,b in zip(pts[:-1],pts[1:]): cx.line_to(*b)
            Q=cx.copy_path()
            for w_ in (74,54,36,20,9): cx.new_path();cx.append_path(Q);cx.set_source_rgba(.46+.05*j,.62,.34,.085);cx.set_line_width(w_+5*(j%3));cx.set_line_cap(1);cx.set_line_join(1);cx.stroke()
    return [Tick(),BG('#241A16','#130E0D',2900,0,0,57.8,1650,rough=.3),Act('carp',-170,1330,1900,smell,58.0,None,held={'N0':candle}),Dark(lambda t:[(80,60,900*(1+.02*math.sin(t*13)),1.)],.72,57.8),Cx(wisps,61.2),
        MG(Text('wet earth',590,-330,86,F(61.8),F(64.2),col=(.62,.82,.80),edge=(.08,.07,.07)),Text('sweet...',560,-330,92,F(65.0),F(66.3),col=(.55,.85,.72),edge=(.08,.07,.07)),Text('rotten',600,-210,120,F(66.3),col=(.40,.72,.55),edge=(.08,.07,.07)))]
@scene(67.4,sfx=[('steps',67.8,.35),('flame',69.7,.4),('boom',70.6,.45),('heart',72.0,.5)],cam=(-60,0,1.0,60,40,1.12))
def s11():
    g=lambda t:float(sm((t-67.8)/2.6))
    def st(t): q=g(t);z=walk((t-67.6)/1.5,.7*(1-float(sm((t-69.9)/.4))));z.update(armN=(58+22*q,80+12*q,95),armF=(20,55,60),lean=8+12*q,head=6*q,look=(.9,.5),open=1+.3*float(sm((t-70.5)/.2)),brow=.8*float(sm((t-70.5)/.2)));return z
    return [Tick(),Full('corner',67.3,w=2700),P('bundle',430,400,470,67.4,dur=.1),Act('carp',-900,430,640,st,67.4,None,path=lambda t:(120*(min(t,70.1)-67.4),0,1),held={'N0':candle}),
        Dark(lambda t:[(-900+120*(min(t,70.1)-67.4)+230,-20,480+330*float(sm((t-69.8)/.9))+10*math.sin(t*13),1.),(430,260,420*float(sm((t-70.4)/.5)),.95)],.93,67.3)]
@scene(73.6,sfx=[('pop',74.9,.4),('swish',77.0,.4),('swish',78.0,.4),('thud',77.6,.3)],cam=(-60,0,1.02,90,0,1.06))
def s12():
    def shr(t):
        e=math.sin(math.pi*np.clip((t-75.4)/1.3,0,1));return dict(armN=(20+38*e,30+75*e,40+90*e),armF=(22+42*e,34+80*e,44+90*e),shN=(0,-12*e),shF=(0,-12*e),head=8*e,look=(.7,.5-.8*e),worry=.4,brow=.6*e)
    def tos(t):
        u=((t-76.7)/1.25)%1;e=float(sm(u/.4)) if u<.45 else 1-float(sm((u-.55)/.4));return dict(armN=(-20+120*e,10+110*e,20+110*e),armF=(20+60*e,40+60*e,60),lean=-4+16*e,look=(.8,.2))
    def rags(cx,t):
        for i in range(3):
            a=t-(76.7+.42+1.25*i)
            if 0<a<.62:
                x,y=475+375*a,-170-330*a+750*a*a
            elif a>=.62: x,y=420+267+i*26,95-i*20
            else: continue
            q=a*5 if a<.62 else i*.8;c=((.55,.35,.42),(.40,.46,.40),(.62,.52,.36))[i];n=np.linspace(0,6.28,10)[:-1];lines(cx,[(x+(52+13*math.sin(3*k+i))*math.cos(k+q),y+(30+9*math.cos(2*k))*math.sin(k+q)) for k in n],6,INK,True,c)
    return [Tick(),BG('#D8C7A6','#A88B63',2400,0,60,73.6,1100),Act('carp',-560,460,660,shr,73.7,None),P('bundle',-170,470,360,73.9),MG(Text('?',-330,-330,190,F(75.1),F(77),col=RED)),
        BG('#EADFC4','#CDB98F',1050,560,-80,76.5,720),Act('brick',330,185,460,tos,76.7,None),Cx(rags,76.7),MG(Text('just rags?',560,-420,90,F(76.9),col=INKC))]
@scene(79.5,sfx=[('creak',80.2,.2),('snap',80.45,.25),('paper',80.6,.5),('page',80.9,.5),('heart',81.2,.5)],cam=(0,0,1.0,0,20,1.16))
def s13():
    e=lambda t:float(sm((t-80.15)/.8));o=lambda t:float(sm((t-80.55)/.35))
    def hands(c,f,cam,org):
        t=f/24
        if t<79.4 or show.STUB: return
        a=pm(art('pinch'));w=900;k=w/a.shape[1];h=a.shape[0]*k;i=float(sm((t-79.4)/.45));T=.05*math.sin(t*9)
        for d in(1,-1): x=d*(-560-420*(1-i)-250*e(t));put(c,a if d>0 else a*np.float32((.92,.92,.92,1)),cam@mv(org[0]+x,org[1]+40-90*e(t)*(1-e(t))*4*.3)@np.diag([d,1,1.])@M(0,0,1,.10+T-.22*e(t))@np.array([[k,0,-w*.55],[0,k,-h*.5],[0,0,1.]]))
    B=P('bundle',0,410,840,79.5,dur=.15,blink_on=False);C=P('cloth',0,430,1150,79.5,dur=.15)
    def both_(c,f,cam,org):
        q=o(f/24);
        if q<1: B.draw(c,f,cam)
        if q>0:
            d=c.copy();C.draw(d,f,cam);n=rnoise();m=np.clip((q*1.2-n)/.14,0,1)[...,None];c*=1-m;c+=d*m
    return [Tick(),Full('corner',79.4,w=3700,x=-500,y=-300),Fn(both_),Dark(lambda t:[(0,120,820+12*math.sin(t*13),1.)],.85,79.4),Fn(hands)]
# ================================================================ 5. the body: told with chalk, never shown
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
@scene(81.6,sfx=[('gasp',81.9,.5),('boom',83.1,.6),('snuff',85.0,.5),('snuff',86.0,.5),('snuff',87.0,.5),('riser',87.0,.25)],cam=(40,0,1.0,60,0,1.10))
def s14():
    def rec(t):
        e=back(np.clip((t-81.8)/.45,0,1));q=math.sin(t*17)*1.2;return dict(lean=-13*e,armN=(40+50*e+q,60+75*e,80+90*e),armF=(40+62*e,60+80*e+q,80+92*e),head=-6*e,look=(1,0),open=1+.42*e,brow=1.1*e,worry=1,mouth=1.2*e,legN=(-14*e,-30*e,68),legF=(16*e,6*e,92))
    return [Tick(),BG('#2A2230','#17131C',2900,0,0,81.5,1650,rough=.35),Act('carp',-640,470,690,rec,81.7,None),Chalk(200,455,880,83.1,dict(head=84.7,arms=85.8,legs=86.8)),
        MG(Text('no head',690,-330,78,F(84.8),col=(.45,.50,.95),edge=(.08,.07,.08)),Text('no arms',695,-60,78,F(85.8),col=(.45,.50,.95),edge=(.08,.07,.08)),Text('no legs',690,230,78,F(86.8),col=(.45,.50,.95),edge=(.08,.07,.08)))]
@scene(88.0,sfx=[('boom',88.6,.45),('swish',89.7,.4),('page',90.4,.4),('page',91.0,.35)],cam=(-60,0,1.0,60,-10,1.12))
def s15():
    def wrap(cx,t):
        r=rng('wrap')
        for i in range(6):
            u=float(np.clip((t-89.2-i*.22)/.5,0,1))
            if u<=0: continue
            y=-170+i*62;n=24;m=int(n*u)+1;up=[(-(150+7*i)+(300+14*i)*j/n,y+46*math.sin(j/n*math.pi)+5*math.sin(j*.9+t*2+i)+(-10 if i%2 else 10)*(j/n-.5)) for j in range(m)];lo=[(x,yy+66) for x,yy in up[::-1]];lines(cx,up+lo,6,INK,True,((.38,.24,.36),(.44,.29,.41))[i%2]);cx.set_source_rgb(.68,.55,.60)
            for j in range(2,m-1,3): X,Y=up[j];cx.arc(X,Y+33,5.5,0,7);cx.fill()
    return [BG('#C7B6B4','#8F7480',2300,0,20,87.9,1050),P('form',0,455,560,88.1,dur=.6),Cx(wrap,89.7),MG(Text('a piece of',500,-400,74,F(89.75),col=INKC),Text('an old dress',520,-310,74,F(90.2),col=INKC),Stroke([(430,-250),(235,-120)],F(90.6),8,9,head=True))]
@scene(91.8,sfx=[('thud',92.4,.6),('rumble',93.0,.4),('boom',94.4,.4),('drum',96.8,.3)],cam=(0,-400,1.0,0,260,1.16),go=(1,1))
def s16():
    def fallb(cx,t):
        u=np.clip((t-91.9)/.75,0,1);y=-260+520*u*u;blit(cx,'bundle',.5,1.,170,(10,y+20),.9*(1-u))
    def pulse(cx,t):
        for i in range(3):
            u=((t-93)*.7+i/3)%1
            if t>93: cx.arc(10,205,90+230*u,0,7);cx.set_source_rgba(.82,.12,.10,.6*(1-u));cx.set_line_width(9);cx.stroke()
    return [BG('#C9D5DA','#9FB2BC',2300,0,-560,91.7,900),P('yard',0,-140,900,91.8,dur=.35),P('found',0,362,1750,91.9,dur=.5),Cx(fallb,91.9),Cx(pulse,93),Birds(92,95,6,-900,1,17,CROW)]
# ================================================================ 6. two days earlier
@scene(97.0,sfx=[('tick',98.6,.4),('stamp',99.5,.4),('page',102.7,.5),('page',103.2,.5),('stamp',103.5,.35)],cam=(0,0,1.0,40,0,1.08))
def s17():
    def worry(t):
        if t<99.75: z=gait(97.2,95,700,amp=.8)(t);z.update(look=(.6,0),worry=.6);return z
        e=float(sm((t-100.1)/.4));q=2*math.sin(t*8);return dict(armN=blend((8,14,18),face('insp',-14,34+q,'N',118,1),e),armF=(16,34,40),head=11*e+2*math.sin(t*2.4),lean=5*e,look=(-.3,.5*e),lid=.0 if t<100.3 or t>102.0 else 1.,worry=1)
    def cal(cx,t):
        n=0 if t<102.7 else 1 if t<103.2 else 2;D=['2','1','30'];Mo=['OCT','OCT','SEPT']
        def leaf(i,a=0,al=1):
            cx.save();cx.translate(420,-250);cx.transform(cairo.Matrix(1,0,a*.35,1-abs(a),0,0));lines(cx,[(-190,0),(190,0),(190,400),(-190,400)],7,INK,True,(.97,.95,.88));cx.rectangle(-187,4,374,86);cx.set_source_rgb(.72,.16,.14);cx.fill();cx.select_font_face('Permanent Marker');cx.restore()
        leaf(n)
        for i,tt in enumerate((102.7,103.2)):
            u=(t-tt)/.4
            if 0<=u<1: leaf(i,float(u)*.96)
        lines(cx,[(320,-275),(320,-225)],16,INK);lines(cx,[(520,-275),(520,-225)],16,INK)
    T=[]
    for i,(d,m,a,b) in enumerate((('2','OCTOBER',97.6,102.62),('1','OCTOBER',102.9,103.14),('30','SEPTEMBER',103.4,None))): T+=[Text(d,420,15,250,F(a),F(b) if b else None,col=INKC),Text(m,420,-204,62,F(a),F(b) if b else None,col=(.88,.95,.97),edge=None)]
    return [BG('#DDCDB0','#B89D78',2300,0,40,96.9,1000),Act('insp',-672,460,700,worry,97.2,None,path=lambda t:(95*(min(t,99.75)-97.2),0,1)),Cx(cal,97.4),MG(*T)]
@scene(104.8,sfx=[('wind',104.8,.45),('steps',105.0,.4),('snuff',106.3,.7),('snuff',107.4,.7),('heart',106.2,.5),('boom',107.4,.45)],cam=(-60,0,1.0,90,0,1.10))
def s18():
    lit=lambda t:[(-640,60,520*(1-float(sm((t-106.2)/.18))),1.),(110,60,540*(1-float(sm((t-107.3)/.18))),1.),(690,60,500,.95)]
    wk=lambda x,t0:gait(t0,60,430,amp=.5,armN=(28,70,80),armF=(34,78,80),look=(-1,0),head=-4,worry=1.)
    return [Tick(),Full('alley',104.7,w=2700),Act('wom',-690,455,480,wk(0,104.8),104.8,106.4,path=lambda t:(50*(t-104.8),0,1)),Act('maid',110,455,475,wk(0,104.8),104.8,107.5,path=lambda t:(50*(t-104.8),0,1)),
        shadowman('rip',-1250,470,760,104.8,None,pose=gait(104.8,390,760,armN=(-4,16,10),armF=(18,40,30),lean=5),path=lambda t:(390*(t-104.8),0,1)),Dark(lit,.84,104.6)]
@scene(109.0,sfx=[('bigdoor',109.4,.5),('runcrowd',109.3,.5),('knock',110.3,.4),('thud',110.9,.5),('gasp',109.9,.35),('bellfar',110.0,.4)],cam=(-90,0,1.02,120,0,1.08))
def s19():
    def scared(t): z=gait(109.1,230,520,amp=.8)(t);q=5*math.sin(t*11);z.update(armN=(48+q,130,140),armF=(52,126-q,140),head=-12 if 110<t<110.9 else 3,look=(-1 if 109.9<t<111 else 1,0),worry=1.2,open=1.25,lean=8);return z
    def shut(t): e=float(sm((t-110.2)/.45));q=3*math.sin(t*10);return dict(armN=(92-34*e,96-10*e,95),armF=(92-20*e,95-4*e,92),head=4+q*.3,look=(math.sin(t*4),0),worry=1.3,open=1.3,lean=6-8*e)
    def door(cx,t):
        e=float(sm((t-110.2)/.45));x0,w,y0,y1=392,150*(1-e)+10,-70,268;lines(cx,[(x0,y0),(x0+6,y0-26*(1-e)) if 0 else (x0+w*1.,y0-34*(1-e)),(x0+w*1.,y1+30*(1-e)),(x0,y1)],7,INK,True,(.30,.36,.34))
    return [BG('#C6CDB8','#8F9C88',2500,0,40,108.9,1000),P('doors',60,330,2000,109.0,dur=.6),Act('maid',560,400,470,shut,109.3,None,dir=-1),Act('wom',-920,470,540,scared,109.1,None,path=lambda t:(230*(t-109.1),0,1)),runner('gent',1250,440,520,500,109.2,113,dir=-1,worry=1.,open=1.3,armF=(120,190,190)),
        MG(Text('TERROR',0,-400,170,F(110.7),col=RED)),Birds(110,113,8,-330,1,18,CROW)]
@scene(111.9,sfx=[('shout',112.2,.45,-.2),('page',112.5,.5),('page',113.0,.4),('murmur',112,.5),('shout',114.0,.35,.2),('bell',113.8,.25)],cam=(-40,0,1.0,60,0,1.09))
def s20():
    def cry(t):
        q=math.sin(t*8.5);return dict(armN=(146+16*q,166+16*q,170+20*q),armF=(22,92,90),mouth=1.1*abs(math.sin(t*9.5)),head=-5+3*math.sin(t*4),lean=2+3*math.sin(t*4),look=(.6*math.sin(t*2),0),brow=.8,open=1.15,dy=-8*abs(math.sin(t*4.25)))
    def news1(cx,wr,ti): x,y=np.array(ti);paper_(cx,x+20,y-92,.25*math.sin(candle.f/24*8.5),1.35)
    def stack(cx,wr,ti):
        for i in range(4): paper_(cx,(wr[0]+ti[0])/2+20+3*i,wr[1]-70-6*i,1.45,1.0)
    def read(t): return dict(armN=(34,104,100),armF=(40,100,98),head=7+2*math.sin(t*3),look=(.4*math.sin(t*5),.7),worry=1.,open=1.2,lean=2)
    def big(cx,wr,ti): x,y=np.array(wr)*.3+np.array(ti)*.7;paper_(cx,x+30,y-60,.05+.02*math.sin(candle.f*.3),2.3)
    def fly(cx,t):
        r=rng('fly')
        for i in range(12): x,y,v,p,s=r.uniform(-1100,900),r.uniform(-420,200),r.uniform(130,330),r.random()*6,r.uniform(.5,1.05);q=t-112.3;e=min(1,max(0,q*2));u=(x+v*q+1200)%2400-1200;cx.save();cx.translate(u,y+50*math.sin(t*2+p)-40*q);cx.scale(1,.55+.45*math.sin(t*4+p));paper_(cx,0,0,p+t*1.2,s*e+1e-3);cx.restore()
    return [Tick(),BG('#E9C08A','#D08D56',2400,0,30,111.8,1050),Cx(fly,112.2),Act('boy',-330,475,620,cry,111.95,None,held={'N':news1,'F':stack}),Act('gent',430,470,650,read,112.4,None,dir=-1,held={'F':big}),MG(Text('WHITECHAPEL!',70,-385,125,F(114.55),col=RED))]
@scene(116.1,sfx=[('bigdoor',116.4,.4),('steps',116.8,.5),('thud',118.2,.4),('gasp',118.6,.5),('murmur',119,.35),('stamp',120.8,.5)],cam=(-80,0,1.0,120,0,1.10))
def s21():
    def ins(t):
        e=back(np.clip((t-118.4)/.4,0,1));q=math.sin(t*9)*2;return dict(armN=(10+48*e,24+108*e+q,30+118*e),armF=(12+72*e,26+112*e-q,30+122*e),head=-6*e,look=(-1,0),open=1+.35*e,brow=1.*e,worry=.8,mouth=.9*e,lean=-7*e)
    def rep(t):
        s=117.9
        if t<s: z=gait(116.5,520,600,run=1.)(t);z.update(mouth=.4);return z
        e=float(sm((t-s)/.25));q=8*math.sin(t*7);return dict(armN=(-88*e+q*.4,-92*e+q*.5,-90),armF=(50+q,110+q,110),lean=5,look=(1,0),mouth=.8*abs(math.sin(t*8)),open=1.25,brow=.7,legN=(8,0,90),legF=(-10,-16,74),dy=-3*abs(math.sin(t*7)))
    return [Tick(),Full('office',116.0,w=2700),Act('insp',585,450,690,ins,116.2,None,dir=-1),Act('pc',-1240,450,680,rep,116.5,None,path=lambda t:(520*(min(t,117.9)-116.5),0,1),dur=.02),P('desk',560,520,810,116.1,dur=.3),
        Tag('POLICE HEADQUARTERS',60,-420,680,120.1,'blue')]
# ================================================================ 7. it isn't
def poster(cx,t):
    q=.012*math.sin(t*1.7);cx.save();cx.translate(-120,-420);cx.rotate(q);lines(cx,[(-300,0),(300,8),(292,800),(-306,790)],8,INK,True,(.93,.86,.68));cx.arc(0,26,10,0,7);cx.set_source_rgb(*INK);cx.fill();cx.restore()
@scene(122.3,sfx=[('stamp',122.9,.5),('murmur',122.6,.4),('swish',125.75,.6),('swish',125.95,.6),('boom',126.1,.8),('heart',126.4,.5)],cam=(0,0,1.0,30,0,1.07))
def s22():
    pt=lambda s,a:(lambda t:dict(armN=(a+4*math.sin(t*5+s),a+6+4*math.sin(t*5+s),a+6),armF=(12,30,30),look=(.8,-.5),mouth=.6*abs(math.sin(t*7+s)),head=-6+3*math.sin(t*3+s),worry=.7,brow=.5))
    def out(t): e=float(sm((t-125.7)/.7));return dict(armN=(4,8,10),armF=(4,10,10),look=(-.8,.2),head=4*e,lean=3,brow=-.5)
    return [Tick(),BG('#B9B0A6','#857B77',2500,0,0,122.2,1150),Act('kil',330,480,900,out,125.55,None,path=lambda t:(330*float(sm((t-125.6)/.8)),0,1),shade=grade((.62,.56,.56))),Cx(poster,122.3),MG(Text('JACK THE RIPPER',-120,-345,54,F(122.6),col=INKC,edge=None),Text('GUILTY?',-120,315,92,F(124.2),col=RED,edge=None)),
        Act('rip',-120,270,520,lambda t:dict(armN=(-10,20,30),armF=(24,60,40),look=(-.3+.8*(t>125.7),0),head=1.5*math.sin(t*1.5)),122.45,None),
        Act('gent',-735,470,590,pt(0,80),122.6,None),Act('maid',-545,490,545,pt(2,84),122.8,None),MG(*Cross(-120,20,290,F(125.75),34))]
layout(0,0,TEND);FM=Film(0,0,TEND)
def frame(f): return FM.frame(f)
import film
film.frame=frame;film.N=FM.N
if __name__=='__main__': film.main(sys.argv)
