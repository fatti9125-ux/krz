"""Thames Torso Killer, 8:14 - 15:53, and the layout of the complete film (scenes of film2 + film3 + film4 in order)."""
from kit2 import *
import film3
from film3 import W_,ms_row,Follow_,wline
TEND=953.3
DARK=(.14,.12,.14);PAL_=(.88,.95,.98);DK=(.10,.08,.09)
def nightT(*a,**k): return Text(*a,col=PAL_,edge=DK,**k)
# ================================================================ is it the Ripper?
@scene(493.9,sfx=[('murmur',494.3,.25),('knock',496.9,.2),('murmur',498.5,.2)],cam=(-30,0,1.0,30,0,1.07),go=(0,1))
def _(): return [BG('#A8682F','#E0B077',2450,0,0,493.8,1080),Man([(494.1,'pub'),(at('question',497),'pub_b'),(499.6,'pub')],0,500,1000,gr=False),MG(Text('is this the ripper?',0,-430,104,F(at('ripper',495)),col=RED))]
@scene(501.7,sfx=[('quill',502.2,.22),('quill',505,.22),('page',507.4,.2),('quill',509,.2)],cam=(0,0,1.0,40,0,1.08))
def _(): return [BG('#4F6E62','#A9BFAE',2350,0,0,501.6,1080),Man([(502.0,'bonddesk')],-120,500,940,gr=False),Tag('DR THOMAS BOND',480,-380,620,at('Thomas',505),'gold')]
@scene(512.2,sfx=[('page',512.6,.25),('thud',513.4,.2),('page',516,.2)],cam=(0,0,1.0,-30,0,1.06),go=(1,1))
def _(): return [BG('#5D3F55','#B090A4',2300,0,0,512.1,1080),Ground(440,512.2,(.42,.46,.56),h=230),P('files',-330,480,-820,512.5,live=0,free=True),Tag('NOVEMBER 1888',420,-330,580,at('November',516),'red'),MG(Text('all the murders',420,-60,96,F(at('murders',521.9)),col=INKC),Text('of whitechapel',420,60,96,F(at('murders',521.9)+.25),col=INKC))]
@scene(522.9,sfx=[('quill',at('detailed',525),.2),('pop',at('first',527.6),.18)],cam=(0,0,1.0,20,0,1.05))
def _():
    a=at('detailed',525);b=at('first',527.6)
    L=[('strong',-560,-190,-215,-110),('cool',560,-190,215,-150),('daring',-590,140,-230,120),('a loner',590,140,240,120)]
    return [BG('#C6A04E','#EBD79C',2400,0,0,522.8,1080),Man([(523.2,'ripst')],0,500,820,kind='sil',gr=False),MG(*[Text(s,x,y,88,F(a-1.+.5*i),col=RED) for i,(s,x,y,_,_) in enumerate(L)],*[Stroke([(x*.70,y),(u,v)],F(a-.9+.5*i),7,8,INKC,curve=False) for i,(s,x,y,u,v) in enumerate(L)],Text('the first criminal profiler',0,-425,88,F(b),col=INKC))]
@scene(534.2,sfx=[('steps',534.8,.3),('runcrowd',537,.12),('wind',540,.2)],cam=(-70,0,1.0,70,0,1.08))
def _():
    t0=534.4;return [BG('#22304A','#667A98',2600,0,0,534.1,1100),Ground(430,534.2,(.42,.42,.42),h=280,kind='stone'),P('housetop',-200,435,1500,534.3,live=0),*lamp(640,440,860,534.4,g=.6),Man([(534.7,'riprun')],-600,490,700,path=lambda t:(max(0,t-535.7)*200,-9*abs(math.sin(t*7)))),MG(nightT('fast',-560,-400,110,F(at('fast',538))),nightT('in the open',300,-400,110,F(at('open',536.8))))]
@scene(541.7,sfx=[('heart',542,.25)],cam=(0,0,1.0,0,0,1.08))
def _(): return [BG('#31405A','#7C8FA8',2200,0,0,541.6,1000),P('cobble',0,330,1100,541.8,live=0),MG(*chalk(0,150,541.9))]
def chalk(x,y,t):
    q=[(-250,30),(-190,-20),(-120,-10),(-60,-40),(60,-46),(120,-84),(190,-60),(150,-20),(240,10),(330,-6),(340,26),(230,44),(120,40),(200,80),(170,104),(60,60),(-90,54),(-190,60),(-250,30)]
    return [Stroke([(x+a,y+b*.9) for a,b in q],F(t),16,9,(.94,.96,.97))]
@scene(544.2,sfx=[('page',544.5,.25),('swish',at('no',546.4),.25)],cam=(0,0,1.0,20,0,1.07))
def _():
    n_=at('no',546.4);return [BG('#6E8F86','#C2D4C6',2300,0,0,544.1,1080),P('anatomy',-300,480,-900,544.4,live=0,free=True),MG(Cross(-300,20,300,F(n_),15,RED),Text('no real skill',400,-40,120,F(n_+.3),col=INKC))]
