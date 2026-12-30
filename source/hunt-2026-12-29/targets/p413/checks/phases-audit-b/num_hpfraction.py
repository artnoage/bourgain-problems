"""High precision: log-uniform random phases s = +-10^{-u}, u in [2,10], fixed energies |E| << 1.
kappa(s) = log sigma_min / log max(|s|,|E|).  The crossing proposition allows a fixed loss outside a small set of s; an exponential
deterioration in L for typical s would show up as kappa growing like L.
Saturation: for |s| < C lam^{-L} the box is too small to resolve s, so only s with |s| >= 10^{-0.6 L} are counted for the given L."""
import sys
import numpy as np
from gmpy2 import mpfr
from multiprocessing import Pool
import num_highprec
from num_highprec import smin
num_highprec.TOL = "1e-4"   # relative tolerance of the Rayleigh quotient; enough for two digits of log10

CASES = [("eta=0 f=3d0", 0, {0: 3}), ("eta=0 f=14,-2,5", 0, {0: 14, 1: -2, -1: 5}), ("eta=0 f=.5,.3,.3", 0, {0: "0.5", 1: "0.3", -1: "0.3"}),
         ("eta=3e-6 f=3d0", "3e-6", {0: 3}), ("eta=0 f=-8,8,-8,2", 0, {0: -8, 1: 8, -1: -8, 2: 2})]

if __name__ == "__main__":
    ns = int(sys.argv[1]); Ls = [int(a) for a in sys.argv[2].split(",")]
    rng = np.random.default_rng(7)
    u = rng.uniform(2, 10, ns); sg = rng.choice([-1, 1], ns)
    S = [mpfr(int(g)) * mpfr(10) ** (-mpfr(float(x))) for g, x in zip(sg, u)]
    with Pool(8) as pool:
        for name, eta, f in CASES:
            for p in (0, 1):
                for E in (0, "1e-6", "-1e-9"):
                    for L in Ls:
                        jobs = [(L, p, 10, eta, f, E, s, 0) for s in S]
                        r = np.array(pool.map(smin, jobs, chunksize=2))
                        ref = np.maximum(-u, np.log10(abs(float(E))) if float(E) != 0 else -99)
                        k = r / ref; ok = u <= 0.6 * L
                        kk = k[ok]
                        print(f"{name} p={p} E={E} L={L:2d} (#s={ok.sum():3d}): median kappa {np.median(kk):.2f}, 90% {np.quantile(kk, .9):.2f}, max {kk.max():.2f}; fraction kappa>2: {np.mean(kk > 2):.3f}, >3: {np.mean(kk > 3):.3f}; min log10 smin {r[ok].min():.2f}", flush=True)
