"""Jointed medieval townsman, side view facing right: walk and run cycles, used as pose guides for the finished drawings."""
from wolfrig import *
import wolfrig as wr
def mfoot(ph,duty,a,b,lift):
    ph%=1
    if ph<duty: u=ph/duty;return a+(b-a)*u,0.,-rad(18)*max(0,1-u/.18)+rad(48)*max(0,(u-.62)/.38)**1.3
    u=(ph-duty)/(1-duty);e=u*u*(3-2*u);return b+(a-b)*(.3*u+.7*e),-lift*np.sin(np.pi*u**.8),rad(48)*(1-u)**1.5*1.4-rad(18)*u**3
def man(ph,run=False,col=((.24,.42,.62),(.20,.25,.33),(.45,.44,.42)),prop=None):
    d,a,b,lift=(.36,34,-44,42) if run else (.60,30,-30,13);w=2*np.pi
    y=-92-(5*np.cos(2*w*(ph-.62*1)) if run else 2.2*np.cos(2*w*(ph-.30)))+(4 if run else 0);lean=rad(14 if run else 4);hip=np.array([0.,y]);up=lambda x,h:hip+R(lean)@np.array([x,-h])
    c=np.zeros((HH,WW,3),np.float32);A=np.zeros((HH,WW),np.float32);n1,_=_tex('man')
    def lay(P,k,sh=1.):
        nonlocal c,A
        m=_m(P);o=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));q=np.array(k,np.float32)*sh*(1+(n1[...,None]-.5)*.5);c=c*(1-o[...,None])+q*m[...,None]+.05*(o-m)[...,None];A=np.maximum(A,o)
    def leg(p,sh):
        x,yy,q=mfoot(p,d,a,b,lift);ank=np.array([x,yy-7])+(-10*np.sin(max(q,0)),-13*np.sin(max(q,0)));kn,ank=ik(hip,ank,*((44.2,44.2) if prop=='legs' else (46,46)),-1);lay(([hip,kn,ank],),col[2],sh) if 0 else lay(limb([hip,(hip+kn)/2,kn,(kn+ank)/2,ank],[12,11,8.5,8.5,5.5]),col[2],sh)
        F=np.array([(-7,-6),(-2,-9),(6,-6),(17,-1),(18,3),(14,6),(-7,6)],float);lay(spl(F@R(q).T+ank,5),(.12,.17,.25),sh)
    def arm(p,sh):
        q=(rad(48) if run else rad(26))*np.cos(w*p);s=up(2,54);e=s+30*np.array([np.sin(q)*1.,np.cos(q)]);f=q+(rad(85) if run else rad(22));h=e+27*np.array([np.sin(f),np.cos(f)]);lay(limb([h,h+(h-e)*.16],[5.5,5]),(.62,.74,.90),sh);lay(limb([s,e,h],[10,9,7]),col[0],sh)
    def reach(h,sh,k=None):                                  # arm that holds something at h
        nonlocal c
        s=up(2,54);e,h=ik(s,np.asarray(h,float),29,27,1);lay(limb([s,e,h-(h-e)*.12],[10,9,7]),k or col[0],sh);lay(spl(h+np.array([(-6,-5),(1,-7),(7,-5),(8,0),(7,6),(0,7),(-6,5)]),4),(.62,.75,.90),sh);z=np.maximum.reduce([_m([h+(0,y_),h+(7.5,y_+.5)],3) for y_ in(-3,0,3)]);c=c*(1-z[...,None])
    def pole(a_,b_,tip=True,sh=1.):
        a_,b_=np.asarray(a_,float),np.asarray(b_,float);v=(b_-a_)/np.hypot(*(b_-a_));n=np.array([-v[1],v[0]]);lay(np.array([a_-n*1.9,b_-n*1.7,b_+n*1.7,a_+n*1.9]),(.28,.42,.60),sh)
        if tip: lay(np.array([b_-n*4,b_+v*17,b_+n*4]),(.78,.78,.76),sh)
    bo=y+92
    if prop=='legs':
        leg(ph+.5,.72);leg(ph,1.);lay(spl([up(-14,6),up(14,6),up(15,-14),up(-15,-14)],5),col[2]);return np.dstack([np.clip(c,0,1),A]).astype(np.float32)
    if prop=='charge': pole((-58,-112+bo),(88,-116+bo));reach((40,-114+bo),.62)
    elif prop=='push': reach((48,-88+bo),.62)
    elif prop=='woman': arm(ph,.62)
    else: arm(ph,.62)
    leg(ph+.5,.62);leg(ph,1.)
    sw=5*np.sin(2*w*ph)+(8 if run else 2);g1=9*np.sin(w*ph)
    if prop=='woman':
        lay(spl([up(-13,56),up(0,63),up(13,56),up(15,30),up(13,10),up(26,-20),(35+abs(g1)*.5,-40),(35+abs(g1),-14),(0,-9),(-24-abs(g1)*1.2,-12),(-24-abs(g1)*.6,-30),up(-15,8),up(-16,34)],6),col[0]);lay(spl([up(6,44),up(14,30),up(13,8),up(20,-22),up(17,-52),up(0,-50),up(2,-10),up(2,10)],5),(.86,.90,.92))
    else: lay(spl([up(-14,56),up(0,63),up(13,56),up(17,30),up(15,8),up(23+sw*.2,-26),up(0,-32),up(-22-sw,-25),up(-16,8),up(-17,34)],6),col[0])
    lay(limb([up(-16,5),up(16,5)],[2.5,2.5]),(.10,.14,.20))
    hd=up(6,80)
    if prop is None:
        lay(spl([hd+(12,-10),hd+(14,-4),hd+(22,2),hd+(14,6),hd+(13,13),hd+(2,14),hd+(-4,0),hd+(2,-12)],5),(.66,.78,.92));k=_m(hd+np.array([12,-2])+np.stack([1.8*np.cos(np.linspace(0,6.28,12)),1.8*np.sin(np.linspace(0,6.28,12))],1));c=c*(1-k[...,None])
        lay(spl([hd+(13,-12),hd+(3,-20),hd+(-14,-14),hd+(-30-sw,-4),hd+(-17,5),hd+(-19,22),hd+(0,30),hd+(17,24),hd+(4,12),hd+(3,-4)],5),col[1])
    else:
        if prop in('march','charge'):
            x_=up(1,30);q=np.array([(-3,-9),(3,-9),(3,-3),(9,-3),(9,3),(3,3),(3,13),(-3,13),(-3,3),(-9,3),(-9,-3),(-3,-3)],float);lay(x_+q,(.16,.14,.72))
        Z=1.10 if prop=='march' else 1.18;hh_=up(6,79);h=lambda P:hh_+np.asarray(P,float)*Z;fc=(.62,.75,.90);op=prop=='charge'
        lay(spl(h([(9,-13),(12,-8),(12,-5),(21,1),(20,4),(13,5),(14,8),(12,10),(13,13+2*op),(9,18+2*op),(0,16),(-5,4),(0,-12)]),5),fc)
        for P_,w_ in(([(5,-7),(13,-8)],7),([(9,10),(13.5,9.5)],9 if op else 5),([(4,-1),(3,4)],3),([(13,5),(10,4)],4)): k_=_m(h(P_),w_);c=c*(1-k_[...,None])+.05*k_[...,None]
        q=np.linspace(0,6.28,14);k_=_m(h(np.stack([8.6+2.6*np.cos(q),-3.4+1.7*np.sin(q)],1)));c=c*(1-k_[...,None])+.97*k_[...,None];k_=_m(h(np.stack([9.6+1.2*np.cos(q),-3.4+1.5*np.sin(q)],1)));c=c*(1-k_[...,None])
        if prop!='woman': k_=cv2.GaussianBlur(_m(h([(2,8),(12,11),(12,16),(6,18),(0,14)])),(0,0),3);c=c*(1-.35*k_[...,None])
        if prop in('march','charge'): lay(spl(h([(1,-12),(3,4),(-1,12),(8,20),(14,22),(4,27),(-12,24),(-16,4),(-14,-8)]),5),(.52,.52,.52));lay(spl(h([(18,-9),(11,-19),(0,-24),(-12,-18),(-17,-5),(-6,-8),(6,-10)]),5),(.68,.68,.66));lay(limb(h([(-18,-6),(2,-9),(20,-9)]),[2.6,2.6,2.6]),(.58,.58,.56))
        else: lay(spl(h([(11,-14),(3,-20),(-12,-15),(-24,-5+sw*.5),(-15,4),(-17,22),(0,29),(15,23),(3,14),(1,-3)]),5),col[1])
    if prop=='march': h=np.array([33+2*np.sin(w*ph),-116+bo]);pole((h[0]+1,h[1]+66),(h[0]+5,h[1]-62));reach(h,1.)
    elif prop=='charge': pole((-8,-114+bo),(40,-115+bo),False);reach((10,-112+bo),1.)
    elif prop=='push': reach((44,-82+bo),1.)
    elif prop=='woman':
        h=np.array([20.,-92+bo]);lay(spl([h+(-15,6),h+(-13,24),h+(13,24),h+(15,6)],5),(.35,.55,.72));lay(limb([h+(-14,6),h+(0,-3),h+(14,6)],[1.6,1.6,1.6]),(.30,.48,.62));reach(h,1.)
    else: arm(ph+.5,1.)
    return np.dstack([np.clip(c,0,1),A]).astype(np.float32)
