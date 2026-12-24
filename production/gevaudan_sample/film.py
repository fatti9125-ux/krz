"""The Beast of Gevaudan: 60 s sample, 1440 frames at 24 fps. Four hard cuts (97, 680, 1026, 1392) as in the reference.
Reveal starts are set from the spoken words in vo/words.json: first mark ~7 f before the word."""
import os,sys,functools
from fx import *
N=1440; CUTS=(97,680,1026,1392)
P=paper()
def pm(a): a=a.astype(np.float32).copy();a[...,:3]*=a[...,3:];return a
def flipx(a): return a[:,::-1].copy()
def ov(c,a,x,y,w):
    """Paste RGBA a (width w) with centre x,y into RGBA canvas c."""
    a=cv2.resize(a,(int(w),int(w*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA);h,w=a.shape[:2];x=int(x-w/2);y=int(y-h/2)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,c.shape[1]),min(y+h,c.shape[0]);A=a[y0-y:y1-y,x0-x:x1-x];R=c[y0:y1,x0:x1];al=A[...,3:]
    o=al+R[...,3:]*(1-al);R[...,:3]=(A[...,:3]*al+R[...,:3]*R[...,3:]*(1-al))/np.maximum(o,1e-4);R[...,3:]=o
def king_in_frame(k):
    ring=ink('frame',gap=3);h,w=ring.shape[:2];hole=np.zeros((h,w),np.float32);cv2.ellipse(hole,(int(HOLE[0]*w),int(HOLE[1]*h)),(int(HOLE[2]*w),int(HOLE[3]*h)),0,0,360,1.,-1,cv2.LINE_AA);ring[...,3]*=1-hole;ring[...,3]*=np.hypot((np.arange(w)[None]/w-HOLE[0])/(HOLE[2]+.012),(np.arange(h)[:,None]/h-HOLE[1])/(HOLE[3]+.010))>1;hole=cv2.dilate(hole,np.ones((7,7)))
    c=np.zeros((h,w,4),np.float32);c[...,:3]=1;b=np.zeros_like(c);b[...,:3]=np.array((.96,.985,1));b[...,3]=hole
    a=ink(k);g=np.zeros_like(c);ys,xs=np.nonzero(hole);ov(g,a,w*KING['u'],(ys.min()+(ys.max()-ys.min())*KING['v']),(xs.max()-xs.min())*KING['s']);arm=None
    if k!='king2':                                         # the waving arm passes in front of the frame
        q=a.copy();yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]].astype(np.float32);q[...,3]*=(xx/a.shape[1]>.757)&(yy/a.shape[0]<.648);arm=np.zeros_like(c);ov(arm,q,w*KING['u'],(ys.min()+(ys.max()-ys.min())*KING['v']),(xs.max()-xs.min())*KING['s'])
    g[...,3]*=hole
    for q in(b,g,ring)+((arm,) if arm is not None else ()): ov(c,q,w/2,h/2,w)
    return c
HOLE=(.4985,.513,.262,.330)
KING=dict(u=.47,v=.62,s=1.45)
class Arms(Sprite):
    """Farmer: both arms rock about the shoulders on a slow loop, head and body still."""
    def __init__(s,art,*a,sh=((.42,.40),(.64,.36)),amp=(-.13,.10),per=66,**k): super().__init__('farmer',art,*a,**k);s.art=pm(art);s.sh,s.amp,s.per=sh,amp,per
    @functools.lru_cache(4)
    def pose(s,q):
        h,w=s.art.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);mx,my=xx.copy(),yy.copy()
        for i,(u,v) in enumerate(s.sh):
            X,Y=u*w,v*h;d=(X-xx) if i==0 else (xx-X);k=sm(d/(.10*w))*s.amp[i]*q*(sm((.97-yy/h)/.4) if i==0 else sm((.62-yy/h)/.08));co,si=np.cos(k),np.sin(k);on=d>0
            nx=X+(xx-X)*co+(yy-Y)*si;ny=Y-(xx-X)*si+(yy-Y)*co;mx=np.where(on,nx,mx).astype(np.float32);my=np.where(on,ny,my).astype(np.float32)
        return s.pyr(cv2.remap(s.art,mx,my,cv2.INTER_LINEAR))
    def draw(s,c,f,cam):
        if f>=s.t0: s.then=[(0,s.pose(round(float(np.sin((f-s.t1)/s.per*2*np.pi)) if f>s.t1 else 0.,3)))]
        super().draw(c,f,cam)

