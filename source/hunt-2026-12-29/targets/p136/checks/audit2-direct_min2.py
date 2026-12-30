"""Second part of the test direct_min.py: points g on the curve Theta = 0.1 (the boundary of the set in Lemma 4.8), all 12 starts;
and convergence of the direct minimum to the BVP value when the mesh is refined."""
import time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from direct_min import Problem, starts, job, R
from toy import params
from toy_excess import solve_half


def one(a):
    kap, sign, ph1, ph2, N = a
    par = params(kap=kap); th = 0.7; T = 60.0
    e = np.array([np.cos(th), np.sin(th)])
    X = (np.pi / 2 + np.array([ph1, ph2]) / 2) / kap
    P = Problem((0.0, X[0], X[1]), e, par, sign, T, N)
    x = starts(P, np.random.default_rng(0))['direct']
    r = minimize(P.f, P.pack(x), jac=True, method='L-BFGS-B', options=dict(maxiter=4000, maxfun=6000, maxcor=30, ftol=1e-15, gtol=1e-9))
    return a, r.fun, solve_half((0.0, X[0], X[1]), e, par, R, sign, T=T)[0], P.bad


if __name__ == "__main__":
    t0 = time.time()
    mu, eps0 = params()[0], params()[1]
    c1, c2 = np.arccos(0.9), np.arccos(0.95)
    pts = [(0.0, 0.0)] + [(s * c1, 0.0) for s in (1, -1)] + [(0.0, s * c1) for s in (1, -1)] + [(s * c2, r * c2) for s in (1, -1) for r in (1, -1)]
    jobs = [(kap, sign, p[0], p[1], 0.0, 0.7, 1000 + i, 60.0, 600) for kap in (0.5, 0.2, 0.05) for sign in (1, -1) for i, p in enumerate(pts)]
    with Pool() as pool:
        out = pool.map(job, jobs, chunksize=1)
        conv = pool.map(one, [(0.2, 1, np.pi, np.pi / 2, N) for N in (600, 1200, 2400)] + [(0.05, -1, np.pi / 2, 0.0, N) for N in (600, 1200, 2400)])
    allv = np.array([[v[0] for v in o[1].values()] for o in out])
    print(f"{len(out)} points g with Theta = 0.1 or at the centre, {allv.shape[1]} starts each; non-finite values: {np.sum(~np.isfinite(allv))}; failed Legendre transforms: {sum(o[3] for o in out)}")
    for kap in (0.5, 0.2, 0.05):
        for sign in (1, -1):
            sel = [o for o in out if o[0][0] == kap and o[0][1] == sign]
            c0 = min(v[0] for v in sel[0][1].values())
            gap = [((min(v[0] for v in o[1].values()) - c0) / (eps0 * np.sqrt(mu)), o[0][2], o[0][3]) for o in sel[1:]]
            low = max(o[1]['direct'][0] - min(v[0] for v in o[1].values()) for o in sel)
            g = min(gap)
            print(f"kap={kap} S^{'+' if sign > 0 else '-'}: smallest gap/(eps0 sqrt mu) on Theta = 0.1: {g[0]:.4f} at phi=({g[1]:.3f},{g[2]:.3f}); best start beats the direct one by at most {low:.1e}")
    for a, v, b, bad in conv:
        print(f"mesh: kap={a[0]} sign={a[1]:+d} phi=({a[2]:.2f},{a[3]:.2f}) N={a[4]}: minimum - BVP value = {v - b:.2e} (failed transforms {bad})")
    print("time %.0f s" % (time.time() - t0))
