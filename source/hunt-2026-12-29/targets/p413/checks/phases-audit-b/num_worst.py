"""Worst parameter sets of num_attack.py: dependence of sigma_min on the box size L and on s."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from num_direct import build

cases = [
    (20.0, -0.001, 0.1218, 1, 0.5, 0.0),
    (6.0, 0.001, 0.1176, 1, 0.5, 9.076109226556382e-05),
    (20.0, 0.001, -0.1029, 1, 0.0, 0.0),
    (6.0, 0.01, 0.2594, 0, 0.5, 0.0),
    (6.0, 0.0, -0.1136, 1, 0.5, -3.705452592170362e-05),
    (20.0, 0.001, -0.1076, 0, 0.0, 0.001057653362107263),
]


def f(a):
    c, L, s = a
    lam, eta, f0, p, ts, E = c
    return np.linalg.svd(build(L, p, lam, 0.5 + eta, {0: f0}, E, s, ts), compute_uv=False)[-1]


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    with Pool(8) as pool:
        for c in cases:
            print("lam=%g eta=%g f0=%g (f0/lam=%.2e) p=%d ts=%g E=%.2e" % (c[0], c[1], c[2], c[2] / c[0], *c[3:]))
            for S0 in (1e-2, 1e-3):
                for L in (4, 6, 8, 10, 12):
                    ss = rng.uniform(-S0, S0, 64)
                    v = np.sort(pool.map(f, [(c, L, s) for s in ss]))
                    print("   S0=%.0e L=%2d: min %.2e  q10 %.2e  median %.2e  max %.2e" % (S0, L, v[0], v[6], np.median(v), v[-1]))
