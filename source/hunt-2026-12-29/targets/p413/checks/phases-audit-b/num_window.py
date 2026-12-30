"""Contrast test: phi = 1/2 (or very near), one antidiagonal p, f = u*delta_0, E = 0 (so |E-f_0| = |u|/lam), u from 0 (inside the window)
to values outside the window (|u| >= lam^{-1+alpha}).  Median of sigma_min over s as a function of L.
If the crossing proposition is right, there is no exponential decay in L for |u| >= lam^{-1+alpha}; inside the window nothing is claimed
(for u = 0, phi = 1/2 every diagonal mode has energy exactly 0 and sigma_min must decay exponentially for every s)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from num_direct import build


def f(a):
    lam, eta, u, p, ts, E, L, s = a
    return np.linalg.svd(build(L, p, lam, 0.5 + eta, {0: u}, E, s, ts), compute_uv=False)[-1]


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    S0 = 1e-2
    with Pool(8) as pool:
        for lam in (6.0, 10.0):
            for eta in (0.0, 1e-5):
                for p, ts in ((0, 0.0), (1, 0.0), (1, 0.5)):
                    print(f"lam={lam:g} eta={eta:g} p={p} ts={ts}   (columns: L=4,6,8,10,12; median of sigma_min over 48 values s in [-1e-2,1e-2]; E=0)")
                    ss = rng.uniform(-S0, S0, 48)
                    for u in (0.0, 1e-4, 1e-3, 1e-2, 3e-2, 0.1, 0.2, 0.4, 0.8, 2.0):
                        row = []
                        for L in (4, 6, 8, 10, 12):
                            v = pool.map(f, [(lam, eta, u, p, ts, 0.0, L, s) for s in ss])
                            row.append(np.median(v))
                        print(f"   u={u:7.4f}  u*lam={u*lam:7.3f} : " + "  ".join(f"{x:.2e}" for x in row))