@scene(549.4,sfx=[('cart',550.2,.18),('steps',551,.25),('cart',553.4,.15)],cam=(-40,0,1.0,80,0,1.06))
def _(): return [BG('#4C444C','#9A8D90',2550,0,0,549.3,1100),Ground(435,549.4,(.40,.42,.46),h=260,kind='stone'),P('fence',300,430,1300,549.5,live=0),Man([(549.8,'handcart')],-460,490,700,path=lambda t:(max(0,t-551)*88,0)),MG(Text('takes them away',300,-390,104,F(at('takes',552)),col=RED))]
@scene(554.2,sfx=[('creak',554.6,.2),('tick',556,.15),('tick',557,.15),('tick',558,.15)],cam=(0,0,1.0,0,-10,1.10))
def _():
    b=at('days',558);return [BG('#1B1A20','#463F47',2450,0,0,554.1,1100,rough=.45),Ground(430,554.2,(.20,.22,.26),h=280,kind='stone'),P('vaultgate',-380,480,-840,554.4,live=0,free=True),*candle1(120,440,380,554.8),Leaf([('DAY','1'),('DAY','2'),('DAY','3'),('DAY','4')],600,-10,300,(556.0,b-.4,b,b+.4)),MG(nightT('somewhere private',220,-410,96,F(at('private',556.4))))]
@scene(559.6,sfx=[('tick',560+.8*i,.14) for i in range(6)]+[('tear',at('apart',560.6),.12)],cam=(0,0,1.0,0,0,1.05))
def _():
    a=at('apart',560.6)
    def spl(cx,t):
        u=float(sm((t-a)/2.6))
        for i,(x,y,w,h) in enumerate(((-130,-190,120,120),(-5,-190,120,120),(120,-190,120,120),(-130,-65,120,120),(-5,-65,120,120),(120,-65,120,120),(-130,60,120,120),(-5,60,120,120),(120,60,120,120),(-130,185,120,120),(-5,185,120,120),(120,185,120,120))):
            dx,dy=(x+5)*u*2.6,(y)*u*.75;cx.save();cx.translate(x+dx,y+dy);cx.rotate(((i*7)%5-2)*.09*u);cx.rectangle(-w/2,-h/2,w,h);cx.set_source_rgb(.42,.30,.42);cx.fill_preserve();cx.set_source_rgb(*INK);cx.set_line_width(6);cx.stroke();cx.restore()
    return [BG('#B9A98C','#E2D8BE',2400,0,0,559.5,1080),Cx(spl,559.8),MG(Text('slowly',-660,-370,100,F(at('slowly',561)),col=INKC),Text('carefully',620,-370,100,F(at('carefully',562)),col=INKC))]
@scene(563.2,sfx=[('water',563.6,.25)]+[('pop',564.4+.42*i,.12) for i in range(6)],cam=(-180,20,.95,20,0,.88),go=(1,-1))
def _():
    P_=[(-840,220),(-560,120),(-430,60),(-260,-130),(-90,40),(160,230)]
    return [Map(563.2),*[Pin(p,564.2+.42*i) for i,p in enumerate(P_)],MG(Text('scattered',330,-340,130,F(at('scatters',564)),col=RED))]
@scene(568.8,sfx=[('heart',569.2,.3),('heart',573.4,.25)],cam=(-50,0,1.0,50,0,1.06))
def _(): return [BG('#7A5A6B','#C4A7B2',2500,0,0,568.7,1080),*[P('fl4a' if i%2==0 else 'fl4b',-690+460*i,190,400,569.0+.3*i,live=0,flip=i>1) for i in range(4)],MG(Text('heads never found',0,360,120,F(at('heads',574.6)),col=RED))]
@scene(576.8,sfx=[('steps',577.6,.25),('boom',577,.3),('steps',580.4,.25)],cam=(0,0,1.0,0,0,1.06))
def _(): return [BG('#7E2126','#B4544A',1330,-560,0,576.7,1080),BG('#2B4A55','#6F939A',1330,560,0,576.9,1080),Ground(445,576.8,(.34,.34,.40),h=230,kind='stone'),Man([(577.0,'ripst')],-520,490,820,kind='sil'),Walk('mw',150,490,790,577.2,584.4,rate=.52),MG(Stroke([(0,-520),(-30,-200),(24,120),(0,520)],F(577.0),10,14,INKC),Text('two killers',0,-425,120,F(at('Two',576.8)),col=PAL_,edge=DK))]
@scene(583.8,sfx=[('birds',585,.2),('birds',589,.2)],cam=(-60,10,1.0,60,-10,1.10))
def _(): return [Full('dawnst',583.8),Birds(585,593,8,-300,1,18,DARK,spread=(600,120)),MG(Text('silence',0,-330,120,F(at('stop',592)),col=PAL_,edge=DK))]
@scene(593.2,sfx=[('birds',593.4,.2)],cam=(-30,0,1.0,60,0,1.05))
def _(): return [BG('#E2B65A','#F6E3A8',2450,0,0,593.1,1080),Ground(440,593.2,(.50,.66,.78),h=240,kind='stone'),Man([(593.4,'hoopkids')],-160,490,640,path=lambda t:(120*max(0,t-594.),-10*abs(math.sin(t*8))),gr=False)]
@scene(596.1,sfx=[('steps',596.4,.35),('heart',597.4,.3)],cam=(-60,0,1.0,60,0,1.10))
def _(): return [BG('#1E2733','#5C6C7A',2550,0,0,596.0,1100),Ground(440,596.1,(.36,.38,.40),h=250,kind='stone'),P('wallend',620,450,-880,596.2,live=0,free=True),Walk('mw',-520,490,860,596.2,600.4,rate=.75),MG(nightT('does not stop',60,-420,120,F(at('stop',598))))]
# ================================================================ Elizabeth Jackson
@scene(599.4,sfx=[('water',599.8,.3),('water',604,.3),('hammer',606,.08)],cam=(-50,0,1.0,60,0,1.07))
def _(): return [BG('#8FAFB8','#D3E0DA',2600,0,40,599.3,1080),P('towerbr',220,300,1250,599.6,live=0),water(230,540,599.7,(.28,.40,.44)),Float('parcel',-440,380,330,at('torso',603),16),Tag('4 JUNE 1889',-560,-400,440,at('June',601),'red'),Tag('HORSELYDOWN',-520,-270,520,at('Horsley',605.8),'blue'),Birds(600,608.5,8,-330,1,18,WHITE,ink=(.25,.22,.2))]
@scene(608.8,sfx=[('water',609.2,.25)],cam=(180,0,1.10,-190,20,1.14))
def _():
    e,b=at('east',614.8),at('Battersea',615.9);return [Map(608.8),Pin('horsley',609.4,'HORSELYDOWN',120,150,50),MG(along('limehouse','battersea',611.6,4.2,14)),Pin('limehouse',e,'EAST END',30,-150,56),Pin('battersea',b,'BATTERSEA',-40,160,56)]
