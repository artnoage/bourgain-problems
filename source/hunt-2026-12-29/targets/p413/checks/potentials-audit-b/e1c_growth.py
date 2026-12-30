"""(E1c) one crossing only (|s| <= s0 = 1e-4), boxes of growing size: is the measure of {sigma_min < delta} independent of the number of flat modes?
Logarithmic grid in |s| (both signs), k nearest eigenvalues with Hellmann-Feynman slopes."""
import numpy as np, time
from multiprocessing import Pool
from model import *

DEL = [1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11]


def job(par):
    c3, lam, eta, p, br, f, E, L, s0 = par
    v = V(c3)
    cr = Crossing(v, lam, GOLD, eta, p, br, f, E, L)
    # logarithmic cells in |s| from 1e-13 to s0
    edges = np.concatenate([[0.0], np.logspace(-13, np.log10(s0), 361)])
    out = np.zeros(len(DEL)); smin = np.inf
    k = min(24, cr.m ** 2 - 2)
    for sg in (1, -1):
        for a, b in zip(edges[:-1], edges[1:]):
            c = sg * (a + b) / 2; h = b - a
            mu, dmu = cr.near(c, k)
            smin = min(smin, abs(mu[0]))
            for i, dl in enumerate(DEL):
                iv = []
                for m, d in zip(mu, dmu):
                    if abs(d) < 1e-14:
                        if abs(m) < dl: iv.append((-h / 2, h / 2))
                        continue
                    x1, x2 = sorted(((-dl - m) / d, (dl - m) / d))
                    x1, x2 = max(x1, -h / 2), min(x2, h / 2)
                    if x2 > x1: iv.append((x1, x2))
                iv.sort(); tot = 0; cur = None
                for x1, x2 in iv:
                    if cur is None: cur = [x1, x2]
                    elif x1 <= cur[1]: cur[1] = max(cur[1], x2)
                    else: tot += cur[1] - cur[0]; cur = [x1, x2]
                if cur is not None: tot += cur[1] - cur[0]
                out[i] += tot
    # number of eigenvalues below 1e-7 at s=0
    mu0, _ = cr.near(0.0, min(3 * L, cr.m ** 2 - 2))
    return par, cr.beta2, smin, out, int(np.sum(np.abs(mu0) < 1e-7))


if __name__ == '__main__':
    pars = []
    lam = 20.0
    for c3 in (0.3, 0.6):
        for eta in (0.0, 1e-5, 0.01):
            for p, br in ((0, 0), (1, 0), (1, 1)):
                for E, f in ((0.0, {0: 0.3}), (0.0, {0: 0.01}), (1e-9, {0: 0.02, 1: 0.3, -1: 0.3}), (-1e-8, {0: -0.013, 1: 0.21, -1: -0.4, 2: 0.1, -2: 0.7})):
                    for L in (6, 12, 24, 40):
                        pars.append((c3, lam, eta, p, br, f, E, L, 1e-4))
    pars.sort(key=lambda x: -x[7])
    print(len(pars), 'jobs', flush=True)
    t0 = time.time(); res = []
    with Pool(8) as pool:
        for r in pool.imap_unordered(job, pars, chunksize=1):
            res.append(r)
    res.sort(key=lambda r: (r[0][0], r[0][2], r[0][3], r[0][4], r[0][6], str(r[0][5]), r[0][7]))
    for par, b2, mn, meas, n0 in res:
        print('c3=%.1f eta=%.0e p=%d br=%d E=%+.0e f=%s L=%2d beta2=%.1f n0=%d min=%.0e | meas/delta: %s' % (
            par[0], par[2], par[3], par[4], par[6], par[5], par[7], b2, n0, mn, ' '.join('%.3g' % (x / d) for x, d in zip(meas, DEL))), flush=True)
    print('time', time.time() - t0)
