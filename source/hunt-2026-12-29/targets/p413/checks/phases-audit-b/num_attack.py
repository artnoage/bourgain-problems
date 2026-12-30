"""Random attack on the crossing proposition: random (eta, f0, f1, f-1, p, E), fraction of s in [-S0,S0] with tiny sigma_min."""
import os
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from num_direct import build

S0 = 1e-2


def one(seed):
    rng = np.random.default_rng(seed)
    lam = rng.choice([6.0, 10.0, 20.0])
    eta = rng.choice([0.0, 1e-4, 1e-3, 1e-2, 5e-2]) * rng.choice([-1, 1])
    m = 2.0
    kind = rng.integers(0, 4)
    if kind == 0:
        f = {0: rng.uniform(-m, m) * lam}
    elif kind == 1:
        f = {0: rng.uniform(-m, m) * lam, 1: rng.uniform(-m, m) * lam, -1: rng.uniform(-m, m) * lam}
    elif kind == 2:   # small f0, but outside the window |E-f0| >= lam^{-2+alpha}
        f = {0: rng.choice([-1, 1]) * lam * lam ** (-2 + rng.uniform(0.2, 1.5))}
    else:
        f = {j: rng.uniform(-m, m) * lam for j in range(-2, 3)}
    p = int(rng.integers(0, 2)); ts = rng.choice([0.0, 0.5])
    E = rng.choice([0.0, rng.uniform(-S0, S0), rng.uniform(-S0 ** 2, S0 ** 2)])
    L = int(rng.choice([6, 8]))
    ss = rng.uniform(-S0, S0, 48)
    v = np.array([np.linalg.svd(build(L, p, lam, 0.5 + eta, f, E, s, ts), compute_uv=False)[-1] for s in ss])
    return seed, lam, eta, {k: round(x, 4) for k, x in f.items()}, p, ts, E, L, np.sort(v)


if __name__ == "__main__":
    n = 2400
    res = []
    with Pool(8) as pool:
        for r in pool.imap_unordered(one, range(n), chunksize=4):
            res.append(r)
    fr = lambda d: np.array([(r[-1] < d).mean() for r in res])
    for d in (1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
        x = fr(d)
        print(f"delta={d:.0e}: mean fraction {x.mean():.4f}, max fraction {x.max():.3f}, #sets with fraction>0.2: {(x > 0.2).sum()}")
    res.sort(key=lambda r: np.median(r[-1]))
    print("worst 12 parameter sets by median sigma_min:")
    for r in res[:12]:
        print(r[:-1], "median %.2e  min %.2e" % (np.median(r[-1]), r[-1][0]))
