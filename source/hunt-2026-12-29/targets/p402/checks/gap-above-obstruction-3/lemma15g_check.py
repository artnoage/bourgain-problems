"""Correction of the normalisation in lemma14_opt.py / lemma14b_check.py.

There the forms of Lemma 1.4 were evaluated in the frames g(e_0),...,g(e_{p+1}), which are orthonormal for the Lorentz form
but not for the Euclidean product; boosted frames make the sum of squares small although nothing degenerates.
Here all maxima are replaced by sums of squares in EUCLIDEAN orthonormal bases, as in 1.2 of the text, and the constraint is
n(B1) >= nu, as in Lemma 1.5(g).  B = span(e_0,...,e_{p+1}), n(B) = 1, B1 = gB, E1 = g(E'), E = e_{p+2},...

  F_a(nu) = min  sum kappa^2 on (B^E) x (B1^E1)
  F_b(nu) = min  (sum kappa^2 on Lambda^2 B x (B1^E1)) / (sum of B(.,.)^2 on B x E1)
  F_c(nu) = min  sum kappa^2 on Lambda^2 B x Lambda^2 B1  +  (sum of the p+1 smallest squares of singular values of B+B1)

1.5(g) predicts for d <= 3p+1: positive, and not smaller than a power of nu.  For d = 3p+2 all three have to be 0.
Floating point, numerical gradient: a test and no proof."""
import sys
import numpy as np
from scipy.optimize import minimize
import lemma14_opt as L

rng = np.random.default_rng(3)


def n_and_basis(M, F):
    Q, _ = np.linalg.qr(M)
    return np.linalg.eigvalsh(Q.T @ F @ Q)[-1], Q


def value(name, x, d, p):
    F = L.form(d)
    g = L.lorentz(x, d)
    I = np.eye(d + 2)
    B, E = I[:, :p + 2], I[:, p + 2:2 * p + 3]
    n1, B1 = n_and_basis(g[:, :p + 2], F)
    if name != 'c':
        E1, _ = np.linalg.qr(g[:, p + 2:2 * p + 3])
    bb = B.T @ F @ B1
    if name == 'a':
        v = np.sum(L.kappa_BE(B, E, B1, E1, F) ** 2)
    elif name == 'b':
        be = B.T @ F @ E1
        K = np.einsum('ij,kl->ikjl', bb, be) - np.einsum('kj,il->ikjl', bb, be)
        v = np.sum(K ** 2) / np.sum(be ** 2)
    else:
        K = np.einsum('ij,kl->ikjl', bb, bb) - np.einsum('il,kj->ikjl', bb, bb)
        sv = np.linalg.svd(np.vstack([B.T @ F, B1.T @ F]), compute_uv=False)
        sv = np.sort(np.concatenate([sv, np.zeros(max(0, d + 2 - len(sv)))]))[:p + 1]
        v = np.sum(K ** 2) + np.sum(sv ** 2)
    return v, n1


def target(x, name, d, p, nu):
    v, n1 = value(name, x, d, p)
    return v + 10 * max(0.0, np.log(nu / max(n1, 1e-300))) ** 2


if __name__ == '__main__':
    # arguments: number of random starts, then optionally one d and one of the letters a, b, c
    p, starts = 2, int(sys.argv[1]) if len(sys.argv) > 1 else 8
    dims = [int(sys.argv[2])] if len(sys.argv) > 2 else [3 * p + 1, 3 * p + 2]
    names = sys.argv[3] if len(sys.argv) > 3 else 'abc'
    for d in dims:
        n = (d + 2) * (d + 1) // 2
        for name in names:
            prev, line = [], f'd={d} (3p+1={3*p+1})  F_{name}(nu): '
            for nu in (0.5, 0.1, 0.01, 0.001, 0.0001):
                best = None
                x0s = prev[-1:] + [rng.normal(size=n) * rng.choice([0.1, 0.3, 0.6]) for _ in range(starts)]
                for x0 in x0s:
                    r = minimize(target, x0, args=(name, d, p, nu), method='L-BFGS-B', options=dict(maxiter=500))
                    if best is None or r.fun < best.fun:
                        best = r
                prev.append(best.x)
                v, n1 = value(name, best.x, d, p)
                line += f' nu={nu:g}: {v:.2e} (n(B1)={n1:.1e});'
            print(line, flush=True)
