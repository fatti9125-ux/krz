"""Drawing -> layered SVG. Each body part (far arm, far leg, body, near leg, near arm, eyes) becomes its own <g>, cut at the joints in joints.py.
trace.py name...   writes svg/<name>.svg"""
import os,sys,re,json
D=os.path.dirname(os.path.abspath(__file__));os.environ.setdefault('KRZ_RAW',f'{D}/art');sys.path[:0]=[D,f'{D}/../gevaudan_sample']
import cv2,numpy as np,vtracer
from fx import ink,load
from joints import J
def cap(shape,P,r):
    m=np.zeros(shape,np.uint8)
    for a,b in zip(P[:-1],P[1:]): cv2.line(m,tuple(int(v) for v in a),tuple(int(v) for v in b),1,int(2*r),cv2.LINE_8)
    return m>0
def half(shape,p,d,off=0):
    """Pixels on the far side of the line through p, square to direction d."""
    y,x=np.mgrid[0:shape[0],0:shape[1]];d=np.array(d,float);d/=np.hypot(*d);return (x-p[0])*d[0]+(y-p[1])*d[1]>off
def disc(shape,p,r): m=np.zeros(shape,np.uint8);cv2.circle(m,(int(p[0]),int(p[1])),int(r),1,-1);return m>0
def absolute(d):
    """Any path text -> absolute M, L, C, Z only."""
    o=[];x=y=sx=sy=0.;px=py=None
    for c,b in re.findall(r'([MmLlHhVvCcSsZz])([^MmLlHhVvCcSsZz]*)',d):
        v=[float(q) for q in re.findall(r'-?(?:\d+\.?\d*|\.\d+)',b)];r=c.islower();C=c.upper();n=dict(M=2,L=2,H=1,V=1,C=6,S=4,Z=0)[C]
        if C=='Z': o.append('Z');x,y=sx,sy;continue
        for i in range(0,len(v),n):
            q=v[i:i+n]
            if C=='H': X,Y=(x if r else 0)+q[0],y;o.append(f'L{X:.1f} {Y:.1f}')
            elif C=='V': X,Y=x,(y if r else 0)+q[0];o.append(f'L{X:.1f} {Y:.1f}')
            else:
                q=[a+((x,y)[j%2] if r else 0) for j,a in enumerate(q)]
                if C=='S': q=([2*x-px,2*y-py] if px is not None else [x,y])+q
                X,Y=q[-2:]
                if C in 'CS': o.append('C'+' '.join(f'{a:.1f}' for a in q));px,py=q[2:4]
                elif C=='M' and i==0: o.append(f'M{X:.1f} {Y:.1f}');sx,sy=X,Y
                else: o.append(f'L{X:.1f} {Y:.1f}')
            if C not in 'CS': px=None
            x,y=X,Y
    return ''.join(o)
def paths(rgb,m,prec=6,step=9,speck=4):
    """Trace one masked part; returns [(fill, [closed cubic outlines])] back to front."""
    ys,xs=np.nonzero(m)
    if not len(ys): return []
    y0,x0=max(ys.min()-3,0),max(xs.min()-3,0);y1,x1=ys.max()+4,xs.max()+4;a=np.dstack([cv2.cvtColor(rgb[y0:y1,x0:x1],cv2.COLOR_BGR2RGB),(m[y0:y1,x0:x1]*255).astype(np.uint8)])
    s=vtracer.convert_pixels(a.tobytes(),a.shape[1],a.shape[0],vtracer.Config(filter_speckle=speck,color_precision=prec,layer_difference=step,path_precision=1))
    o=[]
    for t in re.findall(r'<path ([^>]*)/>',s):
        d=re.search(r' ?d="([^"]*)"',t)[1];fl=re.search(r'fill="(#\w+)"',t)[1];tr=re.search(r'translate\(([-\d.]+)[, ]+([-\d.]+)\)',t);tx,ty=(float(tr[1]),float(tr[2])) if tr else (0,0);o.append((fl,absolute(d),tx+x0,ty+y0))
    return o