def tint(a,k): b=a.copy();b[...,:3]=np.clip(b[...,:3]*np.array(k,np.float32),0,1);return b
def darkmul(a,g): b=a.copy();b[...,:3]=np.clip(b[...,:3],0,1)**g;return b

def hunters3():
    a=sil('hunters',holes=.0008);h,w=a.shape[:2];o=np.zeros((h,int(w*1.36),4),np.float32);o[:,:w]=a;k=a[:,int(.655*w):int(.985*w)][:,::-1].copy();n,l,st,_=cv2.connectedComponentsWithStats((k[...,3]>.3).astype(np.uint8));k[...,3]*=l==1+np.argmax(st[1:,4]);k[...,3]*=edge_fade(r=.05,name='h3')(*k.shape[:2]);ov(o,k,w*1.13,h*(1-.5*1.07)+h*.012,k.shape[1]*1.07);return o
def storm2():
    a,b=sil('storm1',tint=(.07,.05,.03)),sil('storm2',tint=(.07,.05,.03));b[...,3]*=cv2.dilate((a[...,3]>.5).astype(np.uint8),cv2.getStructuringElement(2,(41,41)))
    o=cv2.morphologyEx((b[...,3]>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3)));n,l,st,_=cv2.connectedComponentsWithStats((b[...,3]>.3).astype(np.uint8));k=st[:,4]>900;k[0]=False;b[...,3]*=k[l];return b
# ================================================================ passage builders
def build_title():
    bg=cv2.resize(load('titlebg'),(2080,1170),interpolation=cv2.INTER_CUBIC);m,b=title_art();return bg,m,b
def title(c,f,S):
    bg,m,b=S;y=-34+34*np.exp(-f/20);A=np.array([[1.,0,-80],[0,1,-30+y]]);c[:]=np.clip(cv2.warpAffine(bg,A,(W,H)),0,1)*.92
    a=(m*np.clip((ramp(f,2,46)*1.16-b)/.14,0,1));sh=cv2.warpAffine(a,np.array([[1.,0,-5],[0,1,6]]),(W,H))[...,None]*.7
    c*=1-sh;c+=sh*np.array((.55,.5,.38));a=a[...,None];c*=1-a;c+=a*hexc('#DB3012');rain(c,f+200,.55,seed='t')

