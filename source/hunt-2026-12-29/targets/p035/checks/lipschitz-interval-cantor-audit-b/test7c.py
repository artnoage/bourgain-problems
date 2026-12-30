"""Section 7 tests with regime switching in time (to make rule R3b and the cases of (7.9b) occur)."""
import sys, time
import numpy as np
from test7 import *

def structured2(M, S, p, rng):
    A, nc, h, R = M.A, M.nc, M.h, M.R
    t = np.arange(A+1)*h
    k = int(rng.integers(1, 5))
    cuts = np.concatenate([[0], np.sort(rng.integers(0, A+1, k)), [A]])
    if rng.random() < 0.6:   # cuts on a coarse grid
        g = R**int(rng.integers(0, M.Np)); cuts = np.unique((cuts//g)*g); cuts[-1] = A
    sl = np.zeros(A)
    for a, b in zip(cuts[:-1], cuts[1:]):
        per = int(R**int(rng.integers(0, M.Np)))
        s = np.where((np.arange(A)//per) % 2 == 0, 1.0, -1.0)*(rng.uniform(0.3, 1) if rng.random() < 0.8 else 0.0)
        sl[a:b] = s[a:b]
    base = np.concatenate([[0], np.cumsum(sl)*h])
    f = np.repeat(base[:, None], nc, axis=1)
    i = 0
    while M.nodes[i]['ch'] and rng.random() < 0.4: i = M.nodes[i]['ch'][int(rng.integers(2))]
    if i > 0:
        cut = np.array([0 if M.lo[i] <= c < M.hi[i] else M.dist[c, M.lo[i]] for c in range(nc)])
        f = np.maximum(f-f.min()-cut[None]-rng.uniform(0, 0.5)*(f.max()-f.min()), 0)
    if rng.random() < 0.7: f = f+rng.uniform(0, 0.3)*gen_f(M, rng)
    f = f/max(M.dnorm(f), 1.0)
    f = f-f[0, 0]
    T = np.zeros((S, A, nc))
    q = np.zeros(nc)
    for i in M.inner:
        if rng.random() < rng.uniform(0, 1):
            b1, b2 = M.nodes[M.nodes[i]['ch'][0]], M.nodes[M.nodes[i]['ch'][1]]
            z = rng.normal()*M.size[i]**rng.uniform(-1, 1)
            q[b1['lo']:b1['hi']] += z/(b1['hi']-b1['lo']); q[b2['lo']:b2['hi']] -= z/(b2['hi']-b2['lo'])
    xi = rng.normal(size=S) if rng.random() < 0.5 else (rng.random(S) < rng.uniform(0.1, 1)).astype(float)
    T += (xi[:, None]*q[None])[:, None, :]
    if abs(T).max() == 0: T += gen_T(M, S, p, rng, nev=5)
    F0 = Flow(M, T, p, f, 3); T *= 10.0**rng.uniform(-1, 3)/max(F0.B0, 1e-12)
    if rng.random() < 0.5:
        T2 = gen_T(M, S, p, rng, nev=int(rng.integers(1, 30))); F0 = Flow(M, T2, p, f, 3)
        T += T2*10.0**rng.uniform(-1, 2.5)/max(F0.B0, 1e-12)
    return f, T

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7])
    n0, n1 = int(sys.argv[7]), int(sys.argv[8])
    M = Model(m, R, N, Np)
    t0 = time.time()
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+3*10**6)
        A2 = float(rng.choice([1/8, 1/16, 1/32, 1/100]))
        kap = float(rng.choice([rng.uniform(0.005, 0.05), rng.uniform(0.02, 0.9)/R**lam]))
        mu = float(rng.choice([0.5, rng.uniform(0.001, 0.5), rng.uniform(0.001, 0.05)]))
        eps8 = float(rng.choice([rng.uniform(0.02, 0.3), rng.uniform(0.2, 1)]))
        ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        try:
            run(M, seed, S, lam, kap, mu, eps8, A2, ns, fT=structured2)
        except AssertionError:
            print('ASSERTION FAILED seed', seed, 'kap', kap, 'mu', mu, 'eps8', eps8, 'A2', A2, 'ns', ns); raise
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1))
    print('  ', dict(sorted(STAT.items())))
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))
