"""Group pictures that really walk: the painted legs are cut away below each hem and replaced by the painted walk cycle 'lg', one phase per person; wheels turn, loads swing."""
from show import *
import show
# legs (hip u, ground v, person height as share of picture height, phase) far to near; cut (u0,u1,v) = remove everything below v; keep = boxes that survive; wheels (u,v,ru,rv)
GR={
 'procession':dict(legs=((.235,.925,.65,0.),(.505,.90,.62,.37),(.752,.90,.60,.7)),cut=((0,1,.752),),keep=()),
 'refugees':dict(legs=((.625,.875,.69,0.),(.826,.88,.50,.4)),cut=((.50,.76,.742),(.72,1,.806)),keep=(),wheels=((.1637,.7786,.053,.107),(.4258,.781,.059,.108))),
 'polecarry':dict(legs=((.275,.90,.70,0.),(.715,.90,.71,.45)),cut=((0,.425,.742),(.425,.545,.845),(.545,.585,.80),(.585,1,.738)),keep=(),swing=(.43,.585,.285,.507)),
 'hunters':dict(legs=((.225,.86,.67,.5),(.47,.84,.62,0.)),cut=((0,.34,.665),(.34,.54,.645),(.5,1,.565)),keep=()),
 'villagers':dict(legs=((.155,.855,.73,.1),(.355,.855,.72,.55),(.525,.86,.75,.3),(.655,.855,.71,.8),(.82,.855,.70,.05)),cut=((0,.295,.738),(.295,.44,.740),(.44,.585,.738),(.585,.735,.735),(.735,1,.722)),keep=((.236,.6,.304,.768),(.77,.70,1,.87)),rods=((.432,.695,.350,.838,.0065,(.36,.55,.74)),(.690,.73,.672,.828,.0075,(.36,.52,.68)),(.738,.72,.716,.858,.0085,(.36,.52,.68)))),
 'barrow':dict(legs=((.375,.83,.72,.5),(.185,.86,.78,0.)),cut=((0,.29,.655),(.28,.385,.70)),keep=((.24,.45,.36,.655),),shadow=.90,wheels=((.4124,.796,.058,.118),)),
 'ploughman':dict(legs=((.215,.86,.76,0.),),cut=((0,.33,.685),(.295,.335,.575),(.335,.385,.605),(.385,1,0.)),keep=()),
 'spears2':dict(legs=((.165,.87,.74,.0),(.37,.865,.72,.4),(.575,.86,.70,.75)),cut=((0,.27,.650),(.27,.45,.648),(.45,1,.640)),keep=()),
 'hiker':dict(legs=((.505,.945,.90,0.),),cut=((0,1,.585),),keep=((.385,.55,.49,.645),(.61,.55,.68,.645)),skin=True),
 'dance':dict(legs=((.17,.835,.52,0.),(.35,.905,.62,.5),(.655,.905,.62,.2),(.845,.85,.52,.7)),cut=((0,.25,.728),(.25,.42,.755),(.42,.56,.80),(.56,.77,.785),(.77,1,.728)),keep=(),flip=(2,3)),
}
def wheel(c,x,y,rx,ry,q):
    e=np.linspace(0,2*np.pi,48);E=lambda r:np.stack([x+rx*r*np.cos(e),y+ry*r*np.sin(e)],1);I=(.08,.07,.08)
    fill(c,E(1.0),I,1);fill(c,E(.93),(.42,.55,.68),1);fill(c,E(.76),I,1);fill(c,E(.70),(.20,.24,.29),1)
    for i in range(10): a=q+i*np.pi/5;d=np.array([rx*np.cos(a),ry*np.sin(a)]);p=np.array([x,y]);poly(c,[p+d*.1,p+d*.74],rx*.16,I,1);poly(c,[p+d*.1,p+d*.73],rx*.085,(.46,.58,.70),1)
    for i in range(5): a=q+i*np.pi/2.5+.3;d=np.array([rx*np.cos(a),ry*np.sin(a)]);p=np.array([x,y]);poly(c,[p+d*.77,p+d*.93],rx*.05,I,1)
    fill(c,E(.20),I,1);fill(c,E(.14),(.40,.52,.64),1)
