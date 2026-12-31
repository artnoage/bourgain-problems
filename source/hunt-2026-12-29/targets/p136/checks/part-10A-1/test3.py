"""One dominant large action I_1 = M (others small): dependence of the smallest eigenvalue on M; q nodes large, small continuation steps."""
import numpy as np, sys
from gaps import *
def cont(I,q,fac):
    x=None; s=min(1.0,0.5/np.linalg.norm(I))
    while True:
        x,c,r=solve(I*s,q,x)
        if s>=1: return x,c,r
        s2=min(1.0,fac*s); N=len(I); x=x.copy(); x[N+1:]*=np.sqrt(s2/s); s=s2
for M in (20.0,40.0,80.0,160.0):
    for N in (1,2,4):
        I=np.full(N,1e-3); I[0]=M
        try:
            x,c,r=cont(I,120,1.08)
            Mx=c.second(); ev=np.linalg.eigvalsh(Mx)
            print("M=%g N=%d: eig %.5f .. %.5f  M^(1/3)*min=%.4f rho=%s res %.0e"%(M,N,ev[0],ev[-1],M**(1/3)*ev[0],np.array2string(c.rho,precision=4),r),flush=True)
        except Exception as e: print("M=%g N=%d fail %s"%(M,N,e),flush=True)
