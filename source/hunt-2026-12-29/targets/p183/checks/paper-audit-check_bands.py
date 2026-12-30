"""L^1 norms of dyadic frequency pieces of nu_E (Ulam approximation at resolution pi/2^18) -- illustration only."""
import numpy as np
from check_ids2 import stationary
def bands(f, h):
    n=len(f); F=np.fft.rfft(f); k=np.arange(len(F)); out=[]
    psi=lambda t: np.where(np.abs(t)<=1,1.0,np.where(np.abs(t)>=2,0.0,0.5*(1+np.cos(np.pi*(np.abs(t)-1)))))
    for N in range(2,16):
        m=psi(k/2.0**(N+1))-psi(k/2.0**N); g=np.fft.irfft(F*m,n); out.append(np.abs(g).sum()*h)
    return out
if __name__=="__main__":
  for l in (0.5,0.3,0.15,0.08):
    for E in (0.0,1.0,2-l,2.0,2+l):
        f,h=stationary(E,l,n=2**18)
        b=bands(f,h); print(f"la={l} E={E:.2f} ||f||2={np.sqrt((f*f).sum()*h):.2f} ||f||4={((f**4).sum()*h)**.25:.2f} bands k~2^2..2^15:", " ".join("%.0e"%q for q in b), flush=True)
