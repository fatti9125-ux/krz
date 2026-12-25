"""The whole film: opening minute (paris.py) + everything after it (scenes1.py, scenes2.py) as one 24 fps timeline.
full.py still OUT COLS WIDTH frames... | part OUT.mp4 a b | cues"""
import sys,paris,film
import show
from show import *
CUT=1480
def phone(c,f,cam,o):
    """The phone from the end of the opening, now lying on the same endless sheet; the camera walks away from it."""
    i=paris.frame(min(f,1499)).astype(np.float32)/255;e=int(1+240*ramp(f,CUT,CUT+7));x=np.arange(W,dtype=np.float32);y=np.arange(H,dtype=np.float32);a=np.clip(np.minimum(x,W-1-x)/e+.0,0,1)[None]*np.clip(np.minimum(y,H-1-y)/e,0,1)[:,None]
    if f<CUT+1: a[:]=1
    put(c,np.dstack([i*a[...,None],a]).astype(np.float32),cam@M(o[0],o[1])@M(-W/2,-H/2))
SC.append(Scene(61.0,lambda:[Fn(phone)],(),(0,0,1.0,0,0,1.0)))
import scenes2
TEND=scenes2.TEND;FM=Film(0,0,TEND);N=FM.N
def frame(f): return paris.frame(f) if f<CUT else FM.frame(f)
if __name__=='__main__':
    film.frame=frame;film.N=N;film.main(sys.argv)
