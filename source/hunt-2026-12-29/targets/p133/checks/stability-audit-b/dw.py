"""
Distorted waves of the linearised quintic NLS operator (STABILITY.md, Section 2),
built exactly as in Lemma 2.1 / 2.2: backward integration of the Jost solutions f1, f3
from y = L to y = 0, then delta_sigma, c_sigma, theta_sigma = Im(e^{i delta} f1) + c f3.

Numerical evidence only.
"""
import numpy as np

SQ3 = 3 ** 0.25


def Q(y):
    return SQ3 / np.sqrt(np.cosh(2 * y))


def w(y):
    return 1 / np.cosh(2 * y) ** 2


def rhs(y, F, k2, mu2):
    # F shape (4, K): p, q, p', q'
    ww = 1 / np.cosh(2 * y) ** 2
    p, q, dp, dq = F
    return np.array([dp, dq, -k2 * p - ww * (9 * p + 6 * q), mu2 * q - ww * (6 * p + 9 * q)])


# Gauss-Legendre (implicit, order 6) for the linear system: use matrix form per step.
def integrate_back(k, L, n):
    """Return y grid (0..L), f1 (complex, 4 x K x (n+1)), f3 (real)."""
    K = len(k)
    k2 = k ** 2
    mu2 = k2 + 2
    mu = np.sqrt(mu2)
    h = L / n
    y = np.linspace(0, L, n + 1)
    f1 = np.zeros((4, K, n + 1), complex)
    f3 = np.zeros((4, K, n + 1))
    f1[:, :, n] = np.array([np.exp(1j * k * L), 0 * k, 1j * k * np.exp(1j * k * L), 0 * k])
    f3[:, :, n] = np.array([0 * k, np.exp(-mu * L), 0 * k, -mu * np.exp(-mu * L)])
    # classical RK of order 8 via composition is overkill; use RK4 with Richardson-free tiny steps
    a = f1[:, :, n].copy()
    b = f3[:, :, n].copy()
    for j in range(n, 0, -1):
        yy = y[j]
        for F, store in ((a, f1), (b, f3)):
            k1_ = rhs(yy, F, k2, mu2)
            k2_ = rhs(yy - h / 2, F - h / 2 * k1_, k2, mu2)
            k3_ = rhs(yy - h / 2, F - h / 2 * k2_, k2, mu2)
            k4_ = rhs(yy - h, F - h * k3_, k2, mu2)
            F_new = F - h / 6 * (k1_ + 2 * k2_ + 2 * k3_ + k4_)
            F[...] = F_new
            store[:, :, j - 1] = F_new
        if (j - 1) % 100 == 0:
            # f1 is only unique up to multiples of f3 (cf. proof of Lemma 2.1): keep it bounded
            al = f1[1, :, j - 1] / f3[1, :, j - 1]
            f1[:, :, j - 1:] -= al[None, :, None] * f3[:, :, j - 1:]
            a[...] = f1[:, :, j - 1]
    return y, f1, f3


class Waves:
    def __init__(self, kpos, L=9.0, n=9000):
        """kpos: array of k >= 0"""
        self.k = np.asarray(kpos, float)
        self.L = L
        y, f1, f3 = integrate_back(self.k, L, n)
        self.y = y
        self.delta = {}
        self.c = {}
        self.Delta = {}
        self.p = {}
        self.q = {}
        for s, idx in (("+", (2, 3)), ("-", (0, 1))):
            A1 = f1[list(idx), :, 0]
            A3 = f3[list(idx), :, 0]
            D = A1[0] * A3[1] - A1[1] * A3[0]
            sph = np.conj(D) / D
            d = np.unwrap(np.angle(sph)) / 2
            # normalise delta(0)=0 (first k is the smallest)
            d = d - np.pi * np.round(d[0] / np.pi)
            c = np.exp(-1j * d) * (A1[0] * np.conj(A1[1]) - A1[1] * np.conj(A1[0])) / (2j * D)
            self.delta[s] = d
            self.c[s] = c
            self.Delta[s] = D
            th_p = np.imag(np.exp(1j * d)[:, None] * f1[0]) + np.real(c)[:, None] * f3[0]
            th_q = np.imag(np.exp(1j * d)[:, None] * f1[1]) + np.real(c)[:, None] * f3[1]
            self.p[s] = th_p  # K x (n+1)
            self.q[s] = th_q

    def on_grid(self, ygrid):
        """evaluate p,q on y>=0 grid (cubic interpolation on the fine grid, exact sine beyond L)"""
        from scipy.interpolate import CubicSpline
        out = {}
        yg = np.asarray(ygrid)
        inside = yg <= self.L
        for s in "+-":
            P = np.sin(np.outer(self.k, yg) + self.delta[s][:, None])
            QQ = np.zeros_like(P)
            P[:, inside] = CubicSpline(self.y, self.p[s], axis=1)(yg[inside])
            QQ[:, inside] = CubicSpline(self.y, self.q[s], axis=1)(yg[inside])
            out[s] = (P, QQ)
        return out


if __name__ == "__main__":
    k = np.concatenate([[1e-6], np.linspace(0.01, 12, 1200)])
    W = Waves(k)
    for s in "+-":
        print("sigma", s, "min |Delta|/<k>^(2 or 0):",
              np.min(np.abs(W.Delta[s]) / (1 + k ** 2) ** (1.0 if s == "+" else 0.0)),
              " max|Im c|:", np.max(np.abs(W.c[s].imag)))
        print("   delta at k=0.01, 1, 3, 12:", [float(np.interp(q, k, W.delta[s])) for q in (0.01, 1, 3, 12)],
              " pi/2=", np.pi / 2)
        # smoothness check at y = 0: parity (p'(0)=0 for +, p(0)=0 for -)
        y = W.y
        h = y[1]
        if s == "+":
            dp = (-25 * W.p[s][:, 0] + 48 * W.p[s][:, 1] - 36 * W.p[s][:, 2] + 16 * W.p[s][:, 3] - 3 * W.p[s][:, 4]) / (12 * h)
            print("   max |p'(0)|:", np.max(np.abs(dp)))
        else:
            print("   max |p(0)|, |q(0)|:", np.max(np.abs(W.p[s][:, 0])), np.max(np.abs(W.q[s][:, 0])))
        # vanishing at k=0: slope
        print("   max_y |p(y,k)|/k at k=0.01 on [0,9]:", np.max(np.abs(W.p[s][1])) / 0.01,
              " max_y |q|/k:", np.max(np.abs(W.q[s][1])) / 0.01)
