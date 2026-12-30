# Hidden potentials for irrational omega: linear kernel d*, then nonlinear branch s -> (d(s), b(s)) by continuation; residual for growing K.
import numpy as np, sys
from t19_newton_ls import solve
lam=float(sys.argv[1]); h=float(sys.argv[2]); dy=float(sys.argv[3]); om=float(sys.argv[4]); d0=float(sys.argv[5]); Ks=[int(k) for k in sys.argv[6].split(',')]; ss=[float(s) for s in sys.argv[7:]]
ref={}
for K in Ks:
    u0=None; us=None; ds=None; prev=None
    if ref:
        m=(K+1)//2; pad=lambda v: np.concatenate([v,np.zeros(m-len(v))]); u0=pad(ref['u0']); us=pad(ref['u']); ds=ref['d']; prev=ss[0]
    for s in ss:
        R=solve(lam,h,dy,K,om,d0,s,verbose=False,u0=u0,ustart=None if us is None else us*(s/prev),dstart=ds)
        if R is None: print('K',K,'s',s,'failed'); break
        u0=R['u0']; us=R['u']; ds=R['d']; prev=s
        if not ref: ref=dict(u0=u0.copy(),u=us.copy(),d=ds)
        b=R['b'][R['odd']-1]
        print(f"K={K} s={s}: d={R['d']:.10f} max|a| on curve={R['res']:.1e} max|b_k|={np.abs(b).max():.2e} (k={R['odd'][np.abs(b).argmax()]}), b_1..b_15={np.array2string(b[:8],precision=3)}  |u_last|={np.abs(R['u'][-1]):.1e}"); sys.stdout.flush()
    if R: np.savez(f'irr_{om:.6f}_{K}.npz',c=R['c'],b=R['b'],om=om,lam=lam,h=h)
