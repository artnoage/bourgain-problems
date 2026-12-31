"""Step 1 of Proposition 2 as a pair of linear programs (p = 2, so everything is real).

primal(T p) = max { int Tp dsigma : sigma probability on H, |sigma^| <= delta on S }
dual(T p)   = min { lam + delta * sum|a| : Tp <= lam + sum a_chi chi on H }
The note uses: dual <= primal-bound c0, attained up to 2 c0, lam >= 0.
My second derivation uses: for EVERY probability sigma, int Tp dsigma <= P * max(1, theta/delta), theta = max_S |sigma^|,
and then Tp <= P + sum a chi with sum|a| <= P/delta, where P = max over +-p of the primal value.
"""
import itertools
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(1)


def chars(m):
    pts = np.array(list(itertools.product([0, 1], repeat=m)))
    return np.array([[(-1) ** int(np.dot(g, h) % 2) for h in pts] for g in pts], float), pts


worst_gap = 0.0
worst_lam = 1.0
worst_mix = -1.0
worst_sep = -1.0
ntests = 0
for m in (2, 3, 4, 5):
    X, pts = chars(m)
    N = 2 ** m
    for trial in range(40):
        nA = rng.integers(1, N)
        nS = rng.integers(0, N)
        A = rng.choice(np.arange(1, N), size=nA, replace=False)
        S = rng.choice(np.arange(1, N), size=nS, replace=False)
        delta = rng.uniform(0.02, 1.0)
        kap = rng.dirichlet(np.ones(N) * 0.3)
        kh = X @ kap
        c = rng.normal(size=nA)
        p = c @ X[A]
        c = c / np.max(np.abs(p))
        Tp = (c * kh[A]) @ X[A]
        # primal
        Aub = np.vstack([X[S], -X[S]]) if nS else None
        bub = np.full(2 * nS, delta) if nS else None
        r = linprog(-Tp, A_ub=Aub, b_ub=bub, A_eq=np.ones((1, N)), b_eq=[1.0], bounds=[(0, None)] * N, method="highs")
        P = -r.fun
        r2 = linprog(Tp, A_ub=Aub, b_ub=bub, A_eq=np.ones((1, N)), b_eq=[1.0], bounds=[(0, None)] * N, method="highs")
        Pm = -r2.fun
        # dual: variables lam (free), a+ >= 0, a- >= 0 ; Tp - lam - sum (a+ - a-) chi <= 0
        cobj = np.concatenate([[1.0], np.full(2 * nS, delta)])
        Aub2 = np.hstack([-np.ones((N, 1)), -X[S].T, X[S].T]) if nS else -np.ones((N, 1))
        d = linprog(cobj, A_ub=Aub2, b_ub=-Tp, bounds=[(None, None)] + [(0, None)] * (2 * nS), method="highs")
        worst_gap = max(worst_gap, abs(d.fun - P))
        lam = d.x[0]
        worst_lam = min(worst_lam, lam)
        # separated form: Tp <= P + g with sum|a| <= P/delta  (feasibility)
        if nS:
            obj = np.concatenate([np.ones(2 * nS)])
            f = linprog(obj, A_ub=np.hstack([-X[S].T, X[S].T]), b_ub=P * np.ones(N) - Tp, bounds=[(0, None)] * (2 * nS), method="highs")
            assert f.status == 0
            worst_sep = max(worst_sep, f.fun - P / delta)
        # mixing argument on random sigma
        for _ in range(20):
            s = rng.dirichlet(np.ones(N) * rng.choice([0.05, 0.3, 1.0]))
            th = np.max(np.abs(X[S] @ s)) if nS else 0.0
            worst_mix = max(worst_mix, Tp @ s - P * max(1.0, th / delta))
        ntests += 1
print("tests", ntests)
print("max |dual - primal|            ", worst_gap)
print("min lambda (should be >= 0)    ", worst_lam)
print("max of int Tp ds - P max(1,th/d)", worst_mix, "(should be <= 0)")
print("max of min sum|a| - P/delta    ", worst_sep, "(should be <= 0)")
