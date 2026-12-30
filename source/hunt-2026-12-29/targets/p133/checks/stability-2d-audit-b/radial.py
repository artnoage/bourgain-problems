"""Radial functions on R^2: quasi-discrete Hankel (Fourier-Bessel) collocation on [0,R] with Dirichlet condition at R,
integrating-factor Runge-Kutta method of order 8 (coefficients of Dormand-Prince 8(5,3))."""
import numpy as np
from scipy.special import jn_zeros, j0, j1
from scipy.integrate._ivp import dop853_coefficients as dc
from ground import solve_ground

A8 = dc.A[:12, :12]; B8 = dc.B; C8 = dc.C[:12]


def j0zeros(n):
    z = jn_zeros(0, min(n, 500))
    if n > 500:
        m = np.arange(501, n + 1)
        b = (m - .25) * np.pi
        x = b + 1 / (8 * b) - 124 / (3 * (8 * b) ** 3) + 120928 / (15 * (8 * b) ** 5)
        for _ in range(3):
            x = x + j0(x) / j1(x)
        z = np.concatenate([z, x])
    return z


class Radial:
    def __init__(self, R, n):
        al = j0zeros(n + 1)
        S = al[n]; al = al[:n]
        self.R, self.n, self.S, self.al = R, n, S, al
        self.r = al * R / S
        self.k = al / R
        self.K = S / R
        self.J = np.abs(j1(al))
        T = 2 * j0(np.outer(al, al) / S) / (np.outer(self.J, self.J) * S)
        self.defect = np.abs(T @ T - np.eye(n)).max()
        w, V = np.linalg.eigh((T + T.T) / 2)
        self.T = (V * np.sign(w)) @ V.T
        self.defect2 = np.abs(self.T - T).max()
        # quadrature: int_{R^2} f dx = sum wq f(r_n)
        self.wq = 2 * np.pi * 2 / (self.K ** 2 * self.J ** 2)
        self.sq = np.sqrt(self.wq)          # c_n = sq * f(r_n), |c|^2 = ||f||^2
        # Fourier side: hat f(k_m) = fac_m * (T c)_m ; Plancherel (2 pi)^-2 int |hat f|^2 = |c|^2
        # normalised basis functions phi_m(r) = J0(k_m r) / (sqrt(pi) R |J1(al_m)|)
        self.phin = 1 / (np.sqrt(np.pi) * R * self.J)
        self.sgn = None

    def to_c(self, f):
        return self.sq * f

    def fr(self, c):
        return c / self.sq

    def hat(self, c):
        """coefficients a_m with f = sum a_m phi_m"""
        return self.T @ c

    def evalat(self, a, r):
        """evaluate f = sum a_m phi_m at the points r (<= R)"""
        r = np.atleast_1d(r)
        return j0(np.outer(r, self.k)) @ (a * self.phin)

    def coef_from_ft(self, fh):
        """a_m from the Fourier transform fh(k) (function decaying inside [0,R]): a_m = int f phi_m = phin * fh(k_m)"""
        return self.phin * fh(self.k)


class Flow:
    """ y' = L y + N(y),  L = -i (k^2 + mu),  y = coefficients a_m"""
    def __init__(self, G, mu, h, nonlin):
        self.G, self.h, self.nl = G, h, nonlin
        L = -1j * (G.k ** 2 + mu)
        self.E = [np.exp(c * h * L) for c in C8]
        self.Em = [np.conj(e) for e in self.E]
        self.E1 = np.exp(h * L)

    def T(self, a):
        x = self.G.T @ np.column_stack([a.real, a.imag])
        return x[:, 0] + 1j * x[:, 1]

    def step(self, a):
        h = self.h
        Gs = []
        for i in range(12):
            y = a.copy()
            for j in range(i):
                if A8[i, j] != 0:
                    y = y + h * A8[i, j] * Gs[j]
            y = self.E[i] * y
            Gs.append(self.Em[i] * self.T(self.nl(self.T(y))))
        y = a.copy()
        for i in range(12):
            if B8[i] != 0:
                y = y + h * B8[i] * Gs[i]
        return self.E1 * y


