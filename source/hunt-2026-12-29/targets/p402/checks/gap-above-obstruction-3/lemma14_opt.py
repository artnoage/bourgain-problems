"""Attempts to break Lemma 1.4 (and so (6.1), (6.3), (I), (II)) by numerical minimisation.

V = R^{1,d+1}, form B = diag(1,-1,...,-1).  All statements are invariant under O(1,d+1), so we may take
B0 = span(e_0,...,e_{p+1}) and pseudo-orthonormal bases.  We minimise the sum of the squares of all numbers that vanish
by hypothesis; for d <= 3p+1 the minimum has to stay away from 0, for d = 3p+2 it has to be 0 (control).
Floating point; this is a test and no proof.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261231)


def form(d):
    return np.diag([1.0] + [-1.0] * (d + 1))


def expm(A):
    from scipy.linalg import expm as e
    return e(A)


def lorentz(params, d):
    """boost part and rotation part: exp(S) with S in so(1,d+1)"""
    n = d + 2
    S = np.zeros((n, n))
    iu = np.triu_indices(n, 1)
    S[iu] = params
    S = S - S.T
    S[0, :] = -S[0, :]
    # now S[0,j] = S[j,0]: boosts; the rest antisymmetric: rotations
    return expm(S)


def pieces(params, d, p, dimE):
    """B = e_0..e_{p+1}; E = first dimE vectors of B^perp;  B1,E1 = g(B),g(E')"""
    g = lorentz(params, d)
    I = np.eye(d + 2)
    B = I[:, : p + 2]
    E = I[:, p + 2: p + 2 + dimE]
    return B, E, g[:, : p + 2], g[:, p + 2: p + 2 + dimE]


def kappa_BE(B, E, B1, E1, F):
    bb = B.T @ F @ B1
    ee = E.T @ F @ E1
    be = B.T @ F @ E1
    eb = E.T @ F @ B1
    # K[b,e,b1,e1] = bb[b,b1] ee[e,e1] - be[b,e1] eb[e,b1]
    return np.einsum('ij,kl->ikjl', bb, ee) - np.einsum('il,kj->ikjl', be, eb)


def f_a(params, d, p):
    F = form(d)
    B, E, B1, E1 = pieces(params, d, p, p + 1)
    return np.sum(kappa_BE(B, E, B1, E1, F) ** 2)


def f_b(params, d, p):
    """Lambda^2 B perp B1^E1, normalised by the size of B x E1"""
    F = form(d)
    B, E, B1, E1 = pieces(params, d, p, p + 1)
    bb = B.T @ F @ B1
    be = B.T @ F @ E1
    K = np.einsum('ij,kl->ikjl', bb, be) - np.einsum('kj,il->ikjl', bb, be)
    return np.sum(K ** 2) / np.sum(be ** 2)


def f_c(params, d, p):
    """Lambda^2 B perp Lambda^2 B1, and E2 (dimension p+1, Euclidean orthonormal basis) perp B, B1: the best E2 is given
    by the p+1 smallest singular values of the map V -> B* + B1*"""
    F = form(d)
    B, E, B1, E1 = pieces(params, d, p, 0)
    bb = B.T @ F @ B1
    K = np.einsum('ij,kl->ikjl', bb, bb) - np.einsum('il,kj->ikjl', bb, bb)
    M = np.vstack([B.T @ F, B1.T @ F])
    sv = np.linalg.svd(M, compute_uv=False)
    sv = np.concatenate([sv, np.zeros(max(0, d + 2 - len(sv)))])
    sv = np.sort(sv)[: p + 1]
    return np.sum(K ** 2) + np.sum(sv ** 2)


def run(f, d, p, starts=12):
    n = (d + 2) * (d + 1) // 2
    best = np.inf
    for k in range(starts):
        x0 = rng.normal(size=n) * rng.choice([0.2, 0.6, 1.0])
        try:
            res = minimize(f, x0, args=(d, p), method='L-BFGS-B', options=dict(maxiter=400))
            best = min(best, res.fun)
        except Exception as ex:
            print('  start failed', ex)
    return best


if __name__ == '__main__':
    for p in (2,):
        for d in (2 * p + 1, 3 * p + 1, 3 * p + 2):
            line = f'p={p} d={d} (3p+1={3*p+1}): '
            for name, f in (('a', f_a), ('b', f_b), ('c', f_c)):
                if name in 'ab' and d - p < p + 1:
                    continue
                line += f' min f_{name} = {run(f, d, p):.3e} '
            print(line, flush=True)
