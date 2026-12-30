"""Fraction of s in [-S0,S0] with sigma_min < delta as a function of the box size L, for E = 0 and small E != 0 (|E| <= S0^2), phi = 1/2 or 1/2+1e-4.
Claim (scale-free form): the bad fraction tends to 0 with delta at every L and does not grow quickly with L."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from num_direct import build

lam = 10.0
S0 = 1e-2


def f(a):
    eta, u, p, E, L, s = a
    return np.linalg.svd(build(L, p, lam, 0.5 + eta, u, E, s, 0.0), compute_uv=False)[-1]


if __name__ == "__main__":
    rng = np.random.default_rng(17)
    ss = rng.uniform(-S0, S0, 200)
    with Pool(8) as pool:
        for eta in (0.0, 1e-4):
            for u in ({0: 3.0}, {0: 14.0, 1: -2.0, -1: 5.0}):
                for p in (0, 1):
                    for E in (0.0, 1e-4, -5e-5):
                        row = []
                        for L in (6, 9, 12, 15):
                            v = np.array(pool.map(f, [(eta, u, p, E, L, s) for s in ss], chunksize=5))
                            row.append("/".join(f"{(v < d).mean():.3f}" for d in (1e-3, 1e-4, 1e-5)) + f" (min {v.min():.1e})")
                        print(f"eta={eta:g} f={u} p={p} E={E:g}: fraction with sigma_min < 1e-3/1e-4/1e-5: " + ";  ".join(f"L={L}: {r}" for L, r in zip((6, 9, 12, 15), row)), flush=True)
