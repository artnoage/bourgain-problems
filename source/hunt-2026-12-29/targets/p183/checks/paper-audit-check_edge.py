import numpy as np
from check_ids2 import stationary
from check_bands import bands
def lyap(f,h,E,l):
    n=len(f); x=(np.arange(n)+.5)*h; s=0
    for v in (1,-1): s+=.5*(f*np.log(np.hypot((E-l*v)*np.cos(x)-np.sin(x),np.cos(x)))).sum()*h
    return s
if __name__=="__main__":
  for l in (0.3,0.15,0.08,0.04,0.02,0.01,0.005):
    for E in (2.0,2+l):
        f,h=stationary(E,l,n=2**18,tol=1e-12); b=bands(f,h)
        print(f"la={l} E={E:.3f} 2chi={2*lyap(f,h,E,l):.3f} (log2=0.693) ||f||2={np.sqrt((f*f).sum()*h):.2f} bands:", " ".join("%.0e"%q for q in b), flush=True)
