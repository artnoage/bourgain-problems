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

for d, eps in [(1, 0.0), (1, 0.05), (1, -0.05), (1, 0.12), (2, 0.05), (2, -0.06)]:
    L = LamF(d, eps)
    print(f"--- d={d} eps={eps}: error of the Fourier representation {L.err:.1e}, sup|delta'| = {np.max(np.abs(L.de1(np.linspace(0,1,4001)))):.4f}")
    # (a)
    out = {}
    for l in types:
        best = np.inf; besta = np.inf; bestinfo = None
        for trial in range(200):
            m = len(l)
            scale = 10 ** rng.uniform(-1.7, 0)
            b = rng.random() + scale * rng.random(m) if trial % 2 else rng.random(m)
            rho = rho_of(b)
            if rho < 0.004: continue
            phi = np.linspace(0, 1, 4001) + rng.random() / 4001
            f, f1, f2 = F(L, l, b, phi)
            g = np.maximum(np.maximum(np.abs(f), np.abs(f1)), np.abs(f2))
            i = np.argmin(g)
            r = g[i] / rho ** 6
            if r < best: best = r; bestinfo = (rho, g[i])
            besta = min(besta, g[i] / rho ** 2)
        # local minimisation over (phi, b) of max|f^(k)| with rho >= rho0
        out[l] = (best, bestinfo, besta)
        print(f"  (a) l={l}: min max|f^(k)|/rho^6 = {best:.3g} (rho={bestinfo[0]:.3f}, value {bestinfo[1]:.3g}); min max|f^(k)|/rho^2 = {besta:.3g}")
    # near the poles
    worst = np.inf
    for trial in range(400):
        l = types[rng.integers(len(types))]; m = len(l)
        b = rng.random(m) if trial % 2 else rng.random() + 0.05 * rng.random(m)
        rho = rho_of(b)
        if rho < 1e-4: continue
        i = rng.integers(m)
        D = rho / 40 * rng.random(200) * rng.choice([-1, 1], 200)
        phi = 0.5 + D - b[i]
        f = F(L, l, b, phi)[0]
        worst = min(worst, np.min(np.abs(f)) * rho)
    print(f"  near the poles: min |f| rho = {worst:.3f} (claimed >= 9.4)")
    # (b)
    n = 2_000_000
    phi = (np.arange(n) + 0.5) / n
    La = np.tan(np.pi * (phi + L.de(phi)))
    wr = 0; wr2 = 0
    for l in types:
        w1 = 0; info = None
        for trial in range(60):
            m = len(l)
            # beta on the grid, so that shifts are exact
            sc = 10 ** rng.uniform(-2.5, 0)
            s_ = (rng.random(m) * sc * n).astype(int) % n
            b = s_ / n
            rho = rho_of(b)
            if rho < 1e-3: continue
            f = np.zeros(n)
            for li, si in zip(l, s_):
                f += li * np.roll(La, -si)
            af = np.abs(f)
            for eta in [1, 0.1, 1e-2, 1e-3, 1e-4]:
                me = np.mean(af <= eta)
                r = me / eta ** 0.5 * rho ** 13
                r2 = me / eta ** 0.5 * rho
                if r > wr: wr = r
                if r2 > w1: w1 = r2; info = (rho, eta, me)
        print(f"  (b) l={l}: max measure*rho/eta^(1/2) = {w1:.3g} at (rho,eta,measure)={info}")
    print(f"  (b) max over all of measure*rho^13/eta^(1/2) = {wr:.3g}")
    sys.stdout.flush()
