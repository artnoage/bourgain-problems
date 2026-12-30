# Right-angled hexagon reflection group acting on the unit circle C0, extended by one reflection in a small inner circle.
# Limit set contains C0 and all its images: a convex cocompact reflection group in H^3 with round circles in the limit set, Lambda != S^2.
import numpy as np, math
from collections import deque
gens=[(math.sqrt(2)*math.cos(math.pi*j/3),math.sqrt(2)*math.sin(math.pi*j/3),1.0) for j in range(6)]+[(0.012,0.007,0.385)]
def refl(c,g):
    (x,y,r),(a,b,R)=c,g
    dx,dy=x-a,y-b; k=R*R/(dx*dx+dy*dy-r*r)
    return (a+k*dx,b+k*dy,abs(k)*r)
def orbit(eta,start=(0.0,0.0,1.0)):
    key=lambda c:(round(c[0]/(c[2])*1e5*1.0) if False else round(c[0]*1e9),round(c[1]*1e9),round(c[2]*1e9))
    seen={key(start)}; out=[start]; q=deque([start])
    while q:
        c=q.popleft()
        for g in gens:
            d=refl(c,g)
            if d[2]<eta: continue
            k=key(d)
            # tolerate rounding at cell borders
            if any((k[0]+i,k[1]+j,k[2]+l) in seen for i in (-1,0,1) for j in (-1,0,1) for l in (-1,0,1)): continue
            seen.add(k); out.append(d); q.append(d)
    return np.array(out)
if __name__=="__main__":
    prev=None
    for e in (1e-1,3e-2,1e-2,3e-3,1e-3):
        C=orbit(e); n=len(C); 
        print("eta=%g  #circles=%d  local exponent %s"%(e,n,'' if prev is None else "%.3f"%(math.log(n/prev[1])/math.log(prev[0]/e)))); prev=(e,n)
    print("max |z| of circles:",max(np.hypot(C[:,0],C[:,1])+C[:,2]))
