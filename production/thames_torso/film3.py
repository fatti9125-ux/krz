"""Thames Torso Killer, 2:07 - 8:14. One idea per scene: beige paper, a colour wash, painted people who stand on painted ground; a few places in complete colour."""
from kit2 import *
from film2 import NIGHT,FAR
W_=lambda t,r=1.,f=.8:Ground(440,t,(.52,.62,.70),h=250,kind='stone')
def ms_row(n,x0,gap,y,h,t0,t1,dir=1,rate=1.,k='ms'): return [Walk(k,x0-dir*i*gap,y+(i%2)*12,h+(i%2)*10,t0,t1,dir=dir,ph=i*.29,rate=rate) for i in range(n)]
# ================================================================ the other killer
@scene(127.1,sfx=[('wind',127.2,.25),('steps',127.4,.3),('boom',at('other',128),.3)],cam=(40,0,1.0,-60,0,1.08))
def _():
    return [BG('#54707A','#B4C4C2',2400,0,0,127.0,1080),Ground(445,127.1,(.60,.62,.60),h=250,kind='stone'),*lamp(-640,445,860,127.2),Man([(127.35,'backman')],-150,480,800),MG(Text('the other killer',400,-120,88,F(at('other',128)),col=RED),Text('of 1888',400,10,104,F(at('1888',129)),col=INKC))]
@scene(131.7,sfx=[('march',133.2,.32),('march',135.6,.3),('paper',137.5,.25)],cam=(-50,0,1.0,60,0,1.07))
def _():
    return [BG('#C99E57','#EAD5A4',2500,0,0,131.6,1080),Ground(420,131.7,(.50,.66,.78),h=300,kind='stone'),*ms_row(4,-1150,270,400,520,131.8,140.2,rate=.92),*lamp(330,455,880,131.9,g=.25),Man([(132.0,'killnews')],600,490,800),Birds(133,139,6,-420,-1,17,CROW)]
@scene(139.2,sfx=[('clang',139.8,.25),('stamp',at('caught',140),.35)],cam=(0,0,1.0,20,0,1.05))
def _(): return [BG('#A23A38','#DD9A84',2100,0,30,139.1,1000),P('cuffs',0,330,900,139.4,live=0,dur=.6),MG(Text('never caught',0,-330,150,F(at('never',140)),col=INKC))]
@scene(141.4,sfx=[('wind',141.6,.25)],cam=(0,20,1.0,0,-10,1.10),go=(1,1))
def _():
    return [BG('#8F8AA0','#CFCAD4',2100,0,0,141.3,1080),P('frame',0,440,-880,141.5,live=0,dur=.6,free=True),MG(Text('?',0,20,330,F(142.4),col=(.55,.52,.50)))]
