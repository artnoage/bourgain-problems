"""Longer distances for eigvec.py (D=1, eps=1): turnover of P(max|phi(x)phi(y)|>e^{-gd}) in d for small g. Evidence only."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import eigvec
eigvec.G1 = (0.03, 0.04, 0.05, 0.06)
G = eigvec.G1
D = (80, 120, 200, 320, 480)
def f(a):
    eigvec.G1 = G
    return eigvec.job1(a)
if __name__ == "__main__":
    jobs = []; k = 90000
    for nm in ("cantor*3", "gauss*1", "square*3"):
        for d in D:
            tot = {80: 160000, 120: 120000, 200: 80000, 320: 40000, 480: 24000}[d]
            for p in range(16):
                k += 1; jobs.append((nm, d, k, tot // 16))
    res = {}
    with ProcessPoolExecutor(8) as ex:
        for nm, d, M, c in ex.map(f, jobs):
            r = res.setdefault((nm, d), [0, np.zeros(len(G))]); r[0] += M; r[1] += c
    for nm in ("cantor*3", "gauss*1", "square*3"):
        print(nm, " d:", D)
        for i, g in enumerate(G):
            print(f"   g={g:5.2f}: " + "  ".join(f"{res[(nm, d)][1][i] / res[(nm, d)][0]:.6f}" for d in D))
