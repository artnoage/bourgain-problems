"""Proposition 4 and Theorem 7(b): clusters with 1,2,3,4,5 well separated scales (ratio 1e-2 or 1e-3 between scales)."""
import sys, time
from test_prop4 import *
t0 = time.time()
q = float(sys.argv[1]); which = sys.argv[2]
for ns in (1, 2, 3, 4, 5):
    if q ** ns < 2e-13: break
    cs = np.array([0.0] + [0.3 * q ** i for i in range(ns)])
    b = 0.3 * q ** (ns - 1) * 1e-2
    W = np.full(cs.size, b)
    if which == 'equal': M = np.ones(cs.size)
    elif which == 'scale': M = np.array([q ** (ns - 1)] + [q ** i for i in range(ns)])
    else: M = np.array([1.0] + [1e-2 ** (ns - i) for i in range(ns)])
    nmin = 2 * np.log(b) + np.log(1e-13)
    eps = 0.06
    y = make_grid(cs, W, eps, core=14.0)
    lam0 = density(y, cs, W, M / M.max(), 1e-20)
    R = Run(y, lam0, nmin, 3, 0.05, 2.0 * eps)
    best = {}
    for nb in np.linspace(1.5 * np.log(b), 1.0, 6):
        jb = int(round((nb - nmin) / R.dn))
        for R0 in (3.0,):
            fam, tot = family(R, jb, R0)
            for nm, pl in fam[::4]:
                for (delta, cd, key) in ((0.0, 0.0, 'P4 v=d=0'), (0.3, 2.0, 'T7b delta=.3')):
                    res = backward(R, jb, pl, delta, cd, jmin=5)
                    col = 1 if key.startswith('P4') else 3
                    i = np.nanargmax(res[:, col]); val = res[i, col]
                    if key not in best or val > best[key][0]:
                        best[key] = (val, nm, round(R.n[jb], 2), round(res[i, 0], 2), res[i, col + 1])
    print(f'q={q:.0e} {which} scales {ns} b={b:.0e} pts {y.size} max alpha {max(a.max() for a in R.al):.3f} [{time.time() - t0:.0f}s]  ' +
          ' | '.join(f'{k}: {v[0]:.3f} (nbar={v[2]}, n0={v[3]}, y={v[4]:.2e}, {v[1]})' for k, v in best.items()))
    sys.stdout.flush()
