"""
Section 7 tests with structured data, so that long windows of all types (frozen K, frozen L, L-pairs D1-D3, rules R1, R2, R3a, R3b,
chains, clean windows) occur often.
"""
import sys, time
import numpy as np
from test7 import *

def structured(M, S, p, rng):
    A, nc, h, R = M.A, M.nc, M.h, M.R
    t = np.arange(A+1)*h
    # f: oscillation of one or two scales, amplitude of slopes near 1, possibly different on different cells
    f = np.zeros((A+1, nc))
    k = int(rng.integers(1, 3))
    for _ in range(k):
        ell = h*float(R)**rng.uniform(0, M.Np-1)
        base = tent(t+rng.uniform(0, 1), ell)
        i = 0
        while M.nodes[i]['ch'] and rng.random() < 0.5: i = M.nodes[i]['ch'][int(rng.integers(2))]
        part = base[:, None]*np.ones((1, nc))
        if i > 0:
            # localized near the cell i, in a Lipschitz way
            cut = np.array([0 if M.lo[i] <= c < M.hi[i] else M.dist[c, M.lo[i]] for c in range(nc)])
            part = np.maximum(part-cut[None], 0)
        # a window in time on which the oscillation is switched off or reduced
        if rng.random() < 0.6:
            t0, t1 = np.sort(rng.uniform(-0.2, 1.2, 2)); d = np.maximum(np.maximum(t0-t, t-t1), 0)
            part = np.maximum(part-(d if rng.random() < 0.5 else np.maximum(np.minimum(t-t0, t1-t), 0))[:, None], 0)
        f += part
    if rng.random() < 0.7: f += rng.uniform(0, 0.3)*gen_f(M, rng)
    f = f/max(M.dnorm(f), 1e-300)*rng.uniform(0.3, 1)
    f = f-f[0, 0]
    # T: xi_s q(c), few jumps in time, plus noise
    T = np.zeros((S, A, nc))
    for _ in range(int(rng.integers(1, 4))):
        q = np.zeros(nc)
        for i in M.inner:
            if rng.random() < rng.uniform(0, 1):
                b1, b2 = M.nodes[M.nodes[i]['ch'][0]], M.nodes[M.nodes[i]['ch'][1]]
                z = rng.normal()*M.size[i]**rng.uniform(-1, 1)
                q[b1['lo']:b1['hi']] += z/(b1['hi']-b1['lo']); q[b2['lo']:b2['hi']] -= z/(b2['hi']-b2['lo'])
        xi = rng.normal(size=S) if rng.random() < 0.5 else (rng.random(S) < rng.uniform(0.1, 1)).astype(float)
        j0, j1 = (0, A) if rng.random() < 0.5 else np.sort(rng.integers(0, A+1, 2))
        T[:, j0:j1] += (xi[:, None]*q[None])[:, None, :]*10.0**rng.uniform(-1, 1)
    F0 = Flow(M, T, p, f, 3)
    T *= 10.0**rng.uniform(-1, 3)/max(F0.B0, 1e-12)
    if rng.random() < 0.6:
        T2 = gen_T(M, S, p, rng, nev=int(rng.integers(1, 30)))
        F0 = Flow(M, T2, p, f, 3)
        T += T2*10.0**rng.uniform(-1, 2.5)/max(F0.B0, 1e-12)
    return f, T

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7])
    n0, n1 = int(sys.argv[7]), int(sys.argv[8])
    M = Model(m, R, N, Np)
    t0 = time.time()
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+2*10**6)
        A2 = float(rng.choice([1/8, 1/16, 1/32, 1/100]))
        kap = float(rng.choice([rng.uniform(0.005, 0.05), rng.uniform(0.02, 0.9)/R**lam]))
        mu = float(rng.choice([0.5, rng.uniform(0.001, 0.5), rng.uniform(0.001, 0.05)]))
        eps8 = float(rng.choice([rng.uniform(0.02, 0.3), rng.uniform(0.2, 1)]))
        ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        try:
            run(M, seed, S, lam, kap, mu, eps8, A2, ns, fT=structured)
        except AssertionError:
            print('ASSERTION FAILED seed', seed, 'kap', kap, 'mu', mu, 'eps8', eps8, 'A2', A2, 'ns', ns); raise
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1))
    print('  ', dict(sorted(STAT.items())))
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))
