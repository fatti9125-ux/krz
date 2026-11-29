"""Repetition audit: for each second, is it visually close to something >=10 s earlier?
Usage: python3 -I repeat_audit.py OUT.json video1 [video2 ...]
Tiny 32x18 Lab thumbnails per second; distance = mean abs diff. Repeat if min dist to any
thumbnail at least GAP s earlier (same video list, concatenated) < THR."""
import subprocess, sys, json
import numpy as np, cv2
GAP, THR = 10, 9.0
def thumbs(v):
    p = subprocess.run(["ffmpeg","-v","error","-i",v,"-vf","fps=1,scale=32:18:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    a = np.frombuffer(p,np.uint8).reshape(-1,18,32,3)
    return [cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32) for x in a]
out, vids = sys.argv[1], sys.argv[2:]
T=[]; src=[]
for v in vids:
    t = thumbs(v); T += t; src += [(v.split('/')[-1], i) for i in range(len(t))]
T = np.stack(T); n=len(T)
D = np.abs(T[:,None]-T[None]).mean(axis=(2,3,4))
rep=[]; 
for i in range(n):
    j = [k for k in range(i-GAP+1) if k>=0]
    if j:
        k = int(np.argmin(D[i,j])); 
        if D[i,j[k]] < THR: rep.append((i,j[k],float(D[i,j[k]])))
print(f"{n} s, repeated-looking seconds: {len(rep)} ({100*len(rep)/n:.1f}%)")
json.dump({"n":n,"rep":[(src[a],src[b],d) for a,b,d in rep]},open(out,"w"))
