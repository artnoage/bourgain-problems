# Prop B: slopes of the quantiles of the smallest gap, log-log fit
import numpy as np
from scipy.linalg import eigh_tridiagonal
rng=np.random.default_rng(5)
for law in ((0,1),(-1,1),(-2,2),(0,0.3)):
    Ns=(50,100,200,400,800,1600); Q=[]
    for N in Ns:
        T=3000 if N<=200 else (1000 if N<=800 else 400)
        g=np.array([np.diff(eigh_tridiagonal(np.array(law,float)[rng.integers(0,2,N)],np.ones(N-1),eigvals_only=True)).min() for _ in range(T)])
        Q.append([np.quantile(g,p) for p in (0.5,0.1,0.01)])
    Q=np.log(np.array(Q)); x=np.log(np.array(Ns,float))
    s=[np.polyfit(x,Q[:,j],1)[0] for j in range(3)]
    print("V in %-9s slopes of log(quantile) against log N: 50%%: %.2f  10%%: %.2f  1%%: %.2f;  quantile exponents at N=1600: "%(law,*s),[round(-Q[-1,j]/x[-1],2) for j in range(3)],flush=True)
