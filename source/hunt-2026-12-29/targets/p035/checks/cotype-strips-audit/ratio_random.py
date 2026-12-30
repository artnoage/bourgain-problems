#!/usr/bin/env python3
"""Both sides of (H) for random and structured y, n=2,3; two and three levels. Ratio Pi/M; lower bound (pi/2)^{1/2}=1.2533 always."""
import numpy as np, time, sys
from hh import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def random_Y(M, n, kind):
    Y = np.zeros((M.nv, n))
    if kind == 'atoms':
        for i in range(n):
            for _ in range(4):
                a, b = rng.integers(0, M.nv, 2); w = rng.normal(); Y[a, i] += w; Y[b, i] -= w
    elif kind == 'waves':      # y_i = boundary of (-1)^{c_i} * square wave of period ~ r_i on the strands (the "martingale" example)
        for i in range(n):
            k = 1+(i % M.k1); per = max(2, int(round(M.r[k]/M.tau))); 
            phi = np.zeros(M.ne)
            for t in range(M.Nt):
                for c in range(M.m):
                    sgn = (-1)**(M.parts[k][c] % 2)*(1 if (t % per) < per/2 else -1)
                    phi[t*M.m+c] = sgn*M.tau/M.m
            Y[:, i] = M.D.T @ (phi/M.tau)*1.0
    elif kind == 'gauss':
        Y = rng.normal(size=(M.nv, n)); Y -= Y.mean(0)
    elif kind == 'smooth':
        k = rng.integers(1, 4)
        t = np.arange(M.Nt+1)/M.Nt
        for i in range(n):
            for c in range(M.m):
                Y[np.arange(M.Nt+1)*M.m+c, i] = sum(rng.normal()*np.cos(np.pi*q*t+rng.uniform(0, 6)) for q in range(1, 6))
        Y -= Y.mean(0)
    return Y

for (k1, r, Nt) in [(1, [1/2], 16), (2, [1/2, 1/8], 32), (3, [1/2, 1/4, 1/8], 32)]:
    M = Model(binary(k1), r, 1., Nt)
    for n in (2, 3):
        for kind in ('atoms', 'waves', 'gauss', 'smooth'):
            out = []
            for rep in range(3 if kind != 'waves' else 1):
                Y = random_Y(M, n, kind)
                P, f = M.Pi(Y); Pd, v = M.Pi_dual(Y)
                m, _, _ = M_quad(M, Y, nq=24 if n == 2 else 40)
                assert abs(P-Pd) < 1e-4*P, (P, Pd)
                out.append(P/m)
            print("levels %d n %d %-7s Pi/M = %s" % (k1, n, kind, ["%.4f" % x for x in out]), flush=True)
