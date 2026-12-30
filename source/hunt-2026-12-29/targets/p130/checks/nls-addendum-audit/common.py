"""Galerkin tools (sine basis) for -d^2/dx^2 + V on (0,pi), Dirichlet conditions.

All matrix elements are expressed by the cosine integrals c_k = int_0^pi V(x) cos(kx) dx:
  W_ab = <phi_a, V phi_b> = (1/pi) (c_|a-b| - c_(a+b)).
B_{j,k} := -2 int_0^pi cos(kx) psi_j^2 dx = sum_{a,b} U_aj U_bj (1_{a+b=k} - 1_{|a-b|=k}).
"""
import numpy as np
from scipy.linalg import eigh


def cos_integrals_numeric(V, kmax, breaks=(), n=400):
    """c_k, k=0..kmax, by Gauss-Legendre on many panels (V piecewise smooth, breaks = jump points)."""
    pts = np.unique(np.concatenate(([0.0, np.pi], np.array(breaks, float),
                                    np.linspace(0, np.pi, max(40, kmax // 6)))))
    xg, wg = np.polynomial.legendre.leggauss(24)
    c = np.zeros(kmax + 1)
    ks = np.arange(kmax + 1)
    for l, r in zip(pts[:-1], pts[1:]):
        x = 0.5 * (r - l) * xg + 0.5 * (r + l)
        w = 0.5 * (r - l) * wg
        c += (np.cos(np.outer(ks, x)) * (w * V(x))).sum(axis=1)
    return c


def W_from_cos(c, A):
    a = np.arange(1, A + 1)
    D = np.abs(a[:, None] - a[None, :])
    S = a[:, None] + a[None, :]
    return (c[D] - c[S]) / np.pi


def eig(c, A):
    """eigenvalues, U (columns = eigenvectors in the sine basis), sign psi_j'(0)>0."""
    a = np.arange(1, A + 1)
    H = np.diag(a.astype(float) ** 2) + W_from_cos(c, A)
    lam, U = eigh(H)
    dpsi0 = (a[:, None] * U).sum(axis=0)  # psi_j'(0) up to sqrt(2/pi)
    U = U * np.sign(dpsi0)[None, :]
    return lam, U


def B_row(u, kmax):
    """B_{j,k}, k=0..kmax for one eigenvector u (k=0 entry not meaningful)."""
    A = len(u)
    conv = np.convolve(u, u)                 # index s: a+b = s+2
    corr = np.correlate(u, u, mode='full')   # index A-1+d : sum_b u_{b+d} u_b
    out = np.zeros(kmax + 1)
    for k in range(1, kmax + 1):
        v = 0.0
        if 2 <= k <= 2 * A:
            v += conv[k - 2]
        if k <= A - 1:
            v -= 2 * corr[A - 1 + k]
        out[k] = v
    return out


def Bmat(U, J, kmax):
    return np.array([B_row(U[:, j], kmax) for j in range(J)])


def split(Bk, I):
    """from B_{j,k} (k=0..), return B (k=2i) and B' (k=2i-1), i=1..I."""
    B = Bk[:, 2:2 * I + 1:2]
    Bp = Bk[:, 1:2 * I:2]
    return B, Bp