NF=16
def hem(P,U,V,g,h0):
    """Cut line that follows the painted hem: the darkest smooth path from left to right within a narrow band round each cut height."""
    h,w=P.shape[:2];Y=np.full(w,1e6);dark=np.zeros(w,bool);L=(P[...,:3].mean(2)*P[...,3]+.62*(1-P[...,3])).astype(np.float32);L=cv2.GaussianBlur(L,(0,0),1.2);b=int(.032*h0)
    for u0,u1,v in g['cut']:
        X=np.nonzero((U[0]>=u0)&(U[0]<u1))[0]
        if not len(X): continue
        c0=int(np.argmin(abs(V[:,0]-v)))
        if v<=0: Y[X]=np.minimum(Y[X],0);continue
        lo,hi=max(c0-b,0),min(c0+b,h);C=L[lo:hi][:,X]+.10*((np.arange(lo,hi)-c0)/b)[:,None]**2;n=hi-lo;D=C.copy();B=np.zeros(C.shape,int);K=3
        for i in range(1,len(X)):
            q=np.stack([np.r_[np.full(max(0,d),9e9),D[max(0,-d):n-max(0,d),i-1],np.full(max(0,-d),9e9)]+.012*abs(d) for d in range(-K,K+1)]);j=q.argmin(0);B[:,i]=j-K;D[:,i]+=q[j,np.arange(n)]
        r=int(D[:,-1].argmin());R=np.zeros(len(X),int)
        for i in range(len(X)-1,-1,-1): R[i]=r;r=r-B[r,i]
        R+=lo;t=max(3,int(.0042*h0));Y[X]=np.minimum(Y[X],R+t);dark[X]=L[R,X]<.42
    return np.arange(h)[:,None]>=Y[None],dark
