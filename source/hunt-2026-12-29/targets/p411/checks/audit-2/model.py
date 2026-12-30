"""Tools for the two-particle operator: J_{M,gamma}(x;H,E) of Section 5.1 and related quantities."""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

GOLD = (np.sqrt(5) - 1) / 2


def box(M):
    r = np.arange(-M, M + 1)
    X, Y = np.meshgrid(r, r, indexing="ij")
    return X.ravel(), Y.ravel()


def T_matrix(M, V):
    """restriction T: l2(Q_M) -> l2(Q_{M+1}) of Delta+V (V given on Q_M, shape (2M+1,2M+1)); index order 'ij'"""
    n = 2 * M + 1
    m = n + 2
    idx = lambda i, j: (i + 1) * m + (j + 1)
    I, J = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    I = I.ravel()
    J = J.ravel()
    col = I * n + J
    rows = [idx(I, J), idx(I + 1, J), idx(I - 1, J), idx(I, J + 1), idx(I, J - 1)]
    vals = [V.ravel()] + [np.ones(n * n)] * 4
    R = np.concatenate(rows)
    C = np.concatenate([col] * 5)
    D = np.concatenate(vals)
    return sp.csr_matrix((D, (R, C)), shape=(m * m, n * n))


def pot(M, x, om, th, lam, U=None):
    """potential on Q_M(x)"""
    r = np.arange(-M, M + 1)
    a = 2 * lam[0] * np.cos(2 * np.pi * (th[0] + (x[0] + r) * om))
    b = 2 * lam[1] * np.cos(2 * np.pi * (th[1] + (x[1] + r) * om))
    V = a[:, None] + b[None, :]
    if U is not None:
        X, Y = np.meshgrid(x[0] + r, x[1] + r, indexing="ij")
        V = V + U(X, Y)
    return V


def J(M, gamma, V, E, b=0.95):
    """min over g of |(H-E)g-delta|^2 + exp(-2 gamma M - 2 M^b)|g|^2; returns J, residual, |g|"""
    T = T_matrix(M, V - E)
    kap = np.exp(-2 * gamma * M - 2 * M ** b)
    n = 2 * M + 1
    m = n + 2
    d = np.zeros(m * m)
    d[(M + 1) * m + (M + 1)] = 1.0
    A = (T.T @ T).tocsc() + kap * sp.identity(n * n, format="csc")
    rhs = T.T @ d
    g = spla.spsolve(A, rhs)
    # one step of iterative refinement in the original least squares form
    r = d - T @ g
    g = g + spla.spsolve(A, T.T @ r - kap * g)
    r = d - T @ g
    return float(r @ r + kap * (g @ g)), float(np.sqrt(r @ r)), float(np.sqrt(g @ g))


def H_box(N, om, th, lam, U=None):
    """Dirichlet restriction to Q_N(0), dense"""
    n = 2 * N + 1
    V = pot(N, (0, 0), om, th, lam, U)
    I = np.eye(n)
    D = np.diag(np.ones(n - 1), 1)
    D = D + D.T
    H = np.kron(D, I) + np.kron(I, D) + np.diag(V.ravel())
    return H
