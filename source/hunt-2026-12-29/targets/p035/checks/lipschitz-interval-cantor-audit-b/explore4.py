"""local search over f AND the structured lost sets (S elements, one lost element for each start window / unit): minimize c.
   For ||f||=1 a single point already gives c <= (S-1+eps)/S+eps where |f'|=1; the question is whether c can become much smaller."""
import sys, time
import numpy as np
from lp import *
m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); eps = float(sys.argv[9]); steps = int(sys.argv[10])
M = Model(m, R, N, Np); p = np.full(S, 1.0/S); triv = (S-1+eps)/S+eps
kap = eps/R**lam; mu = eps; ns = lam+1
while 4*R**(-ns) >= kap: ns += 1
class Lost(dict):
    def __init__(self, rng, base=None):
        super().__init__(base or {}); self.rng = rng
    def __missing__(self, e):
        self[e] = int(self.rng.integers(S)); return self[e]
masks = np.eye(S, dtype=bool)
def val(f, L):
    K0, busyk, active, W1, units = status(M, f, kap, mu, lam, ns)
    us, ws = served(M, S, lam, busyk, W1, units, lambda e: masks[L[e]])
    return solve(M, f, p, us, ws, eps)['c'], len(set(W1.values()))+sum(len(u) for u in units.values())
for seed in range(n0, n1):
    t0 = time.time(); rng = np.random.default_rng(seed+2*10**7)
    best = None
    for tr in range(20):
        f = gen_f(M, rng); nf = M.dnorm(f)
        if nf < 1e-9: continue
        f = f/nf; L = Lost(rng); c, k = val(f, L)
        if best is None or c < best[0]-1e-9 or (c <= best[0]+1e-9 and k > best[3]): best = (c, f, L, k)
    c, f, L, k = best; c0 = c; acc = 0
    for it in range(steps):
        f2, L2 = f, Lost(rng, L)
        if rng.random() < 0.7:
            g = gen_f(M, rng); a = 10.0**rng.uniform(-2.5, 0)
            if rng.random() < 0.5:      # localized perturbation in t
                t1, t2 = np.sort(rng.integers(0, M.A+1, 2)); w = np.zeros(M.A+1); w[t1:t2+1] = 1; g = (g-g.mean(1, keepdims=True))*w[:, None]
            f2 = f+a*g; f2 = f2/max(M.dnorm(f2), 1e-12)
        if rng.random() < 0.6 and len(L2):
            ks = list(L2)
            for _ in range(int(rng.integers(1, 5))): L2[ks[int(rng.integers(len(ks)))]] = int(rng.integers(S))
        try: c2, k2 = val(f2, L2)
        except Exception as ex: continue
        if c2 < c-1e-9: acc += 1
        if c2 <= c+1e-9: c, f, L, k = c2, f2, L2, k2
    print(sys.argv[1:7], 'seed', seed, 'trivial %.4f  start %.4f  after search %.4f  improvements %d  number of e %d  time %.0f' % (triv, c0, c, acc, k, time.time()-t0), flush=True)
