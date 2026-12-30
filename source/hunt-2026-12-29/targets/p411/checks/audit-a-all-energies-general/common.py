"""Common tools for the numerical tests (one particle). Numerical evidence only."""
import numpy as np

OMEGA = (np.sqrt(5.0) - 1) / 2
LAM = 2.0


class Pot:
    """v(x) = sum_k 2 Re( c_k e^{2 pi i k x} ), c_k complex, k=1..K (mean zero)."""

    def __init__(self, coeffs, name, cr=None):
        self.c = {k: complex(c) for k, c in coeffs.items()}
        self.name = name
        self.cr = cr

    def v(self, z):
        z = np.asarray(z)
        s = 0
        for k, c in self.c.items():
            s = s + c * np.exp(2j * np.pi * k * z) + np.conj(c) * np.exp(-2j * np.pi * k * z)
        if np.isrealobj(z):
            return s.real
        return s

    def dv(self, z):
        z = np.asarray(z)
        s = 0
        for k, c in self.c.items():
            s = s + 2j * np.pi * k * (c * np.exp(2j * np.pi * k * z) - np.conj(c) * np.exp(-2j * np.pi * k * z))
        if np.isrealobj(z):
            return s.real
        return s


# Example A: v = 2 lam (cos 2 pi x + eps cos 4 pi x), reflection symmetric with c_r = 0
EPS_A = 0.1
POT_A = Pot({1: LAM, 2: LAM * EPS_A}, "A: 4cos(2pi x)+0.4cos(4pi x)", cr=0.0)
# Example B: v = 2 lam cos 2 pi x + 2 del sin 4 pi x, no reflection symmetry
DEL_B = 0.2
POT_B = Pot({1: LAM, 2: DEL_B / 1j}, "B: 4cos(2pi x)+0.4sin(4pi x)", cr=None)
POT_AMO = Pot({1: LAM}, "AMO: 4cos(2pi x)", cr=0.0)


def green_avg(pot, e, y, nx=512, nit=400):
    """W'(e) = int_0^1 dx / (e - v(z) - m+(z) - m-(z)), z = x+iy, and L(e,y) = int log|1/m+|"""
    x = (np.arange(nx) + 0.5) / nx
    z = x + 1j * y
    mp = np.zeros(nx, dtype=complex)
    mm = np.zeros(nx, dtype=complex)
    for j in range(nit, 0, -1):
        mp = 1.0 / (e - pot.v(z + j * OMEGA) - mp)
        mm = 1.0 / (e - pot.v(z - j * OMEGA) - mm)
    g = 1.0 / (e - pot.v(z) - mp - mm)
    L = np.mean(-np.log(np.abs(mp)))
    return np.mean(g), L


def lyap(pot, e, y, N=200000, nx=8, seed=1):
    """L(e,y) by transfer matrices; average over nx starting phases"""
    rng = np.random.default_rng(seed)
    x = rng.random(nx)
    a = np.ones(nx, dtype=complex)
    b = np.zeros(nx, dtype=complex)
    s = np.zeros(nx)
    for n in range(N):
        t = e - pot.v(x + 1j * y + n * OMEGA)
        a, b = t * a - b, a
        if n % 10 == 9:
            r = np.sqrt(np.abs(a) ** 2 + np.abs(b) ** 2)
            a /= r
            b /= r
            s += np.log(r)
    return s.mean() / N, s.std() / N


# Example A' (satisfies (A1)): smaller second harmonic
POT_A2 = Pot({1: LAM, 2: LAM * 0.05}, "A': 4cos(2pi x)+0.2cos(4pi x)", cr=0.0)