def S_A():
    L=[];ad=L.append
    ad(Sprite('gold',blob('gold',1100,1200,hexc('#F9C94A'),hexc('#EF9A3C')),1000,560,1250,80,96,anchor=(.5,.5)))
    k1,k2,kb=king_in_frame('king1'),king_in_frame('king2'),king_in_frame('king1b')
    ad(Sprite('king',k1,1000,545,790,80,96,anchor=(.5,.5),then=((142,kb),(145,k1),(203,k2))))
    ad(Sprite('reader',ink('reader',fade=edge_fade(b=.16,name='rd')),1730,1130,740,172,200,late=((.3,.2,.2),)))
    ad(Sprite('mag',blob('mag',1500,1050,hexc('#D81B7A'),hexc('#5A1636'),rough=.7),2760,560,2350,212,246,anchor=(.5,.5),bias=(-.5,0)))
    ad(Sprite('beast',sil('beast',holes=.03),2790,600,1500,222,256,anchor=(.5,.5),early=((.40,.52,.07),(.60,.52,.07))))
    ad(Sprite('hand',ink('hand',fade=None),3700,-40,640,333,358,anchor=(.5,0),bias=(0,1.6)))
    ad(Sprite('duhamel',ink('duhamel'),4200,1000,640,344,370,late=((.45,.2,.2),),bias=(0,-.5)))
    ad(Sprite('storm',wash('stormbg',fade=edge_fade(l=.07,r=.09,t=0,b=.10,name='st')),6060,540,2500,412,452,anchor=(.5,.5),bias=(.9,0)))
    ad(Sprite('hunters',hunters3(),4980,1010,1240,388,418,late=((.5,.2,.35),)))
    ad(Sprite('party',sil('storm1',tint=(.07,.05,.03)),6060,985,980,430,450,then=((456,storm2()),),bias=(.8,0)))
    t=sil('trees',tint=(.13,.10,.05));q=t.shape[1]//4
    for i,(j,x,y,w_,fl) in enumerate(((1,5290,1010,430,0),(3,6890,1000,520,1),(0,5560,930,250,1),(2,7120,960,300,0),(1,6690,900,170,1))):
        b=t[:,j*q:(j+1)*q];ad(Sprite(f'tree{i}',flipx(b) if fl else b,x,y,w_,462+2*i,482+2*i,bias=(0,-2.2)))
    ad(Sprite('rocks',sil('rocks',tint=(.10,.08,.07)),6050,1150,2300,473,496,bias=(0,-2.0)))
    ad(Sprite('sky',blob('sky',1500,800,hexc('#7FD3E6'),hexc('#C6EEF3'),rough=.5),7560,250,2100,512,540,anchor=(.5,.5)))
    ad(Arms(ink('farmer',cut=((.28,.63),(.52,.85))),7420,985,700,517,542,late=((.5,.15,.15),)))
    ad(Sprite('wheat',ink('wheat',fade=edge_fade(l=.06,r=.10,b=.0,name='wh')),7480,1250,2250,512,538,bias=(-.7,-.4)))
    ad(Sprite('night',wash('nightsky',fade=edge_fade(l=.16,t=0,r=0,b=.05,name='ni')),NS['x'],NS['y'],NS['w'],590,632,anchor=(.5,.5),bias=(-1.2,0)))
    ad(Sprite('hill',wash('hill',soft=1.2,fade=edge_fade(l=.05,r=.05,b=.05,name='hi')),8900,1190,2500,548,574,bias=(-.8,0)))
    ad(Sprite('shrug',ink('shrug',fade=edge_fade(b=.10,name='shr')),9390,SHY,330,592,608,twos=True))
    b=load('hill');h,w=b.shape[:2];b=b[int(.54*h):int(.715*h),int(.215*w):int(.345*w)];a=cv2.GaussianBlur(np.clip((.50-b[...,1]*.6-b[...,2]*.4)/.10,0,1),(0,0),.8);n,l,st,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));a*=np.isin(l,[j for j in range(1,n) if st[j,0]>1 and st[j,1]>1 and st[j,4]>200]);ad(Sprite('bush',np.dstack([b,a]).astype(np.float32),9400,858,430,594,610))
    ad(Sprite('beater',ink('beater'),8620,1100,860,560,586,twos=True,bias=(0,.6)))
    ad(Sprite('wolf',sil('wolf',tint=(.05,.03,.02)),*WOLF,634,660,bias=(0,-1.4)))
    for q in L:
        if q.x>5200: q.x+=DX
    return L
NS=dict(x=10150,y=420,w=2500);SHY=752;WOLF=(10850,622,480);DX=470
CA=Cam((97,1060,555,1.03),(160,1060,555,1.03),(196,1370,560,.98),(212,1370,560,.98),(256,2770,560,.98),(322,2800,555,1.05),(360,4000,545,.98),(374,4000,545,.98),(412,4720,565,.96),(420,4745,565,.96),(476,6060,560,1.0),(504,6060,560,1.10),(542,7480,570,.95),(556,7480,570,.95),(588,8900,590,.95),(606,8900,590,.95),(642,10380,440,1.05),(679,10650,375,1.32));CA.K=tuple((f,x+DX if x>5200 else x,y,z) for f,x,y,z in CA.K)
def A(c,f,S):
    cam=CA.at(f);c[:]=lay_paper(P,cam)
    for s in S:
        s.draw(c,f,cam)
        if s.name=='storm':
            bolt(c,cam,f,443,'b1',(6330,-60),(6260,700));bolt(c,cam,f,456,'b2',(6990,-60),(7200,660))
        if s.name=='rocks' and 446<=f<548:
            x0=(cam@np.array([4870+DX,0,1]))[0];x1=(cam@np.array([7250+DX,0,1]))[0];t=c.copy()
            rain(t,f,ramp(f,444,452)*(1-ramp(f,462,478)));snow(t,f,ramp(f,459,474))
            m=np.clip((np.arange(W)-x0)/160,0,1)*np.clip((x1-np.arange(W))/160,0,1);c[:]=c+(t-c)*m[None,:,None].astype(np.float32)
    ribbon(c,cam,f,'KING LOUIS XV',1000,985,760,106,196,(226,4,158),(169,35,111))

