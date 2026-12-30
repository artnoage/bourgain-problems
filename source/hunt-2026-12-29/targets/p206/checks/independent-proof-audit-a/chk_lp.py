"""Corollary 5.4 on an orbit of H(5,3) and H(5,4): smallest t such that e = E[Omega]+g, |Omega| <= t w, |g| <= t*tol
for random e with |e| <= 1, avg(e sin 2Psi) = 0; and for e = sin 2Psi (must need t ~ 1/h or g ~ size of e)."""
import numpy as np, scipy.sparse as sp, sys, time
from scipy.optimize import linprog
from chk_orbit import build
TP = 2*np.pi
rng = np.random.default_rng(4)
def lp(N, M, h, Xi, kinds, tol):
    n = N**(1+M); Psi = rng.random(n)*TP
    n, out = build(N, M, Psi, (N,), h, Xi)
    # 𝓔[Omega](x) = sum_sigma p avg_v Omega(l(x,v)) E_sigma(x;l); put Omega = w*u, |u| <= t
    rows, cols, vals = [], [], []; c = 0; p = 1/(N+1)
    for (K, name, I, E, w, nl) in out:
        L = len(I)
        rows.append(I.ravel()); cols.append(np.repeat(np.arange(c, c+L), K)); vals.append((E*w[:, None]).ravel()*p/N**M); c += L
    A = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, c))
    s = np.sin(2*Psi)
    prof = A@np.ones(c)
    print('N=%d M=%d h=%g: %d variables; profile E[w]: min %.3g median %.3g max %.3g;  avg(E[w] sin2Psi) = %.4g (bound 2h avg w = %.3g)' % (N, M, h, c, prof.min(), np.median(prof), prof.max(), (prof*s).mean(), 2*h*sum(p*w.sum()/nl for (K, name, I, E, w, nl) in out)))
    for kind in kinds:
        if kind == 'random': e = rng.uniform(-1, 1, n); e -= s*(e@s)/(s@s)
        elif kind == 'random signs': e = rng.choice([-1., 1.], n); e -= s*(e@s)/(s@s)
        elif kind == 'cos 2Psi': e = np.cos(2*Psi); e -= s*(e@s)/(s@s)
        elif kind == 'const': e = np.ones(n); e -= s*(e@s)/(s@s)
        elif kind == 'one t-slice': e = np.zeros(n); e[:N**M] = 1; e -= s*(e@s)/(s@s)
        else: e = s.copy()
        # min t: A u + g = e, -t<=u<=t, |g| <= tol
        t0 = time.time()
        cobj = np.zeros(c+1); cobj[-1] = 1
        I = sp.identity(c, format='csr'); one = sp.csr_matrix(np.ones((c, 1)))
        G = sp.vstack([sp.hstack([I, -one]), sp.hstack([-I, -one]), sp.hstack([A, sp.csr_matrix((n, 1))]), sp.hstack([-A, sp.csr_matrix((n, 1))])]).tocsr()
        b = np.concatenate([np.zeros(2*c), e+tol, -e+tol])
        r = linprog(cobj, A_ub=G, b_ub=b, bounds=[(None, None)]*c+[(0, None)], method='highs-ipm', options={'time_limit': 600})
        print('   e = %-14s tol %.3g: min t = %s  (%s) [%.0fs]' % (kind, tol, None if r.x is None else '%.4f' % r.x[-1], r.message[:40], time.time()-t0), flush=True)
if __name__ == '__main__':
    lp(5, 3, .1, 30., ['random', 'random signs', 'cos 2Psi', 'const', 'one t-slice', 'sin 2Psi'], .1)
    lp(5, 4, .02, 30., ['random', 'random signs', 'cos 2Psi', 'const', 'one t-slice', 'sin 2Psi'], .02)
