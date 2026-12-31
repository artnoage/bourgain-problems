"""Numerical minimisation of the defects of Lemma 1.4 over g in SO(1,d+1) (evidence only).
B, E standard; B1=gB, E1=gE.  Orthonormal coordinates: form = diag(1,-1,...,-1).
kappa(a^b,c^e)=B(a,c)B(b,e)-B(a,e)B(b,c)."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
import sys

rng = np.random.default_rng(3)


def gens(n):
    G = np.diag([1.0] + [-1.0] * (n - 1))
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            A = np.zeros((n, n))
            A[i, j], A[j, i] = 1, -1
            out.append(A @ G)
    return G, np.array(out)


def fval(M, I1, I2, K1, K2, sym1=False, sym2=False):
    """sum of kappa(f_i^f_j, g f_k^g f_l)^2, i in I1, j in I2, k in K1, l in K2 ; M=B(f_i,g f_k)"""
    A = M[np.ix_(I1, K1)]
    D = M[np.ix_(I2, K2)]
    Bm = M[np.ix_(I1, K2)]
    C = M[np.ix_(I2, K1)]
    T = np.einsum('ik,jl->ijkl', A, D) - np.einsum('il,jk->ijkl', Bm, C)
    return (T ** 2).sum()


def run(kind, d, p, starts=40):
    b = list(range(p + 2))
    e = list(range(p + 2, 2 * p + 3))
    if kind == 'c':
        n = d + 1 - p      # orthogonal complement of E2
    else:
        n = d + 2
    G, L = gens(n)
    res = []
    for s in range(starts):
        g0 = np.eye(n)
        for _ in range(3):
            g0 = g0 @ expm(np.tensordot(rng.normal(size=len(L)) * .7, L, 1))

        def f(x, g0=g0):
            g = g0 @ expm(np.tensordot(x, L, 1))
            M = G @ g
            if kind == 'a':
                return fval(M, b, e, b, e)
            if kind == 'b':
                return fval(M, b, b, b, e)
            return fval(M, b, b, b, b)
        x = np.zeros(len(L))
        for rep in range(3):
            r = minimize(f, x, args=(g0,), method='BFGS', options=dict(maxiter=400, gtol=1e-9))
            g0 = g0 @ expm(np.tensordot(r.x, L, 1))
            x = np.zeros(len(L))
            if r.fun < 1e-14:
                break
        res.append((r.fun, abs(g0).max()))
    res.sort()
    return res


for kind in ('abc' if __name__ == '__main__' else ''):
    for d, p in ((4, 1), (5, 1), (7, 2), (8, 2)):
        st = 30 if d < 7 else 12
        r = run(kind, d, p, st)
        print(kind, "d=%d p=%d d<=3p+1:%s  smallest values of the squared defect:" % (d, p, d <= 3 * p + 1),
              ["%.2e" % t[0] for t in r[:4]], " |g| at the minimum %.2f" % r[0][1], flush=True)
