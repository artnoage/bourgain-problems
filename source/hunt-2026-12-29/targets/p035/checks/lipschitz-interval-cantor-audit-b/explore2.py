"""local search for bad STRUCTURED lost sets with S elements: flip the lost element of single start windows/units, keep if c decreases"""
import sys, time
import numpy as np
from lp import *
m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); eps = float(sys.argv[9]); steps = int(sys.argv[10])
M = Model(m, R, N, Np); p = np.full(S, 1.0/S)
for seed in range(n0, n1):
    t0 = time.time()
    rng = np.random.default_rng(seed+9*10**6)
    kap = eps/R**lam; mu = eps; ns = lam+1
    while 4*R**(-ns) >= kap: ns += 1
    best = None
    for tr in range(30):       # choose an f with many start windows
        f = gen_f(M, rng, int(rng.integers(0, 6))); f = f/max(M.dnorm(f), 1e-300)
        st = status(M, f, kap, mu, lam, ns); k = len(set(st[3].values()))+sum(len(u) for u in st[4].values())
        if best is None or k > best[0]: best = (k, f, st)
    k, f, (K0, busyk, active, W1, units) = best
    es = [('s', V) for V in sorted(set(W1.values()))]+[('u', b)+u for b in M.inner for u in units[b]]
    L = {e: int(rng.integers(S)) for e in es}
    masks = np.eye(S, dtype=bool)
    def val(L):
        us, ws = served(M, S, lam, busyk, W1, units, lambda e: masks[L[e]])
        r = solve(M, f, p, us, ws, eps); return r['c'], r
    c, r = val(L); c0 = c; acc = 0
    for it in range(steps):
        L2 = dict(L); q = int(rng.integers(1, 4))
        for _ in range(q): e = es[int(rng.integers(len(es)))]; L2[e] = int(rng.integers(S))
        c2, r2 = val(L2)
        if c2 < c-1e-9: c, L, r, acc = c2, L2, r2, acc+1
        elif c2 <= c+1e-9: L = L2
    v, g = r['v'], r['g']
    print(sys.argv[1:7], 'seed', seed, 'number of e %d  c start %.4f  c after search %.4f  accepted %d  time %.0f' % (len(es), c0, c, acc, time.time()-t0), flush=True)
