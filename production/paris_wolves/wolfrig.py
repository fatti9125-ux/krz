"""Jointed wolf, side view facing right: real footfall gaits solved with inverse kinematics, drawn as ink + wash or as silhouette.
wolf(phase 0..1, gait, style) -> premultiplied BGRA picture; ground line and body centre are fixed (see ORG)."""
import cv2,numpy as np,functools,os,sys
sys.path.append(os.path.dirname(os.path.abspath(__file__))+"/../gevaudan_sample")
from engine import rng,noise
S=4.4;WW,HH=1300,800;ORG=(600,720)                          # px per unit, picture size, (body centre x, ground y)
GAITS={ # footfalls (near hind, far hind, near fore, far fore), duty = share of stride on the ground, reach/back per end, lift, body height, bounce, pitch deg, flex, neck deg, head deg
 'walk':  dict(ph=(0,.5,.22,.72),duty=.63,hx=(26,-30),fx=(30,-24),lift=(11,13),h=0,b=1.2,p=1.0,fl=0,neck=8,head=4),
 'creep': dict(ph=(0,.5,.22,.72),duty=.66,hx=(26,-30),fx=(32,-22),lift=(8,10),h=12,b=1.0,p=1.0,fl=0,neck=36,head=-14),
 'trot':  dict(ph=(0,.5,.5,0),duty=.46,hx=(34,-34),fx=(36,-28),lift=(18,20),h=2,b=3.0,p=.8,fl=.01,neck=14,head=0),
 'gallop':dict(ph=(0,.10,.46,.58),duty=.27,hx=(56,-50),fx=(52,-46),lift=(34,34),h=6,b=6.0,p=6.5,fl=.13,neck=24,head=-10),
}
rad=np.deg2rad
def R(a): c,s=np.cos(a),np.sin(a);return np.array([[c,-s],[s,c]])
def foot(ph,duty,x0,x1,lift):
    """Toe position relative to the joint's ground point, and how folded the foot is (0 flat .. 1 tucked)."""
    ph%=1
    if ph<duty: u=ph/duty;return x0+(x1-x0)*u,0.,max(0,(u-.72)/.28)*.55
    u=(ph-duty)/(1-duty);e=u*u*(3-2*u);e=.35*u+.65*e
    return x1+(x0-x1)*e,-lift*np.sin(np.pi*u**.85)**1.1,.55*(1-u)**2+np.sin(np.pi*u**.8)
def ik(a,b,l1,l2,side):
    d=b-a;L=np.clip(np.hypot(*d),abs(l1-l2)+.5,l1+l2-.4);q=np.arctan2(d[1],d[0]);k=np.arccos(np.clip((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1));m=a+l1*np.array([np.cos(q+side*k),np.sin(q+side*k)]);return m,a+d/max(np.hypot(*d),1e-6)*L
def spl(P,n=10,closed=True):
    P=np.asarray(P,float);o=[];N=len(P)
    for i in range(N if closed else N-1):
        p0,p1,p2,p3=(P[(i-1)%N],P[i],P[(i+1)%N],P[(i+2)%N]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N-1)]);t=np.linspace(0,1,n,endpoint=False)[:,None]
        o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return np.vstack(o)
def limb(J,wd):
    """Outline of a tapering limb through joints J with half widths wd."""
    C=spl(J,8,False);C=np.vstack([C,J[-1]]);u=np.linspace(0,len(J)-1,len(C));w=np.interp(u,range(len(J)),wd);d=np.gradient(C,axis=0);n=np.stack([-d[:,1],d[:,0]],1)/np.maximum(np.hypot(*d.T),1e-6)[:,None];return (C,w)
def paw(toe,ang):
    P=np.array([(-7,-6),(-1,-8),(6,-5.5),(9,-2),(8,0),(-4,0),(-8,-2)],float);return spl(P@R(ang).T+toe,5)