# ---------------------------------------------------------------- B
def key_green(k,ref=None):
    i=load(k);b,g,r=i[...,0],i[...,1],i[...,2];d=g-np.maximum(r,b);bgd=np.median(d[:40]);a=1-np.clip((d-.04)/max(.35*bgd,.05),0,1);a=cv2.GaussianBlur(a,(0,0),.8);a=np.clip((a-.25)/.6,0,1)
    n,l,st,_=cv2.connectedComponentsWithStats((a>.4).astype(np.uint8));a*=cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5)))
    i=i.copy();i[...,1]=np.minimum(i[...,1],np.maximum(r,b)+.02);return np.dstack([i,a.astype(np.float32)])
class Portrait:
    """Painter's time-lapse: dark shape and drawn contour, torn floods of flat colour, then features one by one."""
    X,Y,WID=800,1640,1300
    def __init__(s):
        s.a={k:key_green(n) for k,n in dict(m='antoine',look='antoine_look',shut='antoine_blink').items()};a=s.a['m'];h,w=a.shape[:2]
        for k in('look','shut'):                                           # only the eyes may differ from the master
            z=FACE['eyes'];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);m=np.clip(1.25-np.hypot((xx/w-z[0])/z[2],(yy/h-z[1])/z[3]),0,1)*3;m=np.clip(m,0,1)[...,None];s.a[k]=a*(1-m)+s.a[k]*m;s.a[k][...,3]=a[...,3]
        c=a[...,:3]*a[...,3:]+(1-a[...,3:])*np.array((.17,.10,.06),np.float32);Y=c.mean(2);r=rng('pt');n=noise(h,w,46,r,4)-.5;n2=noise(h,w,14,r,3)-.5;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u,v=xx/w,yy/h
        rb=c[...,2]-c[...,0];face=(np.hypot((u-FACE['c'][0])/FACE['r'][0],(v-FACE['c'][1])/FACE['r'][1])<1)
        skin=cv2.morphologyEx((face&(rb>.10)&(Y>.2)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41)));skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((15,15)))>0
        hat=(v<.40)&~skin&(a[...,3]>.5)&((Y<.26)|(v<.2));hat=cv2.morphologyEx(hat.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25)));n_,l_,st_,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(hat,cv2.MORPH_OPEN,np.ones((9,9))));hat=(l_==1+np.argmax(st_[1:,4]))&~skin;hair=(~skin)&(~hat)&(v<FACE['chin'])&(np.abs(rb)<.16)&(Y>.22);hair=cv2.morphologyEx(hair.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((21,21)))>0;hair&=~skin&~hat
        flat=cv2.medianBlur((np.clip(c,0,1)*255).astype(np.uint8),41);flat=cv2.medianBlur(flat,61).astype(np.float32)/255
        for m in(skin,hair):
            if m.any(): flat[m]=flat[m]*.25+np.median(c[m],0)*.75
        F=np.full((h,w),0.,np.float32);F[:]=60+22*v+n*30+n2*6                # coat and rest: flat colour floods last
        F[hat]=(19+n*8+n2*4)[hat];F[hair]=(14+7*u+n*5)[hair];F[skin]=(11.5+n*5+n2*2)[skin];s.F=F
        T=np.full((h,w),99.,np.float32)-22*(1-v)+n*22+n2*8-9*(Y<.2)
        for(x,y,rx,ry,t0) in FACE['parts']:
            d=np.hypot((u-x)/rx,(v-y)/ry);T=np.where(d<1+n*.5,np.minimum(T,t0+7*d+6*(u-x)/rx+n2*6+6*(Y>np.median(Y[skin])*.62)),T)
        s.T=np.maximum(T,F+3).astype(np.float32);s.flat=flat;s.line=cv2.dilate(skin.astype(np.uint8),np.ones((5,5)))-cv2.erode(skin.astype(np.uint8),np.ones((3,3)))
        ang=(np.arctan2(v-FACE['c'][1],u-FACE['c'][0])+np.pi*1.2)%(2*np.pi);s.Lt=2+8*ang/(2*np.pi)
        al=a[...,3];sh=lambda dx,dy:cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(w,h),borderMode=cv2.BORDER_REPLICATE);s.rimL=cv2.GaussianBlur(np.clip(al-sh(9,5),0,1),(0,0),1.6);s.rimR=cv2.GaussianBlur(np.clip(al-sh(-9,6),0,1),(0,0),1.6)
        Yb=cv2.GaussianBlur(Y,(0,0),2);s.gx=np.clip(-cv2.Sobel(Yb,cv2.CV_32F,1,0,ksize=5)*.0,0,1);s.wh=(w,h)
    def draw(s,c,f,cam,lights):
        g=f-757
        if g<0: return
        a=s.a['m'] if f<960 else s.a['look'];a=s.a['shut'] if 900<=f<903 else a;w,h=s.wh;al=a[...,3:]
        op=ramp(g,0,11);col=np.ones((h,w,3),np.float32)*np.array((.075,.05,.045),np.float32)
        if g<125:
            l=(s.line*np.clip(g-s.Lt,0,1)*(1-ramp(g,16,22)))[...,None]*.9;p=np.clip((g-s.F)/1.6,0,1)[...,None];col=col*(1-p)+s.flat*p;col=col*(1-l)+l*np.array((.55,.52,.72),np.float32)
            p=np.clip((g-s.T)/3.,0,1)[...,None];col=col*(1-p)+a[...,:3]*p
        else: col=a[...,:3].copy()
        k=ramp(f,872,892)
        if k: m=(s.rimL*.8*k)[...,None];col=col*(1-m)+m*np.array((.72,.72,.30),np.float32)
        for lv,cl in lights:
            if lv>.02: m=(np.clip(s.rimR*1.1,0,1)*lv)[...,None];col=col*(1-m)+m*np.minimum(cl*1.05+.08,1)
        p=np.dstack([np.clip(col,0,1),a[...,3]*op]).astype(np.float32);p[...,:3]*=p[...,3:];z=s.WID/w;put(c,p,cam@np.array([[z,0,s.X-s.WID/2],[0,z,s.Y-h*z],[0,0,1.]]))
