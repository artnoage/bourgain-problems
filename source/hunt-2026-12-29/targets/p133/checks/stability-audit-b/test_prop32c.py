"""
Numerical test of Proposition 3.2 (estimate (3.2)) and Proposition 2.9(a) for N = 4
(Section 3 does not use N >= 8).  Profiles: a borderline flat one, h ~ sgn(k)|k|^{N-1/2+0.02},
a smooth flat one, and a generic odd one h ~ k near 0.
"""
import numpy as np
from fft_transform import FastDFT, BT_norm
from dw import Q
import sys

N = 4
kappa = N / 2 + 0.75
D = FastDFT(M=2 ** 19, dy=0.05, Kmax=5.5)
k, y = D.k, D.y
print("dk", D.dk, "nk", D.nk, "ymax", y[-1], flush=True)


def Fm(eta, m):
    """homogeneous part of degree m of F(eta)"""
    c, cb = eta, np.conj(eta)
    QQ = Q(np.minimum(y, 200))
    from math import comb
    s = 0
    for i in range(4):
        for j in range(3):
            if i + j == m:
                s = s + comb(3, i) * comb(2, j) * c ** i * cb ** j
    return QQ ** (5 - m) * s


profiles = {
    "borderline": {"+": k ** (N - 0.48) * np.exp(-1.6 * k ** 2) * (1 + 0.5j), "-": k ** (N - 0.48) * np.exp(-1.4 * k ** 2) * (0.7 - 1j)},
    "smooth flat": {"+": k ** (N + 1) * np.exp(-1.6 * k ** 2) * (1 + 0.5j), "-": k ** (N + 1) * np.exp(-1.4 * k ** 2) * (0.7 - 1j)},
    "generic": {"+": k * np.exp(-1.6 * k ** 2) * (1 + 0.5j), "-": k * np.exp(-1.4 * k ** 2) * (0.7 - 1j)},
}
for name, h in [("generic", profiles["generic"]), ("borderline", profiles["borderline"])]:
    print("profile:", name, flush=True)
    old = None
    for tau in (32, 45, 64, 90, 128, 181, 256, 362, 512, 724, 1000):
        T = np.sqrt(1 + tau ** 2)
        ph = np.exp(-1j * tau * (1 + k ** 2))
        etap, etam = D.G({s: ph * h[s] for s in "+-"})
        nh = sum(BT_norm(k, h[s], T, N, filt=3000)[0] for s in "+-")
        loc = np.sqrt(np.sum(D.wy * np.exp(-0.5 * y) * (abs(etap) ** 2 + abs(etam) ** 2)))
        row = [tau, nh, loc * T ** kappa / nh]
        for m in (2, 3, 4, 5):
            R = D.F(1j * Fm(etap, m), 1j * Fm(etam, m))
            val = sum(BT_norm(k, np.exp(1j * tau * (1 + k ** 2)) * R[s], T, N, filt=2 * tau * 5.5 + 60)[0] for s in "+-")
            row.append(val * T ** 1.5 / nh ** m)
        print("  tau=%4d  ||h||_BT=%9.3e  loc*T^kappa/||h||=%8.3e   ratio(3.2) m=2..5: %s" %
              (row[0], row[1], row[2], "  ".join("%8.2e" % v for v in row[3:])), flush=True)
