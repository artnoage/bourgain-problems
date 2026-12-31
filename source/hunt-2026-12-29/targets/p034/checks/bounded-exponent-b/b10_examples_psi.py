"""Point (f): psi(u)/|E| for a random subset of F_2^n and for F_2^n minus 0 (Monte Carlo), s = 1/(16 log 2), i.e. density constant lam = log 2."""
import math
import numpy as np
import b5_percolation_sim as b5

rng = np.random.default_rng(10)
L2 = math.log(2)


def psi(E, K, u, nmc):
    v = []
    for _ in range(nmc):
        S = np.flatnonzero(rng.random(len(E)) * K <= u)
        L, B, B0, ok, coef = b5.decompose(E, S, 2)
        v.append(ok.sum() - len(L))
    return np.mean(v) / len(E)


s = 1 / (16 * L2)
n, K = 150, 40.0
E = rng.integers(0, 2, size=(int(K * n * L2), n)).astype(np.int16)
E = E[E.any(axis=1)]
K = len(E) / (n * L2)
print("random subset of F_2^150, K=%.1f:" % K, [(round(u, 3), round(float(psi(E, K, u, 30)), 5)) for u in (2 * s, 4 * s, 1.0, 1.3, 1.45, 1.6, 2.0)])
for n in (8, 11, 14):
    E = ((np.arange(1, 2 ** n)[:, None] >> np.arange(n)) & 1).astype(np.int16)
    K = len(E) / (n * L2)
    print("all nonzero elements of F_2^%d, K=%.1f:" % (n, K), [(round(u, 3), round(float(psi(E, K, u, 200 if n < 14 else 60)), 5)) for u in (2 * s, 4 * s, 1.0, 2.0)])
