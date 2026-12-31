"""Follow-up to lemma14_opt.py: the value 7e-8 of min f_b for d=7=3p+1, p=2.
Is it a counterexample to Lemma 1.4(b), or a minimising sequence that leaves every compact set (n(B1) -> 0), which Lemma
1.5(g) allows (hypothesis n(B), n(B1) >= nu)?  For each minimiser: norm of g, n(B1), size of B(B,E1), the values of the
form after normalisation with Euclidean orthonormal bases.  Then minimisation with a penalty that keeps g in a compact set."""
import sys
import numpy as np
from scipy.optimize import minimize
import lemma14_opt as L

rng = np.random.default_rng(7)


def n_of(M):
    """n(B): |det of B-form| in a Euclidean orthonormal basis of the span of the columns of M"""
    Q, _ = np.linalg.qr(M)
    F = L.form(M.shape[0] - 2)
    return abs(np.linalg.det(Q.T @ F @ Q))


def report(x, d, p):
    F = L.form(d)
    B, E, B1, E1 = L.pieces(x, d, p, p + 1)
    g = L.lorentz(x, d)
    QB1, _ = np.linalg.qr(B1)
    QE1, _ = np.linalg.qr(E1)
    bb = B.T @ F @ QB1
    be = B.T @ F @ QE1
    K = np.einsum('ij,kl->ikjl', bb, be) - np.einsum('kj,il->ikjl', bb, be)
    return dict(f=L.f_b(x, d, p), norm_g=np.linalg.norm(g, 2), nB1=n_of(B1), max_be=np.abs(be).max(), max_K=np.abs(K).max(),
                sv_bb=np.linalg.svd(bb, compute_uv=False))


def pen(x, d, p, R):
    g = L.lorentz(x, d)
    nn = np.linalg.norm(g, 2)
    return L.f_b(x, d, p) + 10 * max(0.0, nn - R) ** 2


if __name__ == '__main__':
    p = 2
    for d in (7, 8):
        n = (d + 2) * (d + 1) // 2
        print(f'--- d={d}, unconstrained')
        for k in range(8):
            x0 = rng.normal(size=n) * rng.choice([0.2, 0.6, 1.0])
            r = minimize(L.f_b, x0, args=(d, p), method='L-BFGS-B', options=dict(maxiter=600))
            q = report(r.x, d, p)
            print(f"  f={q['f']:.2e} |g|={q['norm_g']:.2e} n(B1)={q['nB1']:.2e} max|B(B,E1)|={q['max_be']:.2e} max|K|={q['max_K']:.2e}")
        for R in (2.0, 4.0, 8.0, 16.0):
            best = None
            for k in range(8):
                x0 = rng.normal(size=n) * rng.choice([0.1, 0.3, 0.6])
                r = minimize(pen, x0, args=(d, p, R), method='L-BFGS-B', options=dict(maxiter=600))
                if best is None or r.fun < best.fun:
                    best = r
            q = report(best.x, d, p)
            print(f"  |g|<={R:5.1f}: min f_b={best.fun:.3e}  n(B1)={q['nB1']:.2e} max|B(B,E1)|={q['max_be']:.2e} max|K|={q['max_K']:.2e}", flush=True)
