"""Puts the zoomed leg paintings (lgz0-3) back at their place in the walk cell: lg0-7."""
import cv2,numpy as np
for i in range(4):
    z=cv2.imread(f'art/lgz{i}.png');k=640/420;g=cv2.resize(cv2.imread(f'art/guide/lgz{i}.png'),(640,640)).min(2);m=cv2.GaussianBlur((g<250).astype(np.float32),(0,0),2)[...,None];z=z*(1-m+m*np.array([.70,.78,.83]));c=np.full((round(800*k),)*2+(3,),255,np.uint8);x,y=round(205*k),round(330*k);c[y:y+640,x:x+640]=np.minimum(255,z.astype(int)+3)
    for j in(i,i+4): cv2.imwrite(f'art/lg{j}.png',c)
