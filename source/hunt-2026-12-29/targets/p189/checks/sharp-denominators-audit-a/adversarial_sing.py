# (1.3) in the regime where dist(0,spec L) is small but well inside double precision (1e-5<d<1e-2): here the proof gives at most sqrt(8)/3=0.943
import numpy as np
from scipy.optimize import minimize
from adversarial_core import ratio_np, ratio_mp
import mpmath as mp, warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(10)
for N in (3,4,5,6):
    top=(0,None)
    for t in range(80 if N<6 else 25):
        def f(z):
            V=z[:N]*2; b=np.tanh(z[N:])+1e-9
            try: r,d,s=ratio_np(V,b)
            except np.linalg.LinAlgError: return 5
            pen=0 if 1e-5<d<1e-2 else (np.log10(max(d,1e-300)/1e-2) if d>=1e-2 else np.log10(1e-5/max(d,1e-300)))
            return -r+3*pen
        z0=rng.normal(size=2*N-1)*rng.choice([.05,.3,1,2]); r=minimize(f,z0,method='Nelder-Mead',options=dict(maxiter=4000,maxfev=4000,xatol=1e-7,fatol=1e-9))
        if -r.fun>top[0]: top=(-r.fun,r.x.copy())
    z=top[1]; V=z[:N]*2; b=np.tanh(z[N:])+1e-9; rn=ratio_np(V,b); rm=ratio_mp(V,b)
    print('N=%d: largest ratio with 1e-5<dist<1e-2: double %.5f, 80 digits %s, dist %s'%(N,rn[0],mp.nstr(rm[0],6),mp.nstr(rm[1],4)),flush=True)