def fur(P,amp,step,seed,flow=(-1,.35)):
    """Break a smooth outline into tufts that lie back along the coat."""
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(np.vstack([P,P[:1]]),axis=0).T))];r=rng(seed);n=int(L[-1]/step);s=(np.arange(n)+.5*r.random(n))*L[-1]/n;Q=np.vstack([P,P[:1]]);X=np.stack([np.interp(s,L,Q[:,0]),np.interp(s,L,Q[:,1])],1);o=[]
    A=0.5*np.sum(Q[:-1,0]*Q[1:,1]-Q[1:,0]*Q[:-1,1])
    for i in range(n):
        a,b=X[i],X[(i+1)%n];d=b-a;nn=np.array([d[1],-d[0]])/max(np.hypot(*d),1e-6)*(1 if A>0 else -1);k=amp*r.uniform(.35,1.);o+=[a,a+d*.55+nn*k*.6+np.array(flow)*k]
    return np.array(o)
TORSO=[(-66,-88,0),(-63,-99,0),(-48,-105,.05),(-22,-104,.3),(5,-104,.6),(28,-108,.9),(44,-113,1),(60,-118,1.3),(76,-126,1.8),(90,-130,2),(98,-112,2),(88,-99,1.7),(76,-86,1.2),(66,-70,1),(54,-54,1),(36,-47,1),(14,-50,.75),(-8,-57,.45),(-28,-66,.15),(-46,-66,0),(-62,-72,0)]
HEAD=[(-14,-6),(-6,-13),(4,-15),(13,-12),(20,-6),(31,-3),(41,0),(44,4),(41,8),(30,10),(18,12),(6,17),(-6,20),(-15,12)]
EAR=[(-8,-10),(-6,-20),(-1,-31),(0,-31.5),(4,-23),(8,-13)]
def pose(ph,gait='gallop',jaw=0.,tail=1.):
    G=GAITS[gait];w=2*np.pi;gl=gait=='gallop'
    k=1+G['fl']*np.cos(w*(ph-.86)) ;pit=rad(G['p'])*np.sin(w*(ph-.62) if gl else 2*w*ph);y=G['h']-G['b']*(np.cos(w*(ph-.82)) if gl else np.cos(2*w*(ph-.1)))
    C=np.array([0.,-88+y]);hip=C+R(pit)@np.array([-50*k,0]);sho=C+R(pit)@np.array([46*k,-2]);bend=rad(16*G['fl']/.13)*np.cos(w*(ph-.36))
    Fh,Fs=R(pit-bend*.8),R(pit+bend*.5);nk=rad(G['neck'])-(rad(5)*np.sin(w*(ph-.55)) if gl else rad(2.5)*np.sin(2*w*ph));Fn=R(pit*.4+nk);nb=np.array([60.,-104.])
    def sk(x,y_,t):
        a=hip+Fh@np.array([x+50,y_+88]);b=sho+Fs@np.array([x-46,y_+86])
        if t<=1: return a*(1-t)+b*t
        n0=sho+Fs@np.array([nb[0]-46,nb[1]+86]);c=n0+Fn@(np.array([x,y_])-nb);return b*(2-t)+c*(t-1)
    tor=np.array([sk(*p) for p in TORSO]);n0=sho+Fs@np.array([nb[0]-46,nb[1]+86]);hp=n0+Fn@(np.array([93.,-122.])-nb);Fd=R(pit*.3+nk*.45+rad(G['head'])+rad(6));H=np.array(HEAD,float);
    legs=[];toes=[]
    for i in range(4):
        fr=i>=2;j=sho if fr else hip;x0,x1=G['fx'] if fr else G['hx'];fx,fy,q=foot(ph-G['ph'][i],G['duty'],x0,x1,G['lift'][int(fr)]);bx=(46 if fr else -50)+(2 if fr else -4);far=i%2
        toe=np.array([bx+fx+far*4,fy]);o=(5 if far else 0)
        if fr:
            up=np.array([-.10-.95*np.sin(min(q,1.3)*1.35),-np.cos(min(q,1.3)*1.35)]);wr=toe+up*15;a=j+Fs@np.array([2.,18.]);el,wr=ik(a,wr,30,33,1);toe=wr-up*15
            legs.append((far,fr,limb([j+Fs@np.array([4.,2.]),a,el,(el+wr)/2,wr,toe+np.array([0,-3])],[14,14,9.5,6.2,4.8,4.4]),paw(toe,min(q,1.2)*1.1)));toes.append((toe,min(q,1.2)*1.1))
        else:
            t=.42+.75*min(q,1.25);up=np.array([-np.sin(t),-np.cos(t)]);hk=toe+up*27;a=j+Fh@np.array([2.,4.]);kn,hk=ik(a,hk,36,37,-1);toe=hk-up*27
            legs.append((far,fr,limb([j+Fh@np.array([-1.,-3.]),a+(kn-a)*.45,kn,(kn+hk)/2,hk,(hk+toe)/2,toe+np.array([0,-3])],[13,19,13.5,7.4,5.2,4.6,4.6]),paw(toe,min(q,1.2)*.9)));toes.append((toe,min(q,1.2)*.9))
    r=hip+Fh@np.array([-12.,-6.]);sw=np.sin(w*(ph-.2));a0=rad(172 if gl else 163 if tail>1.5 else 148)+rad(9)*sw;T=[r]
    for i in range(4): T.append(T[-1]+15*np.array([np.cos(a0),np.sin(a0)]));a0+=rad(-7 if gl else -9)+rad(8)*np.sin(w*(ph-.2)-i*.7)
    tl=limb(T,[5,8.5,10,7.5,1.2]) if tail>.5 else limb([r,r+(T[1]-r)*.75],[6,4])
    jw=H[[8,9,10]] ;hd=lambda P:hp+(np.asarray(P,float)@Fd.T)
    return dict(td=0 if gl else 20,sk=sk,hp=hp,toes=toes,rig=(hip,sho,Fh,Fs),tor=tor,head=hd(H),ear=hd(EAR),ear2=hd(np.array(EAR,float)+(-6,1)),eye=hd([(18.5,-3.5)])[0],eyed=Fd,nose=hd([(42,2.5)])[0],mouth=hd([(41,8),(32,7.5),(23,7),(17,4.5)]),brow=hd([(13,-7),(19,-6.5),(24,-3)]),legs=legs,tail=tl,cheek=hd([(4,16),(0,4),(-2,-6)]))
