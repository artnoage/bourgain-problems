"""
As drift.py, but the lost labels start from random class patterns: the label of a start window depends on
(generation, sign of the increment, strand, parity of the position), then coordinate descent with the LP certificates.
Output: smallest c over the starts, for |S| = S.
"""
import sys, time
import numpy as np
from model import *
import adv
from lp import status, served
from drift import late, bumps

if __name__ == '__main__':
    N, Np, off, S, lam = map(int, sys.argv[1:6]); gens = [int(x) for x in sys.argv[6].split(',')]
    kap, mu, eta, err, K1 = map(float, sys.argv[7:12]); rounds = int(sys.argv[12]); sg = np.array([float(x) for x in sys.argv[13].split(',')])
    s0, s1 = int(sys.argv[14]), int(sys.argv[15]); kf = float(sys.argv[16]) if len(sys.argv) > 16 else 0.93
    M = late(2, 2, N, Np, off); adv.K1 = K1
    s = bumps(M.A, gens, kap*kf); g = np.concatenate([[0], np.cumsum(s)])*M.h
    f = np.stack([g*sg[c] for c in range(M.nc)], axis=1)
    ns = lam+1
    while 4*2.0**(-ns) >= kap: ns += 1
    p = np.full(S, 1.0/S); st = status(M, f, kap, mu, lam, ns); K0, busyk, active, W1, units = st
    starts = sorted(set(W1.values())); cl = lambda t: min(max(t, 0), M.A)
    triv = (K1*(S-1)+eta)/S+err; best = 99.
    Df = max(M.Df(f, i).max() for i in M.inner)
    for seed in range(s0, s1):
        rng = np.random.default_rng(seed+77); t0 = time.time(); tab = {}; L = {}
        use_par = rng.random() < 0.5; use_str = rng.random() < 0.7
        for V in starts:
            lo, hi = K0.iv(V); b = V[2]; d = f[cl(hi), M.lo[b]:M.hi[b]]-f[cl(lo), M.lo[b]:M.hi[b]]
            key = (V[0], int(np.sign(d[np.abs(d).argmax()])), b if use_str else 0, (V[1]//2) % 2 if use_par else 0)
            if key not in tab: tab[key] = int(rng.integers(S))
            L[('s', V)] = tab[key]
        for b, us in units.items():
            for u in us: L[('u', b)+u] = int(rng.integers(S))
        hist = []
        for it in range(rounds):
            eye = np.eye(S, dtype=bool)
            us_, ws_ = served(M, S, lam, busyk, W1, units, lambda e: eye[L[e]])
            r = adv.solveF(M, f, p, us_, ws_, eta, err); hist.append(r['c'])
            if len(hist) > 1 and hist[-2]-hist[-1] < 1e-4: break
            L, g0, g1, nev = adv.Lstep(M, S, st, lam, L, r['phi'], r['D'], r['ch'], rng)
        best = min(best, hist[-1])
        print('S %d gens %s seed %d c: %s  best %.4f  (single point bound %.4f, max D_f %.4f, units %d) time %.0f' % (S, gens, seed, ' '.join('%.4f' % x for x in hist), best, triv, Df, sum(len(u) for u in units.values()), time.time()-t0), flush=True)
