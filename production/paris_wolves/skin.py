"""One painted wolf (art/wmaster.png), moved by the wolfrig skeleton. Every step, run, dig and howl shows the same coat, so colour and shading never change.
frames(gait,n,...) -> list of premultiplied BGRA pictures, 1300x800, ground line and centre as in wolfrig."""
import cv2,numpy as np,functools,os
import wolfrig as wr
from wolfrig import S,WW,HH,ORG,_m,HEAD,EAR,R
D_=os.path.dirname(os.path.abspath(__file__));RAW=os.environ.get('KRZ_RAW',f'{D_}/art')
SRC='rw1'                                                  # the master painting
px=lambda P:np.asarray(P,np.float64)*S+ORG
def rast(mp,Q,P,shape=(HH,WW)):
    """Write into mp the source position for every pixel of the target quad P (source quad Q)."""
    P=np.asarray(P,np.float32)+np.float32((0,PAD[0]));shape=mp.shape;Q=np.asarray(Q,np.float32);x0,y0=np.floor(P.min(0)).astype(int)-1;x1,y1=np.ceil(P.max(0)).astype(int)+2;x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,shape[1]),min(y1,shape[0])
    if x1<=x0 or y1<=y0: return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.fillConvexPoly(m,np.round((P-(x0,y0))*16).astype(np.int32),1,cv2.LINE_8,4);m=cv2.dilate(m,np.ones((3,3),np.uint8))>0
    A=np.c_[P,np.ones(4)];C,*_=np.linalg.lstsq(A,Q,rcond=None);yy,xx=np.nonzero(m);mp[yy+y0,xx+x0]=(np.c_[xx+x0,yy+y0,np.ones(len(xx))]@C).astype(np.float32)
