r"""norm of K_E 1_{1/X0<|x|<X0} U K_E for uniform densities (theta grid, only cells that are fine compared with the density)."""
import math, sys
import numpy as np
from t2d_core import build
def opnorm(M, it=300):
    r = np.random.default_rng(1); v = r.normal(size=M.shape[1]); v /= np.linalg.norm(v)
    for _ in range(it):
        w = M @ v; u = M.T @ w; n = np.linalg.norm(u); v = u / n
    return math.sqrt(n)
for half, NT, X0 in ((0.3, 3000, 10.0), (1.0, 3000, 18.0), (3.0, 3000, 30.0)):
    for E in (0.0, 1.3):
        K, perm, x, dth, phiE = build(NT, E, half)
        big = np.abs(x) < X0
        K1 = K * big[:, None] * big[None, :]
        PK = K1[perm, :]
        # (K U K) v = K1 @ (K1 v)[perm]
        r = np.random.default_rng(1); v = r.normal(size=NT); v /= np.linalg.norm(v)
        for _ in range(400):
            a = K1 @ v; a = a[perm]; b = K1 @ a
            c = K1.T @ b; d = np.zeros(NT); d[perm] = c; e = K1.T @ d
            n = np.linalg.norm(e); v = e / n
        print(f"rho uniform on [-{half},{half}], E={E}, X0={X0}: |K_trunc|={opnorm(K1):.5f}  |K U K|_trunc={math.sqrt(n):.5f}", flush=True)