@scene(617.8,sfx=[('whoosh',at('thrown',619)+.5,.2),('thud',at('garden',621),.15)],cam=(-40,0,1.0,60,0,1.06))
def _():
    t0=at('thrown',619)+.35
    def fly(cx,t):
        u=(t-t0)/1.0
        if 0<=u<=1.02: blit(cx,'parcel',.5,.5,150,(-330+690*u,-30-1150*u*(1-u)+40*u),4*u)
    return [BG('#7B9A6C','#CBD9B0',2550,0,0,617.7,1080),Ground(440,617.8,(.46,.60,.62),h=250),P('garden',330,455,1180,618.0,live=0),Man([(618.4,'throwman')],-600,490,740,kind='sil'),Cx(fly,t0),Tag('CHELSEA',-560,-400,400,at('Chelsea',624.4),'blue')]
@scene(624.9,sfx=[('page',626.6,.25),('quill',628.4,.2),('fire',630,.1)],cam=(-20,0,1.0,30,0,1.08))
def _():
    f=at('Frankenstein',631);return [BG('#3F5A4C','#93AD98',2350,0,0,624.8,1080),Man([(625.2,'mary')],-370,540,920,gr=False),P('frankbook',420,440,-760,at('author',630)-.4,live=0,free=True),Tag('MARY SHELLEY',-370,430,560,at('Mary',629),'gold'),MG(Text('FRANKEN',420,-100,58,F(f),col=(.45,.80,.95),edge=None),Text('STEIN',420,-30,58,F(f+.1),col=(.45,.80,.95),edge=None))]
@scene(632.5,sfx=[('pop',633.4,.15),('quill',at('name',637.8),.25)],cam=(0,0,1.0,0,0,1.06))
def _():
    n_=at('name',637.8);I=[BG('#CFA94F','#F0DDA2',2400,0,0,632.4,1080)]
    for i,x in enumerate((-660,-220,220,660)): I.append(sheet(x,-10,360,480,632.8+.2*i,(-.04,.02,-.02,.03)[i]));I.append(MG(Text('?',x,0,250,F(633.2+.2*i),col=(.45,.42,.42),edge=None,off=F(n_) if i==3 else None)))
    return I+[Pic('bonnet',660,60,250,n_+.1,live=0),MG(Text('a name',660,150,72,F(n_+.4),col=RED,edge=None),*Ring(660,0,225,280,F(n_+.6)))]
@scene(639.9,sfx=[('tear',640.3,.15),('page',at('scar',642.8),.2)],cam=(-30,0,1.0,40,0,1.06))
def _():
    a,b,c_=at('scrap',640.2),at('scar',642.8),at('detail',647);return [BG('#8D9DB4','#D0D8E2',2450,0,0,639.8,1080),P('scrap',-620,250,500,a,live=0),P('wrist',10,250,700,b-.4,live=0),MG(*Ring(100,70,110,75,F(b+.5)),Text('clothing',-620,380,80,F(a+.2),col=INKC),Text('a scar',10,380,80,F(b+.1),col=INKC),Text('?',640,60,340,F(c_),col=RED),Text('one detail',640,380,80,F(c_+.1),col=INKC))]
