"""P1c: as P1b, for lambda = 1.2 and 1.1 (small Lyapunov exponent), 80 digits."""
import numpy as np
from mpmath import mpf
from p1b_mp import run, convergents
rng=np.random.default_rng(3)
for cf,name in (([1]*15,"golden"),([1,1,8,1,1,1,12,1,1,2],"larger a_k")):
    for lam,N in ((1.2,260),(1.1,280)):
        om=mpf(0)
        for ak in reversed(cf+[1]*150): om=1/(ak+om)
        c=[t for t in convergents(cf+[1]*20) if t[1]<=700]; q=c[-1][1]; NN=min(N,q//2-5)
        xs=[mpf(float(t)) for t in rng.random(20)]
        run(lam,cf,xs,name+" random q=%d"%q,NN)
        om=mpf(c[-1][0])/c[-1][1]
        xs=[(m*om+mpf(e))/2 for m in (0,1,-1,2,-3,4,5,-6) for e in ("1e-1","1e-2","1e-3","1e-4","1e-6")]
        run(lam,cf,xs,name+" near-res q=%d"%q,NN)