PAD=[0]                                                    # extra head room above the picture, for the howl
def new(): return np.full((HH+PAD[0],WW,2),-999.,np.float32)
def pull(tex,mp): return cv2.remap(tex,mp[...,0],mp[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
def strip(l,k):
    C,w=l;C=np.asarray(C);d=np.gradient(C,axis=0);d=cv2.blur(d,(1,3),borderType=cv2.BORDER_REPLICATE);n=np.stack([-d[:,1],d[:,0]],1)/np.maximum(np.hypot(*d.T),1e-6)[:,None];return px(C-n*(w*k)[:,None]),px(C),px(C+n*(w*k)[:,None])
def warp_strip(A,B,k=1.35):
    mp=new();a=strip(A,k);b=strip(B,k)
    for i in range(len(A[0])-1):
        for u,v in((0,1),(1,2)): rast(mp,[a[u][i],a[v][i],a[v][i+1],a[u][i+1]],[b[u][i],b[v][i],b[v][i+1],b[u][i+1]])
    return mp
GX=np.arange(-95,132,6.);GY=np.arange(-160,-14,6.)
def tt(x,y):
    a=np.interp(x,[-48,-22,5,28,44,60,76,90],[.05,.3,.6,.9,1,1.3,1.8,2]);b=np.interp(x,[-46,-28,-8,14,36,66,76,88,98],[0,.15,.45,.75,1,1,1.2,1.7,2]);v=np.clip((y+112)/56,0,1);return a*(1-v)+b*v
def grid(D): return np.array([[px(D['sk'](x,y,tt(x,y))) for x in GX] for y in GY])
def warp_grid(a,b):
    mp=new()
    for i in range(a.shape[0]-1):
        for j in range(a.shape[1]-1): rast(mp,[a[i,j],a[i,j+1],a[i+1,j+1],a[i+1,j]],[b[i,j],b[i,j+1],b[i+1,j+1],b[i+1,j]])
    return mp
def rigid(tex,o0,F0,o1,F1):
    """Move a stiff piece (head, paw) from frame (o0,F0) to (o1,F1)."""
    M=F1@F0.T;t=px(o1)-M@px(o0)+(0,PAD[0]);return cv2.warpAffine(tex,np.c_[M,t],(WW,HH+PAD[0]),flags=cv2.INTER_LINEAR)
el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def solid():
    """Master painting on the rig canvas: colour and one closed, fully opaque body mask."""
    i=cv2.imread(f'{RAW}/{SRC}.png').astype(np.float32)/255;i=cv2.resize(i,(WW,HH),interpolation=cv2.INTER_CUBIC).clip(0,1);d=1-i.min(2);w=cv2.morphologyEx((d>.10).astype(np.uint8),cv2.MORPH_CLOSE,el(4));w=np.pad(1-w,1,constant_values=1);n,l=cv2.connectedComponents(w,connectivity=4);b=(l!=l[0,0])[1:-1,1:-1].astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_OPEN,el(1));n,l,st,_=cv2.connectedComponentsWithStats(b);b=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    core=cv2.erode(b,el(3)).astype(np.float32);a=np.clip(np.maximum(core,np.clip(d*1.35,0,1)*cv2.dilate(b,el(1))),0,1);return np.clip((i-(1-a[...,None]))/np.maximum(a[...,None],.05),0,1),a
G0=1/8;TAIL=((318,262),(262,330),(214,420),(165,520),(103,640))
# centre lines of the painted near legs (point number on the rig limb -> pixel), and the one clean standing paw used for all four feet
LINE=dict(h={16:(460,475),20:(443,510),24:(412,548),28:(385,580),32:(358,616),36:(362,645),40:(376,668),44:(390,692),48:(405,722)},f={12:(779,466),16:(762,520),20:(775,558),24:(793,585),28:(812,615),32:(840,648),36:(872,670),40:(902,688)})
PAW=((366,692),(432,692),(450,700),(470,735),(462,752),(410,757),(366,746))
@functools.lru_cache(1)
def parts():
    D=wr.pose(G0,'walk');col,a=solid();T=(_m(wr.fur(D['tor'],3.8,7,'t'))>.5).astype(np.uint8);near=[i for i,l in enumerate(D['legs']) if not l[0]];far=[i for i,l in enumerate(D['legs']) if l[0]]
    yy,xx=np.mgrid[0:HH,0:WW]
    LM=[np.maximum(_m(l[2]),_m(l[3])) for l in D['legs']];hm=np.maximum(_m(wr.spl(D['head'],6)),np.maximum(_m(D['ear']),_m(D['ear2'])));tail=_m(D['tail']);out={}
    # legs: the painted leg, crisp where it stands free, melting into the body higher up
    inT=cv2.GaussianBlur(cv2.erode(T,el(6)).astype(np.float32),(0,0),6)
    for n,i in(('h',near[0]),('f',near[1])):
        g=(LM[i]>.5).astype(np.uint8);kn=px(D['legs'][i][2][0])[28 if n=='h' else 20,1];hard=np.where(yy>kn+(0 if n=='h' else 30),cv2.dilate(g,el(17)),cv2.dilate(g,el(5))).astype(np.float32)*a;oth=np.zeros((HH,WW),np.float32)
        for j in range(4):
            if j!=i: oth=np.maximum(oth,LM[j])
        hard*=1-np.clip(cv2.dilate((oth>.5).astype(np.uint8),el(1)).astype(np.float32)-cv2.dilate(g,el(7)),0,1);soft=cv2.GaussianBlur(cv2.dilate(g,el(3)).astype(np.float32),(0,0),4.5);m=hard*(1-inT)+np.minimum(soft,1)*inT
        m=m*np.clip(np.interp(yy,[262,300,328,391,455,508,561,598,599],[440,452,474,511,521,509,469,426,2000])+5-xx,0,3)/3 if n=='h' else m;J=px(D['legs'][i][2][0]);dr=J[10]-J[0];dr/=np.hypot(*dr);sd=((xx-J[0,0])*dr[0]+(yy-J[0,1])*dr[1])/S;m=m*(1-inT*(1-np.clip((sd-0)/11,0,1)));
        if n=='h': yb,xb,y0_,xr=[430,455,480,505,530,560,600,640,700],[306,338,372,392,392,368,320,318,364],535,[520,470,415,440,480]
        else: yb,xb,y0_,xr=[505,530,560,590,620,650,680,700],[695,695,706,723,753,783,822,843],545,[850,860,880,930,960]
        lb=np.clip((xx-np.interp(yy,yb,xb)+1)/2,0,1);lb=np.where(yy<yb[0],1,lb);free=np.clip((yy-y0_)/10,0,1);full=a*lb*(xx<np.interp(yy,[540,580,640,690,760],xr));m=m*lb*(1-free)+full*free;out[n]=np.dstack([col*m[...,None],m]).astype(np.float32);out[n+'l']=D['legs'][i][2]
        C,w=D['legs'][i][2];C=np.array(C);k,xy=zip(*sorted(LINE[n].items()));xy=(np.array(xy,float)-ORG)/S;t=np.arange(len(C));f0=np.clip((t-k[0]+4)/4,0,1)[:,None];C=C*(1-f0)+np.stack([np.interp(t,k,xy[:,q]) for q in(0,1)],1)*f0;out[n+'l']=(C,w)
        P=np.zeros((HH,WW),np.uint8);cv2.fillPoly(P,[np.array(PAW)],1);P=P*np.clip((yy-693)/12,0,1)*a;out[n+'p']=(np.dstack([col*P[...,None],P]).astype(np.float32),(np.array((405.,743.))-ORG)/S,R(0))
    # body: legs and head lifted off, coat filled in behind them
    leg=np.maximum(LM[near[0]],LM[near[1]]);top=cv2.erode((a>.5).astype(np.uint8),np.vstack([np.ones((34,3)),np.zeros((33,3))]).astype(np.uint8));XH=(np.stack([(xx-ORG[0])/S,(yy-ORG[1])/S],-1)-D['hp'])@D['eyed'];hole=np.maximum(cv2.dilate((leg>.3).astype(np.uint8),el(9))*top,cv2.dilate((hm>.3).astype(np.uint8),el(9))*((XH[...,0]>-3)|((XH[...,1]<-12)&(XH[...,0]>-16))));U=np.stack([(xx-ORG[0])/S,(yy-ORG[1])/S],-1);box=((U[...,0]>-64)&(U[...,0]<-14)&(U[...,1]>-74)&(U[...,1]<-36))|((U[...,0]<-58)&(U[...,1]>-94)&(U[...,1]<-50));hole=np.maximum(hole,box.astype(np.uint8));bodym=np.maximum(T,cv2.dilate(T,el(9))*(a>.5)*(1-hole));q=4;sm=cv2.resize(col,None,fx=1/q,fy=1/q,interpolation=cv2.INTER_AREA);hs=cv2.resize(hole|(1-bodym),(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
    f=cv2.inpaint((sm*255).astype(np.uint8),hs,6,cv2.INPAINT_TELEA).astype(np.float32)/255;f=cv2.GaussianBlur(cv2.resize(f,(WW,HH),interpolation=cv2.INTER_CUBIC),(0,0),5);hb=np.clip(cv2.GaussianBlur(hole.astype(np.float32),(0,0),4)*1.0,0,1)[...,None]
    x0=int(px([(-10,0)])[0,0]);det=col-cv2.GaussianBlur(col,(0,0),12);sh=np.roll(det,-int(38*S),1);sh2=np.roll(det,int(52*S),1);fl=lambda s:np.where((np.roll(hole,s,1)|np.roll(1-bodym,s,1))[...,None]>0,0,np.roll(det,s,1));dt=np.where(xx[...,None]<x0,fl(-int(40*S)),fl(int(48*S)))
    c2=col*(1-hb)+np.clip(f+dt*.9,0,1)*hb;ma=np.where(hole>0,T,bodym).astype(np.float32);ma=np.where(hole>0,cv2.GaussianBlur(ma,(0,0),.8),a*cv2.dilate(bodym.astype(np.uint8),el(2)));ed=cv2.GaussianBlur(np.clip(T-cv2.erode(T,el(3)),0,1).astype(np.float32),(0,0),.8)*cv2.erode(hole,el(2))*(XH[...,0]<-3);c2=c2*(1-ed[...,None]*.9);out['b']=np.dstack([c2*ma[...,None],ma]).astype(np.float32);out['bg']=grid(D)
    # head
    H=cv2.dilate((hm>.5).astype(np.uint8),el(9)).astype(np.float32);ear=cv2.dilate((np.maximum(_m(D['ear']),_m(D['ear2']))>.5).astype(np.uint8),el(26)).astype(np.float32);X=(np.stack([(xx-ORG[0])/S,(yy-ORG[1])/S],-1)-D['hp'])@D['eyed'];H=np.maximum(H,ear*(X[...,1]<-7))*a;nb=np.clip((X[...,0]+14)/10,0,1);nb=np.maximum(nb,np.clip((-X[...,1]-7)/4,0,1));H=H*nb;out['H']=(np.dstack([col*H[...,None],H]).astype(np.float32),D['hp'],D['eyed'])
    # tail: follows its own painted centre line
    C=np.array(TAIL,float);C=wr.spl((C-ORG)/S,8,False);C=np.vstack([C,(np.array(TAIL[-1])-ORG)/S]);w=np.interp(np.linspace(0,1,len(C)),[0,.25,.6,.85,1],[9,11,12,8,1.5]);tl=(C,w);g=(_m(tl)>.5).astype(np.uint8);oth=np.maximum(LM[near[0]],0);cov=(cv2.dilate((oth>.4).astype(np.uint8),el(8))|T)&cv2.dilate(g,el(6));tm=np.maximum(cv2.dilate(g,el(9)).astype(np.float32)*a*(1-cov),(cov&g).astype(np.float32))
    fi=cv2.inpaint((col*255).astype(np.uint8),cov,5,cv2.INPAINT_TELEA).astype(np.float32)/255;tc=np.where(cov[...,None]>0,fi,col);tm=cv2.GaussianBlur(tm,(0,0),.6);out['t']=np.dstack([tc*tm[...,None],tm]).astype(np.float32);out['tl']=tl;return out
def over(c,p): c*=1-p[...,3:];c+=p;return c
def shade(p,k): q=p.copy();q[...,:3]*=k;return q
def retail(t,n,k=1.35):
    """The rig's tail line, resampled and as long as the painted tail."""
    C,w=t;C=np.asarray(C);u=np.linspace(0,1,n);v=np.linspace(0,1,len(C));C=np.stack([np.interp(u,v,C[:,j]) for j in(0,1)],1);C=C[0]+(C-C[0])*k;return C,np.interp(u,[0,.25,.6,.85,1],[9,11,12,8,1.5])
def ribs():
    """Starved flank: a few curved strokes with a shadow behind each, on the body coat."""
    b=parts()['b'].copy();D=wr.pose(G0,'walk');k=np.zeros((HH,WW),np.float32);k2=k.copy()
    for i in range(7):
        x=-14+i*8.2;P=[(x+3,-97+i*.5),(x-2.5,-88),(x-4,-78),(x-1,-68+i*1.2)];q=wr.spl([D['sk'](a,c,tt(a,c)) for a,c in P],8,False);k=np.maximum(k,_m(q,5));k2=np.maximum(k2,_m(q+(2.4,0),17))
    k=cv2.GaussianBlur(k,(0,0),1.1)*.72;k2=cv2.GaussianBlur(k2,(0,0),5)*.42;m=b[...,3:];b[...,:3]=b[...,:3]*(1-k2[...,None]*.6)*(1-k[...,None]*.85);return b
def scar(tex):
    p,o,F_=tex;p=p.copy();k=np.zeros((HH,WW),np.float32)
    for P in([(11,-13),(14,-5),(19,4),(22,9)],): k=np.maximum(k,_m(o+np.array(P,float)@F_.T,4))
    k=np.vstack([np.zeros((p.shape[0]-HH,WW),np.float32),k]);k=(cv2.GaussianBlur(k,(0,0),.9)*p[...,3])[...,None];p[...,:3]=p[...,:3]*(1-k*.8)+np.array((.30,.30,.40),np.float32)*k*.8;return p,o,F_
@functools.lru_cache(4)
def head(mouth,sc):
    Z=parts();t=Z['H']
    if mouth and os.path.exists(f'{RAW}/hwl.png'): t=openmouth()
    return scar(t) if sc else t
def openmouth():
    """The same head with the mouth open, taken from the howling picture."""
    i=cv2.imread(f'{RAW}/hwl.png').astype(np.float32)/255;i=cv2.resize(i,(WW,HH+240),interpolation=cv2.INTER_CUBIC).clip(0,1);D=howl(1.);d=1-i.min(2);w=np.pad(1-cv2.morphologyEx((d>.10).astype(np.uint8),cv2.MORPH_CLOSE,el(4)),1,constant_values=1);n,l=cv2.connectedComponents(w,connectivity=4);b=(l!=l[0,0])[1:-1,1:-1].astype(np.uint8);a=np.maximum(cv2.erode(b,el(3)).astype(np.float32),np.clip(d*1.35,0,1)*cv2.dilate(b,el(1)));col=np.clip((i-(1-a[...,None]))/np.maximum(a[...,None],.05),0,1)
    yy,xx=np.mgrid[0:HH+240,0:WW];X=(np.stack([(xx-ORG[0])/S,(yy-240-ORG[1])/S],-1)-D['hp'])@D['eyed'];nb=np.maximum(np.clip((X[...,0]+14)/10,0,1),np.clip((-X[...,1]-9)/3,0,1))*(np.hypot(X[...,0]-12,X[...,1])<48);H_=a*nb;t=np.dstack([col*H_[...,None],H_]).astype(np.float32);M=np.eye(2);return _shift(t),D['hp'],D['eyed']
def _shift(t):
    """Move the tall picture so that the head lies inside the normal canvas (offset kept by the caller)."""
    return t
def crumbs(c,D):
    """Loose fur splinters under the groin and behind the thigh are shaved off (only things thinner than any limb)."""
    x,y=px(np.array(D['rig'][0]))+(0,PAD[0]);x0,x1,y0,y1=max(int(x-44*S),0),int(x+40*S),int(y+22*S),int(y+58*S);q=c[y0:y1,x0:x1];h,w=q.shape[:2];k=int(5*S)|1
    P=cv2.copyMakeBorder((q[...,3]>.35).astype(np.uint8),60,60,60,60,cv2.BORDER_REPLICATE);P=cv2.dilate(cv2.morphologyEx(P,cv2.MORPH_OPEN,el(k)),el(int(1.6*S)|1)).astype(np.float32)[60:-60,60:-60];yy,xx=np.mgrid[0:h,0:w]
    v=np.clip(yy/(4*S),0,1)*np.clip((h-1-yy)/(4*S),0,1)*np.clip((w-1-xx)/(4*S),0,1);q*=(1-v*(1-cv2.GaussianBlur(P,(0,0),.8)))[...,None]
def rump(c,D):
    """Tailless wolf: the torn fur edge left by the missing tail becomes one smooth thigh line with a small stump, inked like the rest."""
    hip=np.array(D['rig'][0]);x,y=px(hip)+(0,PAD[0]);x0,x1,y0,y1=int(x-46*S),int(x-2*S),int(y-24*S),int(y+48*S);x0=max(x0,0);q=c[y0:y1,x0:x1];a=(q[...,3]>.5).astype(np.uint8);h,w=a.shape
    P=cv2.copyMakeBorder(a,60,60,60,60,cv2.BORDER_REPLICATE);k=int(7*S)|1;P=cv2.morphologyEx(P,cv2.MORPH_OPEN,el(k));P=cv2.morphologyEx(P,cv2.MORPH_CLOSE,el(k));g=cv2.GaussianBlur(P.astype(np.float32),(0,0),2.6*S)[60:-60,60:-60];m=np.clip((g-.5)*2.6*S*1.6+.5,0,1)
    yy,xx=np.mgrid[0:h,0:w];v=np.clip(yy/(6*S),0,1)*np.clip((h-1-yy)/(9*S),0,1)*np.clip((w-1-xx)/(9*S),0,1);t=q[...,3]*(1-v)+m*v
    bad=((q[...,3]<.97)&(t>.02)).astype(np.uint8);bad=cv2.dilate(bad,el(3));f=cv2.inpaint((q[...,:3]/np.maximum(q[...,3:],.05)*255).clip(0,255).astype(np.uint8),bad,5,cv2.INPAINT_TELEA).astype(np.float32)/255
    e=np.clip(t-cv2.erode(t.astype(np.float32),el(int(1.5*S)|1)),0,1);e=cv2.GaussianBlur(e.astype(np.float32),(0,0),.8)*v;f=f*(1-e[...,None]*.95)+np.array((.07,.07,.08),np.float32)*e[...,None]*.95;t=t.astype(np.float32)[...,None];q[...]=np.dstack([f*t,t])
def stump(c,D):
    """What is left of Courtaud's tail: a short, blunt, tufted stub growing out of the back line, painted like the body."""
    hip,_,Fh,_2=D['rig'];a0=np.array(D['tail'][0])[:8];d=a0[-1]-a0[0];d=d/np.hypot(*d);q_=np.deg2rad(-D.get('td',0));d=np.array([d[0]*np.cos(q_)-d[1]*np.sin(q_),d[0]*np.sin(q_)+d[1]*np.cos(q_)]);d=d+np.array([-.55,.12]);d/=np.hypot(*d);nrm=np.array([-d[1],d[0]])
    C0=hip+Fh@np.array([-8.,-5.]);TIP=33.;yy,xx=np.mgrid[0:c.shape[0],0:WW];U=np.stack([(xx-ORG[0])/S,(yy-PAD[0]-ORG[1])/S],-1)-C0;u=U@d;v=U@nrm;v=v+.0065*u*u                      # nrm points up-left: v>0 is the lower side here
    if nrm[1]<0: v=-v
    # outline: thick root, blunt end with four uneven tufts
    P=np.array([(-6,-10.5),(6,-10),(16,-9.4),(24,-8.6),(29,-7),(33.5,-6.6),(31,-3.6),(36,-1.2),(32,1.4),(34.5,4.8),(29.6,5.2),(28,8.6),(20,9.6),(10,11),(2,12.5),(-6,13)],float)
    PQ=np.vstack([wr.spl(P[:5],6,False),wr.spl(P[4:12],3,False),wr.spl(P[11:],6,False)]);G=C0+PQ[:,:1]*d+(PQ[:,1:]-.0065*PQ[:,:1]**2)*(nrm if nrm[1]>=0 else -nrm)
    big=np.zeros(c.shape[:2],np.uint8);pp=px(G)+(0,PAD[0]);cv2.fillPoly(big,[np.round(pp*16).astype(np.int32)],255,cv2.LINE_AA,4);m=big.astype(np.float32)/255
    ys,xs=np.nonzero(m>.01);R_=(slice(max(ys.min()-8,0),ys.max()+9),slice(max(xs.min()-8,0),xs.max()+9));m,u,v=m[R_],u[R_],v[R_]
    q=c[R_];x,y=px(hip+Fh@np.array([4.,2.]))+(0,PAD[0]);z=c[int(y)-14:int(y)+14,int(x)-14:int(x)+14];base=np.median((z[...,:3]/np.maximum(z[...,3:],.05)).reshape(-1,3),0)
    n=cv2.resize(np.random.default_rng(5).random((7,9)).astype(np.float32),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC);col=np.ones(m.shape+(3,),np.float32)*base*(1.03+.10*(n-.5))[...,None]
    edge=v+1.2*np.sin(u*.55);col*=np.where(edge>3.5,.78,1.)[...,None];col*=np.where((edge<-5.)&(u<27),.90,1.)[...,None]      # wash: darker back, one shadow plane below
    li=np.zeros_like(m)
    for q0,q1,vv,sl in((8,14,-6,.16),(14,21,-3.5,.18),(19,26,-6.2,.10),(10,17,.6,.2),(20,27,1.4,.12),(13,19,5.6,.16),(23,29,-1.6,.05),(22,27,5.2,.1)):
        t=np.clip((u-q0)/(q1-q0),0,1);li=np.maximum(li,np.clip((.62*(1-t*.75)-abs(v-vv-sl*(u-q0)))*S*.9+.5,0,1)*((u>q0)&(u<q1)))
    col*=(1-.85*li)[...,None]
    e=np.clip(m-cv2.erode(m,el(int(1.1*S)|1)),0,1);col=col*(1-e[...,None]*.94)+np.array((.06,.06,.07),np.float32)*e[...,None]*.94
    w=m*np.clip((u+3.+1.5*np.sin(v*.9))/6,0,1);w=w[...,None];q[...]=q*(1-w)+np.dstack([col,np.ones(m.shape,np.float32)])*w
def draw(D,tail=True,far=.62,rib=False,sc=False,mouth=False):
    """The painted wolf in the pose D (a wolfrig pose)."""
    Z=parts();c=np.zeros((HH+PAD[0],WW,4),np.float32)
    if tail: over(c,pull(Z['t'],warp_strip(Z['tl'],retail(D['tail'],len(Z['tl'][0]),D.get('tk',1.35)),1.5)))
    def leg(i,k):
        l=D['legs'][i];n='f' if l[1] else 'h';tx,t0,R0=Z[n+'p'];toe,q=D['toes'][i];pw=rigid(tx,t0,R0,toe,R(q));o=np.zeros_like(c);over(o,pull(Z[n],warp_strip(Z[n+'l'],l[2],1.5)));over(o,pw);over(c,shade(o,k))
    for i,l in enumerate(D['legs']):
        if l[0]: leg(i,far)
    over(c,pull(ribs() if rib else Z['b'],warp_grid(Z['bg'],grid(D))))
    for i,l in enumerate(D['legs']):
        if not l[0]: leg(i,1.)
    tx,o0,F0=head(mouth,sc);M=D['eyed']@F0.T;t=px(D['hp'])-M@(px(o0)+(0,tx.shape[0]-HH))+(0,PAD[0]);over(c,cv2.warpAffine(tx,np.c_[M,t],(WW,HH+PAD[0]),flags=cv2.INTER_LINEAR))
    if not tail: rump(c,D)
    crumbs(c,D)
    if not tail: stump(c,D)
    c=np.clip(c,0,1);n,l,st,_=cv2.connectedComponentsWithStats((c[...,3]<.9).astype(np.uint8));ok=(st[:,4]<(4*S)**2);ok[0]=False;pin=ok[l]
    if pin.any():                                           # pinholes
        pin=cv2.dilate(pin.astype(np.uint8),el(3));f=cv2.inpaint((c[...,:3]/np.maximum(c[...,3:],.05)*255).clip(0,255).astype(np.uint8),pin,3,cv2.INPAINT_TELEA).astype(np.float32)/255;c[pin>0]=np.dstack([f,np.ones(f.shape[:2],np.float32)])[pin>0]
    yy,xx=np.mgrid[0:c.shape[0],0:WW];X=(np.stack([(xx-ORG[0])/S,(yy-PAD[0]-ORG[1])/S],-1)-D['hp'])@D['eyed']
    z=(X[...,0]>-34)&(X[...,0]<0)&(X[...,1]>-30)&(X[...,1]<4);al=c[...,3];cl=cv2.morphologyEx((al>.6).astype(np.uint8),cv2.MORPH_CLOSE,el(13));g=(cl>0)&z&(al<.97)
    if g.any():                                             # no see-through gap between ear and nape
        y0,x0=[max(v.min()-24,0) for v in np.nonzero(g)];y1,x1=[v.max()+24 for v in np.nonzero(g)];q=c[y0:y1,x0:x1];m=g[y0:y1,x0:x1].astype(np.uint8);bad=((m>0)|(q[...,3]<.97)).astype(np.uint8);f=cv2.inpaint((q[...,:3]/np.maximum(q[...,3:],.05)*255).clip(0,255).astype(np.uint8),bad,4,cv2.INPAINT_TELEA).astype(np.float32)/255;w=cv2.GaussianBlur(m.astype(np.float32),(0,0),.7)[...,None];q[...,:3]=q[...,:3]+f*(1-q[...,3:])*w;q[...,3:]=q[...,3:]+(1-q[...,3:])*w
    return c
# ---------------------------------------------------------------- free poses
rad=np.deg2rad
def body(hip,sho,feet,neck=8,head=4,flex=0.,tail=(128,-9,0.),td=0):
    """Pose from joint positions: hip and shoulder (x,y), feet=(near hind, far hind, near fore, far fore) each (x,y,fold 0..1)."""
    hip,sho=np.array(hip,float),np.array(sho,float);d=sho-hip;pit=np.arctan2(d[1]+2,d[0]);Fh,Fs=R(pit-flex),R(pit+flex);nk=rad(neck);Fn=R(pit*.4+nk);nb=np.array([60.,-104.])
    def sk(x,y_,t):
        a=hip+Fh@np.array([x+50,y_+88]);b=sho+Fs@np.array([x-46,y_+86])
        if t<=1: return a*(1-t)+b*t
        n0=sho+Fs@np.array([nb[0]-46,nb[1]+86]);c=n0+Fn@(np.array([x,y_])-nb);return b*(2-t)+c*(t-1)
    n0=sho+Fs@np.array([nb[0]-46,nb[1]+86]);hp=n0+Fn@(np.array([93.,-122.])-nb);Fd=R(pit*.3+nk*.45+rad(head)+rad(6));legs=[];toes=[]
    for i,(x,y,q) in enumerate(feet):
        fr=i>=2;far=i%2;toe=np.array([x,y],float)
        if fr:
            up=np.array([-.10-.95*np.sin(min(q,1.3)*1.35),-np.cos(min(q,1.3)*1.35)]);w_=toe+up*15;a=sho+Fs@np.array([2.,18.]);e,w_=wr.ik(a,w_,30,33,1);toe=w_-up*15;legs.append((far,fr,wr.limb([sho+Fs@np.array([4.,2.]),a,e,(e+w_)/2,w_,toe+np.array([0,-3])],[14,14,9.5,6.2,4.8,4.4]),wr.paw(toe,min(q,1.2)*1.1)));toes.append((toe,min(q,1.2)*1.1))
        else:
            t=.42+.75*min(q,1.25);up=np.array([-np.sin(t),-np.cos(t)]);hk=toe+up*27;a=hip+Fh@np.array([2.,4.]);k,hk=wr.ik(a,hk,36,37,-1);toe=hk-up*27;legs.append((far,fr,wr.limb([hip+Fh@np.array([-1.,-3.]),a+(k-a)*.45,k,(k+hk)/2,hk,(hk+toe)/2,toe+np.array([0,-3])],[13,19,13.5,7.4,5.2,4.6,4.6]),wr.paw(toe,min(q,1.2)*.9)));toes.append((toe,min(q,1.2)*.9))
    T=[hip+Fh@np.array([-12.,-6.])];a0=rad(tail[0])
    for i in range(4): T.append(T[-1]+15*np.array([np.cos(a0),np.sin(a0)]));a0+=rad(tail[1])+rad(8)*np.sin(tail[2]-i*.7)
    H=lambda P:hp+np.asarray(P,float)@Fd.T
    return dict(td=td,sk=sk,hp=hp,toes=toes,rig=(hip,sho,Fh,Fs),tor=np.array([sk(*p) for p in wr.TORSO]),head=H(HEAD),ear=H(EAR),ear2=H(np.array(EAR,float)+(-6,1)),eyed=Fd,legs=legs,tail=wr.limb(T,[5,8.5,10,7.5,1.2]))
def dig(p):
    """Front paws scrape in turn, nose close to the hole, shoulders rocking, hind legs braced. p = 0..1"""
    w=2*np.pi;f=[]
    for k in(0,.5):
        u=(p+k)%1
        if u<.5: v=u/.5;x,y,q=84-62*v,3+6*np.sin(np.pi*v),.15+.5*v                  # claws pull the earth back
        else: v=(u-.5)/.5;x,y,q=22+62*v*v*(3-2*v),3-15*np.sin(np.pi*v),.65+.25*np.sin(np.pi*v)-.5*v
        f.append((x+(4 if k else 0),y,q))
    b=2.2*np.sin(2*w*p);return body((-52,-86+b*.5),(42,-66-b),[(-66,0,0),(-38,0,0),f[0],f[1]],neck=30+4*np.sin(2*w*p+1),head=22+5*np.sin(2*w*p),tail=(150+8*np.sin(w*p),-9,w*p))
def howl(u,b=0.):
    """u: 0 = standing, 1 = head thrown back; b = slow breath -1..1"""
    return body((-50,-87),(46,-90+1.2*u+.7*b),[(-54,0,0),(-30,0,0),(52,0,0),(38,0,0)],neck=8-52*u+1.5*b,head=4-20*u,tail=(122+6*u,-9,b))
def look(q): return body((-50,-87),(46,-90),[(-54,0,0),(-30,0,0),(52,0,0),(38,0,0)],neck=2+10*np.sin(q),head=2+5*np.sin(q+.6),tail=(144,-9,q),td=20)
SHOW=dict(walk=lambda u:wr.pose(u,'walk'),gallop=lambda u:dict(wr.pose(u,'gallop'),tk=1.12),trot=lambda u:wr.pose(u,'trot'),creep=lambda u:wr.pose(u,'creep'),dig=dig,howl=lambda u:howl(min(1,u*1.4),np.sin(u*9)),look=lambda u:look(u*6.283))
# ---------------------------------------------------------------- the wolves of the film: name -> pose list, coat
COAT=dict(pack=(1.,(1,1,1)),court=(.35,(.74,.77,.79)),night=(.55,(.86,.66,.55)),hound=(1.25,(.62,.86,1.12)))
def _k(pose,n,coat='pack',**k): return dict(pose=pose,n=n,coat=coat,k=k)
W_,G_,C_=SHOW['walk'],SHOW['gallop'],SHOW['creep']
KIND=dict(rw=_k(W_,24),rg=_k(G_,16),tw=_k(W_,24,rib=True),cw=_k(W_,24,'court',tail=False,sc=True),cg=_k(G_,16,'court',tail=False,sc=True),hd=_k(G_,16,'hound'),nw=_k(W_,24,'night'),ng=_k(G_,16,'night'),nc=_k(C_,24,'night'),rc=_k(C_,24),
 dg=_k(dig,12),lk=_k(SHOW['look'],36),lc=_k(SHOW['look'],36,'court',tail=False,sc=True),ln=_k(SHOW['look'],36,'night'),hw=_k(None,28),ht=_k(None,28,rib=True),hn=_k(None,28,'night'),hc=_k(None,28,'court',tail=False,sc=True))
def hound(p,D):
    """Hunting dog: drooping ears instead of pointed ones and a red collar."""
    yy,xx=np.mgrid[0:p.shape[0],0:WW];X=(np.stack([(xx-ORG[0])/S,(yy-PAD[0]-ORG[1])/S],-1)-D['hp'])@D['eyed'];u,v=X[...,0],X[...,1];p=p.copy()
    top=np.interp(u,[-24,-16,-6,4,13,18],[-9,-12,-14.2,-14.6,-12,-9]);cutm=np.clip((top-v)*S+.5,0,1)*((u>-30)&(u<16)&(v>-40))
    p*=(1-cv2.GaussianBlur(cutm.astype(np.float32),(0,0),.7))[...,None]
    ln=np.clip(1.6-abs(v-top)*S/1.6,0,1)*np.clip((u+17)/3,0,1)*np.clip((15-u)/3,0,1);ln=(cv2.GaussianBlur(ln.astype(np.float32),(0,0),.7))[...,None];p[:]=p*(1-ln)+np.array((.06,.06,.07,1),np.float32)*ln
    def shape(Q,col,w=2.6):
        Q=np.array(Q,float)@D['eyed'].T+D['hp'];Q=(Q*S+ORG+(0,PAD[0]));m=np.zeros(p.shape[:2],np.uint8);cv2.fillPoly(m,[np.round(Q*16).astype(np.int32)],255,cv2.LINE_AA,4);b=cv2.dilate(m,el(int(2*w)|1)).astype(np.float32)[...,None]/255;m=m.astype(np.float32)[...,None]/255
        g=(1-.22*np.clip((u+8)/12,0,1))[...,None];p[:]=p*(1-b)+np.array((.06,.06,.07,1),np.float32)*b;p[...,:3]=p[...,:3]*(1-m)+np.array(col,np.float32)*g*m
    shape([(-19,-7),(-15.5,-8.6),(-8.5,19),(-12.5,20.5)],(.16,.16,.66))
    E_=wr.spl(np.array([(-9,-12),(-2,-12.5),(1.5,-7),(1,2),(-1,11),(-6,15.5),(-11,11),(-12.5,2),(-12,-6)],float),8,True);shape(E_,(.17,.27,.42));return p
def coat(p,name):
    s,m=COAT[name];g=p[...,:3].mean(-1,keepdims=True);q=p.copy();eye=cv2.GaussianBlur(np.clip((p[...,2]-p[...,0]-.38)*8,0,1),(0,0),1.)[...,None];q[...,:3]=np.clip(g+(p[...,:3]-g)*s,0,None)*np.array(m,np.float32)*(1-eye)+p[...,:3]*eye;q[...,:3]=np.minimum(q[...,:3],p[...,3:]);return q
class Frames:
    """All pictures of one action, kept once on disk and shared by every render process."""
    def __init__(s,k):
        import tempfile,hashlib
        d=os.environ.get('KRZ_CACHE',tempfile.gettempdir()+'/krz_skin');os.makedirs(d,exist_ok=True);h=hashlib.md5(open(__file__,'rb').read()+open(wr.__file__,'rb').read()+b''.join(str(os.path.getmtime(f'{RAW}/{q}.png')).encode() for q in(SRC,'hwl') if os.path.exists(f'{RAW}/{q}.png'))).hexdigest()[:8];p=f'{d}/{k}_{h}.npy'
        if not os.path.exists(p):
            K=KIND[k];L=[];hz=k in('hw','hn','hc','ht');PAD[0]=240 if hz else 0
            for i in range(K['n']):
                if hz: u=min(1,i/11);D=howl(u*u*(3-2*u),np.sin((i-12)/16*2*np.pi) if i>=12 else 0.);q=draw(D,mouth=u>.62,**K['k'])
                else:
                    D=K['pose'](i/K['n'])
                    if K['coat']=='hound': D['tk']=.62
                    q=draw(D,**K['k'])
                q=coat(q,K['coat']);q=hound(q,D) if K['coat']=='hound' else q;L.append((np.clip(q,0,1)*255+.5).astype(np.uint8))
            PAD[0]=0;t=f'{p}.{os.getpid()}.npy';np.save(t,np.array(L));os.replace(t,p)
        s.a=np.load(p,mmap_mode='r')
    def __len__(s): return len(s.a)
    def __getitem__(s,i): return np.asarray(s.a[i]).astype(np.float32)/255
if __name__=='__main__':
    import sys
    R_=[]
    for g in sys.argv[2:]:
        r=[]
        for i in range(8): p=cv2.resize(draw(SHOW[g](i/8)),(520,320),interpolation=cv2.INTER_AREA);r.append(p[...,:3]+(1-p[...,3:])*np.array((.75,.55,.45)))
        R_+=[np.hstack(r[:4]),np.hstack(r[4:])]
    cv2.imwrite(sys.argv[1],np.vstack(R_)*255)
