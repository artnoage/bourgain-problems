"""One fixed Hamiltonian (perturbation) and one fixed point (theta*,0); v is drawn at random AFTER the datum has been fixed.
Three sites, omega_j^(0) = v_j uniform on [0,1], degree 2 in y.  For each v the iteration with postponed terms is run; success means that
the direct solution through the point agrees with K(x*+t omega) up to 1e-7 for 0<=t<=1000."""
import numpy as np, time
from c3_kam_point import KAM, run, Kmap, direct
from c3b_run import rich_V
rng = np.random.default_rng(77)
n = 3; kam = KAM(n, 16, 2, [1.0, 0.4, 0.15]); eps = 1e-5
V = rich_V(kam, eps, rng, 4, 2); thstar = rng.uniform(0, 2*np.pi, n)
good = 0; bad = []; mis = []; t0 = time.time(); NN = 120
for k in range(NN):
    v = rng.uniform(0, 1, n)
    md = min(abs(a*v[0]+b*v[1]+c*v[2]) for a in range(-6, 7) for b in range(-6, 7) for c in range(-6, 7) if 0 < abs(a)+abs(b)+abs(c) <= 6)
    try:
        res = run(kam, v, V, thstar, chi0=0.01, chifac=0.4, nmax=9, verbose=False)
        ts, TH, Y = direct(kam, v, V, thstar, np.zeros(n), 1000., 41, rtol=1e-12)
        KT, KY = Kmap(kam, res, res['x'][None, :]+ts[:, None]*res['omega'][None, :])
        e = max(np.abs(KT-TH).max(), np.abs(KY-Y).max())
    except Exception as ex:
        e = np.inf
    if e < 1e-7: good += 1; mis.append(np.abs(res['z']).max())
    else: bad.append((md, e))
print("fixed datum, %d random v, eps=%.0e: success for %d;  |z| in [%.1e, %.1e];  failures (min |l.v| for |l|<=6, error): %s   (%.0fs)"
      % (NN, eps, good, min(mis), max(mis), ["(%.1e, %.0e)" % b for b in bad], time.time()-t0))
