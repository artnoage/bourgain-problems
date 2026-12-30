#!/usr/bin/env python3
"""As families.py, but p_1 = p_2 = p grows and N = 0.9 q_2 lies above the frequencies of level 1. Few starts, large sizes."""
import numpy as np, sys, time
from math import pi, sqrt
from families import Map
def run(p, a, mult, its, seed=0):
    rng = np.random.default_rng(seed)
    for sign in '-+':
        t0 = time.time(); s = Map(p, a, p, sign, mult); N = .9*s.q2; q2, r2 = s.q2, s.r2
        comb = lambda K, th: ((q2*s.t-th) % 1 < 1/K).astype(complex)
        st = [(np.exp(2j*pi*r2*s.t)*comb(p, 0), np.exp(-2j*pi*r2*s.t)*comb(p, 0), "comb"),
              (np.exp(2j*pi*r2*s.t), np.exp(2j*pi*(q2-r2)*s.t), "character"),
              (rng.normal(size=s.M)+1j*rng.normal(size=s.M), rng.normal(size=s.M)+1j*rng.normal(size=s.M), "random")]
        st[1] = (np.exp(2j*pi*r2*s.t), np.exp(2j*pi*(q2*1-r2)*s.t), "character")
        res = []
        for f, g, nm in st:
            v0 = s.nrm(s.high(s.T(f/s.nrm(f), g/s.nrm(g)), N)); v, f1, g1 = s.tail(N, f, g, its); res.append((v, nm, v0, f1, g1))
        best = max(res, key=lambda r: r[0]); shifts = sorted(set(int(round(x)) for x in np.linspace(-1, 1, 17)*2/q2*s.L)-{0})
        G = max((s.gam((((q2*s.t) % 1 < 1/K-1e-12) & ((r2*s.t) % 1 < .5-1e-12)).astype(np.uint8), shifts)[0], "comb %g" % (K/p)) for K in (p/2, p, 2*p))
        _, _, _, f, g = best; lvl = np.floor(np.log2(abs(f)+1e-300)); H = np.conj(s.high(s.T(f, g), N)); cand = []
        for j in np.unique(lvl[abs(f) > 1e-2*abs(f).max()]):
            for th in np.arange(4)/4:
                S1 = (lvl == j) & (((np.angle(f)/(2*pi)-th) % 1) <= .5)
                if S1.sum(): cand.append((abs((s.T(S1.astype(complex), g)*H).sum()/s.L)/sqrt(S1.sum()/s.L), j, th))
        cand.sort(reverse=True); G2 = 0
        for _, j, th in cand[:2]:
            S1 = ((lvl == j) & (((np.angle(f)/(2*pi)-th) % 1) <= .5)).astype(np.uint8)
            J = s.adj(S1.astype(complex), np.conj(s.high(s.T(S1.astype(complex), g), N)), 2); G2 = max(G2, s.gam(np.roll(S1, -int(np.argmax(abs(J)))), shifts)[0])
        g0 = max(G[0], G2)
        print("%s p=%d q2=%d r2/q2=%d L=%d cells=%d N=%.1f: tail >= %.3f [%s]  gamma(2/q2) >= %.4f (%s), proof's sets >= %.4f  gamma/tail^2=%.2f [%ds]" % (sign, p, q2, r2//q2, s.L, s.nc, N, best[0],
              ", ".join("%s: %.3f->%.3f" % (r[1], r[2], r[0]) for r in res), G[0], G[1], G2, g0/best[0]**2, time.time()-t0), flush=True)
for p, a, mult, its in ((5, 4, 6, 40), (11, 4, 4, 40), (17, 4, 4, 25), (23, 3, 4, 20)): run(p, a, mult, its)
