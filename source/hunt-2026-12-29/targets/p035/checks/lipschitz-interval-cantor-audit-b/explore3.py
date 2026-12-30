"""ratio c / (trivial upper bound from single final points and single node increments), structured lost sets, many random f"""
import sys, time
import numpy as np
from lp import *
m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); eps = float(sys.argv[9])
M = Model(m, R, N, Np); p = np.full(S, 1.0/S); t0 = time.time(); out = []
for seed in range(n0, n1):
    rng = np.random.default_rng(seed+10**7)
    kap = eps/R**lam; mu = eps; ns = lam+1
    while 4*R**(-ns) >= kap: ns += 1
    f = gen_f(M, rng); f = f/max(M.dnorm(f), 1e-300)
    K0, busyk, active, W1, units = status(M, f, kap, mu, lam, ns)
    Ls = {}
    def Lget(e):
        if e not in Ls:
            q = np.zeros(S, bool); q[rng.integers(S)] = True; Ls[e] = q
        return Ls[e]
    us, ws = served(M, S, lam, busyk, W1, units, Lget)
    c = solve(M, f, p, us, ws, eps)['c']
    # trivial bound from single final points only
    fp = np.abs(np.diff(f, axis=0))/M.h if f.shape[0] == M.A+1 else np.abs(np.diff(f, axis=1)).T/M.h
    frac = us.mean(0)                       # served fraction, shape (A,nc)
    ub = (frac+eps*(1-frac)+eps)
    sl = fp if fp.shape == ub.shape else fp.T
    triv = np.min(np.where(sl > 1e-9, ub/np.maximum(sl, 1e-9), np.inf))
    out.append((c, triv, c/triv, len(Ls)))
o = np.array(out)
i = int(np.argmin(o[:, 2]))
print(sys.argv[1:], 'c/trivial: min %.4f (seed %d: c %.3f trivial %.3f, e %d)  quantiles 1%%,10%%,50%%: %s   min c %.3f   time %.0f' % (o[i, 2], n0+i, o[i, 0], o[i, 1], o[i, 3], np.round(np.quantile(o[:, 2], [.01, .1, .5]), 3), o[:, 0].min(), time.time()-t0), flush=True)
