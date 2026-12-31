"""Test A: Section 6.1 conventions for P(n)=n^2.

S_N(lam) = (1/N) sum_n psi(n/N) e(lam n^2) is computed on the grid lam=j/G by FFT.
The main terms are sum_{R<=U dyadic} sum_{R<=q<2R} sum_{(a,q)=1} Gamma(a/q) zeta(100 R^2 v) Phi(L v),
v = lam - a/q, L = N^2, exactly as in (1.3) of hexagon:2612.12324v1.
We print sup_lam |S_N - main| for U = 1, N^(1/4), sqrt(N) and the same for the theta-derivative divided by L.
"""
import numpy as np, sys
from math import gcd

def bump(x):
    y = np.zeros_like(x)
    m = np.abs(x) < 1
    y[m] = np.exp(-1.0 / (1 - x[m] ** 2))
    return y

def smoothstep(x):
    """C-infinity step from 0 (x<=0) to 1 (x>=1)."""
    x = np.clip(x, 0.0, 1.0)
    a = np.where(x > 0, np.exp(-1.0 / np.maximum(x, 1e-300)), 0.0)
    b = np.where(x < 1, np.exp(-1.0 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)

def zeta(u):
    return smoothstep((1 - np.abs(u)) / 0.5)          # 1 on [-1/2,1/2], 0 off (-1,1)

def psi(t):
    return np.e * bump((t - 1.25) / 0.75)               # support (1/2,2)

def gauss(a, q):
    n = np.arange(q)
    return np.exp(2j * np.pi * ((a * n * n) % q) / q).sum() / q

S0 = 2.0
def Phi_table(umax, weight):
    """Phi(u) = int weight(t) e(u t^2) dt.  The table stores Phi(u) e(-S0 u) (all frequencies in [-1.75,2])
    on a grid of spacing 1/smax; phi_eval uses 4-point Lagrange interpolation (relative error about 4e-5)."""
    smax = 64.0
    M = 1 << 23
    s = (np.arange(M) + 0.5) * smax / M
    t = np.sqrt(s)
    dens = np.zeros(M)
    m = (s > 0.25) & (s < 4)
    dens = np.zeros(M, dtype=complex)
    dens[m] = weight(t[m]) / (2 * t[m])
    F = np.fft.ifft(dens) * M * (smax / M)
    k = np.rint(np.fft.fftfreq(M, d=1.0 / M)).astype(np.int64)
    u = k / smax
    F = F * np.exp(2j * np.pi * u * (0.5 * smax / M - S0))
    F = np.fft.fftshift(F)
    return smax, F

def phi_eval(tab, x):
    smax, F = tab
    M = len(F)
    y = x * smax + M // 2
    i = np.floor(y).astype(np.int64)
    h = y - i
    f = [F[np.clip(i + r, 0, M - 1)] for r in (-1, 0, 1, 2)]
    v = (-h * (h - 1) * (h - 2) / 6 * f[0] + (h + 1) * (h - 1) * (h - 2) / 2 * f[1]
         - (h + 1) * h * (h - 2) / 2 * f[2] + (h + 1) * h * (h - 1) / 6 * f[3])
    return v * np.exp(2j * np.pi * S0 * x)

def run(N, deriv=False, G=None):
    L = N * N
    G = G or (1 << int(np.ceil(np.log2(16 * L))))
    n = np.arange(1, 2 * N + 1)
    w = psi(n / N) / N
    if deriv:
        w = w * 2j * np.pi * (n * n) / L
    c = np.zeros(G, dtype=complex)
    np.add.at(c, (n * n) % G, w)
    S = np.fft.ifft(c) * G                              # S(j/G) = sum c_k e(jk/G)
    wt = (lambda t: psi(t)) if not deriv else (lambda t: 2j * np.pi * t * t * psi(t))
    tab = Phi_table(None, wt)
    Phi = lambda x: phi_eval(tab, x)
    if deriv:
        tab0 = Phi_table(None, lambda t: psi(t))
        Phi0 = lambda x: phi_eval(tab0, x)
        h = 1e-5
        dzeta = lambda x: (zeta(x + h) - zeta(x - h)) / (2 * h)
    out = {}
    main = np.zeros(G, dtype=complex)
    R = 1
    marks = {}
    lims = {'U=1': 1, 'U=N^(1/4)': N ** 0.25, 'U=sqrt N': N ** 0.5}
    while R <= N ** 0.5 + 1e-9:
        for q in range(R, 2 * R):
            for a in range(q):
                if gcd(a, q) != 1 and q > 1:
                    continue
                if q == 1 and a != 0:
                    continue
                g = gauss(a, q)
                if abs(g) < 1e-14:
                    continue
                half = int(G / (100 * R * R)) + 2
                j0 = int(round(a * G / q))
                j = np.arange(j0 - half, j0 + half + 1)
                v = j / G - a / q
                val = zeta(100 * R * R * v) * Phi(L * v)
                if deriv:
                    val = val + (100 * R * R / L) * dzeta(100 * R * R * v) * Phi0(L * v)
                np.add.at(main, j % G, g * val)
        for name, u in lims.items():
            if R <= u + 1e-9 and 2 * R > u + 1e-9:
                out[name] = np.abs(S - main).max()
        R *= 2
    return out, np.abs(S).max()

if __name__ == '__main__':
    for e in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        N = 1 << e
        o, m = run(N)
        o2, m2 = run(N, deriv=True)
        print(N, {k: round(float(v), 5) for k, v in o.items()}, 'N^(1/4)*err=%.3f' % (o['U=sqrt N'] * N ** 0.25),
              '| derivative/L', {k: round(float(v), 5) for k, v in o2.items()}, 'N^(1/4)*err=%.3f' % (o2['U=sqrt N'] * N ** 0.25), flush=True)