@scene(649.4,sfx=[('creak',650.2,.12),('heart',651.4,.25)],cam=(0,0,1.0,0,-10,1.12))
def _(): return [BG('#88A3B6','#D6E1E6',2200,0,0,649.3,1080),Ground(440,649.4,(.58,.66,.70),h=230),P('cradle',0,480,820,649.8,live=0),MG(Text('8 months pregnant',0,-390,120,F(at('8',652)),col=INKC))]
@scene(654.4,sfx=[('steps',655,.12),('wind',659.6,.2)],cam=(-30,0,1.0,40,0,1.09))
def _(): return [BG('#C9A46A','#EED9AE',2350,0,0,654.3,1080),Ground(445,654.4,(.50,.64,.74),h=230,kind='stone'),Man([(654.7,'elizabeth')],-260,490,900),Tag('ELIZABETH JACKSON',430,-250,740,at('Elizabeth',655.6),'gold'),MG(Text('24 years old',430,-90,84,F(at('24',658)),col=INKC),Text('homeless',430,20,84,F(at('homeless',659.4)),col=INKC),Text('chelsea',430,130,84,F(at('Chelsea',662)),col=INKC))]
@scene(663.0,sfx=[('flame',at('only',664),.25)],cam=(0,0,1.0,0,0,1.08))
def _():
    o=at('only',664);I=[BG('#1B1B26','#474A60',2500,0,0,662.9,1100,rough=.45)]
    for i,x in enumerate((-690,-230,230,690)):
        I.append(Pic('wax',x,400,-560,663.1+.08*i,dur=.4,live=0,quiet=True,free=True))
        if i==2: I+=[MG(Flame(x,400-560*.985+4,135,F(o)),Glow(x,-150,360,F(o),(.30,.72,1.),.5))]
    return I+[MG(nightT('the only one identified',0,-430,92,F(at('identified',667.8))))]
@scene(669.6,sfx=[('page',670.2,.2),('quill',673,.18),('page',677,.18)],cam=(0,0,1.0,30,0,1.08))
def _(): return [BG('#5C7D93','#B7CDD6',2400,0,0,669.5,1080),Man([(669.9,'twodocs')],0,520,880,gr=False),Tag('CHARLES HEBBERT',560,-440,600,at('Charles',674),'gold'),Tag('THOMAS BOND',-560,-440,480,at('Bond',672.8),'gold')]
@scene(681.0,sfx=[('clang',682.4,.1),('steps',683,.12)],cam=(-30,0,1.0,40,0,1.07))
def _(): return [BG('#A8433C','#DD9C84',2350,0,0,680.9,1080),Ground(445,681.0,(.50,.56,.66),h=230,kind='stone'),Man([(681.3,'butcher'),(684.6,'butcher_b')],-280,490,880),MG(Text('a butcher?',420,-120,130,F(at('butcher',686)),col=INKC))]
@scene(687.0,sfx=[('horsewalk',687.3,.3),('cart',688,.12),('horsewalk',691.4,.25)],cam=(-30,0,1.0,60,0,1.05))
def _(): return [BG('#BC9356','#E8CF9C',2550,0,0,686.9,1080),Ground(440,687.0,(.46,.60,.72),h=250,kind='stone'),Man([(687.2,'knacker')],-160,490,700,path=lambda t:(max(0,t-688.3)*55,0)),MG(Text('or a knacker?',0,-420,120,F(at('nacker',687.4)),col=INKC)),Birds(688,694,6,-200,-1,16,CROW)]
@scene(694.2,sfx=[('steps',694.5,.25),('thud',at('nowhere',697),.3)],cam=(0,30,1.0,0,-20,1.08))
def _():
    def foot(cx,t):
        for i in range(9):
            if t<694.7+.2*i: break
            x=-620+i*62+(0);y=430-i*26+(16 if i%2 else -16);cx.save();cx.translate(x,y);cx.rotate(1.18);cx.scale(.62-.012*i,1-.02*i);cx.arc(0,-12,20,0,7);cx.fill();cx.arc(0,20,13,0,7);cx.set_source_rgba(.25,.2,.2,.8);cx.fill();cx.restore();cx.set_source_rgba(.25,.2,.2,.8)
    return [BG('#7D7F86','#C3C2C0',2350,0,0,694.1,1080),Ground(330,694.2,(.60,.62,.64),h=430,kind='stone'),P('wallend',330,440,-900,694.3,live=0,free=True),Cx(foot,694.7),MG(Text('nowhere',-400,-330,130,F(at('nowhere',697)),col=RED))]
# ================================================================ Pinchin Street
@scene(697.9,sfx=[('page',698.2,.3),('whoosh',at('full',703),.2)],cam=(0,0,1.0,0,0,1.06),go=(1,1))
def _():
    f=at('full',703)
    def circ(cx,t):
        u=float(sm((t-f+.3)/1.3))
        if u<=0: return
        cx.arc(430,20,250,-math.pi/2,-math.pi/2+2*math.pi*u);cx.set_source_rgb(.72,.18,.16);cx.set_line_width(24);cx.set_line_cap(1);cx.stroke()
    return [BG('#3E5C78','#9DB4C6',2400,0,0,697.8,1080),Leaf([('SEPTEMBER','10')],-440,20,440,(698.3,)),Cx(circ,f-.4),MG(Text('1889',430,20,170,F(at('1889',700.6)),col=INKC))]
@scene(705.0,sfx=[('steps',705.4,.35),('steps',708.4,.35),('bellfar',706,.25),('steps',711.4,.3)],cam=(-80,10,1.0,80,0,1.08))
def _():
    w=Walk('ms',-820,430,520,705.0,717.6,rate=.62);return [Full('pinchin',705.0),w,Tag('WILLIAM PENNETT',430,-330,620,at('William',709),'gold'),Tag('PINCHIN STREET',-430,-410,580,at('Pinchin',712.8),'red'),MG(Text('5:15 am',-600,-260,100,F(at('quarter',706)),col=PAL_,edge=DK))]