class Soliton:
    """Q, rho, projections on the radial generalised kernel, on the grid of G"""
    def __init__(self, G):
        H, Q, Qp, Q1, rho = solve_ground(30.0, 901)
        r = G.r
        self.G = G
        inside = r < 29.5
        q = np.zeros(G.n); q1 = np.zeros(G.n); rh = np.zeros(G.n)
        q[inside] = H.interp(Q, r[inside]); q1[inside] = H.interp(Q1, r[inside]); rh[inside] = H.interp(rho, r[inside])
        self.Q, self.Q1, self.rho = q, q1, rh
        self.n = [1j * q, q1.astype(complex), 1j * r ** 2 * q, rh.astype(complex)]
        self.nc = np.array([G.sq * v for v in self.n])            # scaled
        self.M = np.array([[np.imag(np.sum(self.nc[j] * np.conj(self.nc[i]))) for j in range(4)] for i in range(4)])

    def P0coef(self, c):
        b = np.array([np.imag(np.sum(c * np.conj(self.nc[i]))) for i in range(4)])
        return np.linalg.solve(self.M, b)

    def P0(self, c):
        return self.P0coef(c) @ self.nc


def make_nl(G, S, kind, qfac=1.0, cfac=1.0):
    """nonlinear part in physical space acting on scaled values c = sq * eta"""
    sq = G.sq; Q = S.Q if S is not None else None
    if kind == 'free_cubic':
        return lambda c: 1j * np.abs(c / sq) ** 2 * c
    if kind == 'lin':
        Q2 = Q ** 2
        return lambda c: 1j * Q2 * (2 * c + np.conj(c))
    if kind == 'full':
        Q2 = Q ** 2
        def f(c):
            e = c / sq
            ae = np.abs(e) ** 2
            return 1j * sq * (Q2 * (2 * e + np.conj(e)) + qfac * Q * (e ** 2 + 2 * ae) + cfac * ae * e)
        return f


if __name__ == '__main__':
    import time
    for R, n in ((30., 900), (260., 2000)):
        t = time.time(); G = Radial(R, n)
        print('R', R, 'n', n, 'K', G.K, 'defect of T^2=1:', G.defect, 'change of T', G.defect2, 'time', time.time() - t)
        f = np.exp(-G.r ** 2 / 2)
        c = G.to_c(f)
        print('  norm^2 of a Gaussian', np.sum(c ** 2) - np.pi)
        a = G.hat(c)
        print('  its transform', np.abs(a - G.phin * 2 * np.pi * np.exp(-G.k ** 2 / 2)).max())
        lap = G.fr(G.T @ (-G.k ** 2 * a))
        print('  Laplacian', np.abs(lap - (G.r ** 2 - 2) * f).max())
        S = Soliton(G)
        q = G.to_c(S.Q)
        res = G.T @ (-G.k ** 2 * (G.T @ q)) - q + G.sq * S.Q ** 3
        print('  residual of the ground state (L2)', np.linalg.norm(res), ' mass', np.sum(q ** 2))
        lr = -(G.T @ (-G.k ** 2 * (G.T @ (G.sq * S.rho)))) + G.sq * S.rho - 3 * G.sq * S.Q ** 2 * S.rho - G.sq * G.r ** 2 * S.Q
        print('  residual of L+ rho = r^2 Q', np.linalg.norm(lr))
        print('  symplectic matrix\n', np.round(S.M, 8))


def polish(G, S):
    """Newton on the grid itself: Q, Q1, rho as solutions of the discrete equations"""
    Lap = -(G.T * G.k ** 2) @ G.T
    I = np.eye(G.n); q = G.to_c(S.Q)
    for it in range(6):
        Qv = q / G.sq
        res = Lap @ q - q + Qv ** 2 * q
        d = np.linalg.solve(Lap - I + np.diag(3 * Qv ** 2), -res)
        q = q + d
        if np.linalg.norm(d) < 1e-13:
            break
    Qv = q / G.sq
    Lp = -Lap + I - np.diag(3 * Qv ** 2)
    Lm = -Lap + I - np.diag(Qv ** 2)
    q1 = np.linalg.solve(Lp, -2 * q)
    rh = np.linalg.solve(Lp, G.r ** 2 * q)
    r2q = G.r ** 2 * q
    info = dict(resQ=np.linalg.norm(Lap @ q - q + Qv ** 2 * q), dQ1=np.linalg.norm(q1 - G.sq * S.Q1),
                Lm_r2Q=np.linalg.norm(Lm @ r2q + 4 * q1), drho=np.linalg.norm(rh - G.sq * S.rho))
    S.Q, S.Q1, S.rho = Qv, q1 / G.sq, rh / G.sq
    S.nc = np.array([1j * q, q1.astype(complex), 1j * r2q, rh.astype(complex)])
    S.n = [v / G.sq for v in S.nc]
    S.M = np.array([[np.imag(np.sum(S.nc[j] * np.conj(S.nc[i]))) for j in range(4)] for i in range(4)])
    return info
