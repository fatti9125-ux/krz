"""Courtaud pose 6: the painter ended the raised hind leg in a curl of tail; give it the foot of pose 5, turned to the drawn angle. Pose 2 is the same half-step."""
import cv2,numpy as np
a=cv2.imread('art/cw6.png').astype(np.float32);b=cv2.imread('art/cw5.png').astype(np.float32);H,W=a.shape[:2]
P=np.array([[76,369],[115,377]],float);Q=np.array([[83,381],[128,381]],float)
u,v=P[1]-P[0],Q[1]-Q[0];t=np.arctan2(v[1],v[0])-np.arctan2(u[1],u[0]);k=np.hypot(*v)/np.hypot(*u);M=np.zeros((2,3));M[:,:2]=k*np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);M[:,2]=Q.mean(0)-M[:,:2]@P.mean(0)
foot=cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC,borderValue=(253,253,253))
def poly(p): m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[np.int32(p)],255);return cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.2)[...,None]
m=poly([(60,380),(84,379),(128,379),(136,372),(162,366),(167,380),(172,395),(180,420),(195,448),(60,448)])
yy,xx=np.mgrid[0:H,0:W];paper=np.full_like(a,253.);keep=cv2.warpAffine(cv2.fillPoly(np.zeros((H,W),np.uint8),[np.int32([(60,366),(76,366),(116,374),(140,385),(185,405),(190,452),(60,452)])],1),M,(W,H),flags=cv2.INTER_NEAREST)[...,None]
new=np.where(keep>0,foot,paper);g=(cv2.resize(cv2.imread('art/cw6.png'),(W,H)).astype(np.float32))
o=a*(1-m)+new*m;o=np.where((xx[...,None]>172)&(m>0)&(a.min(2,keepdims=True)<245),a,o)
f=cv2.GaussianBlur((keep[...,0]>0).astype(np.float32),(0,0),.7)*np.clip((250-foot.min(2))/10,0,1);n,l,st,_=cv2.connectedComponentsWithStats(((foot.min(2)>247)&(keep[...,0]>0)).astype(np.uint8));f=np.maximum(f,((keep[...,0]>0)&(cv2.morphologyEx((f>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9)))>0)))
f*=np.clip((xx-150)/6,0,1)*(yy>384);f=f[...,None];o=o*(1-f)+foot*f                  # the paw passes in front of the standing leg
o=np.ascontiguousarray(o.clip(0,255).astype(np.uint8));cv2.polylines(o,[np.int32([[142*8,369*8],[134*8,374*8],[127*8,381*8]])],False,(18,18,18),2,cv2.LINE_AA,3)
cv2.imwrite('art/cw6.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('art/cw2.png',o.clip(0,255).astype(np.uint8))