@scene(717.9,sfx=[('steps',718.2,.2),('heart',720.6,.35),('click',at('shines',722.6),.4)],cam=(-60,0,1.0,80,20,1.14))
def _():
    s_=at('shines',722.6);return [BG('#1D2B40','#5A7088',2550,0,0,717.8,1100),Ground(435,717.9,(.42,.42,.42),h=270,kind='stone'),P('railarch',370,455,1080,718.1,live=0),P('bundle',430,470,330,at('bundle',721)-.3,dur=.5,live=0),Man([(718.4,'pclantern')],-520,490,800),cone(-285,-95,250,470,640,330,s_,.34)]
@scene(724.6,sfx=[('gasp',725,.12),('handbell',726,.10),('handbell',728,.08)],cam=(0,0,1.0,30,0,1.07))
def _():
    a,b,c_=at('head',727.2),at('legs',728.2),at('bruises',731.4);return [BG('#34415C','#8493AC',2450,0,0,724.5,1080),Ground(445,724.6,(.46,.46,.48),h=230,kind='stone'),Man([(724.8,'pcwhistle')],-430,490,860),sheet(420,0,620,760,726.0,.02,lines_=0,title=('REPORT',76)),MG(Text('no head',420,-150,80,F(a),col=INKC,edge=None),Text('no legs',420,-30,80,F(b),col=INKC,edge=None),Text('bruises',420,90,80,F(c_),col=RED,edge=None),Text('beaten',420,210,80,F(at('beating',733.4)),col=RED,edge=None))]
@scene(736.2,sfx=[('gasp',736.5,.2),('door',737.6,.2),('runcrowd',736.6,.12)],cam=(-20,0,1.0,20,0,1.08))
def _(): return [BG('#A33A2E','#DF8E70',2350,0,0,736.1,1080),Man([(736.4,'shutwoman'),(at('Jack',738.6)+.3,'shutwoman_b')],-400,470,820,gr=False),MG(Text('jack is back!',430,-40,140,F(at('Jack',738.6)),col=INKC))]
@scene(740.7,sfx=[('steps',741,.12),('drum',744.8,.15)],cam=(-30,0,1.0,30,0,1.08))
def _():
    d=at("doesn't",750.4);return [BG('#5D7F78','#B5CABD',2350,0,0,740.6,1080),Ground(445,740.7,(.56,.62,.62),h=230,kind='stone'),Man([(741.0,'swanson'),(d,'swanson_b')],-280,490,900),Tag('CHIEF INSPECTOR',420,-300,600,at('Chief',743.8),'blue'),Tag('DONALD SWANSON',420,-170,620,at('Donald',745),'gold'),MG(Text('not the ripper',420,60,110,F(at('ripper',752)),col=RED))]
@scene(753.0,sfx=[('pop',756,.1)],cam=(-70,0,.80,60,0,.83))
def _():
    r_,c_,w_=at('Raynham',756.6),at('Chelsea',758),at('Whitehall',760);q=pl('pinchin')
    return [Map(753.0),Pin('pinchin',753.5,'PINCHIN ST',40,-150,54),Pin('rainham',r_,'RAINHAM',0,-130,54),Pin('chelsea',c_,'CHELSEA',-70,150,54),Pin('whitehall',w_,'WHITEHALL',-190,-130,54),MG(*[Stroke([(q[0],q[1]-46),((q[0]+pl(k)[0])/2,(q[1]+pl(k)[1])/2-46+20),(pl(k)[0],pl(k)[1]-46)],F(t-.35),9,6,RED) for k,t in(('rainham',r_),('chelsea',c_),('whitehall',w_))])]
@scene(761.2,sfx=[('stamp',763,.2)],cam=(0,0,1.0,20,0,1.06))
def _(): return [BG('#6F6AA0','#C1BEDA',2300,0,0,761.1,1080),Ground(445,761.2,(.62,.58,.60),h=230,kind='stone'),Man([(761.4,'monro')],-240,490,880),MG(Text('he agrees',420,-60,120,F(at('agrees',763.4)),col=INKC),tick(420,130,80,at('agrees',763.4)+.3))]
@scene(764.8,sfx=[('quill',766,.22),('quill',769,.22),('page',772,.2)],cam=(-20,0,1.0,30,0,1.07))
def _(): return [BG('#86563A','#CFA583',2350,0,0,764.7,1080),Man([(765.1,'macn')],-160,500,980,gr=False),Tag('SIR MELVILLE MACNAGHTEN',420,-420,860,at('Melville',767),'gold'),MG(Text('years later',-560,-300,90,F(765.1),col=INKC))]
@scene(773.7,sfx=[('quill',774+3.*i,.22) for i in range(6)],cam=(0,-40,1.0,0,40,1.06))
def _():
    L=[('The Rainham mystery of 1887,',774.3,INKC),('the Whitehall mystery...',at('Whitehall',778),INKC),("portions of a woman's body",at('portions',780.6),INKC),('found under New Scotland Yard',at('found',782.4),INKC),('were of a similar type',at('similar',786),RED),('to the later Thames',at('Thames',789),INKC),('and Pinchin Street crimes.',at('Pynchon',790.6),INKC)]
    return [BG('#4E4238','#988368',2500,0,0,773.6,1100),sheet(0,10,1240,960,773.8,-.012,(.96,.92,.80)),MG(*[Text(s,-20,-330+112*i,74,F(t),col=c,edge=None,fnt='permanent-marker',rot=-.012) for i,(s,t,c) in enumerate(L)])]
