"""Puts the zoomed leg paintings (lgz0-3) back at their place in the walk cell: lg0-7."""
import cv2,numpy as np
for i in range(4):
    z=cv2.imread(f'art/lgz{i}.png');k=640/420;w=(z.min(2)>225).astype(np.uint8);w[0]=w[-1]=1;w[:,0]=w[:,-1]=1;l=cv2.connectedComponents(w,connectivity=4)[1];m=cv2.GaussianBlur((l!=l[0,0]).astype(np.float32),(0,0),.8)[...,None];z=z*(1-m+m*np.array([.70,.78,.83]));c=np.full((round(800*k),)*2+(3,),255,np.uint8);x,y=round(205*k),round(330*k);c[y:y+640,x:x+640]=np.minimum(255,z.astype(int)+3)
    for j in(i,i+4): cv2.imwrite(f'art/lg{j}.png',c)
