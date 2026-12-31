"""Path estimate (Appendix V, Theorem 7 (a),(b)) for very irregular densities.
E[ int_n^nbar phi(Y_t,t) J(Y_t,t) dt ; survival ] <= C_* E[ psi(Y_nbar) ; survival ],   J = E[exp(-delta0 int V) psi]
(b): E[ int e^{-2 delta0 int_n^t V} phi J dt ] <= C_* J(y,n).    Ratios are maximised over ALL starting points (y,n)."""
import numpy as np, sys, time
from fd import *

def sweep(logf, X, period, M):
    """max-plus convolution: sup_{y'} logf(y') - M |X(y)-X(y')| (periodic)"""
    F = np.concatenate([logf, logf, logf]); Z = np.concatenate([X-period, X, X+period]); n = len(X)
    A = np.maximum.accumulate(F+M*Z)-M*Z; B = np.maximum.accumulate((F-M*Z)[::-1])[::-1]+M*Z
    return np.maximum(A, B)[n:2*n]

def forward(mesh, lam0, n_a, n_b, dn, per):
    sol = FD(mesh, lam0, np.exp(n_a), per_unit=per); lev = []; neg = 0.0
    for q in range(1, int(round((n_b-n_a)/dn))+1):
        n = n_a+q*dn; sol.step(np.exp(n)); sol.maybe_coarsen(); G = sol.geo()
        neg = min(neg, sol.al.min())        # TR-BDF2 is not positive; negative values are discretisation errors
        lev.append((n, sol.m, G['c'].copy(), np.maximum(G['V'], 0), np.maximum(sol.al, 1e-12)))
    if neg < 0: print(f'   (smallest value of the discrete alpha: {neg:.1e}; replaced by 1e-12)')
    return lev

def arclen(m, c, s):
    li = 1/np.sqrt(s*c); w = 0.5*(li+np.roll(li, -1))*m.g          # from centre i to centre i+1
    X = np.concatenate([[0], np.cumsum(w[:-1])]); return X, w.sum()

def majorant(lev, dn, M):
    up = []; prev = None
    for (n, m, c, V, al) in lev:
        f = np.log(al)
        if prev is not None:
            g = prev[1] if prev[0] is m else transfer(prev[0], m, prev[1], False); f = np.maximum(f, g-M*dn)
        X, per = arclen(m, c, np.exp(n)); f = sweep(f, X, per, M); up.append(f); prev = (m, f)
    out = [None]*len(lev); prev = None
    for q in range(len(lev)-1, -1, -1):
        n, m, c, V, al = lev[q]; f = up[q]
        if prev is not None:
            g = prev[1] if prev[0] is m else transfer(prev[0], m, prev[1], False); f = np.maximum(f, g-M*dn)
        X, per = arclen(m, c, np.exp(n)); f = sweep(f, X, per, M); out[q] = np.exp(f); prev = (m, f)
    return out

def backward(lev, dn, psi, d0, phi, kill, every=5.0):
    """implicit Euler backward in n. returns list (nbar-n, sup P/E, sup Pb/J, int over y) """
    n, m, c, V, al = lev[-1]; J = psi.copy(); E = psi.copy(); P = 0*psi; Pb = 0*psi; res = []; nbar = n; nxt = every; worst = (0, 0)
    for q in range(len(lev)-2, -1, -1):
        n, m1, c, V, al = lev[q]; s = np.exp(n)
        if m1 is not m:
            J, E = (transfer(m, m1, f) for f in (J, E)); P, Pb = (np.maximum(transfer(m, m1, f, False), 0) for f in (P, Pb)); m = m1
        cf = np.sqrt(c*np.roll(c, -1)); up = s*cf/m.g/m.h; lo = s*np.roll(cf/m.g, 1)/m.h; ph = phi[q]; d = kill*ph
        sol = lambda rate, r: tri_periodic(-dn*lo, 1+dn*(up+lo+rate), -dn*up, r)
        J = sol(d0*V, J); E = sol(d, E); P = sol(d, P+dn*ph*J); Pb = sol(2*d0*V, Pb+dn*ph*J)
        ra, rb = (P/E).max(), (Pb/J).max(); worst = (max(worst[0], ra), max(worst[1], rb))
        if nbar-n >= nxt-1e-9: res.append((nbar-n, ra, rb)); nxt += every
    return res, worst

if __name__ == '__main__':
    delta = 1e-10; d0 = 0.25
    cases = [('uniform density', lambda m: np.ones(m.N), 0), ('one point mass at 0', lambda m: 1e-13+np.exp(-0.5*(m.y/(3*m.delta))**2)/(np.sqrt(2*np.pi)*3*m.delta), 0),
             ('random amp=6 seed=2', lambda m: random_density(m, 6, 0.8, 2), 6), ('random amp=10 seed=3', lambda m: random_density(m, 10, 1.0, 3), 10), ('random amp=10 corr=2 seed=5', lambda m: random_density(m, 10, 2.0, 5), 10),
             ('poles, equal masses', lambda m: poles_density(m, 0.3, 0.1, lambda j, r: 1.0, 1e-6), 0), ('poles, masses 0.1^j', lambda m: poles_density(m, 0.3, 0.1, lambda j, r: 0.1**j, 1e-14), 10),
             ('poles, random masses', lambda m: poles_density(m, 0.2, 0.1, lambda j, r: 10.0**r.uniform(-6, 0), 1e-12), 8)]
    for per, dn in ((25, 0.04), (50, 0.02)):
        mesh = Mesh(delta, per)
        for name, f, ext in cases:
            t0 = time.time(); lev = forward(mesh, f(mesh), np.log(delta**2)-10-ext, 0.0, dn, per)
            n, m, c, V, al = lev[-1]; X, L = arclen(m, c, np.exp(n))
            for M in (3.0, 10.0):
                phi = majorant(lev, dn, M); rmax = max((p/l[4]).max() for p, l in zip(phi, lev)); pm = max(p.max() for p in phi)
                for pn, psi in (('psi=1', np.ones(m.N)), ('psi peaked, R0=3', np.exp(-3*np.minimum(np.abs(X-X[m.N//3]), L-np.abs(X-X[m.N//3]))))):
                    for kill in (0.0, 0.05):
                        res, w = backward(lev, dn, psi, d0, phi, kill)
                        if kill == 0 or pn == 'psi=1':
                            print(f"{name:28s} dn={dn:.2f} M={M:4.0f} {pn:17s} kill={kill:4.2f} | (a) sup P/E at nbar-n=" + ' '.join(f'{a:.0f}:{b:.2f}' for a, b, _ in res[::2]) + f' max {w[0]:.2f} | (b) ' + ' '.join(f'{b:.2f}' for a, _, b in res[::2]) + f' max {w[1]:.2f} | max phi {pm:.2f}', flush=True)
            print(f'   [{time.time()-t0:.0f}s]', flush=True)
