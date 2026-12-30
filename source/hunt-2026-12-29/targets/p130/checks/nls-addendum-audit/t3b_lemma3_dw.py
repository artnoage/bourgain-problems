"""Lemma 3 for nearly degenerate double wells: min-l2 solution of (6) (upper bound for the minimal sup norm)"""
import numpy as np, common as cm
rng = np.random.default_rng(2)
A = 900
def test(name, V, breaks=(), N=300, Jstar=60, only_even=False, ntry=6):
    c = cm.cos_integrals_numeric(V, 2 * A, breaks=breaks)
    lam, U = cm.eig(c, A)
    B, Bp = cm.split(cm.Bmat(U, N, 2 * N + 1), N)
    E = B - np.eye(N)
    worst = 0; wc = 0
    M = B if only_even else np.hstack([B, Bp])
    sv = np.linalg.svd(M, compute_uv=False)
    for t in range(ntry):
        eps = rng.integers(-1, 2, size=N).astype(float)
        eps2 = eps.copy(); eps2[:Jstar] = 0
        r = np.zeros(N); r[:Jstar] = (eps - E @ eps2)[:Jstar]
        x = np.linalg.lstsq(M, r, rcond=None)[0]
        eh = x[:N]; ehp = np.zeros(N) if only_even else x[N:]
        e = eps2.copy(); e[:Jstar] = eh[:Jstar]
        ep = np.zeros(N); ep[:Jstar] = ehp[:Jstar]
        z = B @ e + Bp @ ep
        worst = max(worst, np.abs(z - eps).max()); wc = max(wc, np.abs(x).max(), 1)
    print('%-34s J*=%3d only_even=%-5s smin=%.3g  sup|e|=%.3g  max|z-eps|=%.4f  lam2-lam1=%.3g' % (name, Jstar, only_even, sv[-1], wc, worst, lam[1] - lam[0]))
for h, tilt in [(60, 0.01), (60, 0.0), (300, 0.0), (300, 1e-6), (300, 0.01)]:
    V = lambda x: h * np.cos(4 * x) + tilt * x
    for J in (60, 120):
        for oe in (False, True):
            test('%g cos4x + %g x' % (h, tilt), V, Jstar=J, only_even=oe)
