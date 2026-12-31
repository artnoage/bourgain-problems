"""Numerical check of Lemma 28.7 (NOT a proof; double precision).

For several frequencies w and several values of m:
  max Sigma_m  = top of the spectrum of g -> g_{n+1}+g_{n-1}+2m cos(2pi(y+2nw)) g_n,
  s_+          = top of the spectrum of K_x = |p|^{-1/2}(2-A)|p|^{-1/2}, |p| = (b^2-w(x)^2)/(2b),
  mu(s)        = s sin^2(pi w)/(2b),  kappa = b^2/sin^2(pi w).
Claim: |mu(s_+)| >= m  <=>  (kappa-2) m <= 2 + max Sigma_m.
The point where |mu(s_+)| = m is found by bisection in kappa, directly from K_x, and it is
compared with 2 + (2+max Sigma_m)/m computed from the almost Mathieu operator.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal

L = 3000


def top_amo(m, w, y=0.0, L=L):
    n = np.arange(L)
    d = 2 * m * np.cos(2 * np.pi * (y + 2 * n * w))
    e = np.ones(L - 1)
    return eigh_tridiagonal(d, e, eigvals_only=True, select='i', select_range=(L - 1, L - 1))[0]


def top_K(b, w, x=0.0, L=L):
    n = np.arange(L)
    wn = np.cos(2 * np.pi * (x + (n + 1) * w)) - np.cos(2 * np.pi * (x + n * w))
    p = (b * b - wn * wn) / (2 * b)          # |p|, b>0
    r = 1 / np.sqrt(p)
    d = 2 * r * r
    e = -r[1:] * r[:-1]
    return eigh_tridiagonal(d, e, eigvals_only=True, select='i', select_range=(L - 1, L - 1))[0]


def mu_plus(kappa, w):
    b = np.sqrt(kappa) * abs(np.sin(np.pi * w))
    s = max(top_K(b, w, x) for x in (0.0, 0.37))
    return s * np.sin(np.pi * w) ** 2 / (2 * b)


freqs = {
    'golden (sqrt5-1)/2': (np.sqrt(5) - 1) / 2,
    'sqrt2-1': np.sqrt(2) - 1,
    '0.47421': 0.47421,
    '1/2 - 1/(100 pi)': 0.5 - 1 / (100 * np.pi),
    'pi-3': np.pi - 3,
}
print('4+sqrt6 = %.6f' % (4 + np.sqrt(6)))
for name, w in freqs.items():
    print('--- w = %s = %.9f, sin^2 = %.6f' % (name, w, np.sin(np.pi * w) ** 2))
    for m in (1.0, 1.1, 1.5, 3.0):
        M = max(top_amo(m, w, y) for y in (0.0, 0.31, 0.5))
        kc = 2 + (2 + M) / m
        lo, hi = 4.0001, 9.5
        # |mu(s_+)| is decreasing in kappa
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if mu_plus(mid, w) >= m:
                lo = mid
            else:
                hi = mid
        print('  m=%.1f  max Sigma_m = %.8f   2+(2+maxS)/m = %.8f   from K_x: %.8f   sufficient (iii): %.8f'
              % (m, M, kc, lo, 2 + (max(top_amo(1.0, w, y) for y in (0.0, .31, .5)) + 2) / m))

print('kappa_c(w) on a grid of w (L=1500):')
ws = np.linspace(0.003, 0.4997, 400) + 1e-4 * np.sqrt(2)
vals = np.array([4 + max(top_amo(1.0, w, y, 1500) for y in (0.0, 0.5, 0.23)) for w in ws])
i = vals.argmin()
print('  min %.5f at w=%.5f, max %.5f at w=%.5f' % (vals[i], ws[i], vals.max(), ws[vals.argmax()]))
for w in (0.49, 0.499, 0.4999, 0.49999):
    ww = w + 1e-6 * np.sqrt(3)
    print('  w=%.6f  kappa_c >= %.6f' % (ww, 4 + max(top_amo(1.0, ww, y, 6000) for y in (0.0, 0.5))))