def grp(id_,P,extra=''): return f'<g id="{id_}"{extra}>\n'+'\n'.join(f'<path fill="{c}" d="{d}" transform="translate({x:g},{y:g})"/>' for c,d,x,y in P)+'\n</g>\n'
def leg_ext(rgb,m,hip,knee,top,r,j_={}):
    """Continue a trouser leg upwards behind the clothes, so no gap opens when the hip swings."""
    d=np.array(hip,float)-knee;d/=np.hypot(*d);n=np.array([-d[1],d[0]]);y,x=np.nonzero(m);v=(np.c_[x,y]-knee)@d;t=v.max();k=(v>t-26)&(v<t-6);w=(np.c_[x,y][k]-knee)@n
    if not k.any(): return ''
    a,b=np.percentile(w,2)+j_.get('exi',13),np.percentile(w,98)-j_.get('exi',13);c=np.median(rgb[y[k],x[k]],0);P=[np.array(knee)+d*(t-70)+n*a,np.array(knee)+d*(t-70)+n*b,np.array(hip)+n*b*.9+d*10,np.array(hip)+n*a*.9+d*10];col=j_.get('sock') or '#%02x%02x%02x'%tuple(int(q) for q in c[::-1])
    return f'<path fill="{col}" stroke="#15110f" stroke-width="5" d="M'+' L'.join(f'{p[0]:.1f} {p[1]:.1f}' for p in P)+'Z"/>\n'
