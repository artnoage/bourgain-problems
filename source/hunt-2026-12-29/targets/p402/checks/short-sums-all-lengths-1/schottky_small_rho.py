"""Continuation of schottky_test.py to smaller rho (d=2, J=2,3; d=3, J=2): the concentration near hyperplanes goes to 0 also for larger J."""
import numpy as np
import schottky_test as S

S.rng = np.random.default_rng(77)
rhos = np.array([1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8])


def go(name, d, gens, tau, Js, npairs, c2):
    A = S.arrays(S.words(gens, tau))
    N = len(A[2])
    print(f"{name}: d={d}, {N} letters; rho =", rhos)
    for J in Js:
        res = []
        while len(res) < npairs:
            a, a1 = S.rng.integers(N, size=2)
            X, du, dw = S.xb(A, tau, A[1][a], A[0][a1], J, d)
            m = (du >= c2) & (dw >= c2)
            if m.mean() < 0.2:
                continue
            X = X[m]
            iqr = np.quantile(X, 0.75, axis=0) - np.quantile(X, 0.25, axis=0)
            res.append(S.concentration((X - np.median(X, axis=0)) / iqr, rhos, starts=400, its=10))
        res = np.array(res)
        print(f"   J={J}: median", np.round(np.median(res, 0), 4), " max", np.round(res.max(0), 4))


c = np.array([[1.0, 0.1], [-0.9, 0.35], [0.25, 1.05], [-0.3, -1.0], [0.05, 0.1], [0.95, -0.95]])
S.rng = np.random.default_rng(402)
g2 = S.generators(2, c, 0.40)
go("Schottky group in PSL(2,C)", 2, g2, 6e-6, (2, 3), 6, 0.25)
V = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
V = V[[0, 7, 1, 6, 2, 5, 3, 4]] * 0.6 + 0.06 * S.rng.normal(size=(8, 3))
go("Schottky group in Isom(H^4)", 3, S.generators(3, V, 0.50), 0.0015, (2,), 4, 0.2)
