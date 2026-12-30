"""As num_hpfraction.py, but for the two worst cases found there, with larger boxes and smaller |s|:
s = +-10^{-u}, u uniform in [2,14], L = 12, 16, 20, 24; for the given L only |s| >= 10^{-0.6 L} is counted."""
import sys
import numpy as np
from gmpy2 import mpfr
from multiprocessing import Pool
import num_highprec
from num_highprec import smin
num_highprec.TOL = "1e-4"

CASES = [("eta=3e-6 f=3d0", "3e-6", {0: 3}), ("eta=0 f=3d0", 0, {0: 3})]

if __name__ == "__main__":
    ns = int(sys.argv[1]); Ls = [int(a) for a in sys.argv[2].split(",")]
    rng = np.random.default_rng(11)
    u = rng.uniform(2, 14, ns); sg = rng.choice([-1, 1], ns)
    S = [mpfr(int(g)) * mpfr(10) ** (-mpfr(float(x))) for g, x in zip(sg, u)]
    with Pool(8) as pool:
        for name, eta, f in CASES:
            for p in (1, 0):
                for E in (0, "1e-11"):
                    for L in Ls:
                        jobs = [(L, p, 10, eta, f, E, s, 0) for s in S]
                        r = np.array(pool.map(smin, jobs, chunksize=1))
                        ref = np.maximum(-u, np.log10(abs(float(E))) if float(E) != 0 else -99)
                        k = r / ref; ok = u <= 0.6 * L
                        kk = k[ok]
                        big = ok & (u >= 0.6 * L - 3)
                        print(f"{name} p={p} E={E} L={L:2d} (#s={ok.sum():3d}): median kappa {np.median(kk):.2f}, 90% {np.quantile(kk, .9):.2f}, max {kk.max():.2f} at u={u[ok][np.argmax(kk)]:.2f}; "
                              f"only the smallest |s| (three decades): max {k[big].max():.2f}; min log10 smin {r[ok].min():.2f}", flush=True)
