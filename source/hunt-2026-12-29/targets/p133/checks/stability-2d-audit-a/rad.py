"""Radial tools: composite Gauss-Legendre panels with spectral integration matrices,
semi-separable kernels a(r_<) b(r_>), the ground state Q of  Q'' + Q'/r - Q + Q^3 = 0.
Independent of the author's programs."""
import numpy as np
from numpy.polynomial import legendre as L
from scipy.special import iv, kv, jv, yv, ive, kve


class Grid:
    def __init__(self, breaks, p=16):
        x, w = L.leggauss(p)
        V = L.legvander(x, p - 1)
        Vinv = np.linalg.inv(V)
        # integration of Legendre polynomials from -1 to x_i
        I = np.zeros((p, p))
        for n in range(p):
            c = np.zeros(n + 1)
            c[n] = 1
            ci = L.legint(c, lbnd=-1)
            I[:, n] = L.legval(x, ci)
        self.S = I @ Vinv            # S f = int_{-1}^{x_i} f
        D = np.zeros((p, p))
        for n in range(1, p):
            c = np.zeros(n + 1)
            c[n] = 1
            D[:, n] = L.legval(x, L.legder(c))
        self.D1 = D @ Vinv
        self.p = p
        self.breaks = np.asarray(breaks, float)
        a, b = self.breaks[:-1], self.breaks[1:]
        self.h = (b - a) / 2
        self.r = (a[:, None] + self.h[:, None] * (x[None, :] + 1)).ravel()
        self.w = (self.h[:, None] * w[None, :]).ravel()
        self.np = len(a)
        self.n = self.np * p
        # matrix of  f -> int_0^{r_i} f(r') dr'
        n = self.n
        T = np.zeros((n, n))
        for j in range(self.np):
            sl = slice(j * p, (j + 1) * p)
            T[sl, sl] = self.h[j] * self.S
            if j + 1 < self.np:
                T[(j + 1) * p:, sl] = self.w[sl][None, :]
        self.Tleft = T
        self.Tright = self.w[None, :] - T
        # differentiation (panelwise)
        Dm = np.zeros((n, n))
        for j in range(self.np):
            sl = slice(j * p, (j + 1) * p)
            Dm[sl, sl] = self.D1 / self.h[j]
        self.Dm = Dm

    def kernel(self, a_lt, b_gt):
        """matrix of  f -> b(r) int_0^r a f r'dr' + a(r) int_r^inf b f r'dr'"""
        r = self.r
        return (b_gt[:, None] * self.Tleft * (a_lt * r)[None, :]
                + a_lt[:, None] * self.Tright * (b_gt * r)[None, :])


def default_breaks(Rmax=24.0, hmax=1.0):
    br = [0.0]
    x = 2.0 ** -14
    while x < 1.0 - 1e-12:
        br.append(x)
        x *= 2
    br = br + list(np.arange(1.0, Rmax + hmax / 2, hmax))
    return br


def yuk_kernel(grid, mu, m):
    """kernel of (-Delta_m + mu^2)^{-1} on the grid: I_m(mu r<) K_m(mu r>)"""
    r = grid.r
    # scaled to avoid overflow
    a = ive(m, mu * r)
    b = kve(m, mu * r)
    e = np.exp(-mu * (r[:, None] - r[None, :]))
    R = r
    lower = b[:, None] * grid.Tleft * (a * R)[None, :] * np.where(r[:, None] >= r[None, :] - 1e9, 1, 1)
    upper = a[:, None] * grid.Tright * (b * R)[None, :]
    # exponential factors: lower uses e^{-mu(r-r')}, upper e^{-mu(r'-r)}; the spectral integration
    # matrices couple nodes of one panel on both sides, so use exact exponentials there
    return lower * np.exp(-mu * (r[:, None] - r[None, :])) + upper * np.exp(-mu * (r[None, :] - r[:, None]))


def ground_state(grid, verbose=False):
    """Newton for Q = (1-Delta)^{-1} Q^3 on the radial grid."""
    from scipy.integrate import solve_ivp

    def rhs(r, y):
        q, qp = y
        return [qp, q - q ** 3 - qp / r]

    def shoot(q0, R=14.0):
        r0 = 1e-6
        y0 = [q0 + (q0 - q0 ** 3) * r0 ** 2 / 4, (q0 - q0 ** 3) * r0 / 2]
        ev1 = lambda r, y: y[0]
        ev1.terminal = True
        ev2 = lambda r, y: y[1] - 1e-14 if r > 0.05 else -1.0
        ev2.terminal = True
        ev2.direction = 1
        s = solve_ivp(rhs, [r0, R], y0, method='DOP853', rtol=1e-12, atol=1e-14, events=[ev1, ev2], dense_output=True)
        return s
    lo, hi = 2.0, 2.4
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        s = shoot(mid)
        if len(s.t_events[0]):
            hi = mid     # crosses zero -> too large
        else:
            lo = mid
    s = shoot(lo)
    r = grid.r
    rc = min(s.t[-1], 9.0)
    Q = np.empty_like(r)
    ins = r <= rc
    Q[ins] = s.sol(np.maximum(r[ins], 1e-6))[0]
    qc = s.sol(rc)[0]
    Q[~ins] = qc * kv(0, r[~ins]) / kv(0, rc)
    K = yuk_kernel(grid, 1.0, 0)
    I = np.eye(grid.n)
    for it in range(12):
        F = Q - K @ Q ** 3
        J = I - K * (3 * Q ** 2)[None, :]
        dQ = np.linalg.solve(J, -F)
        Q = Q + dQ
        if verbose:
            print('newton', it, np.max(np.abs(dQ)))
        if np.max(np.abs(dQ)) < 1e-14:
            break
    return Q, lo


if __name__ == '__main__':
    g = Grid(default_breaks(24.0), 16)
    Q, q0 = ground_state(g, True)
    r, w = g.r, g.w
    # derivative by the integral representation:   r Q' = int_0^r (Q - Q^3) r' dr'
    rQp = g.Tleft @ ((Q - Q ** 3) * r)
    print('n', g.n, 'Q(0) shooting', q0, 'Q first node', Q[0])
    I2 = 2 * np.pi * np.sum(w * r * Q ** 2)
    I4 = 2 * np.pi * np.sum(w * r * Q ** 4)
    Ig = 2 * np.pi * np.sum(w * r * (rQp / r) ** 2)
    print('mass', I2, 'half int Q^4', I4 / 2, 'grad', Ig)
