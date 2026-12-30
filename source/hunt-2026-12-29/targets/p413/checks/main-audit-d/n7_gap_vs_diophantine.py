# Are the very small gaps of distant modes in n3 explained by frequencies outside DC(c0)?
# Odd v (a2=.8), generic phi=.37 and phi=-2x0 (critical point of v at t*), lambda=30.  No proof, only a plausibility test.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from multiprocessing import Pool
from n3_typfreq import stats, make

def dc(om, L):
    k = np.arange(1, L + 1)
    x = k * om
    return np.min(np.abs(x - np.round(x)) * k**1.01)

if __name__ == "__main__":
    rng = np.random.default_rng(11)
    v, dv = make(0.8, 0.0)
    xs = np.linspace(0.05, 0.45, 400001)
    x0 = xs[np.where(np.diff(np.sign(dv(xs))) != 0)[0][0]]
    with Pool(6) as P:
        for phi in (0.37, -2 * x0):
            for M in (50, 100, 200):
                oms = rng.random(800)
                r = np.array(P.map(stats, [(0.8, 0.0, 30.0, phi, o, M) for o in oms], chunksize=10))
                c = np.array([dc(o, 4 * M) for o in oms])
                for c0 in (0.0, 0.003, 0.01, 0.03):
                    ok = c >= c0
                    q = np.quantile(r[ok, 1], [0.01, 0.05, 0.5])
                    print(f"phi={phi:+.4f} M={M:4d} c0={c0:.3f}: share of omega kept {ok.mean():.3f}; "
                          f"gap quantiles 1%,5%,50%: {q[0]:.1e} {q[1]:.1e} {q[2]:.1e}; min {r[ok,1].min():.1e}", flush=True)
        # sin, phi = 1/2 (excluded by (23.1)): largest value over omega of the smallest gap and of the smallest slope
        for M in (50, 100, 200):
            oms = rng.random(800)
            r = np.array(P.map(stats, [(0.0, 0.0, 30.0, 0.5, o, M) for o in oms], chunksize=10))
            print(f"sin, phi=1/2, M={M:4d}: max over 800 omega of min gap {r[:,1].max():.1e}, of min|slope| {r[:,0].max():.1e}", flush=True)
