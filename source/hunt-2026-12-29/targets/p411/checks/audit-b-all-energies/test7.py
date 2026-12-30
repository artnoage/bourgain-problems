"""Audit B, finite model of Section 6 with interactions of size 1 (Prop. 6.1 is stated for all W in the class with sup|W| <= 1,
not only for small W).  lambda = 4.  Checks: (6.12) with the constant 1/2, reality of all zeros of det That (bisection against the
argument principle on |u| = u_*), 0 <= n_T - n_That <= r, and the defect in (5.1).  Numerical evidence only."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np, time
from multiprocessing import Pool
from crossing import *
from test2 import Core
from test3 import zeros_g, counts, winding

CASES = {
  'contact +1, phi=0, p=0':              dict(phi=0.0, p=0, Wfun=lambda a, b: 1.0*(a == b), wmax=0),
  'contact -1, phi=.2, p=1':             dict(phi=0.2, p=1, Wfun=lambda a, b: -1.0*(a == b), wmax=0),
  'alternating along the diagonal, 1':   dict(phi=0.31, p=0, Wfun=lambda a, b: (-1.0)**abs(a)*(a == b), wmax=0),
  'two diagonals |d|=1, strength 1':     dict(phi=0.0, p=0, Wfun=lambda a, b: 1.0*(abs(a-b) == 1), wmax=1),
  'alternating exp, strength 1':         dict(phi=0.31, p=1, Wfun=lambda a, b: (-1.0)**abs(a-b)*np.exp(-3.0*abs(a-b)), wmax=8),
}

def job(args):
    lab, E = args
    M = Model(lam=4.0, k=12, marg=22, **CASES[lab]); C = Core(M, 7.6, 0.01)
    nf, r = C.nf, C.r; g = M.g[C.fa]
    C13 = 0
    for u in [1e-3, -1e-3, 5e-4, 1e-3j, 1e-3*np.exp(0.7j), 1e-4]:
        R = C.schur(u, 0.0)[:nf, :nf] - u*np.diag(g)
        C13 = max(C13, np.linalg.norm(R, 2)*C.eta0/(C.q + abs(u)**2))
    C13 = max(C13, 0.02); us = np.sqrt(C.eta0*abs(E)/(52*C13)); sg = np.sign(E)
    worst = np.inf
    for u in np.concatenate([np.geomspace(us*1e-3, us, 15), -np.geomspace(us*1e-3, us, 15)]):
        h = abs(u)*1e-4
        Sh = lambda v: C.schur(v, E)[:nf, :nf]/v
        Mp = (Sh(u+h) - Sh(u-h))/(2*h)
        worst = min(worst, np.linalg.eigvalsh(sg*(Mp+Mp.T)/2).min()*u*u/abs(E))
    zg = zeros_g(C, g, E, us)
    grid = np.concatenate([-np.geomspace(us, us*1e-4, 200), np.geomspace(us*1e-4, us, 200)])
    d = counts(C, E, grid); diff = d[:, 0] - d[:, 1]
    wg = winding(lambda u: np.linalg.slogdet(C.schur(u, E)[:nf, :nf]), us, 240)
    return (lab, E, M.dim, nf, r, C.q, np.abs(C.mu2).min(), np.abs(g).min(), C13, us, C.q/(C.eta0*abs(E)), worst, len(zg), wg, diff.min(), diff.max())

if __name__ == '__main__':
    t0 = time.time()
    with Pool(8) as P:
        for x in P.imap(job, [(l, E) for l in CASES for E in (1e-4, -1e-5)]):
            print('%-36s E=%+.0e dim=%d far=%d r=%d q=%.1e gap=%.3f gmin=%.2f C13=%.2f u*=%.1e q/(eta0|E|)=%.1e | min of (6.12)*u^2/|E| = %.3f (>=.5) | real zeros of det That %d, winding %.3f | n_T-n_That in [%d,%d]' % x, flush=True)
    print('done %.0f s' % (time.time()-t0))
