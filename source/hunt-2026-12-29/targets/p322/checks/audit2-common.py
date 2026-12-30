"""Tools for the AB model: lifted maps, stationary laws on a grid, Sturm counts.

Conventions of RESULT.md, Section 1: A_{v,E} = [[E-v,-1],[1,0]], e_t = (cos t, sin t),
F_{v,E} lift with F(-pi/2)=0, F(pi/2)=pi, F(t+pi)=F(t)+pi.
"""
import numpy as np

PI = np.pi


def F(v, E, t):
    """lifted map; t real array"""
    t = np.asarray(t, dtype=float)
    k = np.floor((t + PI / 2) / PI)
    s = t - k * PI                     # in [-pi/2, pi/2)
    x = (E - v) * np.cos(s) - np.sin(s)
    y = np.cos(s)
    a = np.arctan2(np.maximum(y, 0.0), x)   # in [0, pi]
    # s=-pi/2 gives (1,0) -> 0
    return a + k * PI


def Finv(v, E, t):
    """inverse lift, by the reflection identity S F S = F^{-1}"""
    return PI / 2 - F(v, E, PI / 2 - np.asarray(t, dtype=float))


class Law:
    """sigma_E as lifted distribution function h_E on a grid (power iteration of (1.8))."""

    def __init__(self, lam, E, M=2 ** 18, tol=1e-12, itmax=20000):
        self.lam, self.E, self.M = lam, E, M
        x = np.linspace(0.0, PI, M + 1)
        self.x = x
        vals = (lam, -lam)
        im = [F(v, E, x) for v in vals]
        im0 = [float(F(v, E, 0.0)) for v in vals]
        h = x / PI
        self.h = h
        for it in range(itmax):
            new = np.zeros_like(h)
            for a, a0 in zip(im, im0):
                new += 0.5 * (self.H(a) - self.H(a0))
            new = np.maximum.accumulate(new)
            new[0] = 0.0
            new /= new[-1]
            err = np.max(np.abs(new - self.h))
            self.h = new
            if err < tol:
                break
        self.iters = it + 1
        self.err = err

    def H(self, y):
        """h_E at arbitrary real points"""
        y = np.asarray(y, dtype=float)
        k = np.floor(y / PI)
        s = (y - k * PI) * (self.M / PI)
        i = np.minimum(s.astype(np.int64), self.M - 1)
        w = s - i
        return k + (1 - w) * self.h[i] + w * self.h[i + 1]

    def rho(self, y):
        """pi-periodic, = -h_E on (-pi/2, pi/2]"""
        y = np.asarray(y, dtype=float)
        k = np.ceil((y - PI / 2) / PI)
        return -self.H(y - k * PI)

    def drift(self, x):
        return 0.5 * sum(self.H(F(v, self.E, x)) for v in (self.lam, -self.lam)) - self.H(x)

    def N(self):
        x = np.linspace(-PI / 2, PI / 2, 2001)
        d = self.drift(x)
        return 1 - d.mean(), d.max() - d.min()

    def Phi(self, x):
        """Phi_E(x)=nu_E((-pi/2,x]) = 1-h_E(pi/2-x), x in (-pi/2,pi/2]"""
        return 1 - self.H(PI / 2 - np.asarray(x, dtype=float))

    def tan_quantile_sample(self, u):
        """samples of tan X, X ~ nu_E, by inversion: X = pi/2 - Y, Y~sigma_E"""
        y = np.interp(u, self.h, self.x)
        return 1 / np.tan(y)            # tan X = cot Y


def all_potentials(lam, n):
    k = np.arange(2 ** n)
    bits = ((k[:, None] >> np.arange(n)[None, :]) & 1)
    return lam * (2.0 * bits - 1.0)


def theta(V, E, n=None):
    """phases theta_n(E) for rows of V (left initial condition 0)"""
    t = np.zeros(V.shape[0])
    n = V.shape[1] if n is None else n
    for j in range(n):
        t = F(V[:, j], E, t)
    return t


def phi(V, E, j0=0):
    """phases phi_{j0}(E) (right initial condition pi/2)"""
    t = np.full(V.shape[0], PI / 2)
    for j in range(V.shape[1] - 1, j0 - 1, -1):
        t = Finv(V[:, j], E, t)
    return t


def count_le(V, E):
    """X_n((-inf,E]) by (1.6)"""
    n = V.shape[1]
    return n - np.ceil((theta(V, E) - PI / 2) / PI - 1e-13).astype(int)