FACE=dict(eyes=(.595,.338,.13,.035),c=(.555,.39),r=(.17,.18),brim=.262,chin=.56,parts=[(.61,.42,.05,.06,26),(.53,.34,.06,.03,36),(.66,.335,.05,.03,43),(.59,.30,.14,.03,50),(.59,.475,.09,.03,56),(.56,.40,.17,.17,64),(.5,.15,.38,.13,72)])
VIL=dict(w=2640)
def S_B():
    v=load('village');k=VIL['w']/v.shape[1];S=dict(v=cv2.resize(v,(VIL['w'],int(v.shape[0]*k)),interpolation=cv2.INTER_CUBIC))
    S['owl']=Sprite('owl',sil('owl',holes=.05),*OWL,892,912,anchor=(.5,.5),early=((.42,.35,.08),(.58,.35,.08)));cr=sil('crowd',tint=(.055,.045,.03));S['crowd']=Sprite('crowd',cr,1950,S['v'].shape[0]+45,1800,752,776,bias=(0,-1))
    a=cr[...,3];h,w=a.shape;S['cr_rim']=cv2.GaussianBlur(np.clip(a-cv2.warpAffine(a,np.float32([[1,0,0],[0,1,7]]),(w,h)),0,1),(0,0),1.1);S['cr']=S['crowd'];S['pt']=Portrait();return S
