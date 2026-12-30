"""Lemma 4: (a) lower bound of max_{k<=2}|f^(k)| / rho^6, (b) measure of the sublevel set against rho^-13 eta^(1/2),
and the intermediate claims (near the poles).  delta_eps is represented by its Fourier series."""
import numpy as np, sys
from maryland import Lam, dist
from scipy.optimize import minimize
rng = np.random.default_rng(11)

class LamF:
    def __init__(s, d, eps, n=64):
        L = Lam(d, eps, 96 if d == 1 else 48)
        g = (np.arange(n) + 0.5) / n - 0.5            # never the pole
        ph = np.arctan(L(g)) / np.pi
        de = ph - g
        de = de - np.round(de)
        c = np.fft.fft(de) / n
        k = np.fft.fftfreq(n, 1 / n)
        c = c * np.exp(-2j * np.pi * k * g[0])
        c[n // 2] = 0
        s.c, s.k = c, k
        keep = np.abs(c) > 1e-18
        s.c, s.k = c[keep], k[keep]
        # check
        s.err = max(np.max(np.abs(s.de(g) - de)), abs(s.de(np.array([0.5]))[0]))
    def _s(s, phi, c):
        phi = np.asarray(phi, float)
        r = np.zeros(phi.shape)
        for ci, ki in zip(c, s.k):
            r += (ci * np.exp(2j * np.pi * ki * phi)).real
        return r
    def de(s, phi): return s._s(phi, s.c)
    def de1(s, phi): return s._s(phi, s.c * 2j * np.pi * s.k)
    def de2(s, phi): return s._s(phi, s.c * (2j * np.pi * s.k) ** 2)
    def all(s, phi):
        L = np.tan(np.pi * (phi + s.de(phi)))
        q = 1 + s.de1(phi)
        L1 = np.pi * (1 + L ** 2) * q
        L2 = 2 * np.pi * L * L1 * q + np.pi * (1 + L ** 2) * s.de2(phi)
        return L, L1, L2

types = [(1, -1), (2, -2), (2, -1, -1), (-2, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1)]

def rho_of(b):
    m = len(b); r = 1
    for i in range(m):
        for j in range(i):
            r = min(r, dist(b[i] - b[j]))
    return r

def F(L, l, b, phi):
    f = f1 = f2 = 0
    for li, bi in zip(l, b):
        a, a1, a2 = L.all(phi + bi)
        f = f + li * a; f1 = f1 + li * a1; f2 = f2 + li * a2
    return f, f1, f2

