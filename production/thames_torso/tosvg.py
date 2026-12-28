"""Saves every painted person as an editable SVG: one named layer per moving part (head, arm...) over the body. python3 tosvg.py OUTDIR key..."""
import sys,os,re,vtracer
from concurrent.futures import ProcessPoolExecutor
from kit import *
def part(rgba):
    a=(np.clip(rgba,0,1)*255).astype(np.uint8);a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA);s=vtracer.convert_pixels(a.tobytes(),a.shape[1],a.shape[0],vtracer.Config(filter_speckle=4,color_precision=6,layer_difference=14,path_precision=1))
    return re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',s,flags=re.S)
def one(k,out):
    cv2.setNumThreads(1);a=art(k).copy();x0,y0,W0=art(k,box=True);H0=load(k).shape[0];h,w=a.shape[:2];G=[];b=a.copy()
    for i,o in enumerate(puppet.J.get(k,())):
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array([(u*W0/10-x0,v*H0/10-y0) for u,v in o['poly']],np.int32)],255);p=a.copy();p[...,3]*=(m>0);b[...,3]*=(m==0);G.append((f"part{i+1}",part(p)))
    G=[('body',part(b))]+G;open(f'{out}/{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'+''.join(f'<g id="{n}">{s}</g>' for n,s in G)+'</svg>');return k,round(os.path.getsize(f'{out}/{k}.svg')/1e6,2)
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    with ProcessPoolExecutor(3) as E:
        for r in E.map(one,sys.argv[2:],[o]*len(sys.argv[2:])): print(*r)
