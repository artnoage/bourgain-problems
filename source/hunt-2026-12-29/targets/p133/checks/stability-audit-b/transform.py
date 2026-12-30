"""
Distorted Fourier transform F, inverse G, projection P0 = I - G F (Section 2.3),
on a symmetric y grid (trapezoid) and k > 0 grid (Gauss-Legendre panels or uniform trapezoid).
All functions of k are odd, so only k > 0 is stored.
"""
import numpy as np
from dw import Waves, Q, w


class DFT:
    def __init__(self, Y=40.0, dy=0.02, Kmax=8.0, dk=0.02):
        self.dy = dy
        self.yp = np.arange(0, Y + dy / 2, dy)      # y >= 0
        self.kp = np.arange(dk, Kmax + dk / 2, dk)  # k > 0 (integrands vanish at k=0)
        self.dk = dk
        W = Waves(self.kp)
        self.W = W
        g = W.on_grid(self.yp)
        self.p = {s: g[s][0] for s in "+-"}
        self.q = {s: g[s][1] for s in "+-"}
        self.wy = np.full(len(self.yp), dy)
        self.wy[0] = dy / 2
        self.wy[-1] = dy / 2

    # functions on R are stored as (f(y), f(-y)) for y>=0
    def F(self, fp, fm):
        out = {}
        for s, sg in (("+", 1), ("-", -1)):
            fs = 0.5 * (fp + sg * fm)
            out[s] = 2 * (self.p[s] @ (self.wy * fs) - self.q[s] @ (self.wy * np.conj(fs)))
        return out

    def G(self, h):
        # 1/(2pi) int_R = 1/pi int_0^infty (integrand even in k)
        parts = {}
        for s in "+-":
            parts[s] = (self.dk / np.pi) * (h[s] @ self.p[s] + np.conj(h[s]) @ self.q[s])
        return parts["+"] + parts["-"], parts["+"] - parts["-"]


def l2(D, a, b):
    return np.sqrt(np.sum(D.wy * (np.abs(a) ** 2 + np.abs(b) ** 2)))


if __name__ == "__main__":
    D = DFT(Y=60.0, dy=0.02, Kmax=9.0, dk=0.015)
    y = D.yp
    # (i) F[N0] = 0
    dQ = lambda y: -np.tanh(2 * y) * Q(y)
    LQ = lambda y: 0.5 * Q(y) + y * dQ(y)
    # rho: L+ rho = y^2 Q  (solve BVP by finite differences, even)
    n = len(y)
    h = D.dy
    import scipy.sparse as sp
    import scipy.sparse.linalg as spl
    # 4th order FD on even functions
    main = (30 / 12) / h ** 2 + 1 - 15 * w(y)
    A = sp.lil_matrix((n, n))
    for i in range(n):
        for off, c in ((-2, 1 / 12), (-1, -16 / 12), (0, 30 / 12), (1, -16 / 12), (2, 1 / 12)):
            j = abs(i + off)
            if j < n:
                A[i, j] += c / h ** 2
        A[i, i] += 1 - 15 * w(y[i])
    rho = spl.spsolve(A.tocsc(), y ** 2 * Q(y))
    basis = {
        "iQ": (1j * Q(y), 1j * Q(y)), "Q'": (dQ(y) + 0j, -dQ(y) + 0j), "LQ": (LQ(y) + 0j, LQ(y) + 0j),
        "iyQ": (1j * y * Q(y), -1j * y * Q(y)), "iy2Q": (1j * y ** 2 * Q(y), 1j * y ** 2 * Q(y)),
        "rho": (rho + 0j, rho + 0j)}
    for name, (a, b) in basis.items():
        F = D.F(a, b)
        print("F[%s]: max %.2e   (norm of fn %.3f)" % (name, max(np.abs(F["+"]).max(), np.abs(F["-"]).max()), l2(D, a, b)))
    # (ii) f - G F f in N0 : test with P0 from the symplectic formula (2.10)
    f = lambda y: np.exp(-(y - 0.7) ** 2) * (1 + 0.5j * y) + 0.3j * np.exp(-0.5 * (y + 1) ** 2)
    fp, fm = f(y), f(-y)
    gp, gm = D.G(D.F(fp, fm))
    om = lambda a, b: np.imag(np.sum(D.wy * (a[0] * np.conj(b[0]) + a[1] * np.conj(b[1]))))
    B = list(basis.values())
    M = np.array([[om(a, b) for b in B] for a in B])   # M_ij = omega(n_i,n_j)
    v = np.array([om((fp, fm), b) for b in B])          # omega(f,n_j)
    c = np.linalg.solve(M.T, v)                         # f0 = sum c_i n_i , omega(f0,n_j)=v_j
    f0p = sum(ci * b[0] for ci, b in zip(c, B))
    f0m = sum(ci * b[1] for ci, b in zip(c, B))
    print("omega matrix on N0, cond:", np.linalg.cond(M))
    print("|| (I-GF) f - P0 f ||_2 = %.2e   (|| f || = %.3f, ||P0 f|| = %.3f)" %
          (l2(D, fp - gp - f0p, fm - gm - f0m), l2(D, fp, fm), l2(D, f0p, f0m)))
    # (iii) F G h = h for odd h
    k = D.kp
    h1 = {"+": k * np.exp(-(k - 1) ** 2) * (1 + 1j * k), "-": k ** 3 * np.exp(-k ** 2) * (0.5 - 1j)}
    gp, gm = D.G(h1)
    h2 = D.F(gp, gm)
    print("||FGh - h||_inf:", max(np.abs(h2[s] - h1[s]).max() for s in "+-"))
    np.savez("n0.npz", y=y, rho=rho)
