"""Jointed 1888 figures, side view facing right: pose guides for the painted steps (8 drawings a cycle).
ms constable walking, mw man carrying the bundle, ww navvy pushing the barrow, lg carpenter with candle, mr gentleman running, mc woman running.
(The two-letter names are the slots the Paris Wolves engine already knows.)"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[f'{D}/../paris_wolves',f'{D}/../gevaudan_sample']
from manrig import *
from manrig import mfoot,_m,_tex
SKIN=(.62,.74,.90);HEAD=[None]
SPEC=dict(ms=((.50,.97),45),mw=((.47,.93),45),ww=((.45,.92),44),lg=((.45,.92),43),mr=((.46,.92),50),mc=((.45,.92),42))   # neck point in the head picture, height in units (a person is about 170)
import functools
@functools.lru_cache(8)
def head(who):
    os.environ['KRZ_RAW']=f'{D}/art'
    import fx;fx.RAW=f'{D}/art';a=fx.ink('hd_'+who);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>.25).astype(np.uint8));a[...,3]*=l==1+np.argmax(st[1:,4]);ys,xs=np.nonzero(a[...,3]>.4);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32);a[...,:3]*=a[...,3:];return (a,*SPEC[who])
def fig(ph,who):
    run=who in('mr','mc');d,a,b,lift=(.36,34,-44,42) if run else (.60,28,-28,13);w=2*np.pi
    y=-92-(5*np.cos(2*w*(ph-.62)) if run else 2.2*np.cos(2*w*(ph-.30)))+(4 if run else -5);lean=rad(dict(mr=13,mc=11,ww=11,mw=1,lg=5).get(who,2));hip=np.array([0.,y]);up=lambda x,h:hip+R(lean)@np.array([x,-h]);bo=y+92
    top,leg_,hatc=dict(ms=((.36,.24,.17),(.33,.22,.16),(.34,.22,.15)),mw=((.42,.38,.36),(.24,.22,.21),(.16,.15,.15)),ww=((.62,.56,.48),(.36,.50,.60),(.25,.38,.33)),lg=((.25,.48,.66),(.20,.27,.36),(.22,.34,.45)),mr=((.36,.50,.38),(.55,.54,.52),(.14,.13,.13)),mc=((.40,.24,.45),(.52,.40,.33),(.20,.25,.32)))[who]
    slv=dict(ww=(.66,.60,.52),lg=(.80,.90,.95)).get(who,top)
    c=np.zeros((HH,WW,3),np.float32);A=np.zeros((HH,WW),np.float32);n1,_=_tex('man')
    def lay(P,k,sh=1.):
        nonlocal c,A
        m=_m(P);o=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));q=np.array(k,np.float32)*sh*(1+(n1[...,None]-.5)*.4);c=c*(1-o[...,None])+q*m[...,None]+.05*(o-m)[...,None];A=np.maximum(A,o)
    def leg(p,sh):
        x,yy,q=mfoot(p,d,a,b,lift);ank=np.array([x,yy-7])+(-10*np.sin(max(q,0)),-13*np.sin(max(q,0)));kn,ank=ik(hip,ank,46,46,-1);lay(limb([hip,(hip+kn)/2,kn,(kn+ank)/2,ank],[12,11.5,9.5,9,8]),leg_,sh)
        F=np.array([(-7,-7),(-2,-10),(6,-6),(17,-1),(18,3),(14,6),(-7,6)],float);lay(spl(F@R(q).T+ank,5),(.13,.15,.17),sh)
    def hand(h,sh): lay(spl(h+np.array([(-6,-5),(1,-7),(7,-5),(8,0),(7,6),(0,7),(-6,5)]),4),SKIN,sh)
    def arm(p,sh):                                           # free arm: swings from the shoulder, the elbow only ever bends forwards
        q=(rad(46) if run else rad(22))*np.cos(w*p);s=up(1,55);e=s+30*np.array([np.sin(q),np.cos(q)]);f=q+(rad(88) if run else rad(20)+rad(8)*np.cos(w*p));h=e+27*np.array([np.sin(f),np.cos(f)]);hand(h+(h-e)*.14,sh);lay(limb([s,e,h],[10,9,7]),slv,sh)
    def reach(h,sh):
        s=up(1,55);e,h=ik(s,np.asarray(h,float),30,28,1);lay(limb([s,e,h-(h-e)*.12],[10,9,7]),slv,sh);hand(h,sh)
    def torso():
        sw=5*np.sin(2*w*ph)+(8 if run else 2)
        if who=='mc':
            g=9*np.sin(w*ph);K=[]                              # the skirt drapes over the lifted knee
            for p in(ph+.5,ph):
                x,yy,q=mfoot(p,d,a,b,lift);ank=np.array([x,yy-7])+(-10*np.sin(max(q,0)),-13*np.sin(max(q,0)));kn,_=ik(hip,ank,46,46,-1);K+=[kn+(12,-10),kn+(17,4),kn+(15,24),kn+(-10,24)]
            H_=cv2.convexHull(np.array([up(-13,8),up(13,8),up(20,-14),(34,-26),(-34-abs(g),-24),(-30,-44)]+K,np.float32))[:,0];lay(spl(H_[::-1],4),leg_)
        if 0: lay(spl([up(-12,6),up(12,6),up(27,-24),(40+abs(g),-44),(44+abs(g),-24),(4,-17),(-34-abs(g)*1.3,-22),(-30-abs(g),-42),up(-20,-20)],6),leg_)
        L=dict(ms=-20,mw=-50,mr=-42).get(who,-4);fl=0 if L>-10 else 7 if L>-30 else 11
        lay(spl([up(-14,57),up(0,64),up(13,57),up(16,32),up(14,8),up(14+fl+sw*.3,L),up(0,L-4),up(-14-fl-sw*.7,L+1),up(-15,8),up(-16,34)],6),top)
        if who=='ms': lay(limb([up(-15,6),up(15,6)],[2.8,2.8]),(.14,.24,.36))
    def bundle(): 
        o=up(37,30);t=np.linspace(0,6.28,17)[:-1];lay(spl(np.stack([o[0]+27*np.cos(t)*(1+.05*np.sin(3*t)),o[1]+20*np.sin(t)],1),3),(.32,.26,.34));lay(limb([o+(-24,2),o+(0,6),o+(25,-1)],[1.3,1.3,1.3]),(.62,.74,.80));lay(limb([o+(2,-19),o+(5,0),o+(2,19)],[1.3,1.3,1.3]),(.62,.74,.80))
    if who=='mw': reach(up(52,14),.62)
    elif who=='ww': reach((47,-83+bo*.4),.62)
    elif who=='mc': arm(ph,.62)
    else: arm(ph,.62)
    if who=='mc': leg(ph+.5,.62);leg(ph,1.);torso()
    else: leg(ph+.5,.62);leg(ph,1.);torso()
    # head: the one painted side-view head of this person, set on the neck (the same drawing in every step)
    img,(u,v),hu=head(who);hh,hw=img.shape[:2];k=hu*wr.S/hh;q=lean*.35+rad(1.2)*np.sin(2*w*ph);n=up(1.5,58)*wr.S+wr.ORG;cs,sn=np.cos(q)*k,np.sin(q)*k;T=np.array([[cs,-sn,0],[sn,cs,0.]]);T[:,2]=n-T[:,:2]@np.array([u*hw,v*hh]);l_=max(1,int(1/k/1.2));pre=cv2.GaussianBlur(img,(0,0),.35/k) if k<.8 else img;L_=cv2.warpAffine(pre,T,(WW,HH),flags=cv2.INTER_LINEAR);fd=np.clip(1-(np.mgrid[0:hh,0:hw][0]/hh-(.76 if who in('ms','mw') else .80 if who=='ww' else .86))/.08,0,1).astype(np.float32)[...,None];HEAD[0]=cv2.warpAffine(pre*fd,T,(WW,HH),flags=cv2.INTER_LINEAR);c=c*(1-L_[...,3:])+L_[...,:3];A=np.maximum(A,L_[...,3])
    lay(limb([up(-9,62),up(0,58.5),up(9,60)],[3.6,4.2,3.6]),dict(ww=(.16,.18,.62),lg=(.80,.90,.95)).get(who,top))      # collar
    # near arm and what it holds
    if who=='mw': bundle();reach(up(40,12),1.)
    elif who=='ww': reach((43,-79+bo*.4),1.)
    elif who=='lg': p_=up(43,34);lay(np.array([p_+(-3,-20),p_+(3,-20),p_+(3,2),p_+(-3,2)]),(.80,.92,.96));lay(limb([p_+(-8,3),p_+(8,3)],[1.8,1.8]),(.20,.35,.42));reach(p_+(-1,8),1.)
    else: arm(ph+.5,1.)
    return np.dstack([np.clip(c,0,1),A]).astype(np.float32)
if __name__=='__main__':
    G=f'{D}/art/guide';os.makedirs(G,exist_ok=True);wr.S=3.05;R_=[]
    for k in sys.argv[2:] or ('ms','mw','ww','lg','mr','mc'):
        r=[]
        for i in range(8):
            g=on_white(fig(i/8,k))[:,200:1000]*255.;cv2.imwrite(f'{G}/{k}{i}.png',g.clip(0,255).astype(np.uint8));cv2.imwrite(f'{G}/{k}{i}_h.png',(HEAD[0][:,200:1000]*255).round().astype(np.uint8));r.append(cv2.resize(g,(300,300)))
        R_.append(np.hstack(r))
    cv2.imwrite(sys.argv[1],np.vstack(R_))
