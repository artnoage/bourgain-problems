import numpy as np, sys
from t19_newton_ls import solve
lam,h,dy,om,d0=2.0,float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
ref=None
for K in [int(k) for k in sys.argv[5].split(',')]:
    for s in [float(t) for t in sys.argv[6:]]:
        m=(K+1)//2; pad=lambda v: np.concatenate([v,np.zeros(m-len(v))])
        R=solve(lam,h,dy,K,om,d0,s,verbose=False) if ref is None else solve(lam,h,dy,K,om,d0,s,verbose=False,u0=pad(ref['u0']),ustart=pad(ref['u'])*s/ref['s'],dstart=ref['d'])
        if R is None: print('fail',K,s); continue
        R['s']=s; ref=R if ref is None or s==ref['s'] else ref
        b=R['b'][R['odd']-1]; print(f"om={om} K={K} s={s}: d={R['d']:.10f} max|a|={R['res']:.1e} max|b|={np.abs(b).max():.2e} at k={R['odd'][np.abs(b).argmax()]} b/{'max'}={np.array2string(b[:8]/np.abs(b).max(),precision=3)} smallest S {R['S'][-2:]*8*np.pi}"); sys.stdout.flush()