@scene(792.5,sfx=[('drum',795.8,.2)],cam=(-30,0,1.0,40,0,1.08))
def _():
    s_=at('second',796);return [BG('#B78B4C','#E4C98F',2450,0,0,792.4,1080),Ground(450,792.5,(.44,.58,.72),h=220),sheet(330,-60,1040,740,792.8,0,(.62,.47,.33)),sheet(100,-70,380,520,793.2,-.03),sheet(570,-70,380,520,s_-.2,.03),Man([(793.4,'ripst')],100,170,440,kind='sil',gr=False),Man([(s_,'backman')],570,170,440,kind='sil',gr=False),MG(Text('1',-20,-280,90,F(793.6),col=RED,edge=None),Text('2',700,-280,90,F(s_+.1),col=RED,edge=None)),Man([(792.7,'inspback')],-560,500,830)]
@scene(798.2,sfx=[('wind',798.5,.3),('bellfar',800,.25)],cam=(0,0,1.0,0,-20,1.09))
def _(): return [BG('#7D8E9A','#CBD3D3',2350,0,0,798.1,1080),Ground(440,798.2,(.36,.52,.50),h=250),P('gravex',0,480,-760,798.5,live=0,free=True),MG(Text('?',-430,-60,300,F(at('never',800.6)),col=INKC),Text('they stop',480,-60,120,F(at('stop',806.4)),col=RED)),Birds(799,807,6,-400,1,17,CROW)]
# ================================================================ who was he?
@scene(807.6,sfx=[('boom',808,.35)],cam=(0,0,1.0,0,-20,1.12))
def _(): return [BG('#39404E','#8B94A2',2300,0,0,807.5,1080),Man([(807.7,'faceless')],0,545,980,gr=False),MG(Text('?',0,-150,190,F(at('who',808.4)),col=RED))]
@scene(810.8,sfx=[('pop',at('butchers',813.6),.15),('pop',at('doctors',814.4),.15),('pop',at('slaughterhouse',815.6),.15),('boom',at('Jack',817.8),.3)],cam=(-30,0,1.0,30,0,1.04))
def _():
    a,b,c_,d=at('butchers',813.6),at('doctors',814.4),at('slaughterhouse',815.6),at('Jack',817.8)
    return [BG('#B08A55','#E3CB98',2650,0,0,810.7,1080),Ground(440,810.8,(.46,.58,.70),h=240,kind='stone'),MG(*[Stroke([(-930,y),(930,y)],F(811),14,4,(.55,.50,.45),curve=False) for y in(-300,-120,60,240)]),Man([(a-.3,'butcher')],-690,485,640),Man([(b-.3,'docpoint')],-230,485,650),Man([(c_-.3,'throwman')],230,485,640,kind='sil'),Man([(d-.3,'ripst')],690,485,680,kind='sil'),MG(*[Text('?',x,-390,130,F(t),col=RED) for x,t in((-690,a),(-230,b),(230,c_),(690,d))])]
@scene(820.6,sfx=[('tick',821+.3*i,.13) for i in range(8)]+[('whoosh',at('1873',832)-.6,.2)],cam=(60,0,1.0,-60,0,1.05))
def _():
    e=at('1873',832);return [BG('#8DA06C','#D4DBB0',2500,0,0,820.5,960),MG(Timeline(0,80,1600,1872,1890,F(820.9),F(e+.4),((1873,'1873',-90),(1887,'1887',-90),(1889,'1889',100)),1),*Ring(-712,0,130,100,F(e+.2)),Stroke([(480,-190),(0,-300),(-640,-160)],F(at('earlier',825.6)),40,13,head=True),Text('even earlier?',0,-390,100,F(at('earlier',825.6)),col=RED))]
@scene(833.7,sfx=[('count',at('lasted',837)-.4,.3)],cam=(0,0,1.0,0,0,1.08))
def _():
    l_=at('lasted',837);return [BG('#8A2C2C','#C97864',2300,0,0,833.6,1080),MG(Text('more than',0,-330,110,F(l_),col=PAL_,edge=DK),Count(1,15,30,-40,420,F(l_-.4),F(l_+1.2),col=PAL_,fmt='{:,} ',edge=DK),Text('years',0,290,150,F(at('years',838.5)),col=PAL_,edge=DK))]
@scene(839.8,sfx=[('stamp',at('proof',841),.3),('stamp',at('confession',842),.3),('stamp',at('name',843.4),.3)],cam=(0,0,1.0,0,0,1.05))
def _():
    T_=[('proof',-600,at('proof',841)),('confession',0,at('confession',842)),('name',600,at('name',843.4))];return [BG('#C3B08A','#EADFC0',2450,0,0,839.7,1000),*[sheet(x,-20,470,560,839.9+.15*i,(-.03,.01,.03)[i]) for i,(s,x,t) in enumerate(T_)],MG(*[Text(s,x,-20,68,F(840.4+.1*i),col=INKC,edge=None) for i,(s,x,t) in enumerate(T_)],*[Cross(x,-20,190,F(t),10,RED) for s,x,t in T_])]
