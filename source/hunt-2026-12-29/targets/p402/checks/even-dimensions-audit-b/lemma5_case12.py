"""Numerical attack on Lemma 5(ii), Cases 1 and 2.

Given V1,V2' in Gr(p,2p) and eps (= rho^{1/3}), find unit vectors e with d(R_e V1, V2') <= 2 eps by
minimisation from random starts and compare with the statements of the text:
  Case 1 (sigma >= eps^{1/3} = rho^{1/9}): e or -e within C eps^{1/2} (= rho^{1/6}) of one of four fixed vectors;
  Case 2 (sigma < eps^{1/3}):  dist(e,V1^X) <= 3 eps^{1/3} (= 3 rho^{1/9}) for X = T or N.
V1,V2' are chosen adversarially: exact pairs R_{e0}V1, perturbed by O(eps), with sigma near 0, generic, near 1,
and also pairs with several comparable singular values (for these no solution should exist).
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(12345)


def orth(n, k):
    Q, R = np.linalg.qr(rng.normal(size=(n, k)))
    return Q


def proj(Q):
    return Q @ Q.T


def refl(e):
    e = e / np.linalg.norm(e)
    return np.eye(len(e)) - 2 * np.outer(e, e)


def dist(Q1, Q2):
    return np.linalg.norm(proj(Q1) - proj(Q2), 2)


def predicted(V1, V2):
    """the four vectors of Case 1 computed from V1,V2' only"""
    d = V1.shape[0]
    P2p = np.eye(d) - proj(V2)
    P1p = np.eye(d) - proj(V1)
    U, s, Vt = np.linalg.svd(P2p @ proj(V1))
    beta = U[:, 0]
    sig = s[0]
    # (P_{V1^perp}|_{V2})^T beta' = sigma alpha'
    U2, s2, Vt2 = np.linalg.svd(P1p @ proj(V2))
    alphap = Vt2[0]
    out = []
    ph1 = 0.5 * np.arcsin(min(1, sig))
    for ph in (ph1, np.pi / 2 - ph1):
        for sg in (1, -1):
            out.append(np.cos(ph) * alphap + sg * np.sin(ph) * beta)
    return sig, s, out


def solve(V1, V2, target, n=40):
    """find many unit vectors e with d(R_e V1,V2) <= target by minimising a smooth surrogate"""
    d = V1.shape[0]
    P2p = np.eye(d) - proj(V2)
    sols = []

    def f(x):
        return np.sum((P2p @ refl(x) @ V1) ** 2)

    for _ in range(n):
        r = minimize(f, rng.normal(size=d), method="BFGS", options={"gtol": 1e-14, "maxiter": 400})
        e = r.x / np.linalg.norm(r.x)
        if dist(refl(e) @ V1, V2) <= target:
            # random walk inside the admissible set to reach its boundary
            best = e
            step = target
            for k in range(60):
                y = best + step * rng.normal(size=d) / np.sqrt(d)
                y /= np.linalg.norm(y)
                if dist(refl(y) @ V1, V2) <= target:
                    best = y
                    sols.append(y)
                    step *= 1.6
                else:
                    step *= 0.6
            sols.append(e)
    return sols


def small_rot(d, size):
    A = rng.normal(size=(d, d))
    A = A - A.T
    A *= size / np.linalg.norm(A, 2)
    from scipy.linalg import expm

    return expm(A)


for p in (2, 3):
    d = 2 * p
    for eps in (1e-3, 1e-5, 1e-7):
        stats = {"case1": [], "case2": [], "n1": 0, "n2": 0}
        for trial in range(24):
            V1 = orth(d, p)
            # choose e0 with prescribed angle phi to V1: sigma = sin(2 phi)
            mode = trial % 6
            phi = [0.3, np.pi / 4, np.pi / 4 + eps ** 0.5, 0.5 * eps ** (1 / 3) * 1.2, 0.5 * eps ** (1 / 3) * 0.6, 0.0][mode]
            a = V1 @ rng.normal(size=p)
            a /= np.linalg.norm(a)
            b = (np.eye(d) - proj(V1)) @ rng.normal(size=d)
            b /= np.linalg.norm(b)
            e0 = np.cos(phi) * a + np.sin(phi) * b
            V2 = small_rot(d, eps) @ refl(e0) @ V1
            sig, s, pred = predicted(V1, V2)
            sols = solve(V1, V2, 2 * eps, n=8)
            for e in sols:
                if sig >= eps ** (1 / 3):
                    dd = min(min(np.linalg.norm(e - u), np.linalg.norm(e + u)) for u in pred)
                    stats["case1"].append(dd / eps ** 0.5)
                    stats["n1"] += 1
                else:
                    dT = np.linalg.norm(e - proj(V1) @ e)
                    dN = np.linalg.norm(proj(V1) @ e)
                    stats["case2"].append(min(dT, dN) / eps ** (1 / 3))
                    stats["n2"] += 1
        print(f"p={p} eps={eps:.0e}: case1 n={stats['n1']} max dist/eps^(1/2)={max(stats['case1']):.3f};"
              f" case2 n={stats['n2']} max dist/eps^(1/3)={max(stats['case2']):.3f} (claim <= 3)")

# several comparable singular values: is there any solution?
print("two comparable singular values: min over e of d(R_e V1,V2')")
for p in (2, 3):
    d = 2 * p
    for th2 in (0.5, 0.1, 0.01, 0.001):
        V1 = np.eye(d)[:, :p]
        V2 = V1.copy()
        th1 = 0.5
        V2[:, 0] = np.cos(th1) * np.eye(d)[:, 0] + np.sin(th1) * np.eye(d)[:, p]
        V2[:, 1] = np.cos(th2) * np.eye(d)[:, 1] + np.sin(th2) * np.eye(d)[:, p + 1]
        best = 9
        P2p = np.eye(d) - proj(V2)
        for _ in range(60):
            r = minimize(lambda x: np.linalg.norm(P2p @ refl(x) @ V1, 2), rng.normal(size=d), method="Nelder-Mead",
                         options={"xatol": 1e-10, "fatol": 1e-12, "maxiter": 4000})
            best = min(best, r.fun)
        print(f"  p={p}, angles (0.5,{th2}): min = {best:.5f}, ratio to sin(second angle) = {best/np.sin(th2):.3f}")
