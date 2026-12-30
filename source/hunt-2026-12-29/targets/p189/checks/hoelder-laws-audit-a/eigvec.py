"""Decay of eigenvectors: P( max over normalised eigenvectors of |phi(x)phi(y)| > e^{-g|x-y|} ).
D=1, eps=1 (Proposition 1(b)) and D=2 at large disorder (Proposition 1(a)).
Numerical evidence only."""
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.linalg import eigh_tridiagonal
from laws import CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE, lattice

L1 = {"cantor*3": (CANTOR3, 3.0), "gauss*1": (GAUSS, 1.0), "cauchy*1": (CAUCHY, 1.0), "square*3": (SQUARE, 3.0)}
D1 = (10, 20, 40, 60, 80, 120)
G1 = (0.02, 0.05, 0.1, 0.15, 0.2)


def job1(a):
    nm, d, seed, M = a
    law, sc = L1[nm]
    rng = np.random.default_rng(seed)
    pad = 15
    n = d + 1 + 2 * pad
    cnt = np.zeros(len(G1))
    for _ in range(M):
        V = sc * law.sample(rng, (n,))
        w, U = eigh_tridiagonal(V, np.ones(n - 1))
        m = np.abs(U[pad] * U[pad + d]).max()
        cnt += [m > np.exp(-g * d) for g in G1]
    return nm, d, M, cnt


L2 = {"cantor*40": (CANTOR3, 40.0), "gauss*15": (GAUSS, 15.0), "cauchy*10": (CAUCHY, 10.0)}
D2 = (1, 2, 3, 4, 5, 6, 8)
G2 = (0.25, 0.5, 1.0)


def job2(a):
    nm, d, seed, M = a
    law, sc = L2[nm]
    rng = np.random.default_rng(seed)
    A, pts = lattice((9, 9))
    n = len(pts)
    idx = {tuple(p): i for i, p in enumerate(pts)}
    d1 = d // 2
    d2 = d - d1
    x = idx[(4 - d1 // 2, 4 - d2 // 2)]
    y = idx[(4 - d1 // 2 + d1, 4 - d2 // 2 + d2)]
    cnt = np.zeros(len(G2))
    b = 200
    for _ in range(M // b):
        V = sc * law.sample(rng, (b, n))
        H = np.repeat(A[None], b, 0)
        H[:, np.arange(n), np.arange(n)] += V
        w, U = np.linalg.eigh(H)
        m = np.abs(U[:, x, :] * U[:, y, :]).max(axis=1)
        cnt += [np.count_nonzero(m > np.exp(-g * d)) for g in G2]
    return nm, d, b * (M // b), cnt


if __name__ == "__main__":
    k = 0
    jobs = []
    for nm in L1:
        for d in D1:
            for p in range(8):
                k += 1
                jobs.append((nm, d, k, 5000))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for nm, d, M, c in ex.map(job1, jobs):
            r = res.setdefault((nm, d), [0, np.zeros(len(G1))])
            r[0] += M
            r[1] += c
    print("D=1, eps=1; P(max|phi(x)phi(y)|>e^{-g d})")
    for nm in L1:
        print(nm, "  d:", D1)
        for i, g in enumerate(G1):
            print(f"   g={g:5.2f}: " + "  ".join(f"{res[(nm, d)][1][i] / res[(nm, d)][0]:.5f}" for d in D1))
    jobs = []
    for nm in L2:
        for d in D2:
            for p in range(8):
                k += 1
                jobs.append((nm, d, k, 6000))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for nm, d, M, c in ex.map(job2, jobs):
            r = res.setdefault((nm, d), [0, np.zeros(len(G2))])
            r[0] += M
            r[1] += c
    print("D=2, 9x9, eps=1; P(max|phi(x)phi(y)|>e^{-g d})")
    for nm in L2:
        print(nm, "  d:", D2)
        for i, g in enumerate(G2):
            print(f"   g={g:5.2f}: " + "  ".join(f"{res[(nm, d)][1][i] / res[(nm, d)][0]:.5f}" for d in D2))