@scene(844.4,sfx=[('wind',844.6,.25),('thud',846,.2)],cam=(0,0,1.0,0,0,1.10))
def _(): return [BG('#4F5560','#9A9FA4',2300,0,0,844.3,1080),Ground(440,844.4,(.40,.46,.54),h=240),P('filebox',0,480,920,844.7,live=0),MG(Text('forgotten',0,-380,140,F(at('forgotten',849.3)),col=RED)),MG(Dust(0,-330,F(845),F(849.6),70,(.62,.64,.66),(-2,2),(0,2),.05,(2,5),90,1100))]
@scene(850.4,sfx=[('boom',850.8,.35),('bellfar',852.6,.2)],cam=(-30,0,1.0,30,0,1.07))
def _(): return [BG('#70191F','#B5483C',2450,0,0,850.3,1100),Ground(445,850.4,(.24,.24,.34),h=230,kind='stone'),*lamp(560,450,900,850.6),Man([(850.8,'ripst')],-200,490,880,kind='sil'),MG(nightT('jack the ripper',220,-420,120,F(at('nickname',856)-.6)))]
@scene(856.6,sfx=[('page',857,.25),('page',at('newspapers',859.2),.25),('pop',at('named',862.8),.15)],cam=(-60,0,1.0,60,0,1.04))
def _():
    a,b,c_=at('letters',857),at('newspapers',859.2),at('named',862.8);return [BG('#D2A24C','#F0D69A',2600,0,0,856.5,1080),P('letters',-640,120,560,a-.2,live=0),P('papers',0,130,560,b-.2,live=0),P('fla',420,130,260,c_-.3,live=0),P('flb',705,130,260,c_-.1,live=0),MG(Text('letters',-640,270,86,F(a),col=INKC),Text('headlines',0,270,86,F(b),col=INKC),Text('faces',560,270,86,F(c_),col=INKC))]
@scene(867.0,sfx=[('swish',at('letters',870.4),.2),('swish',at('nickname',871.8),.2)],cam=(0,0,1.0,0,0,1.07))
def _():
    a,b=at('letters',870.4),at('nickname',871.8);return [BG('#5B6470','#A9B0B6',2400,0,0,866.9,1080),Ground(445,867.0,(.46,.48,.50),h=230,kind='stone'),Man([(867.2,'backman')],0,490,840),sheet(-600,-20,380,480,868.4,-.03),sheet(600,-20,380,480,868.7,.03),MG(Text('letters',-600,-20,76,F(a-.4),col=INKC,edge=None),Cross(-600,-20,150,F(a),10,RED),Text('nickname',600,-20,72,F(b-.4),col=INKC,edge=None),Cross(600,-20,150,F(b),10,RED))]
@scene(873.2,sfx=[('water',873.5,.35),('birds',875,.15)],cam=(-60,0,1.0,70,20,1.10))
def _(): return [Full('mudeve',873.2),P('parcel',-330,330,300,at('scattered',874.6),live=0),P('parcel',250,250,190,at('scattered',874.6)+.5,live=0,flip=True),P('parcel',560,420,330,at('washed',876.4),live=0),Birds(874,879.5,8,-290,-1,18,DARK)]
@scene(879.1,sfx=[('heart',880,.25)],cam=(-60,0,1.0,60,0,1.05))
def _():
    I=[BG('#6B5A78','#B8A9C2',2550,0,0,879.0,1080)]
    for i,x in enumerate((-660,-220,220,660)): I+=[P('frame',x,230,-600,879.3+.2*i,live=0,free=True,quiet=True),Man([(879.8+.2*i,'maidlamp' if i%2 else 'womlamp')],x,170,0,kind='sil')] if False else [P('frame',x,230,-600,879.3+.2*i,live=0,free=True,quiet=True),MG(Text('?',x,-70,200,F(880.0+.2*i),col=(.45,.42,.42)))]
    return I+[MG(Text('faces never seen',0,380,110,F(at('never',880.4)),col=RED))]
@scene(884.9,sfx=[('stamp',at('found',888.8)+.3*i,.35-.05*i) for i in range(3)],cam=(0,0,1.0,0,0,1.06))
def _():
    f=at('found',888.8);return [BG('#93684A','#D8B592',2450,0,0,884.8,1080),*[sheet(x,0,480,640,885.1+.2*i,(-.04,.02,.04)[i],lines_=9,title=('INQUEST',66)) for i,x in enumerate((-590,0,590))],*[Stamp('FOUND DEAD',x,150,70,f+.3*i,(-.14,.08,-.1)[i]) for i,x in enumerate((-590,0,590))]]
