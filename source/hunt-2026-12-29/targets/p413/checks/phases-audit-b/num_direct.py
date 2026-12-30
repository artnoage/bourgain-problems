"""Direct test of the crossing proposition in small boxes.
sigma_min of (H_t - E) on functions supported in the box |n_i-p/2| <= L (rectangular: the output layer is kept),
t = t_* + s/2, 2 t_* + phi + p omega = 1/2.  Everything normalized by lambda.
"""
import numpy as np, sys, itertools, time
from multiprocessing import Pool
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")

OM = (np.sqrt(5) - 1) / 2


def build(L, p, lam, phi, f, E, s, tshift=0.0, om=OM):
    lo = int(np.ceil(p / 2 - L)); hi = int(np.floor(p / 2 + L))
    I = np.arange(lo, hi + 1); J = np.arange(lo - 1, hi + 2)
    n = len(I); m = len(J)
    ts = (0.5 - phi - p * om) / 2 + tshift
    t = ts + s / 2
    A = np.zeros((m * m, n * n))
    for i, a in enumerate(I):
        for j, c in enumerate(I):
            col = i * n + j
            r = lambda x, y: (x - (lo - 1)) * m + (y - (lo - 1))
            A[r(a, c), col] = np.cos(2 * np.pi * (t + a * om)) + np.cos(2 * np.pi * (phi + t + c * om)) + f.get(a - c, 0.0) / lam - E
            for da, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                A[r(a + da, c + dc), col] = 1 / lam
    return A


def smin(args):
    L, p, lam, phi, f, E, s, tshift = args
    A = build(L, p, lam, phi, f, E, s, tshift)
    return np.linalg.svd(A, compute_uv=False)[-1]


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    lam = 10.0
    out = []
    cases = [
        ("phi=1/2,u=3", 0.5, {0: 3.0}),
        ("phi=1/2,u=0.5", 0.5, {0: 0.5}),
        ("phi=1/2,u=14", 0.5, {0: 14.0}),
        ("phi=1/2,u=3,f(1)=-2,f(-1)=5", 0.5, {0: 3.0, 1: -2.0, -1: 5.0}),
        ("phi=1/2+1e-3,u=3", 0.501, {0: 3.0}),
        ("phi=1/2+3e-2,u=0", 0.53, {0: 0.0}),
    ]
    S0 = 1e-2
    with Pool(8) as pool:
        for name, phi, f in cases:
            for p in (0, 1):
                for E in (0.0, S0 * 0.7):
                    line = f"{name:32s} p={p} E={E:7.4f} "
                    for L in (6, 9, 12):
                        ss = rng.uniform(-S0, S0, 160)
                        v = np.array(pool.map(smin, [(L, p, lam, phi, f, E, s, 0.0) for s in ss], chunksize=4))
                        q = np.quantile(v, [0.0, 0.05, 0.25, 0.5])
                        line += f"| L={L:2d} min={q[0]:.1e} q05={q[1]:.1e} q25={q[2]:.1e} med={q[3]:.1e} "
                    print(line, flush=True)
