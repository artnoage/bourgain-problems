"""Exact reduced cocycle of Section 28.2 (numerically; NOT a proof).

H' = Delta' + V on l^2(Z^2),
 (Delta'A)(n,m) = A(n+1,m)+A(n-1,m)-A(n,m+1)-A(n,m-1),
 V(n,m) = lam*F_{n-m}(t+n w),  F_0 = f0 + v(x)-v(x+eta),  F_j = f(j)+v(x)-v(x-j w+eta).
Here f = u delta_0, so f0 = u, f(j) = 0 for j != 0, b = u.

The functions u_s, w_s of (27.29) are computed on a grid in x by the iteration
 (u_s,w_s)(x) = sum_j N_j(x) row_j(x),   row_j = first row of X^{(j)},
with shifts done by trigonometric interpolation.
"""
import numpy as np

NG = 64           # grid points in x
JM = 7            # channels |n-m| <= JM
W = 9             # window |n| <= W for M; then N = -M^{-1}, middle row
JT = 5            # |j| <= JT in the iteration


def v(x):
    return np.cos(2 * np.pi * x)


class Model:
    def __init__(self, lam, u, w, eta=0.0):
        self.lam, self.u, self.w, self.eta = lam, u, w, eta
        self.grid = np.arange(NG) / NG
        self.freq = np.fft.fftfreq(NG, 1.0 / NG)
        self._build()

    def F(self, j, x):
        return v(x) - v(x - j * self.w + self.eta)          # j != 0, f(j)=0

    def F0(self, x):
        return self.u + v(x) - v(x + self.eta)

    def _build(self):
        # sites (n, n-m=j) with j != 0, |j|<=JM, n in [-W-1,W+1]
        ns = np.arange(-W - 1, W + 2 + 1)
        idx = {}
        for n in ns:
            for j in range(-JM, JM + 1):
                if j != 0:
                    idx[(n, j)] = len(idx)
        self.idx = idx
        D = len(idx)
        H = np.zeros((D, D))
        for (n, j), a in idx.items():
            m = n - j
            # Delta': +A(n+-1,m), -A(n,m+-1)
            for (n2, m2, c) in ((n + 1, m, 1.), (n - 1, m, 1.), (n, m + 1, -1.), (n, m - 1, -1.)):
                b = idx.get((n2, n2 - m2))
                if b is not None:
                    H[a, b] += c
        self.Hoff = H
        self.sites = list(idx.keys())
        self.iota = np.zeros((D, 2 * W + 1))
        for k, n in enumerate(range(-W, W + 1)):
            self.iota[idx[(n, -1)], k] = 1.0          # (n,n+1): n-m=-1
            self.iota[idx[(n + 1, 1)], k] = -1.0      # (n+1,n): n-m=+1
        assert np.allclose(H, H.T)

    def Nrow(self, s):
        """N_j(x), |j|<=JT on the grid, for E = lam*u + s/lam."""
        E = self.lam * self.u + s / self.lam
        out = np.zeros((NG, 2 * JT + 1))
        mdiag = np.zeros(NG)
        nn = np.array([a[0] for a in self.sites])
        jj = np.array([a[1] for a in self.sites])
        for g, t in enumerate(self.grid):
            V = self.lam * (v(t + nn * self.w) - v(t + nn * self.w - jj * self.w + self.eta))
            A = -self.Hoff.copy()
            A[np.diag_indices_from(A)] += E - V
            sol = np.linalg.solve(A, self.iota)
            M = self.lam * self.iota.T @ sol
            N = -np.linalg.inv(M)
            out[g] = N[W, W - JT:W + JT + 1]
            mdiag[g] = M[W, W]
        return out, mdiag

    def shift(self, F, k):
        """F(x + k w) for F given on the grid (axis 0)."""
        c = np.fft.fft(F, axis=0)
        ph = np.exp(2j * np.pi * self.freq * k * self.w)
        if NG % 2 == 0:
            ph[NG // 2] = np.cos(2 * np.pi * (NG // 2) * k * self.w)
        ph = ph.reshape((NG,) + (1,) * (F.ndim - 1))
        return np.real(np.fft.ifft(c * ph, axis=0))

    def cocycle(self, s, tol=1e-13):
        N, mdiag = self.Nrow(s)
        slam = s + self.lam ** 2 * (v(self.grid + self.eta) - v(self.grid))
        slam1 = self.shift(slam, 1)
        uu = N[:, JT].copy()
        ww = np.zeros(NG)
        for it in range(200):
            X = np.zeros((NG, 2, 2))
            X[:, 0, 0] = 1 + slam1 * uu
            X[:, 0, 1] = slam1 * (1 + ww)
            X[:, 1, 0] = uu
            X[:, 1, 1] = 1 + ww
            Xi = np.linalg.inv(X)
            res = np.zeros((NG, 2))
            res[:, 0] += N[:, JT]
            P = np.tile(np.eye(2), (NG, 1, 1))
            Q = P.copy()
            for j in range(1, JT + 1):
                P = self.shift(X, j - 1) @ P            # X^{(j)}(x)
                Q = self.shift(Xi, -j) @ Q              # X^{(-j)}(x)
                res += N[:, JT + j][:, None] * P[:, 0, :]
                res += N[:, JT - j][:, None] * Q[:, 0, :]
            d = max(abs(res[:, 0] - uu).max(), abs(res[:, 1] - ww).max())
            uu, ww = res[:, 0].copy(), res[:, 1].copy()
            if d < tol:
                break
        self.last_res = d
        X = np.zeros((NG, 2, 2))
        X[:, 0, 0] = 1 + slam1 * uu
        X[:, 0, 1] = slam1 * (1 + ww)
        X[:, 1, 0] = uu
        X[:, 1, 1] = 1 + ww
        A = X / np.sqrt(1 + ww)[:, None, None]
        return A, X, uu, ww

    def p(self, x):
        dm = -self.u + v(x) - v(x + self.w)
        dp = -self.u + v(x + self.w) - v(x)
        return dm * dp / (dm + dp)


def eval_fourier(A, xs):
    """evaluate the matrix function A (grid values) at the points xs"""
    c = np.fft.fft(A, axis=0) / NG
    k = np.fft.fftfreq(NG, 1.0 / NG)
    keep = np.abs(k) < NG // 2
    E = np.exp(2j * np.pi * np.outer(xs, k[keep]))
    return np.real(np.tensordot(E, c[keep], axes=(1, 0)))


def rot_lyap(A, w, n=200000, t=0.1234):
    """rotation number (lift chosen continuously, |angle step| < 1/2) and Lyapunov exponent"""
    xs = t + np.arange(n) * w
    M = eval_fourier(A, xs % 1.0)
    y = np.array([1.0, 0.0])
    ang = 0.0
    lya = 0.0
    a00, a01, a10, a11 = M[:, 0, 0], M[:, 0, 1], M[:, 1, 0], M[:, 1, 1]
    y0, y1 = 1.0, 0.0
    from math import atan2, hypot, log
    for i in range(n):
        z0 = a00[i] * y0 + a01[i] * y1
        z1 = a10[i] * y0 + a11[i] * y1
        ang += atan2(y0 * z1 - y1 * z0, y0 * z0 + y1 * z1)
        r = hypot(z0, z1)
        lya += log(r)
        y0, y1 = z0 / r, z1 / r
    return ang / (2 * np.pi * n), lya / n


def rot_lyap2(X, uu, ww, slam, w, n=200000, t=0.1234):
    """as rot_lyap, but with the lift that is continuous in s: the angle steps of the two factors
    (J,a) -> (J, u J+(1+w)a) and (J,a) -> (J + slam(x+w) a, a) are added; none of them reaches a half turn.
    slam = s for eta = 0."""
    from math import atan2, hypot, log
    xs = (t + np.arange(n) * w) % 1.0
    U = eval_fourier(uu[:, None], xs)[:, 0]
    Wc = eval_fourier(ww[:, None], xs)[:, 0]
    y0, y1, ang, lya = 1.0, 0.0, 0.0, 0.0
    for i in range(n):
        z0, z1 = y0, U[i] * y0 + (1 + Wc[i]) * y1
        ang += atan2(y0 * z1 - y1 * z0, y0 * z0 + y1 * z1)
        q0, q1 = z0 + slam * z1, z1
        ang += atan2(z0 * q1 - z1 * q0, z0 * q0 + z1 * q1)
        r = hypot(q0, q1)
        lya += log(r) - 0.5 * log(1 + Wc[i])
        y0, y1 = q0 / r, q1 / r
    return ang / (2 * np.pi * n), lya / n
