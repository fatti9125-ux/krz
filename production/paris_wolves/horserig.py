"""Jointed horse (with or without rider) and ox, side view facing right: gallop and walk pose guides for the finished drawings."""
from wolfrig import *
import wolfrig as wr
from wolfrig import _m,_tex
G2={'gallop':dict(ph=(0,.11,.40,.54),duty=.25,hx=(62,-62),fx=(66,-50),lift=(44,46),b=7.,p=6.,neck=6),'walk':dict(ph=(0,.5,.25,.75),duty=.62,hx=(30,-34),fx=(32,-30),lift=(13,17),b=1.5,p=.8,neck=0)}
HT=[(-86,-118),(-82,-138),(-62,-150),(-34,-146),(-4,-140),(26,-146),(46,-156),(66,-146),(80,-120),(74,-98),(54,-86),(20,-82),(-20,-86),(-46,-94),(-66,-96)]
OT=[(-88,-112),(-86,-134),(-60,-140),(-20,-136),(20,-138),(48,-146),(72,-136),(86,-112),(80,-86),(56,-72),(16,-66),(-24,-70),(-52,-80),(-72,-88)]
def horse(ph,gait='gallop',rider=None,ox=False,coat=(.20,.32,.52)):
    G=G2[gait];gl=gait=='gallop';w=2*np.pi;c=np.zeros((wr.HH,wr.WW,3),np.float32);A=np.zeros((wr.HH,wr.WW),np.float32);n1=noise(wr.HH,wr.WW,120,rng('hc'),4)
    y=-G['b']*(np.cos(w*(ph-.80)) if gl else np.cos(2*w*(ph-.1)));pit=rad(G['p'])*np.sin(w*(ph-.66) if gl else 2*w*ph);C=np.array([0.,-116+y]);B=lambda x,yy:C+R(pit)@np.array([x,yy+116.])
    body=None
    def lay(P,k,sh=1.,join=None):
        nonlocal c,A
        m=_m(P);o=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));q=np.array(k,np.float32)*sh*(1+(n1[...,None]-.5)*.5);ln=(o-m)*(1 if join is None else 1-join);a=np.maximum(m,ln);c=c*(1-a[...,None])+q*m[...,None]+.05*ln[...,None];A=np.maximum(A,a);return m
    hf=(.09,.10,.12);k=.94 if ox else 1.
    def leg(i,sh):
        fr=i>=2;x0,x1=G['fx'] if fr else G['hx'];fx,fy,q=foot(ph-G['ph'][i],G['duty'],x0,x1,G['lift'][int(fr)]);far=i%2;toe=np.array([(46 if fr else -58)+fx+far*5,fy])
        H=np.array([(-6,-9),(4,-9),(9,0),(-7,0)],float);a_=min(q,1.2)*(1.0 if fr else .9)*(1 if gl else .7)
        if fr:
            el=B(50,-100);an=toe+R(a_)@np.array([-1.,-8.]);pa=an+R(a_*.7)@np.array([-4.,-10.]);kn,pa=ik(el,pa,47,40,-1);an=pa+R(a_*.7)@np.array([4.,10.]);toe=an+R(a_)@np.array([1.,8.])
            lay(H@R(a_).T+toe,hf,sh);lay(limb([B(44,-116),el,(el+kn)/2,kn,(kn+pa)/2,pa,an],[17,14,9,7,4.6,5.6,4.6]),coat,sh,body)
        else:
            t=.10+(.95 if gl else .5)*min(q,1.2);up=np.array([-np.sin(t),-np.cos(t)]);an=toe+R(a_)@np.array([-1.,-8.]);hk=an+up*42;hp=B(-58,-118);st,hk=ik(hp,hk,42,42,-1);an=hk-up*42;toe=an+R(a_)@np.array([1.,8.])
            lay(H@R(a_).T+toe,hf,sh);lay(limb([B(-60,-122),hp+(st-hp)*.5,st,(st+hk)/2,hk,(hk+an)/2,an-(0,4),an],[20,22,15,9,7.4,4.6,5.6,4.6]),coat,sh,body)
    for i in(1,3): leg(i,.55)
    sw=np.sin(w*(ph-.2));tb=B(-84,-136)
    if ox: T=[tb,tb+(-9,8),tb+(-10+3*sw,40),tb+(-8+8*sw,72)];lay(limb(T,[4,3.4,3,3]),coat);lay(limb([T[3],T[3]+(sw*3,14)],[4,6]),hf)
    else: a=.30 if gl else 1.25;T=[tb]+[tb+24*j*np.array([-np.cos(a),np.sin(a)])+np.array([0,(3*j if gl else 0)+6*np.sin(w*ph-j)*(.7 if gl else .3)]) for j in(1,2,3)];lay(limb(T,[6,10,10,2]),hf)
    nd=rad(G['neck'])+rad(5 if gl else 3)*np.sin(w*(ph-.45) if gl else 2*w*ph)
    N0=B(60,-134);Nk=R(pit+nd)
    if ox:
        tm=lay(spl([B(*p) for p in OT],6),coat);body=cv2.erode(tm,np.ones((15,15)));hd=N0+Nk@np.array([34.,2.]);lay(limb([N0+(-10,8),N0+(12,6),hd],[30,26,18]),coat);F=R(rad(30)+nd);h=lambda P:hd+np.asarray(P,float)@F.T
        lay(limb(h([(-4,-12),(4,-30),(18,-36)]),[5,4,1.5]),(.75,.86,.90));lay(spl(h([(-12,-14),(6,-17),(24,-10),(44,-6),(50,4),(44,13),(24,13),(2,16),(-14,8)]),5),coat);lay(spl(h([(-12,-8),(-30,-14),(-34,-4),(-18,0)]),4),coat,.8);lay(spl(h([(40,-6),(50,-2),(50,8),(42,12)]),4),(.55,.60,.72));lay(spl(h([(14,-7),(18,-10),(22,-7),(18,-4)]),4),hf,.3)
    else:
        hd=N0+Nk@np.array([44.,-46.]);lay(limb([N0+(-8,16),N0+Nk@np.array([18.,-12.]),hd],[27,20,13]),coat);F=R(rad(38 if gl else 52)+nd*.6);h=lambda P:hd+np.asarray(P,float)@F.T
        lay(spl(h([(-6,-12),(-8,-26),(-2,-30),(4,-14)]),4),coat,.8);lay(spl(h([(-12,-10),(4,-14),(22,-9),(42,-6),(52,-2),(53,7),(44,11),(26,11),(12,18),(-6,14)]),5),coat);lay(spl(h([(14,-6),(18,-9),(22,-6),(18,-3)]),4),hf,.3);lay(spl(h([(46,0),(50,-1),(49,3)]),3),hf,.3)
        fl=lambda j:np.array([-10-9*(1+np.sin(w*ph-j*.8)),4+4*np.sin(w*ph-j)]) if gl else np.array([-7,9]);M=[hd+(-6,-16)]+[hd+(N0-hd)*u+Nk@np.array([-13.,-8.]) for u in(.25,.5,.75,1.)];lay(spl([hd+(4,-14)]+M+[m+fl(j) for j,m in reversed(list(enumerate(M)))],5),hf)
        nk=(lambda:0);tm=lay(spl([B(*p) for p in HT],6),coat,1.,cv2.GaussianBlur(_m((np.array([N0+(-8,14),N0+Nk@np.array([10.,-6.])]),np.array([22.,17.]))),(0,0),4));body=cv2.erode(tm,np.ones((15,15)))
        for P_ in([(-70,-122),(-60,-104),(-66,-94)],[(54,-128),(62,-112),(58,-98)],[(-30,-90),(0,-87),(24,-89)]): k_=_m(spl([B(*p) for p in P_],8,False),4);c=c*(1-k_[...,None]*.7)
        lay(limb(h([(30,-9),(32,11)]),[1.6,1.6]),(.10,.14,.2));bit=h([(38,9)])[0]
    for i in(0,2): leg(i,1.)
    if rider is not None:
        tun,hood,leg_,kind=rider;b2=(3.5*np.cos(w*(ph-.55)) if gl else 0);lean=rad(20 if gl else 3);pv=B(-2,-154)+(0,-b2);up=lambda x,h_:pv+R(lean)@np.array([x,-h_])
        lay(spl([B(-30,-150),B(-10,-155),B(22,-150),B(26,-118),B(-28,-116)],5),(.25,.25,.62) if kind!='king' else (.62,.30,.20))
        if kind=='raid': f=lambda j:6*np.sin(w*ph*1-j);lay(spl([up(-6,52),up(-22,34)+(-4,f(0)),up(-26,14)+(-24,f(1)-14),up(-30,4)+(-46,f(2)-18),up(-22,-2)+(-40,f(2)+6),up(-14,2)+(-10,f(1)+4),up(-8,14)] if gl else [up(-4,52),up(-18,40),up(-24,10),up(-30+2*sw,-22),up(-14,-20),up(-6,10)],6),(.16,.14,.22))
        s=up(2,46);hand=B(34,-166)+(0,-b2*.4) if gl else B(32,-160);rm=(bit+hand)/2;lay(np.array([bit-(0,1),rm+(0,4),hand-(0,1),hand+(0,1),rm+(0,6),bit+(0,1)]),(.10,.14,.2))
        e,q_=ik(s,hand,26,26,1);lay(limb([s,e,q_],[8,7,5]),tun,.6)
        lay(spl([up(-13,48),up(0,55),up(12,48),up(14,24),up(18,2),up(12,-10),up(-16,-8),up(-15,22)],6),tun)
        kn=B(26,-134)+(0,-b2*.5);ft=B(12 if gl else 20,-92);lay(limb([pv+(0,-2),(pv+kn)/2,kn],[13,12,9]),leg_);lay(limb([kn,(kn+ft)/2,ft],[9,8,5]),leg_);lay(spl(np.array([(-7,-5),(4,-6),(16,1),(15,5),(-7,5)])+ft,4),(.12,.17,.25))
        Z=1.32;H=up(7,72);h=lambda P:H+np.asarray(P,float)*Z;fc=(.62,.75,.90)
        lay(spl(h([(9,-13),(12,-8),(12,-5),(21,1),(20,4),(13,5),(14,8),(12,10),(13,13),(9,18),(0,16),(-5,4),(0,-12)]),5),fc)
        for P_,w_ in(([(5,-7),(13,-8)],7),([(9,10),(13.5,9.5)],5),([(4,-1),(3,4)],3),([(13,5),(10,4)],4)): k=_m(h(P_),w_);c=c*(1-k[...,None])+.05*k[...,None]
        q=np.linspace(0,6.28,14);k=_m(h(np.stack([8.6+2.6*np.cos(q),-3.4+1.7*np.sin(q)],1)));c=c*(1-k[...,None])+.97*k[...,None];k=_m(h(np.stack([9.6+1.2*np.cos(q),-3.4+1.5*np.sin(q)],1)));c=c*(1-k[...,None])
        k=cv2.GaussianBlur(_m(h([(2,8),(12,11),(12,16),(6,18),(0,14)])),(0,0),3);c=c*(1-.35*k[...,None])
        if kind=='raid': lay(spl(h([(1,-12),(3,4),(-1,12),(8,20),(14,22),(4,27),(-12,24),(-16,4),(-14,-8)]),5),(.52,.52,.52));lay(spl(h([(18,-9),(11,-19),(0,-24),(-12,-18),(-17,-5),(-6,-8),(6,-10)]),5),(.68,.68,.66));lay(limb(h([(-18,-6),(2,-9),(20,-9)]),[2.6,2.6,2.6]),(.58,.58,.56))
        else: lay(spl(h([(11,-14),(3,-20),(-12,-15),(-26,-6+3*sw),(-15,4),(-16,20),(0,27),(14,22),(3,14),(1,-3)]),5),hood)
        s=up(0,46);hh=up(30,26) if gl else up(32,30);d=np.array([np.sin(rad(34)),-np.cos(rad(34))]) if gl else np.array([.10,-1.]);d=d/np.hypot(*d)
        if kind!='king': a_,b_=hh-d*56,hh+d*62;nn=np.array([-d[1],d[0]]);lay(np.array([a_-nn*1.9,b_-nn*1.7,b_+nn*1.7,a_+nn*1.9]),(.28,.42,.60));lay(np.array([b_-nn*4,b_+d*17,b_+nn*4]),(.75,.75,.74))
        e,hh=ik(s,hh,26,25,1);lay(limb([s,e,hh],[9.5,8,5.5]),tun);lay(spl(hh+np.array([(-7,-5),(0,-7),(7,-5),(8,0),(7,6),(0,7),(-7,5)]),4),(.62,.75,.90));[lay(np.array([hh+(1,y_),hh+(8,y_+.4)]),(.05,.05,.05)) if 0 else None for y_ in(-2,1,4)];k=np.maximum.reduce([_m([hh+(0,y_),hh+(7.5,y_+.5)],3) for y_ in(-3,0,3)]);c=c*(1-k[...,None])
    return np.dstack([np.clip(c,0,1),A]).astype(np.float32)
def canvas(h=1000,oy=940,ox=590,s=3.45): wr.HH,wr.WW,wr.S=h,1300,s;wr.ORG=(ox,oy)
RAID=((.36,.38,.45),(.3,.3,.3),(.40,.38,.36),'raid');HUNT=((.24,.42,.22),(.18,.22,.62),(.35,.42,.50),'hunt')
if __name__=='__main__':
    import sys
    W=lambda p:(p[...,:3]+(1-p[...,3:]))*255.
    for i in range(8):
        canvas();p=i/8
        cv2.imwrite(f'{sys.argv[1]}/kg{i}.png',W(horse(p,'gallop',RAID,coat=(.16,.18,.22))));cv2.imwrite(f'{sys.argv[1]}/hg{i}.png',W(horse(p,'gallop',HUNT)));cv2.imwrite(f'{sys.argv[1]}/kw{i}.png',W(horse(p,'walk',RAID,coat=(.62,.66,.70))))
        canvas(800,740,590,3.9);cv2.imwrite(f'{sys.argv[1]}/ox{i}.png',W(horse(p,'walk',ox=True)))