@scene(890.2,sfx=[('heart',890.6,.3),('swish',at('names',894),.2),('swish',at('faces',895),.2),('wind',896.4,.25)],cam=(0,0,1.0,0,0,1.10))
def _():
    b=at('faces',895)
    def wipe(cx,t):
        u=float(sm((t-b)/1.8))
        if u<=0: return
        cx.save();cx.translate(-300,0);cx.scale(.78,1);cx.arc(0,-20,268,0,7);cx.restore();cx.set_source_rgba(.84,.80,.72,.96*u);cx.fill()
    n_=at('names',894);return [BG('#403A44','#8F8590',2400,0,0,890.1,1080),P('ladyface',-300,440,-880,890.5,free=True),Cx(wipe,b),MG(Text('her life',430,-190,110,F(at('lives',892.4)),col=PAL_,edge=DK),Text('her name',430,-20,110,F(n_),col=PAL_,edge=DK),Text('her face',430,150,110,F(b),col=PAL_,edge=DK),*[Stroke([(190,y),(670,y-14)],F(t+.7),9,12,RED) for y,t in((-190,at('lives',892.4)),(-20,n_),(150,b))])]
@scene(900.1,sfx=[('wind',900.4,.2)],cam=(0,0,1.0,0,-20,1.14))
def _(): return [BG('#121116','#322D36',2550,0,0,900.0,1100,rough=.45),MG(Glow(0,-110,420,F(900.8),(.25,.62,1.),.45)),*candle1(0,430,520,900.2),MG(nightT('the darkest part',0,-430,100,F(at('darkest',901.6))))]
@scene(904.0,sfx=[('birds',909,.15)],cam=(-20,0,1.0,30,0,1.09))
def _(): return [BG('#E0B45A','#F7E4AE',2400,0,0,903.9,1080),Man([(904.3,'lizface')],-330,545,980,gr=False),Tag('ELIZABETH JACKSON',430,-90,760,at('Elizabeth',908.2),'gold'),MG(Text('her name came back',430,90,84,F(at('back',910.8)),col=INKC))]
# ================================================================ today
@scene(912.1,sfx=[('bellfar',912.6,.35),('birds',914,.18)],cam=(-80,20,1.0,90,-10,1.10),go=(1,-1))
def _(): return [Full('embank',912.1),Birds(912.4,918.4,9,-340,1,18,WHITE,ink=(.25,.22,.2)),Tag('TODAY',-560,-400,340,912.6,'red')]
@scene(918.3,sfx=[('thud',918.8,.2)],cam=(0,0,1.0,0,0,1.07))
def _(): return [BG('#5E82A0','#BCD0DC',2200,0,0,918.2,1080),Ground(440,918.3,(.54,.62,.66),h=230),P('helmetbox',0,480,880,918.6,live=0),MG(Text('moved out',0,-390,120,F(at('moved',919.4)),col=INKC))]
@scene(921.3,sfx=[('steps',922,.25),('steps',925,.25),('steps',928,.2),('rumble',at('dark',931),.3)],cam=(0,-120,1.0,0,-40,1.0),keys=[(927.6,0,-110,1.03),(930.4,0,130,1.03)])
def _():
    d=at('dark',931);return [BG('#C9A968','#EDDBAA',2500,0,-250,921.2,760),BG('#17151A','#3A343C',2500,0,430,929.0,560,rough=.4),Ground(60,921.3,(.42,.56,.68),h=170,kind='stone'),Man([(921.6,'mps')],-200,95,480,path=lambda t:(60*max(0,t-922.5),0)),P('vaultdoor',0,640,520,d-.6,live=0),MG(Text('members of parliament',0,-520,84,F(at('members',923.6)),col=INKC),nightT('unaware',560,380,100,F(at('unaware',930)+1.2)))]
@scene(933.9,sfx=[('creak',934.4,.18),('rumble',936,.25),('heart',939,.3)],cam=(0,0,1.0,0,10,1.16))
def _(): return [BG('#1E1C22','#4F4750',2500,0,0,933.8,1100,rough=.45),Ground(440,933.9,(.22,.24,.28),h=260,kind='stone'),P('vaultgate',0,480,-880,934.1,live=0,free=True),MG(Text('?',0,60,280,F(at('mystery',938.4)),col=RED)),MG(Mist(300,420,F(934.4),(.50,.46,.46),.35))]
@scene(941.9,sfx=[('march',942.2,.35),('march',944.8,.3),('boom',at('Jack',946),.3)],cam=(0,0,1.0,0,0,1.05))
def _(): return [BG('#2A3750','#74879E',2700,0,0,941.8,1100),Ground(300,941.9,(.44,.44,.44),h=430,w=2800,kind='stone'),*ms_row(5,-560,300,370,470,942.0,948.4,rate=.9),*[Walk('ms',1080+i*270,485,560,942.2,948.4,dir=-1,ph=i*.3,rate=.95) for i in range(4)],MG(nightT('1888',0,-330,190,F(at('1888',942.6))))]
@scene(947.5,sfx=[('steps',947.8,.35),('steps',950.6,.3),('boom',at('other',952.3),.35)],cam=(-40,0,1.0,60,0,1.10))
def _(): return [BG('#1A222C','#56656F',2600,0,0,947.4,1100),Ground(440,947.5,(.36,.38,.40),h=260,kind='stone'),*lamp(-620,450,880,947.6),Walk('mw',-560,490,800,947.5,960,rate=.60),MG(nightT('the other one',300,-400,130,F(at('other',952.3))))]
FM=Film(0,0,TEND)
def frame(f): return FM.frame(f)
import film
film.frame=frame;film.N=FM.N
if __name__=='__main__': film.main(sys.argv)