@functools.lru_cache(8)
def group(k):
    """Sixteen finished pictures of one step cycle, premultiplied, cropped like art(k); with world scale of one person."""
    a=art(k);g=GR[k];x0,y0,_=art(k,box=True);h0,w0=load(k).shape[:2];h,w=a.shape[:2];pad=int(.06*h0);pw=int(.13*h0);P=np.zeros((h+pad,w+2*pw,4),np.float32);P[:h,pw:pw+w]=a;h+=pad;w+=2*pw;x0-=pw;V=((np.arange(h)+y0)/h0)[:,None];U=((np.arange(w)+x0)/w0)[None]
    kp=np.zeros((h,w),bool);cu=np.zeros((h,w),bool)
    for u0,v0,u1,v1 in g['keep']: kp|=(U>=u0)&(U<u1)&(V>=v0)&(V<v1)
    if g.get('skin'): kp&=cv2.dilate(cv2.morphologyEx(((P[...,2]-P[...,0]>.09)&(P[...,2]>.55)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))),np.ones((9,9)))>0
    cu,dk=hem(P,U,V,g,h0)
    B=P.copy();B[...,3]*=~(cu&~kp);sw=None
    n_,l_,st_,_c=cv2.connectedComponentsWithStats((B[...,3]>.25).astype(np.uint8));bad=np.nonzero(st_[:,4]<.0012*h*w)[0];B[...,3]*=~cv2.dilate(np.isin(l_,bad[bad>0]).astype(np.uint8),np.ones((5,5))).astype(bool)
    if 'shadow' in g: B[...,3]*=~((V>g['shadow'])|((V>.868)&(U>.455)))
    if 'swing' in g: u0,u1,v,uc=g['swing'];m=((U>=u0)&(U<u1)&(V>=v)).astype(np.float32);sw=pm(np.dstack([B[...,:3],B[...,3]*m]));B[...,3]*=1-m;piv=(uc*w0-x0,v*h0-y0)
    e=cv2.dilate((cu&~kp).astype(np.uint8),np.ones((max(5,h0//150)*2+1,1)))[...,None]*.88*(~dk)[None,:,None];B[...,:3]=B[...,:3]*(1-e)+np.array((.08,.07,.08))*e;B=B.astype(np.float32)   # ink line along the new hem
    B=pm(B);L=cycle('lg')[0];O_=[];cell=L[0].shape[1];S0=3.55*cell/800
    for i in range(NF):
        c=np.zeros((H,W,3),np.float32);A=np.zeros((H,W,3),np.float32)
        def lay(p,M): put(c,p,M);q=p.copy();q[...,:3]=q[...,3:];put(A,q,M)
        for n,(u,v,H_,ph) in enumerate(g['legs']):
            s=H_*h0/200/S0*1.02;fl=n in g.get('flip',());p=L[int(((i/NF+ph)%1)*len(L))];lay(p,np.array([[-s if fl else s,0,u*w0-x0+(s if fl else -s)*cell/2],[0,s,v*h0-y0-.9*cell*s],[0,0,1.]]))
        bob=-1.6*np.cos(4*np.pi*(i/NF-.30))*g['legs'][0][2]*h0/200;T=mv(0,bob)
        if sw is not None: lay(sw,T@rot(.045*np.sin(2*np.pi*i/NF),*piv))
        for u1,v1,u2,v2,r_,co in g.get('rods',()):
            q=tr(T,[(u1*w0-x0,v1*h0-y0),(u2*w0-x0,v2*h0-y0)])
            for z_,cc in((r_*w0+5,(.08,.07,.08)),(r_*w0,co)): poly(c,q,z_,cc,1,.8);poly(A,q,z_,(1,1,1),1,.8)
        lay(B,T)
        for u,v,ru,rv in g.get('wheels',()):
            for t in(c,): wheel(t,u*w0-x0,v*h0-y0,ru*w0,rv*h0,-0.);
            wheel(A,u*w0-x0,v*h0-y0,ru*w0,rv*h0,0.);A[:]=np.maximum(A,0);e=((U-u)/ru)**2+((V-v)/rv)**2<1.0;A[:h,:w][e]=1
        O_.append(np.dstack([np.clip(c[:h,:w],0,1),np.clip(A[:h,:w,0],0,1)]).astype(np.float32))
    return O_,g['legs'][-1][2]*h0/200,w0,h0,x0,y0
class Walk(Pic):
    """A painted group walking through the scene. It is at x at second tm; pace 1 = one full step pair a second; back=distance multiplier (0 = in place)."""
    def __init__(s,k,x,y,w,t0,t1,tm=None,rate=1.,go=1.,ph=0.):
        super().__init__(k,x,y,w,t0,live=0,quiet=True);s.t0,s.t1=F(t0),F(t1);s.tm=F(tm if tm is not None else t1);s.r=rate;s.go=go;s.p0=ph;s.k=k;s.act=lambda f,q:mv(s.dx(f),0);s.t_on=-1
    def dx(s,f): return 0. if STUB or show.STUB else (f-s.tm)/24*s.r*100*group(s.k)[1]*s.w/s.aw*s.go
    def draw(s,c,f,cam):
        if not s.t0<=f<s.t1: return
        if 'aw' not in s.__dict__: a=art(s.k);s.aw,s.ah=a.shape[1],a.shape[0]
        L,u,w0,h0,x0,y0=group(s.k);k=s.w/s.aw;i=((f-s.t0)/24*s.r+s.p0)%1;p=L[int(i*NF)];A=cam@s.matrix(f)@np.array([[k,0,s.x-s.w/2],[0,k,s.y-s.ah*k],[0,0,1.]])@mv(-int(.13*h0),0);o=min(1,(f-s.t0+1)/5,(s.t1-f)/5);put(c,p,A,o)
        if GR[s.k].get('wheels'):                            # wheels turn with the distance covered
            for u_,v_,ru,rv in GR[s.k]['wheels']: X,Y=tr(A,[(u_*w0-x0,v_*h0-y0)])[0];z=A[0,0];wheel(c,X,Y,ru*w0*z,rv*h0*z,s.dx(f)/max(rv*h0*k,1)) if o==1 else 0
        if s.eyes and o==1:
            for j,(x,y,p) in enumerate(blink.patches(s.key)):
                if blink.shut(s.bt+str(j),f): put(c,p,A@mv(x-x0,y-y0))
class TorchMan(Cyc):
    """Marching soldier whose pole burns at the tip."""
    def draw(s,c,f,cam):
        super().draw(c,f,cam)
        if not s.t0+3<=f<s.t1-3: return
        a=f-s.t0;per=s.str[1]/s.r;x=s.x+(0 if s.stay else s.d*a/per*s.str[0]*s.w)+s.d*.172*s.w;y=s.y-.815*s.w
        if not hasattr(s,'fl'): s.fl=Flame(x,y,s.w*.16,s.t0+3)
        s.fl.x,s.fl.y=x,y;s.fl.g.__dict__.update(x=x,y=y-s.w*.06);s.fl.draw(c,f,cam,(0,0))
class Flag:
    """White flag with a red cross on a pole, waving."""
    def __init__(s,x,y,w,t0,t1,vx=0.,pole=520): s.v=(O[0]+x,O[1]+y,w,F(t0),F(t1),vx,pole);s.sfx=[]
    def draw(s,c,f,cam):
        x,y,w,a,b,vx,pl=s.v
        if not a<=f<b: return
        o=min(1,(f-a+1)/6,(b-f)/6);x=x+vx*(f-a);u=np.linspace(0,1,26);wv=lambda q:np.sin(q*7-f*.38)*w*.055*np.maximum(q,0)**.6;h=w*.56;top=np.stack([x-u*w,y+wv(u)+u*w*.05],1);bot=np.stack([x-u*w*.98,y+h+wv(u-.08)+u*w*.05],1)
        poly(c,tr(cam,[(x,y-30),(x,y+pl)]),15*cam[0,0],(.08,.07,.09),o);poly(c,tr(cam,[(x,y-30),(x,y+pl)]),9*cam[0,0],(.26,.38,.52),o);P=np.vstack([top,bot[::-1]]);fill(c,tr(cam,P),(.90,.94,.96),o);C=lambda p,q:top*(1-p)+bot*p
        fill(c,tr(cam,np.vstack([C(.42,0),C(.60,0)[::-1]])),(.16,.14,.74),o);i,j=11,15;fill(c,tr(cam,np.vstack([top[i:j+1],bot[i:j+1][::-1]])),(.16,.14,.74),o)
        for k in(5,13,20): poly(c,tr(cam,[top[k],bot[min(k+1,25)]]),3*cam[0,0],(.62,.66,.70),.6*o)
        poly(c,tr(cam,np.vstack([P,P[:1]])),6*cam[0,0],(.08,.07,.09),o)
class Door:
    """City gate seen straight from the front: two oak leaves swing inwards and the camera goes through into the street behind."""
    def __init__(s,t_in,t_open,t_through,w=2700,y=0): s.t,s.a,s.b=F(t_in),F(t_open),F(t_through);s.o=np.array(O,float);s.w=w;s.y=y;s.sfx=[]
    @staticmethod
    @functools.lru_cache(1)
    def parts():
        i=load('doorfront');b,g,r=i[...,0],i[...,1],i[...,2];m=np.clip((g-np.maximum(r,b)-.10)*7,0,1).astype(np.float32);n,l,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));j=1+np.argmax(st[1:,4]);x,y,ww,hh,_a=st[j];q=cv2.dilate((l==j).astype(np.uint8),np.ones((7,7)));m=np.maximum(m*q,cv2.GaussianBlur((cv2.dilate((l==j).astype(np.uint8),np.ones((5,5)))).astype(np.float32),(0,0),1.));i=i.copy();i[...,1]=np.minimum(i[...,1],np.maximum(r,b)+.03);e=edge_fade(name='doorf',l=.05,r=.05,t=.04,b=.05)(*m.shape)
        lf=ink('doorleaf');ys,xs=np.nonzero(lf[...,3]>.5);lf=pm(lf[ys.min():ys.max()+1,xs.min():xs.max()+1]);hl=load('hallin');hl=pm(np.dstack([hl,edge_fade(name='hl2',l=.05,r=.05,t=.002,b=.05)(*hl.shape[:2])]).astype(np.float32));return pm(np.dstack([i,e*(1-m)]).astype(np.float32)),(x,y,ww,hh),lf,hl
    def draw(s,c,f,cam):
        if f<s.t-20: return
        P,(hx,hy,hw,hh),lf,hl=s.parts();g=ramp(f,s.t-18,s.t+6);k=s.w/P.shape[1];w0,h0=P.shape[1],P.shape[0];ox,oy=s.o[0]-s.w/2,s.o[1]+s.y-h0*k/2;cx,by,ty=ox+(hx+hw/2)*k,oy+(hy+hh)*k,oy+hy*k;HW,HH_=hw*k/2,hh*k;out=ramp(f,s.b,s.b+10)
        z=cam[0,0];iz=z**-.42;vx,vy=cx,by-HH_*.42;wi=HW*2*3.6*iz;ki=wi/hl.shape[1]           # the street lies further away, so it grows more slowly
        o_=1. if f>s.a-6 else 0.
        if o_: put(c,hl,cam@np.array([[ki,0,vx-wi/2],[0,ki,vy-hl.shape[0]*ki*.52],[0,0,1.]]),g)
        s.inner=(vx,vy,HW,HH_,by)
        for I in getattr(s,'inside',()): I(c,f,cam@np.array([[iz,0,vx*(1-iz)],[0,iz,vy*(1-iz)],[0,0,1.]]),s.inner)   # they stand in the street, so they grow with it
        u=np.clip((f-s.a)/(1.55*24),0,1);u=u*u*(3-2*u);q=u*1.42+.05*np.sin(u*9)*u*(1-u)
        if out<1:
            if f<s.a+2: pass
            for sd in(-1,1):
                hx_=cx+sd*HW;d=1/(1+.62*np.sin(q));fx=hx_-sd*HW*1.01*np.cos(q)*d;T,B_=ty,by;ft,fb=vy+(T-vy)*d,vy+(B_-vy)*d;h,w=lf.shape[:2]
                A=np.array([[0,0],[w,0],[w,h],[0,h]],np.float32);X=tr(cam,[(hx_,T),(fx,ft),(fx,fb),(hx_,B_)]).astype(np.float32);M=cv2.getPerspectiveTransform(A,X);v=cv2.warpPerspective(lf,M,(W,H),flags=cv2.INTER_LINEAR);sh=1-.45*np.sin(q);v[...,:3]*=sh;c*=1-v[...,3:]*(1-out)*g;c+=v[...,:3]*(1-out)*g
                if q>.05: t=.035*HW*np.sin(q);poly(c,tr(cam,[(fx,ft),(fx,fb)]),max(2,t*2*z),(.07,.07,.09),(1-out)*g)
            put(c,P,cam@np.array([[k,0,ox],[0,k,oy],[0,0,1.]]),g*(1-out))
if __name__=='__main__':
    R=[]
    for k in sys.argv[2:]:
        L=group(k)[0]
        for i in(0,3,6,10): p=L[i];q=p[...,:3]+(1-p[...,3:]);s=min(620/q.shape[1],440/q.shape[0]);q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);b=np.ones((440,620,3),np.float32);b[:q.shape[0],:q.shape[1]]=q;R.append(b)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)])*255)
