"""Lemma 1.4(b): minimise the squared defect of  L2B orth B1^E1  under the side condition |B(.,.)|_{B x E1}|_F = 1
(numerical evidence only)."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from min_lemma14 import gens, fval

rng = np.random.default_rng(5)


def run(d, p, starts):
    b = list(range(p + 2))
    e = list(range(p + 2, 2 * p + 3))
    n = d + 2
    G, L = gens(n)
    res = []
    for s in range(starts):
        g0 = np.eye(n)
        for _ in range(3):
            g0 = g0 @ expm(np.tensordot(rng.normal(size=len(L)) * .7, L, 1))

        def parts(x, g0):
            g = g0 @ expm(np.tensordot(x, L, 1))
            M = G @ g
            return fval(M, b, b, b, e), np.sqrt((M[np.ix_(b, e)] ** 2).sum())

        def f(x, g0):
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
        res.append((r.fun, m, abs(g0).max()))
    res.sort()
    return res


for d, p in ((4, 1), (5, 1), (7, 2), (8, 2)):
    r = run(d, p, 30 if d < 7 else 12)
    print("b d=%d p=%d d<=3p+1:%s  smallest penalised values:" % (d, p, d <= 3 * p + 1), ["%.2e" % t[0] for t in r[:4]],
          " |B|_{BxE1}|=%.3f |g|=%.2f" % r[0][1:], flush=True)
