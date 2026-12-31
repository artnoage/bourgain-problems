"""Exact cocycle of Section 28.2 for the operators H'_{omega',t} (functions F_j are those for omega).
Double precision version.  Everything is computed on the orbit x_i = t + i*omega', i = 0..q-1 (omega' = p/q)
or on a finite piece of an orbit.

M_j, N_j by a finite box around the origin, (u,w) by the fixed point iteration (27.29) with shift omega'.
"""
import numpy as np
from math import pi


class Model:
    def __init__(self, v, vmax_strip, f, k, om, eta, lam):
        self.v, self.f, self.k, self.om, self.eta, self.lam = v, f, k, om, eta, lam

    def F(self, j, x):
        """F_j(x) of Section 28.2"""
        if j == 0:
            return self.f(self.k) + self.v(x) - self.v(x + self.eta)
        return self.f(self.k + j) + self.v(x) - self.v(x - j * self.om + self.eta)

    def V(self, n, m, t, omp):
        return self.lam * self.F(n - m, t + n * omp)

    def s_lam(self, s, x):
        return s + self.lam ** 2 * (self.v(x + self.eta) - self.v(x))


def M_matrix(mod, s, t, omp, J, W, pad):
    """matrix M_{n,n'} , |n|,|n'| <= J, computed with the box -J-pad<=n<=J+pad, 1<=|n-m|<=W"""
    lam = mod.lam
    E = lam * mod.f(mod.k) + s / lam
    N0 = J + pad
    idx = {}
    pts = []
    for n in range(-N0, N0 + 1):
        for d in list(range(-W, 0)) + list(range(1, W + 1)):
            idx[(n, n - d)] = len(pts)
            pts.append((n, n - d))
    L = len(pts)
    A = np.zeros((L, L), dtype=complex if np.iscomplexobj(np.array(s)) or np.iscomplexobj(np.array(t)) else float)
    for (n, m), i in idx.items():
        A[i, i] = E - mod.V(n, m, t, omp)
        for (dn, dm, sg) in ((1, 0, 1), (-1, 0, 1), (0, 1, -1), (0, -1, -1)):
            q = (n + dn, m + dm)
            if q in idx:
                A[i, idx[q]] -= sg
    R = np.arange(-J, J + 1)
    iota = np.zeros((L, len(R)))
    for c, n in enumerate(R):
        iota[idx[(n, n + 1)], c] = 1.0
        iota[idx[(n + 1, n)], c] = -1.0
    X = np.linalg.solve(A, iota)
    return lam * iota.T @ X


def N_rows(mod, s, xs, omp, J, W=5, pad=3):
    """N_j(x) for x in xs, |j|<=J  -> array [len(xs), 2J+1]"""
    out = []
    for x in xs:
        M = M_matrix(mod, s, x, omp, J + 2, W, pad)
        N = -np.linalg.inv(M)
        c = J + 2
        out.append(N[c, c - J:c + J + 1])
    return np.array(out)


def fixed_point(mod, s, xs, omp, Nj, periodic=True, itmax=60, tol=1e-16):
    """solve (27.29) on a periodic orbit xs (length q)"""
    q = len(xs)
    J = (Nj.shape[1] - 1) // 2
    u = Nj[:, J].copy()
    w = np.zeros_like(u)
    sl = np.array([mod.s_lam(s, x + omp) for x in xs])
    for it in range(itmax):
        X = np.zeros((q, 2, 2), dtype=u.dtype)
        for i in range(q):
            X[i] = np.array([[1, sl[i]], [0, 1]]) @ np.array([[1, 0], [u[i], 1 + w[i]]])
        Xi = np.linalg.inv(X)
        unew = np.zeros_like(u)
        wnew = np.zeros_like(w)
        for i in range(q):
            r = np.array([1.0, 0.0], dtype=u.dtype)
            tot = Nj[i, J] * r
            P = np.eye(2, dtype=u.dtype)
            for j in range(1, J + 1):
                P = X[(i + j - 1) % q] @ P
                tot = tot + Nj[i, J + j] * P[0]
            P = np.eye(2, dtype=u.dtype)
            for j in range(1, J + 1):
                P = Xi[(i - j) % q] @ P
                tot = tot + Nj[i, J - j] * P[0]
            unew[i], wnew[i] = tot[0], tot[1]
        d = max(np.abs(unew - u).max(), np.abs(wnew - w).max())
        u, w = unew, wnew
        if d < tol * 10:
            break
    X = np.zeros((q, 2, 2), dtype=u.dtype)
    for i in range(q):
        X[i] = np.array([[1, sl[i]], [0, 1]]) @ np.array([[1, 0], [u[i], 1 + w[i]]])
    return u, w, X, it


def H_zeta(mod, t, p, q, zeta, W):
    """fibre operator on the unit cell 0<=n<q, |n-m|<=W, A(n+q,m+q)=e^{2 pi i zeta}A(n,m)"""
    omp = p / q
    L = q * (2 * W + 1)
    ind = lambda n, d: n * (2 * W + 1) + (d + W)      # d = n-m
    H = np.zeros((L, L), dtype=complex)
    ph = np.exp(2j * pi * zeta)
    for n in range(q):
        for d in range(-W, W + 1):
            i = ind(n, d)
            H[i, i] += mod.V(n, n - d, t, omp)
            # neighbours (n+1,m): d+1 ; (n-1,m): d-1 ; (n,m+1): d-1 ; (n,m-1): d+1
            for (dn, dd, sg) in ((1, 1, 1), (-1, -1, 1), (0, -1, -1), (0, 1, -1)):
                nn, d2 = n + dn, d + dd
                if abs(d2) > W:
                    continue
                f = 1.0
                if nn >= q:
                    nn -= q
                    f = ph
                elif nn < 0:
                    nn += q
                    f = np.conj(ph)
                H[i, ind(nn, d2)] += sg * f
    return H


def rot_lift_step(X, y):
    """one step of the lift: y -> y + phi(y), angle in full turns, |phi| small branch by homotopy from identity.
    X = [[1,sl],[0,1]] [[1,0],[u,1+w]] : apply the two shears/scale one after the other (each keeps an axis fixed),
    so the branch of the homotopy to the identity is the one with |change| < 1/2."""
    c, s_ = np.cos(2 * pi * y), np.sin(2 * pi * y)
    z = X @ np.array([c, s_])
    d = np.arctan2(c * z[1] - s_ * z[0], c * z[0] + s_ * z[1]) / (2 * pi)
    return y + d


def translation_number(Xs, sl, u, w, nper=400, y0=0.123):
    """translation number of the product over one period, using the two factors separately"""
    y = y0
    q = len(Xs)
    for it in range(nper):
        for i in range(q):
            y = rot_lift_step(np.array([[1, 0], [u[i], 1 + w[i]]]), y)
            y = rot_lift_step(np.array([[1, sl[i]], [0, 1]]), y)
    return (y - y0) / nper
