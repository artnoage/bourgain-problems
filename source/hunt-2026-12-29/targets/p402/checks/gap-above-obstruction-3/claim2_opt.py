"""Claim 2 on the level of linear algebra: is there a linking pair (B, B') and a later time with the state A?

Unknown: Lorentzian B, B', B_t of dimension p+2 and E1 in B_t^perp of dimension p+1 (everything transported to one time) with
   (7.1)  Lambda^2 B perp Lambda^2 B',      (R1) at the two times of the pair:  Lambda^2 B perp B_t^E1,  Lambda^2 B' perp B_t^E1.
Section 7 (I) says: impossible for d <= 3p+1.  We minimise the sum of squares over frames g B0 with |g| <= R (so n(.) is
bounded below).  For d = 3p+2 the minimum has to be 0 (three linked spheres).  Also (6.1) and (6.3) with |g| <= R.
Floating point, analytic form of the function, numerical gradient: a test and no proof."""
import sys
import numpy as np
from scipy.optimize import minimize
import lemma14_opt as L

rng = np.random.default_rng(11)


def k22(bb):
    return np.einsum('ij,kl->ikjl', bb, bb) - np.einsum('il,kj->ikjl', bb, bb)


def k2BE(bb, be):
    return np.einsum('ij,kl->ikjl', bb, be) - np.einsum('kj,il->ikjl', bb, be)


def system(x, d, p, R):
    n = (d + 2) * (d + 1) // 2
    F = L.form(d)
    I = np.eye(d + 2)
    g1, g2 = L.lorentz(x[:n], d), L.lorentz(x[n:], d)
    Bt, E1 = I[:, :p + 2], I[:, p + 2:2 * p + 3]
    B, Bp = g1[:, :p + 2], g2[:, :p + 2]
    val = np.sum(k22(B.T @ F @ Bp) ** 2)
    val += np.sum(k2BE(B.T @ F @ Bt, B.T @ F @ E1) ** 2) + np.sum(k2BE(Bp.T @ F @ Bt, Bp.T @ F @ E1) ** 2)
    for g in (g1, g2):
        val += 10 * max(0.0, np.linalg.norm(g, 2) - R) ** 2
    return val


def f63(x, d, p, R):
    g = L.lorentz(x, d)
    return L.f_a(x, d, p) + 10 * max(0.0, np.linalg.norm(g, 2) - R) ** 2


if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    starts = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    for d in (3 * p + 1, 3 * p + 2):
        n = (d + 2) * (d + 1) // 2
        for R in (3.0, 6.0):
            best = np.inf
            for _ in range(starts):
                x0 = rng.normal(size=2 * n) * rng.choice([0.1, 0.3])
                r = minimize(system, x0, args=(d, p, R), method='L-BFGS-B', options=dict(maxiter=300))
                best = min(best, r.fun)
            b2 = np.inf
            for _ in range(starts):
                x0 = rng.normal(size=n) * rng.choice([0.1, 0.3])
                r = minimize(f63, x0, args=(d, p, R), method='L-BFGS-B', options=dict(maxiter=300))
                b2 = min(b2, r.fun)
            print(f'p={p} d={d} (3p+1={3*p+1}) |g|<={R}: min of the system of Claim 2 (I) = {best:.3e};  min of (6.1)/(6.3) = {b2:.3e}', flush=True)
