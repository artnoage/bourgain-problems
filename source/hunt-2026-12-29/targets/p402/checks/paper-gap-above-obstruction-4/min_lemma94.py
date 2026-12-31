"""Lemma 9.4/9.5(g), numerically: smallest violation over configurations with n(B), n(B1) >= nu, p = 2.
For d = 7 = 3p+1 it should stay away from 0, for d = 8 it is 0. (Floating point, random starts, no proof.)"""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)
def frames(z, n, dims):
    out, k = [], 0
    for m in dims:
        Q, _ = np.linalg.qr(z[k:k+n*m].reshape(n, m)); out.append(Q); k += n*m
    return out
def nB(Q, G): return np.linalg.eigvalsh(Q.T @ G @ Q)[-1]
def perp2(M):                      # sum of squares of 2x2 minors of the matrix of the form
    S = M.T @ M; return 0.5*(np.trace(S)**2-np.trace(S @ S))
def run(d, item, nu=0.3, p=2, starts=25):
    n = d+2; G = np.diag([1.]+[-1.]*(d+1)); best = 9
    def f(z):
        B, B1, E, E1 = frames(z, n, (p+2, p+2, p+1, p+1)); pen = sum(max(0, nu-nB(Q, G))**2 for Q in (B, B1))*50
        M = B.T @ G @ B1
        if item == "c": return perp2(M)+np.sum((B.T @ G @ E)**2)+np.sum((B1.T @ G @ E)**2)+pen
        M12, M21, M22 = B.T @ G @ E1, E.T @ G @ B1, E.T @ G @ E1
        if item == "a":            # B^E perp B1^E1, E perp B, E1 perp B1
            T = np.einsum("ab,cd->acbd", M, M22)-np.einsum("ad,cb->acbd", M12, M21)
            return np.sum(T**2)+np.sum((B.T @ G @ E)**2)+np.sum((B1.T @ G @ E1)**2)+pen
        T = np.einsum("ac,bd->abcd", M, M12)-np.einsum("bc,ad->abcd", M, M12)          # L2B perp B1^E1, |B(B,E1)| >= 0.3
        return 0.5*np.sum(T**2)+np.sum((B1.T @ G @ E1)**2)+pen+50*max(0, 0.3-np.linalg.norm(M12, 2))**2
    for _ in range(starts):
        r = minimize(f, rng.normal(size=n*(4*p+6)), method="L-BFGS-B", options=dict(maxiter=1500, ftol=1e-15, gtol=1e-9)); best = min(best, r.fun)
    return best
for item in "abc": print("item", item, " d=7: min =", "%.2e" % run(7, item, starts=8), "  d=8: min =", "%.2e" % run(8, item, starts=8))
