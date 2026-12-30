"""Zeros of g = det That and of f = det T, the counting (6.17), (5.1); zeros in the complex disc by the argument principle."""
import numpy as np, sys, time
from crossing import *
from test2 import Core
np.set_printoptions(linewidth=170, precision=3)

def zeros_g(C, g, E, us):
    """zeros of det Shat on (0,us] and [-us,0): every eigenvalue of sgn(E)*M(u) is increasing -> bisection"""
    nf = C.nf; sg = np.sign(E); out = []
    def ev(u): 
        S = C.schur(u, E)[:nf, :nf]; S = (S+S.T)/2
        return np.linalg.eigvalsh(sg*S/u)
    for (a, b) in [(us*1e-7, us), (-us, -us*1e-7)]:
        ea, eb = ev(a), ev(b)
        for j in range(nf):
            if ea[j] < 0 < eb[j]:
                lo, hi = a, b
                for _ in range(60):
                    mid = 0.5*(lo+hi) if lo*hi < 0 or abs(hi/lo) < 4 and abs(lo/hi) < 4 else np.sign(lo)*np.sqrt(lo*hi)
                    if ev(mid)[j] < 0: lo = mid
                    else: hi = mid
                    if abs(hi-lo) < 1e-13*abs(hi): break
                out.append(0.5*(lo+hi))
    return np.sort(np.array(out))

def counts(C, E, us_grid):
    """d(u)=n_T - n_That on a grid"""
    nf = C.nf; d = []
    for u in us_grid:
        S = C.schur(u, E); S = (S+S.T)/2
        nT = (np.linalg.eigvalsh(S) < 0).sum(); nTh = (np.linalg.eigvalsh(S[:nf, :nf]) < 0).sum()
        d.append((nT, nTh))
    return np.array(d)

def winding(fun, R, n):
    th = np.linspace(0, 2*np.pi, n+1)
    lp = 0.0; prev = None
    for t in th:
        sgn, la = fun(R*np.exp(1j*t))
        if prev is not None:
            lp += np.angle(sgn/prev)
        prev = sgn
    return lp/(2*np.pi)

if __name__ == '__main__':
    tests = [
      ('contact 0.02, phi=0,p=0', dict(phi=0.0,p=0,Wfun=lambda a,b:0.02*(a==b),wmax=0), 7.5),
      ('exp alternating, phi=.31,p=1', dict(phi=0.31,p=1,Wfun=lambda a,b:0.05*(-1)**abs(a-b)*np.exp(-2.5*abs(a-b)),wmax=8), 7.6),
      ('two diagonals +-1, phi=0,p=0 (exact zero mode at s=0)', dict(phi=0.0,p=0,Wfun=lambda a,b:0.02*(abs(a-b)==1),wmax=1), 7.5),
      ('phi near 1/2: phi=.47,p=0', dict(phi=0.47,p=0,Wfun=lambda a,b:0.002*(a==b),wmax=0), 7.5)]
    for lab, kw, K0 in tests:
        M = Model(lam=3.0, k=12, marg=25, **kw)
        C = Core(M, K0, 0.01)
        g = M.g[C.fa]; nf, r = C.nf, C.r
        print('==', lab, 'dim', M.dim, 'far', nf, 'r', r, 'q=%.1e' % C.q, 'gmin far %.3f' % np.abs(g).min(), 'gap', '%.3f' % np.abs(C.mu2).min())
        C13 = 0
        for u in [1e-3, -1e-3, 5e-4, 1e-3j, 1e-3*np.exp(0.7j), 1e-4]:
            R = C.schur(u, 0.0)[:nf, :nf] - u*np.diag(g)
            C13 = max(C13, np.linalg.norm(R, 2)*C.eta0/(C.q + abs(u)**2))
        for E in [1e-5, -1e-5]:
            us = np.sqrt(C.eta0*abs(E)/(52*max(C13, 0.02)))
            zg = zeros_g(C, g, E, us)
            pred = np.sort(E/g)
            print('  E=%+.0e us=%.1e zeros of g:' % (E, us), zg, '\n        E/g_a            :', pred)
            grid = np.concatenate([-np.geomspace(us, us*1e-4, 300), np.geomspace(us*1e-4, us, 300)])
            d = counts(C, E, grid); diff = d[:, 0]-d[:, 1]
            print('        n_T-n_That min,max:', diff.min(), diff.max(), '(must be in [0,%d])' % r, ' n_That jumps', np.abs(np.diff(d[:300,1])).sum()+np.abs(np.diff(d[300:,1])).sum(), ' variation of n_T', np.abs(np.diff(d[:300,0])).sum()+np.abs(np.diff(d[300:,0])).sum())
            # argument principle on |u| = us (all zeros of g and of f inside)
            def fg(u):
                S = C.schur(u, E)[:nf, :nf]; return np.linalg.slogdet(S)
            def ff(u):
                S = C.schur(u, E); return np.linalg.slogdet(S)
            print('        winding numbers on |u|=us: g', round(winding(fg, us, 240), 4), ' f', round(winding(ff, us, 240), 4), ' (number of real zeros of g found: %d)' % len(zg))
