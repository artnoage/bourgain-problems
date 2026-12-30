"""Audit B, finite model of Section 6.  Dependence of the loss on the number of far flat modes.

F = det T/det That = det S_1 (r x r).  Everything is computed from the Schur complement S of B-E, which acts on F_f + F_1:
F = det S / det S_ff.  One solve with B per point u.  (Replaces test4.py, which was slow because of BLAS threads.)
Numerical evidence only.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, sys, time
from multiprocessing import Pool
from crossing import *
from test2 import Core

CASES = {
    'contact .02, phi=0, p=0': (dict(phi=0.0, p=0, Wfun=lambda a, b: 0.02*(a == b), wmax=0), 4.5),
    'alternating exp .05, phi=.31, p=1': (dict(phi=0.31, p=1, Wfun=lambda a, b: 0.05*(-1)**abs(a-b)*np.exp(-2.5*abs(a-b)), wmax=8), 4.6),
    'two diagonals .02, phi=0, p=0': (dict(phi=0.0, p=0, Wfun=lambda a, b: 0.02*(abs(a-b) == 1), wmax=1), 4.5),
    'contact .002, phi=.47, p=0': (dict(phi=0.47, p=0, Wfun=lambda a, b: 0.002*(a == b), wmax=0), 4.5),
}

def job(args):
    lab, k, E, umax, npt = args
    kw, K0 = CASES[lab]
    M = Model(lam=3.0, k=k, marg=22, **kw); C = Core(M, K0, 0.01)
    nf, r = C.nf, C.r
    us = np.random.default_rng(2026).uniform(-umax, umax, npt)      # the same points for every k
    lF, sm = [], []
    for u in us:
        S = C.schur(u, E).real; S = (S + S.T)/2
        lF.append(np.linalg.slogdet(S)[1] - np.linalg.slogdet(S[:nf, :nf])[1])
        sm.append(np.abs(np.linalg.eigvalsh(S)).min())
    return lab, k, E, C.dim, nf, r, np.array(lF), np.array(sm)

if __name__ == '__main__':
    t0 = time.time()
    jobs = [(lab, k, E, 2e-3, 200) for lab in CASES for E in (1e-4, 1e-7) for k in (18, 14, 10, 6)]
    res = []
    with Pool(8) as P:
        for x in P.imap_unordered(job, jobs):
            res.append(x)
    res.sort(key=lambda x: (x[0], -x[2], x[1]))
    last = None
    for lab, k, E, dim, nf, r, lF, sm in res:
        if (lab, E) != last:
            print('== %s, E=%.0e, u uniform in [-2e-3,2e-3]' % (lab, E)); last = (lab, E)
        q = np.quantile(lF, [0, .1, .5, .9, 1])
        print('  k=%2d dim=%4d far modes=%2d r=%2d   log|F|: min %7.2f  10%% %7.2f  median %7.2f  90%% %7.2f  max %7.2f   min |eig S| over u: %.1e'
              % (k, dim, nf, r, *q, sm.min()))
    print('done, %.0f s' % (time.time() - t0))