OWL=(2130,470,800)
CB=Cam((680,*(870,470),1.28),(706,870,470,1.28),(764,1320,740,.80),(800,1320,740,.80),(1025,1320,735,.835))
FW=np.array([[1,0,430],[0,1,120],[0,0,1.]])
def B(c,f,S):
    cam=CB.at(f);v=S['v'];c[:]=cv2.warpAffine(v,cam[:2],(W,H),flags=cv2.INTER_LINEAR if cam[0,0]>.6 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE);np.clip(c,0,1,out=c)
    S['owl'].draw(c,f,cam);g=f-944;L=[]
    if g>=0:
        fireworks(c,cam@FW,g);L=[(burst_level(g,i) if g>=BURSTS[i][0] else 0.,hexc(BURSTS[i][5 if i%2 else 4])) for i in range(4)]
    S['pt'].draw(c,f,cam,L)
    s=S['crowd'];s.draw(c,f,cam);w=S['cr_rim'].shape[1];u=np.arange(w)/w;z=s.w/w
    for i,(lv,cl) in enumerate(L):
        if lv>.03 or i==0:
            q=(BURSTS[i][1]+430-(s.x-s.w/2))/s.w;m=S['cr_rim']*np.exp(-((u-q)/.13)**2)[None]*lv*1.1+S['cr_rim']*.22*ramp(f,872,892);m=np.clip(m,0,1).astype(np.float32);p=np.dstack([m[...,None]*cl,m]).astype(np.float32);put(c,p,cam@np.array([[z,0,s.x-s.w/2],[0,z,s.y-S['cr_rim'].shape[0]*z],[0,0,1.]]))
    ribbon(c,cam,f,'1765',1500,430,430,712,762,(236,112,38),(190,66,22),(255,244,232));ribbon(c,cam,f,'FRANÇOIS ANTOINE',1800,860,960,783,866,(214,32,42),(134,20,34))

# ---------------------------------------------------------------- C
WIND=[(5480,470),(5800,330),(6080,300),(6330,450),(6560,560),(6720,420),(6620,300),(6480,400),(6640,590),(6960,560)]
def troop():
    """The gunmen, one by one, all aiming right, each with a long cast shadow."""
    a=sil('gunmen',tint=(.16,.10,.18));m=cv2.dilate((a[...,3]>.4).astype(np.uint8),np.ones((7,7)));n,l,st,_=cv2.connectedComponentsWithStats(m);h,w=m.shape
    P=[(*st[j,:4],l==j) for j in range(1,n) if st[j,4]>900];P.sort(key=lambda p:(round(p[1]/h*4),p[0]));o=np.zeros((700,1500,4),np.float32)
    S=[(560,260,130),(765,185,120),(960,275,140),(1190,200,130),(370,500,205),(700,570,230),(1120,500,285)]
    for (x,y,ww,hh,k),(X,Y,z) in zip(P,S):
        b=a[y:y+hh,x:x+ww].copy();b[...,3]*=k[y:y+hh,x:x+ww];u=(b[...,3]*(np.arange(hh)[:,None]<hh*.45)).sum(0);c=(u*np.arange(ww)).sum()/max(u.sum(),1)
        top=b[:max(3,int(hh*.5)),:,3];tip=np.nonzero(top.max(0)>.5)[0];f=np.nonzero(b[...,3].max(1)>.5)[0]
        if x/w>.60 and (y/h<.25 or y/h>.6): b=b[:,::-1].copy()
        q=z/hh;sh=b[::-1].copy();sh[...,:3]=np.array((.42,.30,.38));H2=int(hh*1.0);A=np.float32([[1,.9,0],[0,.55,0]]);sh[...,3]*=.55;sh=cv2.warpAffine(sh,A,(int(ww+hh*.95),H2));t=sh.shape[1]
        ov(o,sh,X+(t-ww)*q/2,Y+H2*q/2-4,t*q);ov(o,b,X,Y-hh*q/2,ww*q)
    return o
def navy(a):
    """Grey cloth to Antoine's navy; skin, curls, linen and gold are left alone."""
    c=a[...,:3];y=c.mean(2);s=c.max(2)-c.min(2);m=np.clip((.17-s)/.06,0,1)*np.clip((y-.10)/.08,0,1)*np.clip((.70-y)/.10,0,1);h,w=y.shape;yy,xx=np.mgrid[0:h,0:w]
    m=m*(1-((yy/h>.26)&(yy/h<.44)));m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.)[...,None];b=a.copy();b[...,:3]=c*(1-m)+m*c*np.array((.92,.66,.52),np.float32);return b