from wolfrig import _m,_tex
def on_white(p): return p[...,:3]+(1-p[...,3:])
MARCH=((.62,.68,.72),(.4,.4,.4),(.38,.42,.46));PUSH=((.30,.44,.50),(.30,.42,.62),(.42,.42,.40));WOMAN=((.52,.34,.24),(.86,.90,.93),(.50,.33,.235))
if __name__=='__main__':
    import sys
    W=lambda p,a=200,b=1000:on_white(p)[:,a:b]*255.
    for i in range(8):
        p=i/8;wr.S=4.4
        for k,g,c,t in(('rg','gallop','grey',1.),('rw','walk','brown',1.),('hd','gallop','brown',1.),('cw','walk','grey',0.),('cg','gallop','grey',0.)): cv2.imwrite(f'{sys.argv[1]}/{k}{i}.png',W(wolf(p,g,c,tail=t),0,1300))
        wr.S=3.55
        cv2.imwrite(f'{sys.argv[1]}/mw{i}.png',W(man(p)));cv2.imwrite(f'{sys.argv[1]}/mr{i}.png',W(man(p,True,((.30,.52,.42),(.62,.80,.90),(.30,.33,.40)))))
        cv2.imwrite(f'{sys.argv[1]}/ms{i}.png',W(man(p,False,MARCH,'march')));cv2.imwrite(f'{sys.argv[1]}/mc{i}.png',W(man(p,True,MARCH,'charge')));cv2.imwrite(f'{sys.argv[1]}/mp{i}.png',W(man(p,False,PUSH,'push')));cv2.imwrite(f'{sys.argv[1]}/ww{i}.png',W(man(p,False,WOMAN,'woman')));q=W(man(p,False,((.4,.4,.4),(.4,.4,.4),(.62,.68,.72)),'legs'));cv2.imwrite(f'{sys.argv[1]}/lg{i}.png',q)