def _m(P,wd=0):
    if isinstance(P,tuple):                                  # limb: union of discs and quads, never self-cancelling
        C,w=P;m=np.zeros((HH,WW),np.uint8);X=C*S+ORG
        for i in range(len(X)-1):
            for u in(0,.5): cv2.circle(m,tuple(int(v*16) for v in X[i]+(X[i+1]-X[i])*u),int((w[i]*(1-u)+w[i+1]*u)*S*16),255,-1,cv2.LINE_AA,4)
        return m.astype(np.float32)/255
    m=np.zeros((HH,WW),np.uint8);q=np.round((np.asarray(P)*S+ORG)*16).astype(np.int32)
    if wd: cv2.polylines(m,[q],False,255,int(wd),cv2.LINE_AA,4)
    else: cv2.fillPoly(m,[q],255,cv2.LINE_AA,4)
    return m.astype(np.float32)/255
@functools.lru_cache(8)
def _tex(seed): r=rng(seed);return noise(HH,WW,170,r,5),noise(HH,WW,26,r,3)
PAL={'grey':((.50,.51,.52),(.80,.82,.83)),'brown':((.33,.40,.47),(.68,.76,.82)),'pale':((.62,.61,.58),(.90,.90,.88))}
def wolf(ph,gait='gallop',style='grey',blink=False,tail=1.,tint=(.05,.03,.04)):
    D=pose(ph,gait,tail=tail)
    if style=='sil':
        m=_m(fur(D['tor'],3.6,7,'t'));
        for P in[spl(D['head'],6),D['ear'],D['ear2'],D['tail']]+[x for l in D['legs'] for x in(l[2],l[3])]: m=np.maximum(m,_m(P))
        return np.dstack([np.ones((HH,WW,3),np.float32)*np.array(tint,np.float32)*m[...,None],m])
    dk,lt=(np.array(c,np.float32) for c in PAL[style]);n1,n2=_tex(style);c=np.zeros((HH,WW,3),np.float32);A=np.zeros((HH,WW),np.float32);yy=np.arange(HH,dtype=np.float32)[:,None]
    def lay(P,shade,line=5.,under=None,noline=None):
        nonlocal c,A
        m=_m(P);k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(line)|1,)*2);o=cv2.dilate(m,k);
        t=np.clip(shade+(n1-.5)*1.5+(n2-.5)*.5,0,1);e=np.clip((t-.5)*5+.5,0,1)*.65+t*.35;col=dk*(1-e[...,None])+lt*e[...,None]
        if under is not None: col=col*(1-under[...,None])+np.array((.93,.95,.96),np.float32)*under[...,None]
        ink=o-m if noline is None else (o-m)*(1-noline);a=np.maximum(m,ink);c=c*(1-a[...,None])+col*m[...,None]+np.array((.07,.06,.07),np.float32)*(ink)[...,None];A=np.maximum(A,a);return m
    grd=lambda y0,y1:np.clip((yy-(y0*S+ORG[1]))/((y1-y0)*S),0,1)*np.ones((1,WW),np.float32)
    lay(D['tail'],.32)
    for far,fr,l,p in D['legs']:
        if far: lay(p,.05);lay(l,.02);lay(p,.05,line=1)
    lay(D['ear2'],.05)
    bel=np.clip(grd(-78,-52)+(n1-.5)*.9,0,1)*.75;tm=lay(fur(D['tor'],3.8,7,'t'),.48-.0,under=bel);rc=rng('tick')
    TT=D['tor']
    for i in range(70):                                      # hair strokes that travel with the body
        a,b=TT[rc.integers(1,9)],TT[rc.integers(11,19)];u=rc.uniform(.08,.8);p=a+(b-a)*u;L=rc.uniform(5,10);v=np.array([-1,.45+rc.uniform(-.2,.3)]);k=_m([p,p+v*L*.5+(0,.6),p+v*L],3)*tm*.8;c=c*(1-k[...,None])+np.array((.09,.08,.09),np.float32)*k[...,None]
    for far,fr,l,p in D['legs']:
        if not far:
            top=np.clip(1-grd(-86,-66),0,1);lay(p,.8);lay(l,.62,noline=np.clip(top*1.0,0,1)*tm);lay(p,.8,line=1)
    H=fur(spl(D['head'],6),1.4,5,'h');lay(D['ear'],.25);nb=np.zeros((HH,WW),np.float32);cv2.circle(nb,tuple(int(v) for v in(D['head'][0]*S+ORG)),int(20*S),1,-1);nb=cv2.GaussianBlur(nb,(0,0),12)
    mz=_m([D['mouth'][0],D['mouth'][1],D['mouth'][2],D['mouth'][3],D['cheek'][0],D['head'][11],D['head'][10],D['head'][9],D['head'][8]]);lay(H,.55,under=cv2.GaussianBlur(mz,(0,0),4)*.9,noline=nb)
    I=lambda P,w_:_m(P,w_);k=np.maximum(I(D['mouth'],5),I(D['brow'],6))
    e=D['eye'];q=np.linspace(0,2*np.pi,20);E_=lambda a,b:e+np.stack([a*np.cos(q),b*np.sin(q)],1)@D['eyed'].T
    k=np.maximum(k,_m(D['nose']+np.stack([3.6*np.cos(q),3.*np.sin(q)],1)));c=c*(1-k[...,None])+.06*k[...,None]
    k=_m(E_(3.5,2.5));c=c*(1-k[...,None])+.05*k[...,None]
    if not blink:
        k=_m(E_(2.4,1.7));c=c*(1-k[...,None])+np.array((.10,.62,.92),np.float32)*k[...,None];k=_m(E_(.9,1.2));c=c*(1-k[...,None])
    else: k=_m(E_(3.0,1.7)+np.array([0,-.8]));c=c*(1-k[...,None])+.62*k[...,None]
    return np.dstack([np.clip(c,0,1)*1.0,A]).astype(np.float32)
