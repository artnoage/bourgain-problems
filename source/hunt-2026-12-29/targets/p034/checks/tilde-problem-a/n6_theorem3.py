"""Theorem 3: transform of kappa, Bernoulli, the set S and its size against (M+1)^l, exact enumeration for M<=12."""
import math, itertools
bad=0;tight=0
for M in range(1,13):
    for r in range(1,M+3):
        rho=1-1/(2*r); assert rho**r>=.5-1e-15
        for delta in (.5,.3,.1,.03):
            l=2*r*math.log(1/delta); qs=[q for q in range(1,M+1) if rho**q>delta]
            assert all(q<=l for q in qs)
            s=sum(math.comb(M,q) for q in qs); b=(M+1)**l
            if s>b: bad+=1
            tight=max(tight,math.log(s)/math.log(b) if s>1 else 0)
print("violations of |S| <= (M+1)^l:",bad," largest log|S|/log bound:",round(tight,3))
# transform of kappa on F_2^M for M=5
import numpy as np
M=5; X=np.array(list(itertools.product((0,1),repeat=M))); F=1-2*((X@X.T)%2); rho=.83
d=np.prod(1+rho*(1-2*X),axis=1); print("max |kappa^(chi)-rho^|Q|| =",abs(F@d/2**M-rho**X.sum(1)).max(), " min density",d.min())