def S_C():
    L=[];ad=L.append
    ad(Sprite('field',wash('field',fade=edge_fade(l=.03,r=.06,t=.05,b=.03,name='fi')),1020,600,2350,1010,1025,anchor=(.5,.5)))
    red=stripe('red',[(120,250),(520,330),(900,560),(1300,760),(1800,840),(2500,800),(3200,870)],3300,1150,lambda u:4+22*min(1,u*9)+60*min(1,u*6)*np.sin(u*7)**2+290*np.clip((u-.34)/.5,0,1)**1.3,hexc('#DE2413'),0,.35)
    r2=stripe('red2',[(980,260),(1020,420),(1130,640),(1250,740)],3300,1150,lambda u:4+90*u,hexc('#DE2413'),0,.4);al=np.maximum(red[...,3],r2[...,3]);red=np.dstack([np.where((r2[...,3]>red[...,3])[...,None],r2[...,:3],red[...,:3]),al])
    red[...,3]*=edge_fade(r=.16,name='re')(*red.shape[:2])
    ad(Sprite('red',red,1800,560,3300,1050,1112,anchor=(.5,.5),bias=(3.2,0)))
    ad(Sprite('sh1',ink('shepherd'),830,690,430,1058,1078));ad(Sprite('sh2',flipx(ink('shepherd')),1300,480,300,1064,1084));ad(Sprite('hat',ink('hatcrook'),520,560,330,1054,1074));ad(Sprite('sh3',tint(ink('shepherd'),(.8,.95,.85)),1340,960,520,1070,1092))
    ad(Sprite('abbey',ink('abbey',fade=edge_fade(b=.08,l=.03,r=.03,name='ab')),2720,860,1150,1098,1132,late=((.5,.35,.22),)))
    ad(Sprite('vio',blob('vio',1500,820,hexc('#6E4F7C'),hexc('#A58AAE'),rough=.6),4320,640,1700,1156,1190,anchor=(.5,.5),bias=(.9,0)))
    ad(Sprite('point',navy(ink('point',fade=edge_fade(b=.12,name='po'))),3700,900,1050,1142,1172,late=((.42,.25,.2),),bias=(.3,-.6)))
    ad(Sprite('sand',blob('sand',1500,600,hexc('#F6DDA8'),hexc('#FBEBC6')),4060,1010,2100,1148,1172,anchor=(.5,.5)))
    p=sil('pines',tint=(.80,.93,.985));k=1550/p.shape[1];v=L[[q.name for q in L].index('vio')].then[0][1][0][...,3];q=1700/1500   # paper-coloured pines exist only inside the violet
    p[...,3]*=cv2.warpAffine(v,np.array([[k/q,0,(4420-775-(4320-850))/q],[0,k/q,(960-p.shape[0]*k-(640-820*q/2))/q]]),(p.shape[1],p.shape[0]),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    ad(Sprite('pines',p,4420,960,1550,1180,1204,bias=(0,-1.6)))
    ad(Sprite('gunmen',troop(),4420,1060,1450,1160,1184))
    ad(Sprite('forest',wash('forest',soft=1.2,fade=edge_fade(l=.05,r=.05,t=.04,b=.05,name='fo')),6100,545,1500,1228,1262,anchor=(.5,.5),bias=(.5,0)))
    ad(Sprite('seated',ink('seated2'),5270,1050,760,1214,1250,twos=True,seeds=14,late=((.5,.15,.15),)))
    w=[(x-5400,y-150) for x,y in WIND];ad(Sprite('wind',stripe('wind',w,1650,620,lambda u:12+58*np.sin(np.pi*min(1,u*1.2))**1.3 if u<.83 else 12+50*(1-u),(.70,.82,.84),3,.3,.93),5400,150,1650,1254,1286,anchor=(0,0),bias=(1.,0)))
    ad(Sprite('musket',ink('musket'),7300,480,1300,1305,1326,anchor=(.5,.5),bias=(.8,0)))
    ad(Sprite('mag2',blob('mag2',1300,1100,hexc('#D81B7A'),hexc('#5A1636'),rough=.7),8420,560,1350,1336,1360,anchor=(.5,.5),bias=(.3,0)))
    ad(Sprite('beast2',sil('beast',holes=.03),8440,600,1180,1341,1364,anchor=(.5,.5),early=((.40,.52,.07),(.60,.52,.07))))
    ad(Sprite('ball',ink('ball'),7300,960,430,1329,1342))
    return L
CC=Cam((1026,1010,600,1.0),(1062,1010,600,1.0),(1120,2620,570,.98),(1142,2620,570,.98),(1180,3930,600,.92),(1204,3930,600,.92),(1244,5400,560,.97),(1256,5460,560,.97),(1296,5960,555,.98),(1322,7240,555,1.0),(1338,7260,555,1.0),(1366,7840,560,.96),(1391,7880,560,1.0))
def C(c,f,S):
    cam=CC.at(f);c[:]=lay_paper(P2,cam)
    for s in S: s.draw(c,f,cam)
    if f>=1264: leaves(c,cam,f,WIND,1264,95)
    if f>=1182:
        r=rng('birds')
        for i in range(9):
            t=f-1184-i*2
            if t>0:
                x,y=4500+r.uniform(-250,260)+t*2.2,300+r.uniform(-90,80)-t*.7;q=np.array([(x-17,y-9+5*np.sin(f/2.2+i)),(x-6,y-3),(x,y+3),(x+6,y-3),(x+17,y-9+5*np.sin(f/2.2+i))]);poly(c,(cam[:2,:2]@q.T).T+cam[:2,2],3.2,(.12,.09,.1),1)
    ribbon(c,cam,f,'ABBEY OF CHAZES',2720,1000,860,1134,1172,(52,191,244),(42,110,190))
P2=paper('p2',(.875,.965,.995))
def S_E():
    e=load('eye');h,w=e.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=np.hypot((xx/w-.54)/.62,(yy/h-.53)/.72)
    e=e*np.array((.92,.70,.72),np.float32)*(1.06-.62*np.clip(d,0,1.25)**2)[...,None]                 # night grade, dark corners
    b=sil('beast',holes=.03);m=np.zeros((h,w),np.float32);cv2.circle(m,(int(.5385*w),int(.527*h)),int(.045*w),1.,-1,cv2.LINE_AA)
    o=np.zeros((h,w,4),np.float32);ov(o,b,.5375*w,.533*h,.118*w);o[...,3]*=cv2.GaussianBlur(m,(0,0),1.5)
    f=e*(1-o[...,3:])+o[...,:3]*o[...,3:];return [cv2.resize(np.clip(q,0,1),(2560,1440),interpolation=cv2.INTER_CUBIC) for q in(e,f)]
def E(c,f,S):
    z=(1.0+.30*ramp(f,1386,1446));u=ramp(f,1400,1409);h,w=S[0].shape[:2];q=S[0] if u==0 else S[1] if u==1 else S[0]*(1-u)+S[1]*u
    c[:]=np.clip(cv2.warpAffine(q,np.array([[z,0,W/2-(.52)*w*z],[0,z,H/2-.50*h*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),0,1)
SEG=[(0,97,build_title,title),(97,680,S_A,A),(680,1026,S_B,B),(1026,1392,S_C,C),(1392,N,S_E,E)]
_S={}
def frame(f):
    a,b,bd,dr=next(s for s in SEG if s[0]<=f<s[1])
    if a not in _S: _S[a]=bd()
    c=np.zeros((H,W,3),np.float32);dr(c,f,_S[a]);return (np.clip(c,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    # film.py still out.jpg cols width f f f ...   |   film.py part out.mp4 a b
    if sys.argv[1]=='still':
        T=[]
        for f in map(int,sys.argv[5:]):
            i=cv2.resize(frame(f),(int(sys.argv[4]),int(int(sys.argv[4])*9/16)),interpolation=cv2.INTER_AREA);cv2.putText(i,str(f),(5,18),0,.55,(0,0,255),2);T.append(i)
        n=int(sys.argv[3])
        while len(T)%n:T.append(T[0]*0)
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
    else:
        import subprocess;a,b=int(sys.argv[3]),int(sys.argv[4]);p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -an -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -threads 1 {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
