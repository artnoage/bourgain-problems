"""Tests of the single steps of the second derivation of Lemma 9.5(b) (`AUDIT-PAPER-GAP-ABOVE-OBSTRUCTION-3.md`, 4.2).

Coordinates: v(x) = (1, x, |x|^2), form B(w,w') = s t' + t s' - 2<x,x'>.
(1) isotropic frame b_u = f_0 + sum u_i f_i of a Lorentzian subspace B: B(b_u,b_u) = 0, and
    for an isotropic unit vector c: B(c,b_u) = l_0 (1 + <v,u>), |v| <= 1, |l_0| >= c n(B).
(2) unit vectors of B are combinations of the vectors b_u with coefficients <= C/n(B).
(3) B and B_1 that almost intersect: the unit vectors of B^B_1 are NOT combinations of products b^c of unit
    vectors with bounded coefficients; the derivation must use only the products b^c themselves.
"""
import numpy as np
rng = np.random.default_rng(5)


def form(d):
    G = np.zeros((d + 2, d + 2))
    G[0, d + 1] = G[d + 1, 0] = 1.0
    G[1:d + 1, 1:d + 1] = -2.0 * np.eye(d)
    return G


def v(x):
    return np.concatenate([[1.0], x, [x @ x]])


def lorentz_space(d, l, eps):
    """span of v(x_1),...,v(x_l); the points have mutual distance about eps, so n(B) is about eps^2."""
    x0 = rng.normal(size=d)
    P = np.array([v(x0 + eps * rng.normal(size=d)) for _ in range(l)])
    q, _ = np.linalg.qr(P.T)
    return q[:, :l]


def frame(Q, G):
    S = Q.T @ G @ Q
    w, U = np.linalg.eigh(S)
    n = w[-1]
    om0 = Q @ U[:, -1]
    f0 = om0 / np.sqrt(n)
    comp = Q @ U[:, :-1]
    return n, f0, comp / np.sqrt(-w[:-1])


for d in (2, 3, 5, 7):
    G = form(d)
    worst_iso, worst_v, worst_l0, worst_lin, worst_len = 0.0, 0.0, np.inf, 0.0, 0.0
    for _ in range(4000):
        l = int(rng.integers(3, d + 2))
        Q = lorentz_space(d, l, 10 ** rng.uniform(-1.5, 0.3))
        n, f0, F = frame(Q, G)
        u = rng.normal(size=l - 1); u /= np.linalg.norm(u)
        b = f0 + F @ u
        worst_iso = max(worst_iso, abs(b @ G @ b) / (b @ b))
        x = rng.normal(size=d) * 10 ** rng.uniform(-1, 1)
        c = v(x) / np.linalg.norm(v(x))
        l0 = c @ G @ f0
        vec = (F.T @ G @ c) / l0
        worst_v = max(worst_v, np.linalg.norm(vec))
        worst_lin = max(worst_lin, abs(c @ G @ b - l0 * (1 + vec @ u)))
        worst_l0 = min(worst_l0, abs(l0) / n)
        worst_len = max(worst_len, max(np.linalg.norm(f0), np.linalg.norm(F, 2)) * n)
    print(f"d={d}: |B(b_u,b_u)|/|b_u|^2 <= {worst_iso:.1e}, |v| <= {worst_v:.6f}, "
          f"|l_0|/n(B) >= {worst_l0:.3f}, frame length * n(B) <= {worst_len:.3f}, "
          f"|B(c,b_u) - l_0(1+<v,u>)| <= {worst_lin:.1e}")


def wedge(a, b):
    M = np.outer(a, b)
    return (M - M.T)[np.triu_indices(len(a), 1)]


print()
d = 8  # dim V = 10 > 4 + 4, so B and B_1 do not intersect for delta > 0
G = form(d)
for delta in (1e-1, 1e-2, 1e-3, 1e-4):
    Q = lorentz_space(d, 4, 1.0)
    e = rng.normal(size=d + 2); e /= np.linalg.norm(e)
    other = rng.normal(size=(d + 2, 3))
    first = Q[:, 0] + delta * e
    Q1, _ = np.linalg.qr(np.column_stack([first, Q[:, 1] + 0.7 * other[:, 0], other[:, 1:]]))
    A = np.array([wedge(Q[:, i], Q1[:, j]) for i in range(4) for j in range(4)])
    s = np.linalg.svd(A, compute_uv=False)
    print(f"angle {delta:.0e}: smallest nonzero singular value of (b_i^c_j) = {s[s > 1e-12].min():.2e} "
          f"(so unit vectors of B^B_1 need coefficients up to {1 / s[s > 1e-12].min():.1e})")
