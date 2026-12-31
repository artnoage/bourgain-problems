# Lemma 9.2, far part of the energy, theta=1/100: near legs fixed, sum over the far legs up to N.  Evidence only.
# (i)  two far legs f, f-r of opposite sign, near legs c,d with f-(f-r) = d-c =: r  (k = e_f + e_c - e_{f-r} - e_{d})
# (ii) three far legs g1,g2 (+), g3=g1+g2-c (-), near leg c (-)
# weight: |sum k_n/a_n| * prod y / |k.n^2|,  y_n^2 = lam_n a_n ;  everything is scaled by a_f so that no overflow occurs.
import numpy as np
from mpmath import mp, mpf
th = 0.01; l0 = 3.0
def lam(n): return l0 + np.abs(n) ** th
def two(c, d, N, cancel=True):
    r = d - c
    f = np.arange(200, N + 1, dtype=np.float64)
    g = f - r
    kn = np.abs(f * f + c * c - g * g - d * d)
    la, lb = lam(f), lam(g)
    # 1/a_f - 1/a_g = e^{2 la}(1-e^{2(lb-la)}),  y_f y_g = sqrt(la lb) e^{-la-lb};  lb-la is computed accurately
    dl = np.abs(g) ** th * -np.expm1(th * np.log1p(r / g))       # lb-la = |g|^th - |f|^th
    diff = -np.expm1(2 * dl) if cancel else np.ones_like(f)
    near = np.exp(2 * lam(np.float64(c))) - np.exp(2 * lam(np.float64(d)))
    t = np.abs(diff + (near * np.exp(-2 * la) if cancel else 0)) * np.exp(la - lb) * np.sqrt(la * lb) / kn
    return t.sum()
for (c, d) in ((0, 1), (-1, 3), (2, -5)):
    print('two far legs, near legs %3d,%3d:' % (c, d), ['N=1e%d: %.5e' % (p, two(c, d, 10 ** p)) for p in (3, 4, 5, 6, 7)])
    print('      without the cancellation  :', ['N=1e%d: %.5e' % (p, two(c, d, 10 ** p, False)) for p in (3, 4, 5, 6, 7)])
def three(c, N, G2):
    s = 0.0
    g1 = np.arange(200, N + 1, dtype=np.float64)
    for g2 in list(range(200, G2 + 1)):
        ok = g1 >= g2
        x = g1[ok]; g3 = x + g2 - c
        A = np.abs(g3 - g2); B = np.abs(g3 - x)
        kn = np.abs(x * x + g2 * g2 - g3 * g3 - c * c)
        l1, l2, l3, lc = lam(x), lam(np.float64(g2)), lam(g3), lam(np.float64(c))
        dl = x ** th * np.expm1(th * np.log1p((g2 - c) / x))      # l3-l1
        al = np.abs(np.expm1(2 * dl) * 1.0 - np.exp(2 * (l2 - l1)) + np.exp(2 * (lc - l1)))
        t = al * np.exp(l1 - l3) * np.sqrt(l1 * l3) / kn * np.sqrt(l2) * np.exp(-l2) * np.sqrt(lc) * np.exp(-lc)
        s += t.sum()
    return s
print('three far legs, c=1, g2<=2000:', ['N=%d: %.5e' % (N, three(1, N, 2000)) for N in (4000, 40000, 400000)])
