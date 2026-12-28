"""Moves the SVG people. Every outline point of every part turns round its joints (shoulder, elbow, wrist, hip, knee, ankle, neck, waist),
with a soft bend at the joint, so lines and colours stay whole. Angles in degrees: 0 = limb hangs down, + = towards the way the figure faces."""
import re,os,math,numpy as np,cairo
D=os.path.dirname(os.path.abspath(__file__))
from joints import J
SM=lambda u:(lambda v:v*v*(3-2*v))(np.clip(u,0,1))
def parse(d,tx,ty):
    """Path text -> (points, ops). ops: list of (kind, number of points)."""
    P=[];O=[]
    for c,b in re.findall(r'([MCLZ])([^MCLZ]*)',d):
        v=[float(q) for q in re.findall(r'-?[\d.]+',b)];v=np.array(v).reshape(-1,2)
        if c=='M': P+=list(v[:1]);O.append('M')
        elif c=='L': 
            for q in v: a=P[-1];P+=[a+(q-a)/3,a+(q-a)*2/3,q];O.append('C')
        elif c=='C':
            for i in range(0,len(v),3):
                a=np.array(P[-1]);b_,c_,e=v[i:i+3];L=np.hypot(*(e-a));n=max(1,int(L//28))      # long lines are split so that they can bend
                for k in range(n):
                    t0,t1=k/n,(k+1)/n;B=lambda t:(1-t)**3*a+3*(1-t)**2*t*b_+3*(1-t)*t*t*c_+t**3*e;dB=lambda t:3*(1-t)**2*(b_-a)+6*(1-t)*t*(c_-b_)+3*t*t*(e-c_);h=(t1-t0)/3;p,q=B(t0),B(t1);P+=[p+dB(t0)*h,q-dB(t1)*h,q];O.append('C')
        else: O.append('Z')
    return np.array(P,float).reshape(-1,2)+(tx,ty),''.join(O)
def load_svg(k):
    s=open(f'{D}/svg/{k}.svg').read();G={}
    for id_,b in re.findall(r'<g id="(\w+)"[^>]*>(.*?)</g>',s,re.S):
        L=[]
        for t in re.findall(r'<path ([^>]*)/>',b):
            g=lambda n,z='':(re.search(r'(?<![\w-])'+n+r'="([^"]*)"',t) or [0,z])[1];tr=re.findall(r'-?[\d.]+',g('transform','0 0'));P,O=parse(g('d'),*map(float,tr));c=[int(g('fill','#000000')[i:i+2],16)/255 for i in(1,3,5)];L.append((P,O,c,float(g('stroke-width','0'))))
        G[id_]=L
    return G
def rotp(P,o,a): c,s=np.cos(a),np.sin(a);x,y=P[...,0]-o[0],P[...,1]-o[1];return np.stack([o[0]+c*x-s*y,o[1]+s*x+c*y],-1)
def ang(a,b): d=np.subtract(b,a);return math.atan2(d[0],d[1])                 # 0 = down, + = to the right of the picture
class Part:
    def __init__(s,L): s.P=np.vstack([p for p,*_ in L]) if L else np.zeros((0,2));s.L=[];i=0
    @staticmethod
    def of(L):
        s=Part(L);i=0
        for p,o,c,w in L: s.L.append((i,o,c,w));i+=len(p)
        return s
def emit(cx,P,L,tint=None,flat=None):
    for i,O,c,w in L:
        for o in O:
            if o=='M': cx.move_to(*P[i]);i+=1
            elif o=='C': cx.curve_to(*P[i],*P[i+1],*P[i+2]);i+=3
            else: cx.close_path()
        c=flat or (c if tint is None else [min(1,a*b) for a,b in zip(c,tint)]);cx.set_source_rgb(*c)
        if w: cx.fill_preserve();cx.set_source_rgb(*(flat or (.08,.07,.06)));cx.set_line_width(w);cx.stroke()
        else: cx.fill_preserve();cx.set_line_width(.7);cx.stroke()                                     # hairline closes seams between neighbours
INK=(.085,.07,.065)
class Puppet:
    """One character. draw(cx, pose): pose is a dict of angles, see REST."""
    def __init__(s,k):
        s.k=k;s.j=J[k];s.p={q:np.array(v,float) for q,v in s.j['p'].items()};G=load_svg(k);s.G={q:Part.of(v) for q,v in G.items()};p=s.p
        shin=float(re.search(r'data-shin="([-\d.]+)',open(f'{D}/svg/{k}.svg').read())[1])
        if s.j.get('dup',1) and 'legF' in s.G:                    # near shin and shoe are the far leg's, moved to the near knee (trace.py)
            for q in('an','to'): p[q+'N']=p[q+'F']+(shin,p['knN'][1]-p['knF'][1])
        s.ground=max(p[q][1] for q in('toN','toF')) if 'toN' in p else s.j['ground'];s.mid=p['pel'];h_=s.j.get('hem',s.ground);s.hem=max(q[1] for q in h_) if isinstance(h_,list) else h_;s.W={}
        for t in 'NF':
            for a,c in(('arm',('sh','el','wr','ti')),('leg',('hp','kn','an','to'))):
                if a+t in s.G and c[0]+t in p:
                    Q=[p[q+t] for q in c];X=s.G[a+t].P;W=[]
                    for i in(1,2):                               # weight of the lower segment at elbow/knee and wrist/ankle
                        d0,d1=Q[i]-Q[i-1],Q[i+1]-Q[i];d=d0/np.hypot(*d0)+d1/np.hypot(*d1);d/=np.hypot(*d);w=s.j.get('soft',26)*(1 if i==1 else .7);W.append(SM(((X-Q[i])@d+w)/(2*w)))
                    s.W[a+t]=W
                    if a=='leg': s.W['h'+t]=SM((X[:,1]-Q[0][1]+45)/110)
        X=s.G['body'].P;s.wn=SM((p['neck'][1]+14-X[:,1])/34);s.ws=SM((p['pel'][1]-X[:,1])/(p['pel'][1]-p['chest'][1]));s.wh=np.clip((X[:,1]-p['pel'][1])/max(s.hem-p['pel'][1],1),0,1.2)
    def reach(s,t,target,hand=None,bend=1,grip=.6):
        """Arm angles that bring the palm to `target` (picture coordinates of the drawing). hand = direction of the hand; bend = side to which the elbow goes."""
        sh,el,wr,ti=(s.p[q+t] for q in('sh','el','wr','ti'));a,b,h=(np.hypot(*(v-u)) for u,v in((sh,el),(el,wr),(wr,ti)));T=np.array(target,float);ha=math.radians(hand) if hand is not None else ang(sh,T)
        w=T-np.array([math.sin(ha),math.cos(ha)])*h*grip;d=w-sh;L=min(np.hypot(*d),(a+b)*.995);L=max(L,abs(a-b)*1.05);q=ang((0,0),d);c=math.acos(np.clip((a*a+L*L-b*b)/(2*a*L),-1,1));u=q-bend*c;e=sh+np.array([math.sin(u),math.cos(u)])*a;w=sh+d/np.hypot(*d)*L;f=ang(e,w);D=math.degrees
        return D(u),D(f),D(ha)
    def limb(s,part,a,t,A):
        """A = absolute angles of the three segments (None = as drawn)."""
        c=('sh','el','wr','ti') if a=='arm' else ('hp','kn','an','to');Q=[s.p[q+t] for q in c];P=part.P;W=s.W[a+t];r=[ang(Q[i],Q[i+1]) for i in range(3)];q=[r[i] if A[i] is None else math.radians(A[i]) for i in range(3)]
        if a=='leg' and A[2] is not None: q[2]=r[2]+math.radians(A[2]-90)      # 90 = sole flat on the ground
        d=[-(q[i]-r[i]) for i in range(3)];d2=d[2]-d[1];d1=d[1]-d[0];w=lambda z:(z+math.pi)%(2*math.pi)-math.pi;d2=w(d2);d1=d1 if a=='arm' and abs(d1)<=math.pi else w(d1)
        P=rotp(P,Q[2],W[1]*d2);P=rotp(P,Q[1],W[0]*d1);P=rotp(P,Q[0],d[0]*(1 if a=='arm' else s.W['h'+t]));T=Q[3];T=rotp(T,Q[2],d2);T2=rotp(rotp(np.array([Q[2],T]),Q[1],d1),Q[0],d[0]);return P,T2[0],T2[1],d[0]+d1+d2
    def draw(s,cx,z,flat=None,tint=None,held=None):
        """z: lean, head, armN/armF (upper, fore, hand), legN/legF, sway, squash; eyes: look (x,y), lid 0..1, brow; mouth 0..1. held: {'N': fn(cx,wrist,tip,angle)}"""
        p=s.p;le=math.radians(z.get('lean',0));hd=math.radians(z.get('head',0));dx,dy=z.get('dx',0),z.get('dy',0);Lg={t:s.limb(s.G['leg'+t],'leg',t,z.get('leg'+t,(None,)*3))[0] for t in 'NF' if 'leg'+t in s.G}
        if Lg: dy+=s.ground-max(float(q[:,1].max()) for q in Lg.values())            # the lower foot always stands on the floor
        s.dy=dy
        def spine(P,w): return rotp(P,p['pel'],w*le)+(dx,dy)
        B=s.G['body'].P;sw=z.get('sway',0);wd=z.get('wide',0);B=B.copy();h=s.wh**1.4;B[:,0]+=sw*h+(B[:,0]-p['pel'][0])*wd*h
        m=z.get('mouth',0)
        if m and 'jaw' in p: y=p['jaw'][1];q=np.clip((B[:,1]-y)/14,0,1)*(np.abs(B[:,0]-p['jaw'][0])<s.j.get('jawr',46))*np.clip((p['neck'][1]-B[:,1])/26,0,1);B[:,1]+=m*s.j.get('jawd',12)*q
        B=rotp(B,p['neck'],s.wn*hd);B=spine(B,s.ws);s.hold={}
        nod=lambda P:spine(rotp(np.asarray(P,float),p['neck'],hd),1.)
        def arm(t):
            if 'arm'+t not in s.G: return
            P,wr,ti,an=s.limb(s.G['arm'+t],'arm',t,z.get('arm'+t,(None,)*3));o=z.get('sh'+t,(0,0));P,wr,ti=(spine(q+np.array(o),1.) for q in(P,wr,ti));s.hold[t]=(wr,ti);h=(held or {}).get(t);u=(held or {}).get(t+'0')
            if u: u(cx,wr,ti)
            emit(cx,P,s.G['arm'+t].L,tint,flat)
            if h: h(cx,wr,ti)
        def leg(t):
            if t in Lg: emit(cx,Lg[t]+(dx,dy),s.G['leg'+t].L,tint if t=='N' or flat else [q*.80 for q in(tint or (1,1,1))],flat)
        if 'pelvis' in s.G and not z.get('nearback') : pel=lambda:emit(cx,spine(s.G['pelvis'].P,0),s.G['pelvis'].L,tint,flat)
        else: pel=lambda:None
        if z.get('farfront'): pel();leg('F');leg('N');emit(cx,B,s.G['body'].L,tint,flat);s.face(cx,z,nod,flat,hd+le);arm('F');arm('N')
        elif z.get('nearback'): arm('N');arm('F');leg('F');leg('N');emit(cx,B,s.G['body'].L,tint,flat);s.face(cx,z,nod,flat,hd+le)
        else: arm('F');pel();leg('F');leg('N');emit(cx,B,s.G['body'].L,tint,flat);s.face(cx,z,nod,flat,hd+le);arm('N')
        return s.hold
    def face(s,cx,z,nod,flat,a):
        E=s.j.get('eyes')
        if not E or flat: return
        lx,ly=z.get('look',(0,0));lid=z.get('lid',0);br=z.get('brow',0);cr=z.get('worry',0);wd=z.get('open',1.)*s.j.get('open',.82)
        for i,(x,y,w,h) in enumerate(E):
            h=h*wd;skin=s.j['skin'];c=nod((x,y));cx.save();cx.translate(*c);cx.rotate(a);cx.scale(1,1)
            cx.save();cx.scale(w*1.35,h*1.7);cx.arc(0,0,1,0,7);cx.restore();cx.set_source_rgb(*skin);cx.fill()          # clean skin under the eye
            def alm(k): cx.move_to(-w,h*.12);cx.curve_to(-w*.55,-h*1.25*k,w*.5,-h*1.25*k,w,h*.05);cx.curve_to(w*.5,h*1.05,-w*.5,h*1.1,-w,h*.12);cx.close_path()
            o=max(0,1-lid)
            if o>.15:
                cx.save();alm(o);cx.set_source_rgb(.97,.95,.90);cx.fill_preserve();cx.clip();r=h*.62;cx.arc(lx*w*.42,ly*h*.4+h*.02,r,0,7);cx.set_source_rgb(.13,.10,.09);cx.fill();cx.arc(lx*w*.42-r*.3,ly*h*.4-r*.35,r*.24,0,7);cx.set_source_rgb(1,1,1);cx.fill();cx.restore()
                cx.set_source_rgb(*INK);cx.set_line_width(h*.36);cx.set_line_cap(1);cx.move_to(-w*1.06,h*.16);cx.curve_to(-w*.55,-h*1.3*o,w*.5,-h*1.3*o,w*1.08,h*.05);cx.stroke();cx.set_line_width(h*.13);cx.move_to(-w*.6,h*.72);cx.curve_to(-w*.3,h*.98,w*.4,h*.95,w*.75,h*.55);cx.stroke()
            else: cx.set_source_rgb(*INK);cx.set_line_width(h*.36);cx.set_line_cap(1);cx.move_to(-w,h*.2);cx.curve_to(-w*.4,h*.75,w*.4,h*.75,w,h*.15);cx.stroke()
            yb=-h*1.75-br*h*.7;q=(1 if i==0 else -1)*cr*h*.5                                                      # brow
            cx.set_source_rgb(*s.j.get('hair',INK));cx.move_to(-w*1.25,yb+h*.25+q);cx.curve_to(-w*.4,yb-h*.55,w*.5,yb-h*.5,w*1.3,yb+h*.2-q);cx.curve_to(w*.5,yb+h*.12,-w*.4,yb+h*.12,-w*1.25,yb+h*.25+q);cx.fill_preserve();cx.set_line_width(h*.14);cx.stroke();cx.restore()
# ------------------------------------------------------------ gaits
def walk(u,amp=1.,run=0.):
    """One step cycle, u in 0..1 = two steps. Returns a pose and the body height."""
    def leg(v):
        v%=1.;s=math.sin(2*math.pi*v);th=(25 if not run else 40)*amp*math.cos(2*math.pi*v);sw=max(0,-math.sin(2*math.pi*(v))) ;kn=(8+ (56 if not run else 95)*sw**1.3)*amp
        lo=th-kn;bp=lambda m,w:math.exp(-(((v-m+.5)%1-.5)/w)**2);fo=90+(16 if not run else 6)*bp(0,.09)-(40 if not run else 62)*bp(.6,.13)-(0 if not run else 34)*bp(.76,.12);return th,lo,fo
    a=(24 if not run else 50)*amp;c=math.cos(2*math.pi*u);z=dict(legN=leg(u),legF=leg(u+.5),armN=(-a*c,-a*c+12+(60 if run else 8),None),armF=(a*c,a*c+12+(60 if run else 8),None),dy=(0 if not run else -34*abs(c)),lean=2+run*9,sway=6*math.sin(4*math.pi*u),wide=.05*abs(c));return z
