"""measure of {s in [-smax,smax] : sigma_min(H(s)-E) < delta} for the full two-particle box operator,
E near 0 and near f(k)/lambda.  Own code."""
import numpy as np, sys, time
from cross import *
from multiprocessing import Pool
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'

def levels(args):
    c, s = args
    H = c.Hmodes(s); return np.linalg.eigvalsh((H + H.T) / 2)

def main(lam, phi, p, w, L, K0, Es, smax=0.05, m=6001):
    c = Crossing(lam, phi, p, L, w, K0)
    # refined grid: uniform + points near the predicted crossings s_a = E/g_a
    S = np.linspace(-smax, smax, m)
    with Pool(8) as P: ev = np.array(P.map(levels, [(c, s) for s in S], chunksize=25))
    print('lam', lam, 'phi', phi, 'p', p, 'w', w, 'dim', c.N1**2, 'g_min %.3f' % np.abs(c.g).min())
    ds = S[1] - S[0]
    for name, E in Es:
        # number of levels crossing E, slopes and measures of small-denominator sets by linear interpolation of the
        # sorted levels between grid points
        d = ev - E
        meas = []
        for delta in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
            # for each branch and each cell [s_i,s_{i+1}] linear interpolation: measure of {|x|<delta}
            a, b = d[:-1], d[1:]
            lo = np.minimum(a, b); hi = np.maximum(a, b)
            ln = np.where(hi - lo > 0, np.clip((np.minimum(hi, delta) - np.maximum(lo, -delta)) / np.where(hi - lo > 0, hi - lo, 1), 0, 1), (np.abs(a) < delta) * 1.0) * ds
            meas.append(min(ln.sum(), 2 * smax))
        cross = ((d[:-1] * d[1:]) < 0).sum()
        minabs = np.abs(d).min()
        # smallest slope at crossings
        i, j = np.where((d[:-1] * d[1:]) < 0)
        sl = np.abs((d[i + 1, j] - d[i, j]) / ds) if len(i) else np.array([np.nan])
        print(f'  {name:28s} E={E:+.3e}: crossings {cross:3d}, min slope at crossings {np.nanmin(sl):.3f}, measure(delta=1e-2..1e-6) =',
              ' '.join('%.1e' % x for x in meas), ' ratio meas/delta:', ' '.join('%.1f' % (x / de) for x, de in zip(meas, (1e-2, 1e-3, 1e-4, 1e-5, 1e-6))))

if __name__ == '__main__':
    t0 = time.time()
    for (lam, phi, p, w) in [(10, 0.2137, 0, {0: 0.9}), (10, 0.2137, 1, {0: 0.9, 1: -0.5, -1: 0.4}),
                             (10, 0.0, 0, {0: 0.9}), (20, 0.377, 0, {0: 1.5, 1: 0.7, -1: 0.7, 2: -0.3, -2: -0.3}),
                             (10, 0.2137, 0, {0: 1e-3, 1: -2e-3})]:
        Es = [('E=0', 0.0), ('E=1e-3', 1e-3), ('E=1e-5', 1e-5), ('E=-1e-4', -1e-4)]
        for k, v in w.items():
            Es += [(f'E=f({k})/lam', v), (f'E=f({k})/lam+1e-3', v + 1e-3), (f'E=f({k})/lam-1e-5', v - 1e-5)]
        main(lam, phi, p, w, 9, 6, Es, m=4001)
    print('time %.0f' % (time.time() - t0))
