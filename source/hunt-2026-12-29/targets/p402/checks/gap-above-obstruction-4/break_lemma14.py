"""Attempt to break Lemma 1.4 and Claim 2' numerically (floating point; no part of any proof).

Minimise the violation of the forbidden relations over all configurations with a bounded boost. For d <= 3p+1 the
minimum must stay away from 0, for d = 3p+2 it must be 0 (rounding level). p = 2: d = 5,6,7 against d = 8.
(a)  B^E  orthogonal to B1^E1
(b)  L2B  orthogonal to B1^E1, |form on B x E1| normalised to 1
(c)  L2B  orthogonal to L2B1, E2 orthogonal to B and to B1
"""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares

rng = np.random.default_rng(4)


def so1(q, n):
    """bounded element of so(1,n-1)"""
    q = 1.5 * np.tanh(q)
    X = np.zeros((n, n))
    X[0, 1:] = X[1:, 0] = q[:n - 1]
    iu = np.triu_indices(n - 1, 1)
    A = np.zeros((n - 1, n - 1))
    A[iu] = q[n - 1:]
    X[1:, 1:] = A - A.T
    return X


def orth(M):
    Q, R = np.linalg.qr(M)
    return Q * np.sign(np.diag(R) + 1e-300)


def setup(p, d, which):
    n = d + 2
    eta = np.diag([1.0] + [-1.0] * (n - 1))
    nX = (n - 1) + (n - 1) * (n - 2) // 2
    B0 = np.eye(n)[:, :p + 2]                      # Lorentzian, dimension p+2
    N0 = np.eye(n)[:, p + 2:]                      # its orthogonal complement, dimension d-p
    c = d - p

    def kap(A1, A2, C1, C2):
        G11, G22, G12, G21 = A1.T @ eta @ C1, A2.T @ eta @ C2, A1.T @ eta @ C2, A2.T @ eta @ C1
        return (np.einsum('ik,jl->ijkl', G11, G22) - np.einsum('il,jk->ijkl', G12, G21)).ravel()

    def res(z):
        g = expm(so1(z[:nX], n))
        z = z[nX:]
        B1 = g @ B0
        if which == 'a':
            E = N0 @ orth(z[:c * (p + 1)].reshape(c, p + 1))
            E1 = g @ N0 @ orth(z[c * (p + 1):].reshape(c, p + 1))
            return kap(B0, E, B1, E1)
        if which == 'b':
            E1 = g @ N0 @ orth(z.reshape(c, p + 1))
            G = B0.T @ eta @ E1
            return np.append(kap(B0, B0, B1, E1), np.sqrt(np.sum(G * G) + 1e-300) - 1)
        E2 = N0 @ orth(z.reshape(c, p + 1))         # E2 orthogonal to B
        return np.append(kap(B0, B0, B1, B1), (E2.T @ eta @ B1).ravel())
    nz = nX + {'a': 2, 'b': 1, 'c': 1}[which] * c * (p + 1)
    return res, nz


starts = int(sys.argv[1]) if len(sys.argv) > 1 else 6
p = 2
for which in 'abc':
    for d in (5, 6, 7, 8):
        res, nz = setup(p, d, which)
        best = np.inf
        for _ in range(starts):
            r = least_squares(res, rng.normal(size=nz) * 0.7, max_nfev=150, xtol=1e-12, ftol=1e-12, gtol=1e-12)
            best = min(best, np.sqrt(2 * r.cost))
        print(f"({which}) p={p} d={d} ({'d=3p+2' if d == 3 * p + 2 else 'd<=3p+1'}): smallest violation found {best:.3e}", flush=True)
