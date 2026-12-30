"""c(eps) for small S: lost sets of start windows/units (structured) against lost sets chosen independently at every point (unstructured)"""
import sys, time
import numpy as np
from lp import *
m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); eps = float(sys.argv[9])
M = Model(m, R, N, Np); p = np.full(S, 1.0/S); t0 = time.time(); out = []
for seed in range(n0, n1):
    rng = np.random.default_rng(seed+9*10**6)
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
    c1 = solve(M, f, p, us, ws, eps)['c']
    # unstructured: every busy final point and every active node gets its own lost element
    us2 = np.zeros_like(us); 
    for c in range(M.nc):
        for j in range(M.A):
            if busyk[(Np, j, M.strand_node[c])]:
                us2[:, j, c] = True; us2[rng.integers(S), j, c] = False
    ws2 = {b: np.zeros((S, M.A), bool) for b in M.inner}
    for b in M.inner:
        an = ws[b].any(0)
        for j in range(M.A):
            if an[j]: ws2[b][:, j] = True; ws2[b][rng.integers(S), j] = False
    c2 = solve(M, f, p, us2, ws2, eps)['c']
    out.append((c1, c2, len(Ls)))
o = np.array(out)
print(sys.argv[1:], 'structured c: min %.3f med %.3f | unstructured c: min %.3f med %.3f | number of e: med %d max %d | time %.0f' % (o[:, 0].min(), np.median(o[:, 0]), o[:, 1].min(), np.median(o[:, 1]), np.median(o[:, 2]), o[:, 2].max(), time.time()-t0))
