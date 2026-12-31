"""Lemma 1.4(b): minimise the squared defect of  L2B orth B1^E1  under the side condition |B(.,.)|_{B x E1}|_F = 1
(numerical evidence only)."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from min_lemma14 import gens, fval

rng = np.random.default_rng(5)


def run(d, p, starts, R):
    b = list(range(p + 2))
    e = list(range(p + 2, 2 * p + 3))
    n = d + 2
    G, L = gens(n)
    res = []
    for s in range(starts):
        g0 = expm(np.tensordot(rng.normal(size=len(L)) * .5, L, 1))

        def parts(x, g0):
            g = g0 @ expm(np.tensordot(x, L, 1))
            M = G @ g
            return fval(M, b, b, b, e) + 100 * max(0, np.sqrt((g ** 2).sum()) - R) ** 2, np.sqrt((M[np.ix_(b, e)] ** 2).sum())

        def f(x, g0):
            if not np.all(np.isfinite(x)) or np.abs(x).max() > 5:
                return 1e8
            a, m = parts(x, g0)
            return a + 100 * max(0, 1 - m) ** 2
        x = np.zeros(len(L))
        for rep in range(3):
            r = minimize(f, x, args=(g0,), method='BFGS', options=dict(maxiter=400, gtol=1e-9))
            g0 = g0 @ expm(np.tensordot(r.x, L, 1))
            x = np.zeros(len(L))
            if r.fun < 1e-13:
                break
        a, m = parts(x, g0)
        if np.isfinite(r.fun):
            res.append((r.fun, m, abs(g0).max()))
    res.sort()
    return res



for d, p in ((4, 1), (5, 1), (7, 2), (8, 2)):
    for R in (6, 12, 24):
        r = run(d, p, 16 if d < 7 else 6, R)
        print("b d=%d p=%d d<=3p+1:%s |g|_F<=%d  smallest penalised values:" % (d, p, d <= 3 * p + 1, R), ["%.2e" % t[0] for t in r[:3]],
              " |B|_{BxE1}|=%.3f max|g_ij|=%.2f" % r[0][1:], flush=True)
