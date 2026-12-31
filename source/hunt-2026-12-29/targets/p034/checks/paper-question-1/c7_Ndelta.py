"""Lower bounds of N_delta(A) in Z_2^n by alternating linear programs (real p is enough there), for
independent sets, random sets, all nonzero characters (a subgroup without 0), a coset, a coset plus a point.
Also the trivial bound N_delta(A) >= min(delta, 1/2), and the largest kappa allowed by the hypothesis of Theorem 2."""
import numpy as np
from scipy.optimize import linprog
from lib3 import *

rng = np.random.default_rng(7)


def best_nu(G, p, delta):
    """max int p dnu over P_delta (LP)"""
    n = G.n
    X = np.delete(G.T.real, G.zero, 0)
    r = linprog(-p, A_ub=np.vstack([X, -X]), b_ub=delta * np.ones(2 * (n - 1)), A_eq=np.ones((1, n)), b_eq=[1], bounds=(0, None), method='highs')
    return -r.fun, r.x


def best_p(G, A, nu):
    """max int p dnu over real p with spectrum in A, |p| <= 1 (LP)"""
    X = G.T.real[A]
    r = linprog(-(X @ nu), A_ub=np.vstack([X.T, -X.T]), b_ub=np.ones(2 * G.n), bounds=(None, None), method='highs')
    return -r.fun, r.x @ X


def N_lower(G, A, delta, starts=8):
    best = 0
    for s in range(starts):
        c = rng.normal(size=len(A))
        p = c @ G.T.real[A]
        p /= np.abs(p).max()
        v = 0
        for _ in range(12):
            v1, nu = best_nu(G, p, delta)
            v2, p = best_p(G, A, nu)
            if v2 < v + 1e-7:
                break
            v = v2
        best = max(best, v)
    return best


def kappa_max(G, A, delta):
    U = G.gen(list(A))
    ell = np.log(len(U)); K = len(A) / ell
    phi = G.T.real[A].sum(0) / K
    lam = 1 + 4 * delta ** -4 * np.log(2)
    ks = np.exp(np.linspace(np.log(1e-60), 0, 6000))
    # e^x - 1 - x without cancellation; the mean of phi is exactly 0
    g = lambda x: np.where(np.abs(x) < 1e-3, x * x / 2 * (1 + x / 3 * (1 + x / 4)), np.expm1(x) - x)
    ok = [k for k in ks if np.log1p(np.mean(g(3 * k * k * phi))) <= k * k * np.exp(-lam) * ell]
    return max(ok) if ok else 0.0, K


print('Z_2^n, set, delta: |A|, K, lower bound of N_delta(A), kappa_max/16 of Theorem 2')
for n in (3, 4, 5, 6):
    G = Grp((2,) * n)
    nz = [k for k in range(G.n) if k != G.zero]
    e = [G.idx[tuple(int(i == j) for j in range(n))] for i in range(n)]
    coset = [k for k in range(G.n) if G.els[k][0] == 1]
    sets = {'basis': e, 'random 2n': sorted(rng.choice(nz, size=min(2 * n, len(nz)), replace=False)), 'subgroup minus 0': nz,
            'coset': coset, 'coset + point': coset + [G.idx[tuple(int(j == 1) for j in range(n))]]}
    for name, A in sets.items():
        A = [int(a) for a in A]
        for delta in (.95, .5, .25, .125):
            km, K = kappa_max(G, A, delta)
            print(f'{n} {name:18s} {delta:5.3f}  {len(A):3d} {K:6.2f}  {N_lower(G, A, delta, 6 if n < 6 else 3):.4f}  {km / 16:.2e}', flush=True)
