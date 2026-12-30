"""(E1d) E = f0 with |eta| not small (weights beta^2 = 1/|eta|): this energy is admitted when |eta| >= lambda^{-2+alpha}.
And, for comparison, E near f0 with eta = 0 (excluded window): there the claim must fail."""
import numpy as np, time
from multiprocessing import Pool
from model import *
from e1c_growth import job, DEL

if __name__ == '__main__':
    pars = []
    lam = 20.0
    for c3 in (0.3, 0.6):
        for eta in (0.01, 0.03):
            for p, br in ((0, 0), (1, 0), (1, 1)):
                for E, f in ((0.0, {}), (1e-8, {0: 1e-8, 1: 0.3, -1: 0.3}), (0.0, {1: -0.7, -1: 0.2, 2: 0.4, -2: 3.0})):
                    for L in (6, 12, 24):
                        pars.append((c3, lam, eta, p, br, f, E, L, 1e-4))
    pars.sort(key=lambda x: -x[7])
    t0 = time.time(); res = []
    with Pool(8) as pool:
        for r in pool.imap_unordered(job, pars, chunksize=1):
            res.append(r)
    res.sort(key=lambda r: (r[0][0], r[0][2], r[0][3], r[0][4], r[0][6], str(r[0][5]), r[0][7]))
    for par, b2, mn, meas, n0 in res:
        print('c3=%.1f eta=%.0e p=%d br=%d E=%+.0e f=%s L=%2d beta2=%.1f n0=%d min=%.0e | meas/delta: %s' % (
            par[0], par[2], par[3], par[4], par[6], par[5], par[7], b2, n0, mn, ' '.join('%.3g' % (x / d) for x, d in zip(meas, DEL))), flush=True)
    # excluded window, eta = 0: f = f0 at the diagonal, energies E inside f0 + O(lambda^-2): width of the flat band
    print('--- excluded window: spectrum of H_s near f0 for eta=0, f={0:0.3}, |s|<=1e-4')
    from e1b_flat import bands
    for L in (6, 10):
        cr = Crossing(V(0.3), lam, GOLD, 0.0, 1, 0, {0: 0.3}, 0.0, L)
        a = bands(cr, -1e-4)[0]; b = bands(cr, 1e-4)[0]
        sel = np.abs(a - 0.3) < 0.01
        print(L, 'number of eigenvalues within 0.01 of f0:', sel.sum(), 'maximal change for s in [-1e-4,1e-4]: %.2e' % np.max(np.abs((a - b)[sel])))
    print('time', time.time() - t0)