# ================================================================ London
@scene(144.6,sfx=[('bellfar',144.8,.35),('murmur',145,.2)],cam=(-140,30,1.0,150,-20,1.10))
def _(): return [Full('citytop',144.6),Birds(144.8,151,9,-210,1,18,CROW,spread=(700,160)),Tag('LONDON, 1880s',0,-400,520,145.3,'red')]
@scene(149.9,sfx=[('count',150.3,.3),('rumble',153,.18)],cam=(0,0,1.0,0,10,1.04))
def _():
    r=rng('mil');G_=[(-880+(i%44)*41,60+(i//44)*66) for i in range(176)]
    return [BG('#B98E63','#E4CBA2',2600,0,-160,149.8,860),P('factory',0,-40,1700,150.0,live=0,dur=.8),Cx(smoke([(-430,-330),(-150,-350),(260,-340),(560,-320)],150.8),150.8),MG(Grid(person_tint((.12,.10,.12)),[(x,y+110) for x,y in G_],62,F(150.6),.42),Count(1,5000000,0,-395,150,F(150.4),F(152.6),col=RED,fmt='{:,}'))]
@scene(156.7,sfx=[('drum',157.2,.2),('ping',160.0,.15)],cam=(-30,0,1.0,40,0,1.06))
def _():
    def pie(cx,t):
        u=float(sm((t-at('quarter',159))/.7));cx.translate(470,-10)
        cx.arc(0,0,250,0,2*math.pi);cx.set_source_rgb(.92,.87,.74);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(8);cx.stroke()
        if u>0: cx.move_to(0,0);cx.arc(0,0,250,-math.pi/2,-math.pi/2+u*math.pi/2);cx.close_path();cx.set_source_rgb(.78,.20,.18);cx.fill_preserve();cx.set_source_rgb(*INK);cx.stroke()
    return [BG('#6D93AE','#C6D9DF',2400,0,0,156.6,1080),P('globe',-450,480,-950,156.9,live=0,free=True),Cx(pie,158.6,sfx=[('pop',158.6,.15)]),MG(Text('1/4 of the world',470,370,86,F(at('quarter',159)),col=INKC))]
@scene(162.4,sfx=[('wind',162.6,.25)],cam=(0,0,1.0,-30,10,1.09))
def _(): return [BG('#7E8790','#C3C8C6',2200,0,20,162.3,1080),Ground(440,162.4,(.56,.58,.58),h=240,kind='stone'),Man([(162.7,'beggars')],0,480,840)]
@scene(166.9,sfx=[('murmur',167.6,.2),('creak',170,.12)],cam=(0,20,1.0,0,-20,1.12))
def _(): return [BG('#A87D4E','#E0C290',2500,0,0,166.8,1100),P('oneroom',0,440,1220,167.1,live=0,dur=1.),Tag('WHITECHAPEL',-600,-400,500,168.0,'red'),MG(Text('one room',600,-400,96,F(at('single',172)),col=RED))]
@scene(174.6,sfx=[('steps',174.8,.2)],cam=(-30,0,1.0,30,0,1.05))
def _(): return [BG('#5F7D6C','#B7C8B3',2300,0,10,174.5,1080),Ground(440,174.6,(.50,.56,.56),h=240,kind='stone'),Man([(174.8,'matchwoman'),(176.6,'matchwoman_b')],-20,480,860)]
@scene(177.8,sfx=[('wind',178,.2),('creak',178.8,.1)],cam=(0,10,1.0,0,0,1.06),go=(1,-1))
def _(): return [BG('#40546E','#8FA2B4',2500,0,0,177.7,1080),P('doss',0,330,1500,177.9,live=0,dur=.8),MG(Text('doss house',0,-380,100,F(178.3),col=INKC))]
@scene(180.6,sfx=[('steps',181,.25)],cam=(-40,0,1.0,50,0,1.07))
def _():
    I=[BG('#2B3850','#74869C',2550,0,0,180.5,1100),Ground(430,180.6,(.44,.44,.44),h=300,kind='stone')]
    for x,t in((-640,180.7),(60,180.9),(720,181.1)): I+=lamp(x,440,900,t)
    return I+[Man([(181.0,'womlamp')],-440,480,560,kind='sil',dur=.4),Man([(181.3,'matchwoman')],280,480,560,kind='sil',dur=.4),Man([(181.6,'maidlamp')],880,480,540,kind='sil',dur=.4)]
@scene(183.7,sfx=[('swish',at('disappear',186)+.2*i,.12) for i in range(6)]+[('heart',184.4,.25)],cam=(0,0,1.0,0,0,1.05))
def _():
    g=silfig('maidlamp',300,(.20,.15,.17));p=[(-800+i*200+(100 if j else 0),-20+j*400) for j in range(2) for i in range(9-j)];o=[3,12,7,15,0,10,5,14,8,1,11];d=at('disappear',186)-.6
    return [BG('#C8B48C','#EADFC2',2600,0,20,183.6,1100),MG(Grid(g,p,300,F(183.9),2.,out=[(k,F(d+.16*i)) for i,k in enumerate(o)]),Text('nobody looks for them',0,-400,92,F(at('nobody',185)),col=RED))]
# ================================================================ the Thames
@scene(188.9,sfx=[('water',189.2,.3)],cam=(-260,20,1.18,330,-10,.92))
def _(): return [Map(188.9),MG(along('battersea','rainham',189.5,2.6,16,(.52,.34,.10),0)),MG(Text('THAMES',420,-190,120,F(at('Thames',191)),col=(.45,.26,.08)))]
@scene(193.1,sfx=[('water',193.2,.35),('water',197,.3),('birds',194,.12)],cam=(-60,0,1.0,70,0,1.05))
def _():
    def arrows(cx,t): pass
    a,b=at('tide',195),at('river',198)
    return [BG('#8B9A8C','#C7CDB9',2700,0,260,193.0,760),P('factory',0,70,1500,193.2,live=0,dur=.7,op=.8),water(90,520,193.2,(.24,.33,.32)),Float('rubbish',-620,330,330,194.3,42),Birds(193.5,200,8,-300,1,20,WHITE,ink=(.25,.22,.2)),MG(Stroke([(300,-240),(700,-240)],F(a+1.6),9,16,head=True),Stroke([(-300,-240),(-700,-240)],F(a+2.3),9,16,head=True),Text('up',-500,-330,80,F(a+2.3),col=INKC),Text('down',500,-330,80,F(a+1.6),col=INKC))]
@scene(199.3,sfx=[('water',199.4,.35),('boom',at('something',204),.35),('water',203,.3)],cam=(-60,0,1.0,60,10,1.10))
def _():
    a,b,c_,d=at('rubbish',199),at('sewage',200),at('dead',201),at('something',204)
    return [BG('#6C7C6C','#B4BCA2',2700,0,200,199.2,860),water(60,540,199.3,(.22,.30,.28)),Float('rubbish',-760,200,360,a,14),Float('deadfish',-160,250,330,c_,14),Float('sack',470,330,520,d,10,9),
        MG(Text('rubbish',-740,-110,72,F(a),col=INKC),Text('sewage',-420,-260,72,F(b),col=INKC),Text('dead animals',-110,-110,72,F(c_),col=INKC),Text('something worse',470,-200,80,F(d+.2),col=RED)),
        Cx(lambda cx,t:[(cx.set_source_rgba(.30,.33,.18,.22*min(1,(t-b)*2)),cx.save(),cx.translate(-430+14*(t-b),140),cx.scale(1,.28),cx.arc(0,0,170+8*math.sin(t*2),0,7),cx.restore(),cx.fill()) for _ in(0,)],b)]
# ================================================================ Rainham, May 1887
@scene(206.4,sfx=[('tick',207+.25*i,.15) for i in range(6)],cam=(0,0,1.0,20,0,1.05),go=(1,1))
def _(): return [BG('#C9A35C','#EBD8A8',2400,0,0,206.3,900),MG(Timeline(0,60,1500,1886,1890,F(206.7),F(208.6),((1887,'1887',-80),(1888,'1888',-80),(1889,'1889',-80)),1),*Ring(-370,-20,150,100,F(209.0)),Text('first sign',-370,200,84,F(209.3),col=RED),Stroke([(-370,150),(-370,90)],F(209.3),7,9,head=True))]
@scene(210.8,sfx=[('water',211,.3),('water',215,.3),('birds',212,.15)],cam=(-120,0,1.0,130,0,1.08))
def _():
    pth=lambda t:(120-30*(t-212),4*math.sin(t*1.9))
    return [Full('marsh',210.8),Man([(212.4,'hughes')],-200,400,620,path=pth,gr=False),Cx(wline(-200,392,760,pth,213.3),213.0),Tag('11 MAY 1887',-520,-400,440,211.8,'red'),Tag('EDWARD HUGHES',430,-320,540,at('Edward',213),'gold'),Birds(211,218,7,-300,-1,16,WHITE,ink=(.25,.22,.2))]
def wline(x,y,w,pth,t0,col=(.80,.86,.82)):
    """Water in front of a hull."""
    def g(cx,t):
        dx,dy=pth(t);a=min(1,(t-t0+.3)/.5);cx.push_group();q=cairo.LinearGradient(0,y-46,0,y+90)
        for o,v in((0,0),(.35,.62),(.7,.5),(1,0)): q.add_color_stop_rgba(o,*col,max(0,v*a))
        cx.set_source(q);cx.rectangle(x+dx-w*.62,y-46,w*1.24,140);cx.fill();p=cx.pop_group();m=cairo.LinearGradient(x+dx-w*.62,0,x+dx+w*.62,0)
        for o,v in((0,0),(.15,1),(.85,1),(1,0)): m.add_color_stop_rgba(o,0,0,0,v)
        cx.set_source(p);cx.mask(m);cx.set_line_cap(1)
        for i in range(4): u=(t*.4+i/4)%1;cx.set_source_rgba(.35,.45,.48,.5*(1-u)*a);cx.set_line_width(4);cx.move_to(x+dx-w*.45-40*u,y+6+34*u);cx.curve_to(x+dx-w*.15,y+18+34*u,x+dx+w*.15,y+18+34*u,x+dx+w*.45+40*u,y+6+34*u);cx.stroke()
    return g
@scene(217.9,sfx=[('water',218.2,.2)],cam=(200,0,1.10,260,-10,1.24))
def _(): return [Map(217.9),MG(along('towerbr','rainham',218.2,1.5)),Pin('rainham',at('Rainham',217),'RAINHAM',0,-150,84),MG(Text('to the east',640,190,70,F(at('east',221)),col=INKC),Stroke([(470,190),(420,190)],0,1,1,off=1))]
@scene(222.9,sfx=[('water',223,.3),('creak',226,.15),('water',226.6,.35)],cam=(-60,0,1.0,60,0,1.08))
def _():
    pth=lambda t:(0,4*math.sin(t*1.9))
    return [BG('#A9BFB2','#DBE2CF',2600,0,120,222.8,980),water(330,540,222.9),Man([(223.1,'haul')],-60,440,800,path=pth,gr=False),Cx(wline(-60,430,1040,pth,223.8,(.80,.86,.80)),223.6)]
@scene(228.1,sfx=[('heart',228.6,.35),('boom',at('torso',228),.3)],cam=(-30,0,1.0,40,0,1.08))
def _(): return [BG('#3E3547','#7E7089',2350,0,0,228.0,1080,rough=.5),Ground(440,228.1,(.40,.36,.38),h=240),Man([(228.3,'hughshock'),(230.4,'hughshock_b')],-420,480,840),P('sack',380,460,640,228.5,live=0)]
@scene(231.4,sfx=[('water',231.6,.3)],cam=(0,0,1.0,40,0,1.05))
def _(): return [BG('#7FA0A6','#C9D8D2',2600,0,180,231.3,900),water(120,540,231.4),Leaf([('MAY','11'),('MAY','20'),('MAY','31'),('JUNE','5')],-560,-150,300,(231.7,232.8,233.6,234.4)),*[Float('sack',x,y,w,t,16,ph=i) for i,(x,y,w,t) in enumerate(((-40,150,230,232.4),(330,330,300,233.3),(690,190,250,234.3)))]]
@scene(235.6,sfx=[('water',235.8,.3),('creak',237.5,.15),('water',239,.25)],cam=(-40,0,1.0,60,20,1.08))
def _(): return [BG('#C0A77E','#E6D8B8',2500,0,40,235.5,1080),water(380,560,235.6),Man([(235.8,'pierman')],-240,505,900,gr=False),Float('parcel',470,440,360,at('thigh',238),6,6,sink=.30),Tag('EARLY JUNE',560,-390,440,236.4,'red'),MG(*Ring(490,400,230,110,F(at('thigh',238)+.7)))]
@scene(241.3,sfx=[('water',241.6,.2)],cam=(-70,0,.80,60,0,.82),go=(1,1))
def _():
    a=at('different',242);b=at('miles',245)
    return [Map(241.3),Pin('rainham',241.9,'RAINHAM',0,-130,56),Pin('westminster',a,'WESTMINSTER',-330,-60,56),Pin('battersea',a+.7,'BATTERSEA',-60,150,56),Pin('limehouse',a+1.4,'EAST END',30,-150,56),MG(Stroke([pl('battersea'),(60,300),pl('rainham')],F(b),16,8,dash=26),Text('miles apart',200,350,84,F(b),col=RED))]
@scene(246.4,sfx=[('wind',246.6,.3),('steps',247,.2),('water',at('dropping',248)+1.1,.55)],cam=(-60,-20,1.0,60,30,1.12))
def _():
    t0=at('dropping',248)+.3
    def drop(cx,t):
        u=(t-t0)/.95
        if 0<=u<1: blit(cx,'parcel',.5,.5,64,(40+20*u,-150+430*u*u),1.6*u)
        v=(t-t0-.95)/1.6
        if 0<v<1:
            for i in(1,.6): cx.save();cx.translate(60,285);cx.scale(1,.25);cx.arc(0,0,20+210*v*i,0,7);cx.restore();cx.set_source_rgba(.80,.92,.94,.8*(1-v));cx.set_line_width(6);cx.stroke()
            for i in range(9): a_=-math.pi/2+(i-4)*.2;w=min(1,v*2.4);cx.arc(60+110*w*math.cos(a_)*1.1,285+150*w*math.sin(a_)+150*w*w,6,0,7);cx.set_source_rgba(.80,.92,.94,.9*(1-w));cx.fill()
    return [Full('bridgeN',246.4),Cx(drop,t0)]
@scene(252.5,sfx=[('pop',253+.3*i,.1) for i in range(4)],cam=(-40,0,1.0,60,0,1.06))
def _():
    T={k:253.2+.28*i for i,k in enumerate([(1,2),(0,3),(2,3),(1,3),(0,4),(2,2),(1,4),(0,2),(2,4),(0,1),(1,1),(2,1)])}
    return [BG('#6F8F9A','#C3D3D2',2450,0,0,252.4,1100),Ground(450,252.5,(.56,.60,.62),x=-520,w=1100,h=220),Man([(252.7,'docpoint')],-560,480,830),Jigsaw(330,470,900,T,'matchwoman'),MG(Text('?',330,-335,200,F(at('head',259)),col=RED),*Ring(330,-335,190,130,F(at('never',259)+.1)))]
@scene(261.6,sfx=[('tick',262+i,.12) for i in range(5)],cam=(0,0,1.0,30,0,1.07))
def _(): return [BG('#B49B70','#E2D2AC',2300,0,0,261.5,1080),Man([(261.8,'sergeant'),(at('no',264)+.2,'sergeant_b')],-280,480,860,gr=False),sheet(520,-20,420,520,262.6,.03,lines_=0,title=('MISSING',70)),MG(Text('NAME: ______',520,-60,48,F(263.2),col=INKC,edge=None),Text('?',520,110,220,F(at('who',265)),col=RED,edge=None))]
@scene(267.1,sfx=[('murmur',267.4,.18)],cam=(-20,0,1.0,30,0,1.06))
def _(): return [BG('#7B6A8C','#C6BACB',2300,0,0,267.0,1080),Ground(445,267.1,(.62,.56,.58),h=230,kind='stone'),Man([(267.4,'docshrug'),(269.4,'docshrug_b'),(270.9,'docshrug')],-330,480,840),MG(Text('how did she die?',400,-160,92,F(at('how',270)),col=INKC),Text('?',400,110,260,F(at('died',271)),col=RED))]
@scene(272.2,sfx=[('murmur',272.6,.18),('boom',at('found',278),.35)],cam=(0,0,1.0,0,20,1.06),go=(1,-1))
def _():
    f=at('found',278);return [BG('#8E5A3C','#D9B08A',2500,0,20,272.1,1100),Man([(272.4,'jury')],-330,480,760,gr=False),sheet(560,-30,520,640,275.2,-.03,lines_=7,title=('VERDICT',78)),Stamp('FOUND DEAD',560,130,84,f)]
@scene(280.1,sfx=[('water',280.3,.3),('birds',281.5,.12)],cam=(-50,0,1.0,60,0,1.05))
def _():
    return [BG('#A9C2CE','#E1E9E4',2600,0,60,280.0,1000),water(60,520,280.1),Float('swan',420,240,430,280.5,-34,3,sink=.10),MG(Text('quiet',-420,-260,130,F(at('quiet',281)),col=(.55,.42,.30)))]
@scene(284.6,sfx=[('bellfar',285,.35),('steps',286.5,.3),('boom',at('Jack',288),.4)],cam=(30,0,1.0,-30,0,1.10))
def _():
    return [BG('#6E1D22','#B44A3E',2450,0,0,284.5,1100),Ground(445,284.6,(.24,.24,.34),h=240,kind='stone'),*lamp(-430,450,930,284.8,g=.6),Man([(at('Jack',288)-.3,'ripst')],120,490,900,kind='sil'),Tag('AUGUST 1888',-560,-400,460,at('August',286),'gold'),MG(Text('jack the ripper',520,-250,66,F(at('Jack',288)),col=(.88,.95,.98),edge=(.1,.08,.09)))]
# ================================================================ autumn of terror
@scene(290.2,sfx=[('bellfar',291,.3)],cam=(0,0,1.0,0,10,1.06))
def _():
    f=at('five',294);I=[BG('#201C26','#4C4450',2550,0,0,290.1,1100,rough=.45)]
    for i,(x,d) in enumerate(((-720,'31 AUG'),(-360,'8 SEPT'),(0,'30 SEPT'),(360,'30 SEPT'),(720,'9 NOV'))): I+=candle1(x,330,460,290.4+.12*i,f+.15+.62*i)+[MG(Text(d,x,410,60,F(f+.2+.62*i),col=(.82,.92,.96),edge=(.1,.08,.09)))]
    return I
@scene(298.8,sfx=[('page',299.2,.35),('page',300.6,.3),('page',302.2,.3),('clang',299.8,.12),('clang',301.6,.12)],cam=(-40,0,1.0,50,0,1.07))
def _():
    def fly(cx,t):
        r=rng('pf')
        for i in range(16):
            u=((t-299.4)*.42-i/16)
            if u<0: continue
            u%=1;q=r.uniform(-1,1);cx.save();cx.translate(60+900*u,40+q*160*u-560*u*(1-u)*(1+.4*q)+160*u*u);cx.scale(1,.55+.45*math.sin(t*4+i));paper_(cx,0,0,u*4+i,.55+.55*u);cx.restore()
    return [BG('#D49A4A','#EECB8C',2500,0,0,298.7,1080),Ground(440,298.8,(.42,.60,.76),h=230),P('press',-420,480,880,299.0,live=0),Cx(fly,299.4),MG(Text('horror!',420,-380,140,F(at('frenzy',302)),col=RED))]
@scene(304.3,sfx=[('quill',304.7,.3),('quill',305.8,.3)],cam=(0,0,1.0,30,10,1.08))
def _():
    j=at('Jack',306);return [BG('#7D2A2A','#C77A68',2300,0,0,304.2,1080),sheet(-120,0,820,900,304.4,-.04,(.96,.92,.80)),MG(Script(-130,-280,640,6,82,F(304.7),F(306.3),col=(.12,.10,.62),amp=17),Text('Jack the Ripper',-120,290,82,F(j),col=(.12,.09,.70),edge=None,fnt='permanent-marker',rot=-.05)),P('inkpot',640,400,430,304.7,live=0)]
@scene(307.5,sfx=[('murmur',307.6,.28),('gasp',308.6,.18)],cam=(-60,20,1.0,60,10,1.06))
def _(): return [BG('#7D8F9C','#C8D1D2',2500,0,-20,307.4,1080),MG(Glow(0,-150,420,F(307.7),(.35,.80,1.),.35)),P('crowdback',0,560,1750,307.7,live=1,free=True)]
@scene(310.0,sfx=[('march',310.3,.35),('march',312.2,.4)],cam=(0,0,1.0,0,0,1.03))
def _():
    a,b=at('doubled',311),at('doubled',312.6);I=[BG('#5C7596','#B2C2D2',2700,0,0,309.9,1100),Ground(170,310.0,(.60,.58,.54),h=640,w=2800,kind='stone')]
    I+=ms_row(3,-420,480,215,330,310.1,315.4,rate=.9)+ms_row(4,1000-500,440,335,410,a,315.4,-1,.9)[0:0]
    I+=[Walk('ms',980+i*300,345+(i%2)*8,410,a,315.4,dir=-1,ph=i*.3,rate=.95) for i in range(4)]+[Walk('ms',-1000-i*250,495+(i%2)*8,520,b-.5,315.6,ph=i*.27,rate=1.05) for i in range(6)]
    return I+[MG(Text('x2',-330,-330,190,F(a),col=RED),Text('x4',330,-330,240,F(b),col=RED))]
@scene(314.4,sfx=[('murmur',314.8,.18)],cam=(-30,0,1.0,60,0,1.04))
def _(): return [BG('#C28A5A','#E9C79C',2450,0,0,314.3,1080),Ground(445,314.4,(.48,.62,.76),h=230,kind='stone'),Man([(314.6,'watchers')],-300,480,800),P('signpost',560,480,-760,315.0,live=0,free=True),MG(Text('EAST',650,-165,66,F(at('east',316)),col=RED))]
@scene(319.6,sfx=[('steps',319.8,.3),('steps',322.4,.3),('heart',323,.25)],cam=(60,0,1.0,-70,0,1.06))
def _(): return [BG('#39434F','#87939B',2550,0,0,319.5,1100),Ground(440,319.6,(.46,.46,.46),h=250,kind='stone'),P('housetop',300,440,1500,319.8,live=0),Walk('mw',860,485,740,319.6,326,dir=-1,rate=.72),MG(Text('west',-620,-350,130,F(at('west',323)),col=RED),Stroke([(-520,-230),(-760,-230)],F(at('west',323)),8,14,head=True))]
@scene(325.2,sfx=[('water',325.4,.3),('birds',326.5,.18),('water',330,.25)],cam=(-50,0,1.0,60,10,1.08))
def _():
    p=at('arm',329);return [BG('#A48F6E','#DCCDAA',2600,0,40,325.1,1080),water(20,190,325.2),Ground(200,325.2,(.33,.42,.52),h=520,w=2700),Man([(325.6,'mudlark')],-330,430,690),P('parcel',380,500,520,p-.3,live=0),Tag('11 SEPTEMBER 1888',-480,-400,620,326.0,'red'),Tag('PIMLICO',540,-330,400,at('Pimlico',333),'blue'),MG(*Ring(380,400,330,150,F(p+.7))),Birds(326,334,7,-250,-1,20,WHITE,ink=(.25,.22,.2))]
@scene(335.6,sfx=[('murmur',336,.15)],cam=(0,0,1.0,30,0,1.06))
def _(): return [BG('#C8A24A','#EDD794',2300,0,0,335.5,1080),Ground(445,335.6,(.44,.62,.74),h=230),Man([(335.8,'editor')],-260,480,840),MG(Text('a sick joke?',440,-160,120,F(at('sick',337)),col=RED))]
@scene(339.6,sfx=[('murmur',340,.18),('knock',342,.15),('knock',343.4,.15)],cam=(-30,0,1.0,30,0,1.07))
def _(): return [BG('#6F9A86','#C4DAC4',2400,0,0,339.5,1080),Ground(445,339.6,(.56,.64,.62),h=230,kind='stone'),Man([(339.8,'students')],0,485,860),MG(Text('medical students',0,-440,84,F(340.0),col=INKC))]
@scene(346.0,sfx=[('page',346.3,.3),('steps',347.5,.3),('steps',350,.25),('creak',349.5,.15)],cam=(-40,0,1.0,60,0,1.10),go=(1,1))
def _():
    w=Walk('lg',-760,480,640,346.4,354.2,rate=.72);return [BG('#4B5560','#9BA5A6',2500,0,0,345.9,1100),Ground(430,346.0,(.44,.46,.48),h=260,kind='stone'),P('vaultdoor',560,470,820,346.2,live=0),w,MG(Text('3 weeks later',-480,-380,100,F(346.5),col=INKC)),Follow_(w,125,-150)]
def Follow_(w,dx,dy,r=260):
    from film2 import Follow
    return Follow(w,dx,dy,r)
# ================================================================ the Whitehall Mystery
@scene(352.9,sfx=[('page',353.2,.35),('boom',at('Whitehall',356),.3)],cam=(0,20,1.0,0,-20,1.16))
def _():
    w=at('Whitehall',356);return [BG('#5B4A3C','#A08C70',2400,0,0,352.8,1080),sheet(0,60,1000,900,353.1,-.025,(.95,.91,.80),lines_=0),MG(Text('THE LONDON NEWS',0,-320,62,F(353.4),col=INKC,edge=None),Stroke([(-430,-270),(430,-280)],F(353.4),6,6,INKC),Text('THE WHITEHALL',0,-180,112,F(w),col=INKC,edge=None),Text('MYSTERY',0,-40,150,F(w+.35),col=RED,edge=None)),P('archway',0,430,560,w+.5,live=0)]
@scene(358.8,sfx=[('steps',359,.2)],cam=(-30,0,1.0,50,0,1.07))
def _(): return [BG('#5F8296','#BBD0D4',2350,0,0,358.7,1080),Ground(445,358.8,(.58,.62,.62),h=230,kind='stone'),Man([(359.0,'bond'),(362.8,'bond_b')],-260,480,880),Tag('DR THOMAS BOND',420,-220,640,359.6,'gold'),MG(Text('police surgeon',420,-80,80,F(at('surgeon',361)),col=INKC))]
@scene(367.1,sfx=[('snap',at('found',369)+.1,.2)],cam=(0,0,1.0,0,0,1.07))
def _():
    m=at('arm',368.4)
    def pc_(cx,t):
        e=float(sm((t-m)/.8));k=1-e
        def piece(x,col,knob):
            cx.save();cx.translate(x,20);cx.move_to(-230,-220);cx.line_to(230,-220)
            if knob: cx.line_to(230,-60);cx.curve_to(330,-120,350,60,230,50)
            cx.line_to(230,220);cx.line_to(-230,220)
            if not knob: cx.line_to(-230,50);cx.curve_to(-110,60,-130,-120,-230,-60)
            cx.close_path();cx.set_source_rgb(*col);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(9);cx.set_line_join(1);cx.stroke();cx.restore()
        piece(235+420*k,(.72,.80,.70),False);piece(-230-420*k,(.86,.76,.58),True)
    T_=[Text('torso',-240,-40,92,F(m+.9),col=INKC,edge=None),Text('whitehall',-240,80,56,F(m+1.1),col=RED,edge=None),Text('arm',270,-40,92,F(m+1.2),col=INKC,edge=None),Text('pimlico',270,80,56,F(m+1.4),col=RED,edge=None)]
    return [BG('#B98F9C','#E3CACD',2400,0,0,367.0,1000),Cx(pc_,367.4),MG(*T_,tick(0,-350,90,at('Pimlico',370)+.4))]
@scene(371.7,sfx=[('quill',372.4,.2),('quill',374,.2),('quill',375.8,.2)],cam=(0,0,1.0,20,0,1.06))
def _():
    a=at('nourished',372);b=at('young',373);c_=at('mid',375);return [BG('#9FA878','#DADDB4',2400,0,0,371.6,1080),P('notebook',0,460,1450,371.9,live=0,free=True),MG(Text('a young woman',-370,-120,64,F(b),col=INKC,edge=None),Text('well nourished',-370,0,64,F(a),col=INKC,edge=None),Text('about 25',-370,120,72,F(c_),col=RED,edge=None)),Man([(at('woman',374),'maidlamp')],350,330,560,kind='sil',gr=False)]
@scene(378.0,sfx=[('tick',378.4+.5*i,.18) for i in range(16)],cam=(-20,0,1.0,30,0,1.07))
def _():
    def hands(cx,t):
        u=t-378.6;cx.translate(-430,-50)
        for l,w,a in((105,13,u*.9),(155,8,u*7)): cx.move_to(-math.sin(a)*22,math.cos(a)*22);cx.line_to(math.sin(a)*l,-math.cos(a)*l);cx.set_source_rgb(*INK);cx.set_line_width(w);cx.set_line_cap(1);cx.stroke()
        cx.arc(0,0,13,0,7);cx.fill()
    s=at('skilfully',383);return [BG('#3F4F5C','#92A0A4',2450,0,0,377.9,1080),P('clock',-430,205,520,378.2,live=0,free=True),Cx(hands,378.9),P('toolroll',400,330,860,s-.6,live=0),MG(Text('somewhere else',400,-330,84,F(at('somewhere',379)),col=INKC),Text('cold patience',-430,380,84,F(at('cold',384)),col=RED))]
@scene(386.8,sfx=[('steps',389.6,.25),('wind',387,.25),('steps',392,.25)],cam=(-40,0,1.0,50,0,1.06))
def _(): return [BG('#26364C','#6B8096',2550,0,0,386.7,1100),Ground(420,386.8,(.36,.40,.44),h=280),P('fence',0,425,1800,387.0,live=0,free=True,dur=.9),Man([(389.4,'guard')],-560,480,640),Walk('ms',900,480,600,389.2,394.4,dir=-1,rate=.7),MG(Glow(-560,170,190,F(390.2),(.30,.78,1.),.45),Text('guarded at night',0,-400,96,F(at('guarded',391)),col=INKC))]
@scene(393.5,sfx=[('steps',395,.2),('steps',398,.2),('boom',402.5,.25)],cam=(-120,-40,1.0,130,50,1.14))
def _():
    a=at('carry',394);return [BG('#A98B5E','#DCC79C',2600,0,40,393.4,1120),P('section',0,520,1560,393.7,live=0,free=True,dur=.9),MG(Stroke([(-700,-300),(-520,-290),(-330,-140),(-80,40),(120,190),(420,300)],F(a),int((at('leave',401)-a)*24),14,RED,dash=30,head=True),Text('how?',480,-330,170,F(at('How',393)),col=RED)),*[MG(Text('?',x,y,110,F(t),col=RED)) for x,y,t in((-560,-400,at('guards',397)),(-60,-120,at('dark',398)),(470,150,at('noticing',403)))]]
@scene(404.3,sfx=[('drum',404.6,.18),('drum',406.5,.18)],cam=(0,0,1.0,0,0,1.08))
def _(): return [BG('#C0883F','#E8C184',2400,0,0,404.2,1080),Ground(445,404.3,(.42,.58,.74),h=230),Man([(404.5,'workers3')],0,485,860),MG(Text('?',0,-440,150,F(at('work',406)),col=RED))]
@scene(407.6,sfx=[('steps',408,.2),('swish',411,.15),('door',412.5,.18)],cam=(-30,0,1.0,50,0,1.08))
def _(): return [BG('#872A2E','#CC7868',2400,0,0,407.5,1080),Ground(445,407.6,(.38,.40,.52),h=230,kind='stone'),P('gate',470,470,720,407.8,live=0),Man([(408.0,'tiphat'),(at('right',411)+.6,'tiphat_b')],-320,485,820),MG(Text('a message?',-300,-420,110,F(at('message',409)),col=INKC))]
# ================================================================ a reporter and his dog
@scene(414.9,sfx=[('page',415.2,.25),('quill',416.4,.2)],cam=(0,0,1.0,30,0,1.06),go=(1,-1))
def _(): return [BG('#7FA0B4','#CBDCE0',2400,0,0,414.8,1080),Ground(445,414.9,(.58,.62,.64),h=230,kind='stone'),Man([(415.1,'reporters')],0,485,840)]
@scene(418.8,sfx=[('ping',at('idea',421),.18)],cam=(-20,0,1.0,30,0,1.07))
def _(): return [BG('#DDB34C','#F3E0A0',2300,0,0,418.7,1080),Ground(445,418.8,(.46,.66,.78),h=230),Man([(419.0,'waring'),(421.9,'waring_b')],-240,485,860),Tag('JASPER WARING',430,-210,580,at('Jasper',419),'gold'),MG(Text('!',430,60,260,F(at('idea',421)),col=RED))]
@scene(422.9,sfx=[('stamp',at('permission',425),.35)],cam=(0,0,1.0,20,0,1.06))
def _(): return [BG('#6F8A5E','#C0CEA4',2350,0,0,422.8,1080),Leaf([('OCTOBER','17')],-470,-20,430,(423.1,)),sheet(400,10,560,680,424.6,.03,lines_=8,title=('POLICE',76)),Stamp('PERMITTED',400,120,82,at('permission',425)+.2)]
@scene(428.3,sfx=[('steps',428.6,.25),('bark',430.3,.16),('steps',431.6,.2)],cam=(-60,0,1.0,70,0,1.06))
def _(): return [BG('#C98F5C','#EDCDA0',2500,0,0,428.2,1080),Ground(445,428.3,(.46,.60,.74),h=230,kind='stone'),Man([(428.5,'waringdog')],-200,485,820,path=lambda t:(62*max(0,t-429.6),0)),Tag('SPITSBERGEN TERRIER',420,-380,760,at('Spitsbergen',428),'gold'),Birds(429,435,6,-230,-1,15,CROW)]
@scene(433.2,sfx=[('bark',433.7,.14),('paw',435,.2)],cam=(20,0,1.0,-20,0,1.12))
def _():
    def sn(cx,t):
        for i in range(3):
            u=((t-434)*.8+i/3)%1;cx.set_source_rgba(.25,.35,.30,.55*(1-u));cx.set_line_width(7);cx.set_line_cap(1);x=320+190*u;cx.move_to(x,-60);cx.curve_to(x+35,-100,x+35,-20,x+70,-60);cx.stroke()
    return [BG('#86A7A0','#CFE0D4',2200,0,0,433.1,1080),Ground(445,433.2,(.52,.60,.60),h=230,kind='stone'),Man([(433.4,'dogsit')],-60,480,800),Cx(sn,434.0)]
@scene(437.6,sfx=[('dig',438.2,.35),('dig',440.4,.35),('bark',442.2,.12)],cam=(-20,0,1.0,30,0,1.08),go=(1,1))
def _():
    n=int((443-438.4)/.34);return [BG('#4F4238','#A08B72',2450,0,0,437.5,1100),Ground(430,437.6,(.24,.32,.42),h=280),Man([(437.8,'dogdig')],-160,480,560),show.Earth(20,455,438.4,443.2,8,-17,-15,9,4.5,(5,14),1.05,floor=480),P('mound',470,480,620,438.0,live=0)]
@scene(443.2,sfx=[('heart',443.8,.3),('boom',at('leg',445),.3)],cam=(0,0,1.0,20,10,1.10))
def _(): return [BG('#1F1D22','#51474A',2400,0,0,443.1,1100,rough=.45),Ground(420,443.2,(.18,.24,.32),h=290),P('mound',60,480,1050,443.4,live=0),cone(-880,-330,-220,440,430,400,443.8),MG(*Ring(200,240,220,150,F(at('leg',445)+.2)),Text('the same victim',300,-330,92,F(at('same',449)),col=(.88,.95,.98),edge=(.1,.08,.09)))]
@scene(450.9,sfx=[('steps',451.2,.18)],cam=(0,0,1.0,20,0,1.06))
def _(): return [BG('#8196AE','#CBD6E0',2300,0,0,450.8,1080),Ground(445,450.9,(.60,.60,.58),h=230,kind='stone'),Man([(451.1,'pcembar'),(452.9,'pcembar_b')],0,485,860)]
@scene(454.0,sfx=[('bark',454.6,.14),('pop',456,.15),('stamp',457.2,.3)],cam=(0,0,1.0,20,0,1.05))
def _():
    a=at('dog',455);b=at("couldn't",457);return [BG('#E0B74E','#F4E2A4',2400,0,0,453.9,1080),Man([(454.2,'dogsit')],-440,330,560),P('helmetbox',440,320,620,454.6,live=0),MG(Text('DOG',-440,430,86,F(454.8),col=INKC),Text('POLICE',440,430,86,F(455.2),col=INKC),Text('1',-440,-380,240,F(a),col=RED),Text('0',440,-380,240,F(b),col=RED),Text(':',0,-380,200,F(a),col=INKC))]
@scene(458.4,sfx=[('dig',459,.25),('fire',459,.12),('dig',462,.25)],cam=(-70,0,1.0,70,10,1.12))
def _():
    w=Walk('lg',-980,440,520,458.4,465,rate=.6);return [Full('digcellar',458.4),w,Follow_(w,100,-125,230)]
@scene(464.3,sfx=[('stamp',at('Nothing',464)+.2,.25),('stamp',at('never',468),.25),('stamp',at('never',470),.25)],cam=(0,0,1.0,0,0,1.05))
def _():
    a,b=at('head',467),at('name',469.3);return [BG('#8C8478','#CBC5B6',2400,0,0,464.2,1080),P('bonnet',-460,250,560,464.6,live=0),P('frame',440,300,-560,465.4,live=0,free=True),MG(Text('head',-460,-270,86,F(a),col=INKC),Text('never found',-460,390,86,F(at('never',468)),col=RED),Text('name',440,-370,86,F(b),col=INKC),Text('never known',440,390,86,F(at('never',470)),col=RED))]
@scene(471.8,sfx=[('murmur',472.2,.15),('knock',at('verdict',477),.35),('knock',at('verdict',477)+.5,.3)],cam=(-20,0,1.0,30,0,1.06))
def _():
    v=at('verdict',477);return [BG('#6B4A6E','#B79CB6',2400,0,0,471.7,1080),Man([(472.0,'coroner'),(v,'coroner_b'),(v+.3,'coroner'),(v+.5,'coroner_b')],-330,490,900,gr=False),sheet(520,0,520,640,474.6,.03,lines_=8,title=('INQUEST',78)),Stamp('FOUND DEAD',520,130,84,at('Found',478),.10)]
@scene(480.2,sfx=[('cheer',at('opens',485),.16),('snap',at('opens',485)+.1,.2)],cam=(0,0,1.0,20,0,1.07))
def _():
    o=at('opens',485);return [BG('#B8902F','#EBCF85',2400,0,0,480.1,1080),Ground(445,480.2,(.44,.62,.74),h=230,kind='stone'),P('gate',0,440,900,483.6,live=0),Man([(480.5,'ribbon')],0,490,760)]
@scene(487.4,sfx=[('rumble',488,.2),('boom',at('unsolved',491),.35)],cam=(0,-60,1.0,0,60,1.06))
def _():
    u=at('unsolved',491);return [BG('#A8BCC2','#DCE4DF',2500,0,-160,487.3,900),Ground(120,487.4,(.40,.54,.66),h=560,w=2500),P('yard',0,130,760,487.6,live=0,dur=.7),MG(Text('?',0,320,420,F(u),col=RED),Text('unsolved',-520,320,92,F(u),col=INKC),Text('murder',520,320,92,F(at('murder',492)),col=INKC)),Birds(488,494,7,-420,1,17,CROW)]
