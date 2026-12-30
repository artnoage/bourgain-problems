"""Toy Monte Carlo for the new Lemma 4.4(b): affine frequencies omega = D v with D = (B | B') of a large potential (first n modes,
low coefficients corrected by e supported in Lambda_* and supp eps); box half sides b_i very different.
Checks P(|l.omega|<=chi) <= (2 chi/|l|) sum |e_i|/b_i   (this is the bound before (4.11) is inserted)."""
import numpy as np
from scipy.optimize import linprog
import common as cm
rng = np.random.default_rng(5)
A = 500; n = 14; Js = 9


def best_e(D, eps, allowed, tol=0.125):
    """min |e|_inf s.t. |D e - eps|<=tol, e supported in allowed"""
    k = len(allowed); Da = D[:, allowed]
    c = np.zeros(k + 1); c[-1] = 1
    Aub = np.vstack([np.hstack([Da, np.zeros((D.shape[0], 1))]), np.hstack([-Da, np.zeros((D.shape[0], 1))]),
                     np.hstack([np.eye(k), -np.ones((k, 1))]), np.hstack([-np.eye(k), -np.ones((k, 1))])])
    bub = np.concatenate([eps + tol, tol - eps, np.zeros(2 * k)])
    r = linprog(c, A_ub=Aub, b_ub=bub, bounds=[(None, None)] * k + [(0, None)], method='highs')
    if r.status != 0:
        return None
    e = np.zeros(D.shape[1]); e[allowed] = r.x[:-1]
    return e


V = lambda x: 12 * np.cos(x) - 9 * np.cos(3 * x) + 7 * np.sin(2 * x)
lam, U = cm.eig(cm.cos_integrals_numeric(V, 2 * A), A)
B, Bp = cm.split(cm.Bmat(U, n, 2 * n + 1), n)
D = np.hstack([B, Bp])
print('smallest singular value of B (n=%d): %.4g' % (n, np.linalg.svd(B, compute_uv=False)[-1]))
worst = 0; cnt = 0; fail = 0
for trial in range(300):
    l = np.zeros(n)
    supp = rng.choice(n, size=rng.integers(1, 5), replace=False)
    l[supp] = rng.integers(-3, 4, size=len(supp))
    if not l.any():
        continue
    eps = np.sign(l)
    allowed = sorted(set(np.nonzero(eps)[0]) | set(range(Js)) | set(n + i for i in range(Js)))
    e = best_e(D, eps, allowed)
    if e is None:
        fail += 1; continue
    b = 10.0 ** rng.uniform(-1.5, 0, size=2 * n)
    chi = 10.0 ** rng.uniform(-3.5, -1.5)
    g = l @ D
    v = rng.uniform(-1, 1, size=(200000, 2 * n)) * b
    c0 = 0.0 if trial % 2 else rng.uniform(-1, 1) * np.abs(g * b).sum() * 0.3
    p = (np.abs(v @ g + c0) <= chi).mean()
    bound = 2 * chi / np.abs(l).sum() * (np.abs(e) / b).sum()
    if bound < 1:
        worst = max(worst, p / bound); cnt += 1
print('cases with nontrivial bound: %d, no direction found: %d, worst P/bound = %.3f' % (cnt, fail, worst))
