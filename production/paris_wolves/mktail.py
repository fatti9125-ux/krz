"""Courtaud at full gallop: the grey runner's painted frames with the tail taken off along the skeleton (cg0-7.png)."""
from show import *
import wolfrig as wr
from wolfrig import _m
wr.S=4.4
for i in range(8):
    p=load(f'rg{i}');h,w=p.shape[:2];D=wr.pose(i/8,'gallop');hip=D['tail'][0][0];T=_m(D['tail']);C,wd=D['tail'];T=_m((C,wd+5.));B=_m(fur_ if 0 else D['tor']);L=np.zeros_like(B)
    for far,fr,l,q in D['legs']: L=np.maximum(L,_m((l[0],l[1]+2)))
    keep=np.maximum(cv2.dilate(B,np.ones((9,9))),L);m=np.clip(T-keep,0,1)
    n0=hip+(C[len(C)//4]-hip)*.5;d=C[-1]-hip;d/=np.hypot(*d);yy,xx=np.mgrid[0:wr.HH,0:wr.WW];X=(xx-wr.ORG[0])/wr.S-n0[0];Y=(yy-wr.ORG[1])/wr.S-n0[1];m*=(X*d[0]+Y*d[1]>0)
    wide=cv2.dilate(m.astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))*(1-keep)*((X*d[0]+Y*d[1])>0)
    e=cv2.GaussianBlur(cv2.resize(wide.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA),(0,0),1)[...,None];bg=np.median(p[:8].reshape(-1,3),0);o=p*(1-e)+bg*e
    cv2.imwrite(f'{fx.RAW}/cg{i}.png',np.clip(o*255,0,255).astype(np.uint8))
