"""(E1) smallest singular value of the weighted operator at the crossing, for |s| <= s0, for growing boxes."""
import numpy as np, sys, itertools, json, time
from multiprocessing import Pool
from model import *

deltas = [1e-3, 1e-4, 1e-5, 1e-6, 1e-8, 1e-10]


def job(par):
    c3, lam, eta, p, br, f, E, L, s0, ng = par
    v = V(c3)
    cr = Crossing(v, lam, GOLD, eta, p, br, {int(k): x for k, x in f.items()}, E, L)
    s, smin, slo, meas = measure_small(cr, s0, ng, deltas, k=8)
    return par, cr.beta2, float(np.min(smin)), [float(x) for x in meas], float(np.max(smin)), float(np.median(smin))


if __name__ == '__main__':
    pars = []
    lam = 20.0
    s0 = 0.02
    for c3 in (0.3, 0.6):
        for eta in (0.0, 1e-6, 0.01):
            for p in (0, 1):
                for br in (0, 1):
                    for E, f in ((0.0, {0: 0.5}), (0.0, {0: 0.01}), (1e-4, {0: 0.02, 1: 0.3, -1: 0.3}), (-1e-3, {0: -0.013, 1: 0.21, -1: -0.4, 2: 0.1, -2: 0.7})):
                        for L in (8, 14, 20):
                            pars.append((c3, lam, eta, p, br, f, E, L, s0, 400))
    print(len(pars), 'jobs', flush=True)
    t0 = time.time()
    with Pool(8) as pool:
        for r in pool.imap(job, pars, chunksize=1):
            par, b2, mn, meas, mx, med = r
            print('c3=%.1f eta=%.0e p=%d br=%d E=%.0e f=%s L=%2d beta2=%.1f min=%.1e med=%.1e meas/2s0: %s' % (
                par[0], par[2], par[3], par[4], par[6], par[5], par[7], b2, mn, med, ' '.join('%.1e' % (x / (2 * par[8])) for x in meas)), flush=True)
    print('time', time.time() - t0)