def build(k):
    j=J[k];a=ink(k,cut=j.get('cut',()));rgb=(np.clip(a[...,:3],0,1)*255).astype(np.uint8);A=a[...,3]>.5;n,l,st,_=cv2.connectedComponentsWithStats(A.astype(np.uint8));S=A.shape;v=load(k);lo,hi=v.min(2),v.max(2);yy=np.mgrid[0:S[0],0:S[1]][0];HM=np.interp(np.arange(S[1]),*zip(*j['hem']))[None] if isinstance(j.get('hem'),list) else j.get('hem',9999)
    if 'hem' in j or 'pale' in j:                                       # paper and grey floor shadow caught between the legs
        q=(lo>.70)&(hi-lo<.075)&(yy>j.get('pale',HM))|(lo>.40)&(v[...,0]-v[...,2]>.012)&(yy>j.get('shy',9999))|(lo>.48)&(hi-lo<.05)&(yy>j.get('shg',9999))
        for x0,y0,x1,y1 in j.get('keep',()): q[y0:y1,x0:x1]=False              # white socks
        n,l,st,_=cv2.connectedComponentsWithStats(q.astype(np.uint8));big=st[:,4]>220;big[0]=False;A&=~(cv2.dilate(big[l].astype(np.uint8),np.ones((3,3)))>0)&(1>0)
    n,l,st,_=cv2.connectedComponentsWithStats(A.astype(np.uint8));A&=l==1+np.argmax(st[1:,4]);p={q:np.array(v,float) for q,v in j['p'].items()};G={};ART={};ED=[];SK=[];SH=[0]
    for t in 'NF':                                                      # paper seen between the fingers
        if 'ti'+t in p:
            q=(lo>.915)&disc(S,p['ti'+t],np.hypot(*(p['ti'+t]-p['wr'+t]))*.8);n,l,st,_=cv2.connectedComponentsWithStats(q.astype(np.uint8));g=st[:,4]>25;g[0]=False;A&=~(cv2.dilate(g[l].astype(np.uint8),np.ones((3,3)))>0)
    rest=A.copy()
    rgb=cv2.bilateralFilter(rgb,7,28,5)
    for s in 'FN':
        if 'sh'+s in p:
            sh,el,wr,ti=(p[q+s] for q in('sh','el','wr','ti'));r=j.get('ra',95);c=cap(S,[sh,el,wr,ti+(ti-wr)*.35],r);L=np.hypot(*(el-sh));ax=(el-sh)/L;nm=np.array([-ax[1],ax[0]]);sec=[]
            for f_ in(.42,.55,.68):
                C=sh+ax*L*f_;v_=np.array([-w for w in range(70)]);e_=[]
                for sg in(1,-1):
                    w=0
                    while w<80 and A[int(np.clip(C[1]+sg*w*nm[1],0,S[0]-1)),int(np.clip(C[0]+sg*w*nm[0],0,S[1]-1))]: w+=1
                    e_.append(w)
                sec.append(((e_[0]-e_[1])/2,(e_[0]+e_[1])/2))
            off,R=np.median(sec,0);R=j.get('R',min(R*j.get('rk',1.04),j.get('rs',60)));sh=sh+nm*off*.6;dc=np.array([ax[0],ax[1]*j.get('tilt',.30)]);h=half(S,sh,dc);c&=cap(S,[sh,el],R*1.25)|half(S,sh+ax*L*.55,ax)
            m=A&c&h;q=ax;u_=m&~half(S,sh+q*np.hypot(*(el-sh))*.55,el-sh)&(hi>.30);cl=np.percentile(rgb[u_],68,axis=0) if u_.any() else (60,60,60)
            Y_,X_=np.mgrid[0:S[0],0:S[1]];al=(X_-sh[0])*ax[0]+(Y_-sh[1])*ax[1];pr=np.abs((X_-sh[0])*nm[0]+(Y_-sh[1])*nm[1]);lim=R+np.clip(al/L-.18,0,1)*j.get('flare',60)          # shoulder corners outside the joint's round would stick out when the arm turns
            m0=m;m=m&((pr<=lim)|(al>L*.6));n_,l_,s_,_c=cv2.connectedComponentsWithStats(m.astype(np.uint8));m=l_==1+np.argmax(s_[1:,4]);cutl=m0&~m&(al<L*.62);s=='N' and SK.append((sh,R,cl))
            cp=disc(S,sh+q*2,R)&~h;mm=m|cp;g=rgb.copy();g[cp]=cl;g[cp&~disc(S,sh+q*2,R-j.get('seam',4.5))]=(20,17,22);g[m&(cv2.dilate(cutl.astype(np.uint8),np.ones((9,9)))>0)]=(20,17,22);ART[s]=g;rest&=~m0;edge=cv2.dilate(m.astype(np.uint8),np.ones((9,9)))>0;ED.append(edge&cap(S,[sh-0*q,sh],R*1.5))
            G['arm'+s]=(mm,'')
    A0=A;A=rest.copy()
    for s in 'FN':
        if 'hp'+s in p:
            hp,kn,an,ti=(p[q+s] for q in('hp','kn','an','to'));o=p['hpN' if s=='F' else 'hpF'],p['knN' if s=='F' else 'knF'],p['anN' if s=='F' else 'anF'],p['toN' if s=='F' else 'toF'];y,x=np.mgrid[0:S[0],0:S[1]].astype(np.float32)
            def dist(Q):
                e=np.full(S,1e9,np.float32)
                for u,v in zip(Q[:-1],Q[1:]): w=v-u;t=np.clip(((x-u[0])*w[0]+(y-u[1])*w[1])/(w@w),0,1);e=np.minimum(e,np.hypot(x-u[0]-t*w[0],y-u[1]-t*w[1]))
                return e
            m=A&(y>HM)&(dist([hp,kn,an,ti])<=dist(list(o)));n_,l_,s_,_c=cv2.connectedComponentsWithStats(m.astype(np.uint8));m=l_==1+np.argmax(s_[1:,4]);G['leg'+s]=(m,'' if j.get('noext') else leg_ext(rgb,m,hp,kn,0,30,j))
    rest0=rest.copy()
    for s in 'FN':
        if 'leg'+s in G: rest&=~G['leg'+s][0]
    for t in 'NF':
        if 'sh'+t in p:                                                # no slivers of sleeve left on the body
            op=cv2.morphologyEx(rest.astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))>0;z=disc(S,p['sh'+t]+(p['el'+t]-p['sh'+t])*.55,j.get('trim',85));rest&=op|~z
    if 'hem' in j and 'hpN' in p: ov=A&(yy>HM-3)&(yy<=HM+3);rest|=ov
    n,l,st,_=cv2.connectedComponentsWithStats(rest.astype(np.uint8));rest=l==1+np.argmax(st[1:,4]);o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S[1]} {S[0]}">\n'
    if j.get('dup',1) and 'legF' in G:                                  # near leg: its own thigh with the far leg's shin and shoe, which point forwards
        def sect(m,k):
            x=np.nonzero(m[int(k[1])])[0];x=x[np.abs(x-k[0])<90];return (x.min()+x.max())/2,(x.max()-x.min())/2
        cN,wN=sect(G['legN'][0],p['knN']);cF,wF=sect(G['legF'][0],p['knF']);kr=np.clip(wN/wF,.85,1.2);yy_,xx_=np.mgrid[0:S[0],0:S[1]].astype(np.float32);dy=p['knN'][1]-p['knF'][1];tt=np.clip((yy_-p['knN'][1])/(p['anF'][1]-p['knF'][1]),0,1);sc=kr*(1-tt)+tt;mx=(cF+(xx_-cN)/sc).astype(np.float32);my=(yy_-dy).astype(np.float32);lowF=G['legF'][0]&half(S,p['knF'],(0,1),-10);lm=cv2.remap(lowF.astype(np.uint8),mx,my,0)>0;li=cv2.remap(rgb,mx,my,cv2.INTER_LINEAR)
        up=G['legN'][0]&~half(S,p['knN'],(0,1),2);SH[0]=cN-cF;g=rgb.copy();g[lm]=li[lm];g[up]=rgb[up];ART['legN']=g;G['legN']=(up|lm,'' if j.get('pelvis') else G['legN'][1])
    if j.get('pelvis') and 'legF' in G: G['legF']=(G['legF'][0],'')
    for q in('armF','legF','legN','body','armN'):
        if q=='body':
            b_=rgb.copy()
            for e in ED: b_[e&rest]=(20,17,22)
            for sh,R,cl in SK:                                          # cloth between collar and shoulder, so no paper shows when the arm hangs
                u=rest|disc(S,sh,R-3);K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(71,71));w=(cv2.morphologyEx(np.pad(u,80).astype(np.uint8),cv2.MORPH_CLOSE,K)[80:-80,80:-80]>0)&disc(S,sh,R*1.9)&half(S,sh,(0,-1),-R*.2);w|=disc(S,sh,R-3)&half(S,sh,(0,-1),-R*.2);nw=w&~rest;al_=rest|w;ed=al_&~(cv2.erode(al_.astype(np.uint8),np.ones((9,9)))>0)
                b_[nw]=cl;b_[cv2.dilate(nw.astype(np.uint8),np.ones((13,13)))>0]=np.where((rest&(b_.max(2)<60))[...,None],np.uint8(cl),b_)[cv2.dilate(nw.astype(np.uint8),np.ones((13,13)))>0];b_[ed&(nw|disc(S,sh,R*1.9)&half(S,sh,(0,-1),0))]=(20,17,22);rest=al_
            if j.get('pelvis'): pv=rest0&(yy>HM-8)&(yy<j['pelvis']);pv=cv2.erode(pv.astype(np.uint8),np.ones((1,37)))>0;o=o.replace('<g id="legF">',grp('pelvis',paths(rgb,pv))+'<g id="legF">')
            o+=grp('body',paths(b_,rest))
        elif q in G:
            P=paths(ART.get(q[3:] if q[:3]=='arm' else q,rgb),G[q][0]);o+=f'<g id="{q}">\n{G[q][1]}'+grp(q+'_art',P)[len(f'<g id="{q}_art">\n'):]
    o=o.replace('<svg ',f'<svg data-shin="{SH[0]:.1f}" ',1);open(f'{D}/svg/{k}.svg','w').write(o+'</svg>\n');print(k,o.count('<path'),'paths',len(o)//1024,'KB')
if __name__=='__main__': [build(k) for k in sys.argv[1:] or J]
