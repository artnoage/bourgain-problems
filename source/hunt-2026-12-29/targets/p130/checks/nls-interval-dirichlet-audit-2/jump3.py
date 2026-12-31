# worst values of V_2|P'| (V_2=h/v) at the places where the sets of Step 2 begin (h ~ 64 r^2 w_4^2) and at the places where P begins; low letters (a,a,b,b), degree 10, f=y+y^2
import sys
sys.argv=['x','2','1','6','1','1']
from full import *
f=lru_cache(None)(lambda j,a,b:P(NS+NW,INF,diag(a,a,b,b,j)))
import time
t0=time.time()
for b in range(1,7):
    for a in range(1,b+1):
        best=(0,0); 
        hs=set()
        for w in range(1,b+1):
            for r in (4,6,8):
                c=64*r*r*w*w
                hs|=set(range(c-2*b-3,c+2*b+4))
            for r in (4,6,8):
                c=GAM*(r*w)**2
                hs|=set(range(c-2*b-3,c+2*b+4))
        for h in hs:
            for s in (1,-1):
                v=abs(float(f(s*h,a,b)))*h/b
                if v>best[0]: best=(v,s*h)
        P.cache_clear(); Delta.cache_clear(); ad.cache_clear(); f.cache_clear()
        print("low (%d,%d,%d,%d): max V_2|P'| = %.4g at h=%d   (%d values of h, %.0f s)"%(a,a,b,b,best[0],best[1],2*len(hs),time.time()-t0),flush=True)
