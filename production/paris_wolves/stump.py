"""Courtaud means bobtail: cut the painted tail off courtaud.png, leave a blunt stump, re-ink the outline -> courtaud2.png"""
import cv2,numpy as np
i=cv2.imread('art/courtaud.png');P=lambda q:(739+q[0]/2,150+q[1]/2);S=8
def spline(q,n=14):
    q=np.array(q,float);o=[]
    for a in range(len(q)-1):
        p0,p1,p2,p3=q[max(a-1,0)],q[a],q[a+1],q[min(a+2,len(q)-1)]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return np.array(o+[q[-1]])
thigh=[P(q) for q in[(317,372),(323,410),(322,455),(316,515),(303,575),(292,625),(290,655),(296,688),(312,722),(334,756),(351,784)]]
cut=[P(q) for q in[(371,346),(372,360),(365,368),(357,384),(346,378),(336,392),(317,372)]]          # ragged blunt end
T=spline(thigh);poly=np.vstack([cut,T,[P((372,784)),P((372,920)),P((600,920)),P((600,330)),P((376,336))]])
big=np.zeros((i.shape[0]*4,i.shape[1]*4),np.uint8);cv2.fillPoly(big,[np.int32(poly*4)],255);m=cv2.resize(big,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255.
o=i*(1-m)+253*m
ln=np.zeros_like(big);wv=lambda p:np.int32(p*4)
cv2.polylines(ln,[wv(T)],False,255,18,cv2.LINE_AA);cv2.polylines(ln,[wv(np.array([P((368,336))]+cut))],False,255,16,cv2.LINE_AA)
r=np.random.default_rng(3)
for k in range(6,len(T)-40,9):                                    # fur ticks along the thigh, like the original line
    a=T[k];cv2.line(ln,tuple(wv(a)),tuple(wv(a+[r.uniform(3,6),r.uniform(6,10)])),255,8,cv2.LINE_AA)
l=cv2.resize(ln,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_AREA)[...,None]/255.;o=o*(1-l)+18*l
cv2.imwrite('art/courtaud2.png',o.astype(np.uint8))
