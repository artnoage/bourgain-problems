"""Order of vanishing of sigma_min at s -> 0 for the most degenerate crossings: phi = 1/2, E = 0, p even / odd, several interactions and box sizes.
Prints local exponents d log(sigma_min) / d log(s).  A bounded exponent independent of L is compatible with the crossing proposition."""
import os
os.environ["OMP_NUM_THREADS"] = "8"; os.environ["OPENBLAS_NUM_THREADS"] = "8"
import numpy as np
from num_direct import build

lam = 10.0
S = np.array([1e-2, 1e-3, 1e-4, 1e-5, 1e-6])
for f in ({0: 3.0}, {0: 14.0, 1: -2.0, -1: 5.0}, {0: 0.5, 1: 0.3, -1: 0.3}):
    for p in (0, 1, 2):
        for ts in (0.0, 0.5):
            for L in (6, 9, 12):
                v = np.array([np.linalg.svd(build(L, p, lam, 0.5, f, 0.0, s, ts), compute_uv=False)[-1] for s in S])
                e = np.diff(np.log(v)) / np.diff(np.log(S))
                print(f"f={f} p={p} ts={ts} L={L}: sigma_min(s=1e-2..1e-6) = " + " ".join(f"{x:.2e}" for x in v) + "  exponents " + " ".join(f"{x:.2f}" for x in e))
