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
        x,yy,q=mfoot(p,d,a,b,lift);ank=np.array([x,yy-7])+(-10*np.sin(max(q,0)),-13*np.sin(max(q,0)));kn,ank=ik(hip,ank,46,46,-1);lay(([hip,kn,ank],),col[2],sh) if 0 else lay(limb([hip,(hip+kn)/2,kn,(kn+ank)/2,ank],[12,11,8.5,8.5,5.5]),col[2],sh)
        F=np.array([(-7,-6),(-2,-9),(6,-6),(17,-1),(18,3),(14,6),(-7,6)],float);lay(spl(F@R(q).T+ank,5),(.12,.17,.25),sh)
    def arm(p,sh):
        q=(rad(48) if run else rad(26))*np.cos(w*p);s=up(2,54);e=s+30*np.array([np.sin(q)*1.,np.cos(q)]);f=q+(rad(85) if run else rad(22));h=e+27*np.array([np.sin(f),np.cos(f)]);lay(limb([h,h+(h-e)*.16],[5.5,5]),(.62,.74,.90),sh);lay(limb([s,e,h],[10,9,7]),col[0],sh)
    arm(ph,.62);leg(ph+.5,.62);leg(ph,1.)
    sw=5*np.sin(2*w*ph)+(8 if run else 2)
    lay(spl([up(-14,56),up(0,63),up(13,56),up(17,30),up(15,8),up(23+sw*.2,-26),up(0,-32),up(-22-sw,-25),up(-16,8),up(-17,34)],6),col[0]);lay(limb([up(-16,5),up(16,5)],[2.5,2.5]),(.10,.14,.20))
    hd=up(6,80);lay(spl([hd+(12,-10),hd+(14,-4),hd+(22,2),hd+(14,6),hd+(13,13),hd+(2,14),hd+(-4,0),hd+(2,-12)],5),(.66,.78,.92));k=_m(hd+np.array([12,-2])+np.stack([1.8*np.cos(np.linspace(0,6.28,12)),1.8*np.sin(np.linspace(0,6.28,12))],1));c=c*(1-k[...,None])
    lay(spl([hd+(13,-12),hd+(3,-20),hd+(-14,-14),hd+(-30-sw,-4),hd+(-17,5),hd+(-19,22),hd+(0,30),hd+(17,24),hd+(4,12),hd+(3,-4)],5),col[1]);arm(ph+.5,1.)
    return np.dstack([np.clip(c,0,1),A]).astype(np.float32)
from wolfrig import _m,_tex
def on_white(p): return p[...,:3]+(1-p[...,3:])
if __name__=='__main__':
    import sys
    for i in range(8):
        wr.S=4.4
        p=i/8
        cv2.imwrite(f'{sys.argv[1]}/rg{i}.png',on_white(wolf(p,'gallop','grey'))*255.);cv2.imwrite(f'{sys.argv[1]}/rw{i}.png',on_white(wolf(p,'walk','brown'))*255.)
        wr.S=3.55
        cv2.imwrite(f'{sys.argv[1]}/mw{i}.png',on_white(man(p))[:,200:1000]*255.);cv2.imwrite(f'{sys.argv[1]}/mr{i}.png',on_white(man(p,True,((.30,.52,.42),(.62,.80,.90),(.30,.33,.40))))[:,200:1000]*255.)
