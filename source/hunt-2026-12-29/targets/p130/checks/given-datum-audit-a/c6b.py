import numpy as np
from c3_kam_point import KAM, run, Kmap, direct
from c3b_run import rich_V
rng = np.random.default_rng(77)
n = 3; kam = KAM(n, 16, 2, [1.0, 0.4, 0.15]); eps = 1e-5
V = rich_V(kam, eps, rng, 4, 2); thstar = rng.uniform(0, 2*np.pi, n)
R = range(-6, 7)
for k in range(120):
    v = rng.uniform(0, 1, n)
    md, l = min((abs(a*v[0]+b*v[1]+c*v[2]), (a, b, c)) for a in R for b in R for c in R if 0 < abs(a)+abs(b)+abs(c) <= 6)
    if 2.9e-3 < md < 3.1e-3:
        print("v =", v, "smallest divisor", md, "l =", l)
        for (chi0, fac, nmax) in ((0.01, 0.4, 9), (0.01, 0.4, 14), (0.002, 0.4, 9)):
            res = run(kam, v, V, thstar, chi0=chi0, chifac=fac, nmax=nmax, verbose=(nmax == 14))
            ts, TH, Y = direct(kam, v, V, thstar, np.zeros(n), 1000., 41, rtol=1e-12)
            KT, KY = Kmap(kam, res, res['x'][None, :]+ts[:, None]*res['omega'][None, :])
            print("  chi0=%g nmax=%d: error theta %.1e, y %.1e, |z|=%.2e" % (chi0, nmax, np.abs(KT-TH).max(), np.abs(KY-Y).max(), np.abs(res['z']).max()), flush=True)
