"""Jacobi form of the exact cocycle:  J_s a = 0,  (J_s a)_n = b_n a_{n+1} + b_{n-1} a_{n-1} - d_n a_n,
 b_n=(1+sigma_n)/u_n, d_n=b_n(1+w_n)+(1+sigma_n)(1/u_{n-1}+s_lam(x_n)).
 Tests: (1) (28.5) for sigma from the explicit formula; (2) S(s) = s_lam - nabla^* M nabla = -G J_s with G = 1+O(1/lam), G off-diagonal O(lam^-2);
        (3) d/ds J_s = -1+O(1/lam); (4) sign changes of a / negative eigenvalues of J_s on [1,N] against eigenvalues of H'_box and against rho."""
import numpy as np, scipy.linalg as sl
from math import pi
from exact_cocycle import *
from test_count import make, v1, f1, f2, v3, f3, golden
from test_irr import rho, box_eigs

def data(mod, s, xs, W=4, J=3):
    om = mod.om
    Nj = N_rows(mod, s, xs, om, J, W=W, pad=2)
    u, w, X, it = fixed_point(mod, s, xs, om, Nj)
    q = len(xs); sig = np.zeros(q, dtype=u.dtype)
    for c in range(J + 1, q - J - 1):
        row = {0: np.array([1, 0], dtype=u.dtype)}
        P = np.eye(2, dtype=u.dtype)
        for i in range(1, J + 1): P = X[c + i - 1] @ P; row[i] = P[0]
        P = np.eye(2, dtype=u.dtype)
        for i in range(1, J + 1): P = np.linalg.inv(X[c - i]) @ P; row[-i] = P[0]
        t = 0
        for i in range(0, J + 1):
            for m in range(-J, 0):
                if i - m <= J:
                    t += Nj[c + i, J + (m - i)] * (row[i][0] * row[m][1] - row[i][1] * row[m][0])
        sig[c] = t
    return u, w, sig, X, Nj

def jacobi(mod, s, xs, u, w, sig):
    sl_ = np.array([mod.s_lam(s, x) for x in xs])
    b = (1 + sig) / u
    d = np.zeros_like(b); d[1:] = b[1:] * (1 + w[1:]) + (1 + sig[1:]) * (1 / u[:-1] + sl_[1:])
    return b, d

models = (("general v, eta=.4/lam^2", v1, f1, 0.4, 1.3), ("general v, p>0", v1, f2, 0.4, -1.3), ("cos u=2.5", v3, f3, 0.0, 3.0))
for name, v, f, e, s0 in models:
    for lam in (40., 80., 160.):
        mod = make(v, f, golden, lam, e)
        n = 41; t = 0.2137
        xs = [t + i * mod.om for i in range(-20, 21)]
        s = s0 + 0.5j
        u, w, sig, X, Nj = data(mod, s, xs)
        chk = max(abs((1 + sig[i + 1]) * (1 + w[i]) - (1 + sig[i])) for i in range(5, n - 6))
        b, d = jacobi(mod, s, xs, u, w, sig)
        JJ = np.diag(-d) + np.diag(b[:-1], 1) + np.diag(b[:-1], -1)
        # S(s) on the same sites from the matrix M of a larger box
        Mm = M_matrix(mod, s, t, mod.om, 20, 4, 2)
        nab = np.zeros((n, n)); nab[np.arange(n), np.arange(n)] = -1; nab[np.arange(n - 1), np.arange(1, n)] = 1
        S = np.diag([mod.s_lam(s, x) for x in xs]) - nab.T @ Mm @ nab
        c = slice(5, n - 6)
        G = -S[c, c] @ np.linalg.inv(JJ[c, c])
        k = G.shape[0]; m = slice(12, k - 12)
        dg = np.diag(np.diag(G))
        h = 1e-3
        dat = []
        for ss in (s0 + h, s0 - h):
            uu, ww, sg, _, _ = data(mod, ss, xs); dat.append(jacobi(mod, ss, xs, uu, ww, sg))
        db = (dat[0][0] - dat[1][0])[8:-8] / (2 * h); dd = (dat[0][1] - dat[1][1])[8:-8] / (2 * h)
        print("%-24s lam=%4.0f  (28.5): %.1e  lam*max|G_nn-1|=%.3f  lam^2*max offdiag G (centre)=%.3f  lam*max|d/ds d_n - 1|=%.3f lam*max|d/ds b_n|=%.3f" % (
            name, lam, chk, lam * np.abs(np.diag(G)[m] - 1).max(), lam ** 2 * np.abs((G - dg)[m, m]).max(), lam * np.abs(dd - 1).max(), lam * np.abs(db).max()))
print("counting: negative eigenvalues of J_s on [1,N] (differences) / eigenvalues of H' in a box / 2N(rho(s0)-rho(s))")
N = 1000
for name, v, f, e, _ in models:
    mod = make(v, f, golden, 80., e); t = 0.2137
    ev = box_eigs(mod, t, N, 3)
    grid = {"general v, eta=.4/lam^2": [-0.6, 0.7, 1.6, 3.0], "general v, p>0": [-3.0, -1.6, -.7, .6], "cos u=2.5": [-0.5, 1.2, 3.0, 8.0]}[name]
    neg, r, sc = [], [], []
    for s in grid:
        xs = [t + i * mod.om for i in range(-8, N + 8)]
        u, w, sig, X, Nj = data(mod, s, xs, W=3, J=2)
        b, d = jacobi(mod, s, xs, u, w, sig)
        b, d = b[8:N + 8], d[8:N + 8]
        neg.append(np.sum(sl.eigvalsh_tridiagonal(-d, b[:-1]) < 0))
        a0, a1, c = 0.0, 1.0, 0
        for i in range(N):
            a2 = (d[i] * a1 - (b[i - 1] if i else 0) * a0) / b[i]
            c += (a2 * a1 < 0); a0, a1 = a1 / max(abs(a2), 1e-300), a2 / max(abs(a2), 1e-300)
        sc.append(c); r.append(rho(mod, s, t, N))
    print("%-24s" % name, "  ".join("%d / %d / %.2f" % (neg[i] - neg[0], np.sum((ev > grid[0]) & (ev <= grid[i])), 2 * N * (r[0] - r[i])) for i in range(1, len(grid))), "  sign changes of a:", sc, " |2N rho|:", ["%.1f" % abs(2 * N * x) for x in r])
