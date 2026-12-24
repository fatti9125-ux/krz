import cv2,sys,glob,os,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T=[]
for f in sys.argv[4:]:
    i=cv2.imread(f); h=int(w*.8); s=min(w/i.shape[1],h/i.shape[0]); i=cv2.resize(i,None,fx=s,fy=s,interpolation=3)
    q=np.full((h,w,3),90,np.uint8); q[:i.shape[0],:i.shape[1]]=i; cv2.putText(q,os.path.basename(f)[:-4],(4,h-6),0,.5,(0,0,255),2); T.append(q)
while len(T)%c:T.append(T[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
