"""Kernels which live on a proper subgroup of G, so that a(chi,0) = 1 for some chi != 0.
G = Z_12, T_w = unit mass at 3*floor(4u), w = e(u); then chi = 4, 8 are trivial on the support, a(4,0) = a(8,0) = 1.
Also T_w = unit mass at 0 (a(chi,0) = 1 for all chi) and T_w = Haar measure.
nu^t is computed as the law of y+s-s' (Gauss-Legendre), and compared with (3.8).  For comparison: the law of y+s alone.
"""
import numpy as np
e = lambda u: np.exp(2j * np.pi * u)
N = 12; M = 4
G = np.arange(N); ch = e(np.outer(G, G) / N)
xg, wg = np.polynomial.legendre.leggauss(20); xg = (xg + 1) / 2; wg = wg / 2
rng = np.random.default_rng(3)
b = np.array([1, 5, 4])                                   # characters of S (4 is trivial on the support of T_w)
eps = e(rng.random(3)); S = sum(z * ch[c] for z, c in zip(eps, b)) / np.sqrt(3)
Psi = S / np.maximum(1, np.abs(S))
t = e(rng.random())
def law(name):
    T = np.zeros((M, N))                                  # law of s on the arc number j
    for j in range(M):
        if name == "subgroup": T[j, 3 * j] = 1
        if name == "point": T[j, 0] = 1
        if name == "haar": T[j] = 1 / N
    return T
for name in ("subgroup", "point", "haar"):
    T = law(name)
    D = np.array([[sum(T[(j + i) % M, (s + r) % N] * T[j, s] for j in range(M) for s in range(N)) / M for r in range(N)] for i in range(M)])
    nu = np.zeros(N)
    for i in range(M):
        for l, q in zip(xg, wg):
            w = e((i + l) / M)
            R = (1 - l) * D[i] + l * D[(i + 1) % M]
            Nt = 1 + .5 * (t * w * Psi).real
            nu += q / M / N * np.array([np.sum(Nt * R[(g - G) % N]) for g in range(N)])
    nuhat = np.conj(ch) @ nu
    That = T @ np.conj(ch).T                              # That[j,chi]
    arc = lambda n: np.full(M, 1 / M) if n == 0 else (e(n * (np.arange(M) + 1) / M) - e(n * np.arange(M) / M)) / (2j * np.pi * n)
    a = {n: arc(n) @ That for n in (-1, 0, 1)}
    Nh = {0: np.eye(N)[0], 1: np.conj(ch) @ Psi / N / 4 * t, -1: np.conj(ch) @ np.conj(Psi) / N / 4 / t}
    rhs = sum(np.abs(a[n]) ** 2 * Nh[n] for n in a)
    mx = max(np.abs(Nh[1]).max(), np.abs(Nh[-1]).max())
    print(f"{name:9s} |a(chi,0)| =", np.round(np.abs(a[0]), 3), "\n          |a(chi,1)| =", np.round(np.abs(a[1]), 3),
          "\n          |nu^(chi)| =", np.round(np.abs(nuhat), 4), " error of (3.8): %.1e" % np.abs(nuhat - rhs).max(),
          " max|N^| = %.4f" % mx, " nu >= 0:", nu.min() > -1e-14)
    assert np.abs(nuhat[1:]).max() <= mx + 1e-13 and abs(nu.sum() - 1) < 1e-12
