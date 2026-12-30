"""Floating point illustration of Proposition 10 (c): int tau e(q_m b) dy -> int_C tau dy. Not a proof.

On C the phase q_m b(y) is an integer up to 2^{-m-...} (see exact_checks.py, item 8), on gaps of step k > m it is
constant up to an integer and a tiny error, on gaps of step k <= m it is (integer) + 2^{m^3-k^3} Phi(t),
t = 8^k (y-a_G), Phi(t) = int_0^t phi_0.  The gaps are generated exactly with fractions.
"""
from fractions import Fraction as Fr
import numpy as np

n = 2_000_000
t = np.linspace(0, 1, n + 1)
p = np.zeros_like(t)
p[1:-1] = np.exp(-1 / (t[1:-1] * (1 - t[1:-1])))
C0 = 1 / (np.sum(p) / n)
phi = C0 * p
Phi = np.concatenate(([0], np.cumsum((phi[1:] + phi[:-1]) / 2) / n))
Phi /= Phi[-1]


def tau(y):
    y = np.asarray(y, dtype=float)
    o = np.zeros_like(y)
    m = (y > 0) & (y < 1)
    o[m] = C0 * np.exp(-1 / (y[m] * (1 - y[m])))
    return o


def gaps(K):
    comps = [(Fr(0), Fr(1))]
    out = []
    for k in range(1, K + 1):
        l = Fr(1, 8**k)
        new, g = [], []
        for (u, v) in comps:
            c = (u + v) / 2
            g.append((c - l / 2, c + l / 2))
            new += [(u, c - l / 2), (c + l / 2, v)]
        comps = new
        out.append(g)
    return out, comps


def osc(aG, k, N):
    """int_G tau(y) e(N Phi(8^k (y-a_G))) dy, piecewise linear phase (exact integration on each cell)."""
    y = float(aG) + t / 8**k
    A = tau(y)
    ph = 2 * np.pi * N * Phi
    d = np.diff(ph)
    E0 = np.exp(1j * ph[:-1])
    small = np.abs(d) < 1e-6
    f = np.where(small, 1 + 0.5j * d, 0)
    nz = ~small
    f[nz] = (np.exp(1j * d[nz]) - 1) / (1j * d[nz])
    return np.sum((A[1:] + A[:-1]) / 2 * E0 * f) / n / 8**k


K = 7
G, comps = gaps(K)
print("total length of C_%d:" % K, float(sum(v - u for u, v in comps)))
tot = 1.0
gm = [sum(np.mean(tau(float(g[0]) + t[::200] / 8**k)) / 8**k for g in G[k - 1]) for k in range(1, K + 1)]
intC = 1 - sum(gm)
print("int_C tau ~ %.6f (gaps up to step %d removed)" % (intC, K))
for m in range(1, 5):
    val = 1.0 + 0j
    for k in range(1, m + 1):
        N = 2.0**(m**3 - k**3)
        for g in G[k - 1]:
            full = np.mean(tau(float(g[0]) + t[::200] / 8**k)) / 8**k
            val += (osc(g[0], k, N) if N < 1e9 else 0) - full
    print("m = %d:  int tau e(q_m b) ~ %.6f %+.6fi   difference to int_C tau: %.2e" % (m, val.real, val.imag, abs(val - intC)))
print("(for m = 4 the gap integrals with frequency 2^(64-k^3), k <= 3, are replaced by 0)")
