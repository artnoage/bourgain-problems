"""UNCONDITIONAL-v1.md, Lemmas 2, 4, 5 and Lemma 10: checks by enumeration with the numerically computed h_E."""
import sys
import numpy as np
sys.path.insert(0, '..')
from chk_common import *

n = 18
W = words(n)
G = 1 << 17
cache = {}


def H(lam, E):
    if (lam, E) not in cache:
        cache[lam, E] = Hfun(lam, E, grid=G, iters=60000)
    return cache[lam, E]


xx = np.linspace(0, PI, 40001)
print('Lemma 2 / (3.1): E h_E(theta_n) = n(1-N(E)); W_j drift; Lemma 5(a),(b)')
for lam, a, b in [(0.25, 1.0, 1.02), (0.25, 1.98, 2.0), (0.25, 2.1, 2.13), (0.25, 2.2, 2.25), (0.25, 0.0, 0.03), (0.25, -2.25, -2.2), (0.1, 2.0, 2.02), (0.1, 2.08, 2.1), (0.25, 1.98, 1.985)]:
    ha, hb = H(lam, a), H(lam, b)
    vs = lam * W
    ta, tb = theta(vs, a), theta(vs, b)
    m = ha(ta) - ha(tb)
    Wj = ha(ta) - hb(tb)
    dN = hb.N - ha.N
    dr = np.max(np.abs(Wj.mean(axis=1) - np.arange(n + 1) * dN))
    om = np.max(np.abs(ha(xx) - hb(xx)))
    d = b - a
    kap = max(np.max(h(xx + d) - h(xx)) for h in (ha, hb))
    PA = (m >= .5).any(axis=0).mean()
    eta = n * dN + 2 * om + kap
    X = np.ceil(ta[-1] / PI - .5) - np.ceil(tb[-1] / PI - .5)
    row = [(X >= k + 1).mean() for k in (1, 2, 3)]
    print(f'  lam={lam} [{a},{b}]: iter err {max(ha.err, hb.err):.0e}, drift err {dr:.1e}, dN={dN:.5f}, omega={om:.4f}, kappa={kap:.4f}, omega/(kappa log 1/d)={om/kap/np.log(1/d):.2f}; '
          f'(a) {PA:.4f} <= {2*(n*dN+om):.4f}; (b) ' + ', '.join(f'{r:.5f}<={eta**(k+1):.4f}' for k, r in enumerate(row)))

print('Lemma 10 (n = 18): |E X_n - n dN| and P(X_n != X1 + X2) for a cut in the middle, shrinking intervals')
for lam, a in [(0.25, 1.99), (0.25, 2.1), (0.25, 0.4)]:
    S = spectra(lam * W)
    S1, S2 = spectra(lam * W[:, :9]), spectra(lam * W[:, 9:])
    for d in (0.1, 0.03, 0.01, 0.001):
        c = lambda S: np.sum((S > a) & (S <= a + d), axis=1)
        X, X1, X2 = c(S), c(S1), c(S2)
        dN = H(lam, round(a + d, 6)).N - H(lam, a).N
        print(f'  lam={lam} ({a},{a+d:.3f}]: E X_n={X.mean():.4f}, n dN={n*dN:.4f}, P(X_n != X1+X2)={np.mean(X != X1 + X2):.4f}, P(X_n>=1)={np.mean(X>=1):.4f}')
