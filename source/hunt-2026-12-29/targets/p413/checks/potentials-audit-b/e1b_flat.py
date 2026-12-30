"""(E1b) search for flat eigenvalues: for the unweighted operator H_s (|s| <= s0) in the box I x I compute all
eigenvalues e_j(s) in |E| <= Emax and the function  m_delta(E) = |{|s|<=s0 : dist(E, spec H_s) < delta}| / (2 s0).
Compare its maximum over E outside the window |E-f0| < win with the maximum inside (only relevant when eta is small)."""
import numpy as np, sys, time
from multiprocessing import Pool
from model import *


def bands(cr, s):
    """dense eigenvalues in a window around 0 of H_s (no weight), with derivative"""
    from scipy.linalg import eigh
    t = cr.ts + s / 2.0
    v = cr.v
    W = v(t + cr.n1 * cr.w) + v(cr.phi + t + cr.n2 * cr.w) + cr.U
    H = cr.K0.toarray() + np.diag(W)
    e, X = eigh(H, subset_by_value=(-0.35, 0.35))
    dp = 0.5 * (v.d(t + cr.n1 * cr.w) + v.d(cr.phi + t + cr.n2 * cr.w))
    return e, np.einsum('ij,i,ij->j', X, dp, X)


def mfun(E, S, delta, h):
    """E: grid of energies; S: list of (e,de) per grid point s; returns fraction of s with dist<delta (first order interpolation)"""
    tot = np.zeros(len(E))
    for e, de in S:
        lo = np.full(len(E), np.inf); hi = np.full(len(E), -np.inf)
        acc = np.zeros(len(E))
        for a, b in zip(e, de):
            # {x in [-h/2,h/2] : |a + b x - E| < delta}
            r = delta + abs(b) * h / 2
            i0, i1 = np.searchsorted(E, [a - r, a + r])
            if i1 <= i0: continue
            EE = E[i0:i1]
            if abs(b) * h < 1e-3 * delta:
                acc[i0:i1] = np.maximum(acc[i0:i1], np.where(np.abs(a - EE) < delta, h, 0.0))
            else:
                x1 = (EE - a - delta * np.sign(b)) / b; x2 = (EE - a + delta * np.sign(b)) / b
                ln = np.clip(np.minimum(x2, h / 2) - np.maximum(x1, -h / 2), 0, h)
                acc[i0:i1] = np.minimum(h, acc[i0:i1] + ln)
        tot += acc
    return tot


def job(par):
    c3, lam, eta, p, f, L, s0, ng, seed = par
    v = V(c3)
    cr = Crossing(v, lam, GOLD, eta, p, 0, f, 0.0, L)
    h = 2 * s0 / ng
    s = -s0 + h * (np.arange(ng) + 0.5)
    S = [bands(cr, si) for si in s]
    f0 = f.get(0, 0.0)
    out = []
    for delta in (1e-3, 1e-4, 1e-5, 1e-6):
        E = np.arange(-0.3, 0.3, delta / 2) if delta >= 1e-5 else np.concatenate([np.linspace(-0.3, 0.3, 1200001)])
        m = mfun(E, S, delta, h) / (2 * s0)
        wins = np.abs(E - f0) < 3 * lam ** -2 * 1.0
        k1 = np.argmax(np.where(wins, -1, m)); 
        in_ = m[wins].max() if wins.any() else 0.0
        out.append((delta, float(m[k1]), float(E[k1]), float(in_)))
    return par, out


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    pars = []
    for trial in range(96):
        c3 = rng.choice([0.3, 0.6]); lam = float(rng.choice([10.0, 20.0, 40.0]))
        eta = float(rng.choice([0.0, 0.0, 1e-3, 0.03])); p = int(rng.integers(0, 6))
        R = int(rng.integers(0, 3))
        even = rng.random() < 0.5
        f = {}
        for j in range(0, R + 1):
            a = float(rng.normal() * 10 ** rng.uniform(-2, 1)); f[j] = a
            if j > 0: f[-j] = a if even else float(rng.normal() * 10 ** rng.uniform(-2, 1))
        pars.append((float(c3), lam, eta, p, f, 6, 0.02, 100, trial))
    t0 = time.time()
    res = []
    with Pool(8) as pool:
        for par, out in pool.imap_unordered(job, pars):
            res.append((par, out))
            print('c3=%.1f lam=%g eta=%.0e p=%d f={%s}' % (par[0], par[1], par[2], par[3], ', '.join('%d:%.3g' % kv for kv in sorted(par[4].items()))), flush=True)
            for d, m, E, i in out:
                print('    delta=%.0e  max outside window %.3g at E=%+.6f | max inside %.3g' % (d, m, E, i), flush=True)
    for k in range(4):
        r = sorted(res, key=lambda x: -x[1][k][1])[:5]
        print('delta', r[0][1][k][0], [('%.3g' % x[1][k][1], x[0][8]) for x in r])
    print('time', time.time() - t0)
