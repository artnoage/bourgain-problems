"""Lemmas 1-3 of [V] for very uneven smooth densities with several well separated scales and with gaps."""
import numpy as np, sys, time
from fd import *

rng = np.random.default_rng(1)


def density(y, centers, widths, masses, bg):
    lam = np.full_like(y, bg)
    for c, b, M in zip(centers, widths, masses):
        d = np.abs(y - c)
        d = np.minimum(d, 1 - d)
        lam += M / (b * np.sqrt(2 * np.pi)) * np.exp(-0.5 * np.minimum((d / b) ** 2, 1400.0))
    return lam


def stats(name, centers, widths, masses, bg, nmin, nmax, dn=0.02, eps=0.04, sub=5, core=12.0):
    t0 = time.time()
    y = make_grid(centers, widths, eps, core=core)
    lam0 = density(y, centers, widths, masses, bg)
    R = Run(y, lam0, nmin, nmax, dn, 2.5 * eps)
    maxal = 0; minal = 9; maxz = 0; minp = 9; mine = 9; ming = 9
    rDp = 0; rdne = 0; rDV = 0; rpe = 0
    where = None
    n = R.n
    eprev = None
    minV = 9
    for j in range(2, len(n), 1):
        yy, l, a, k, e, p = R.geom(j)
        al = R.al[j]
        if al.max() > maxal:
            maxal = al.max(); where = (n[j], yy[al.argmax()], e[al.argmax()], p[al.argmax()])
        minal = min(minal, al.min())
        # m - y : integrate alpha - 1, normalise by periodicity:  m_s - y periodic with d/dn int lam (m - y) ... use equation:
        g = e - p / 2
        minp = min(minp, p.min()); mine = min(mine, e.min()); ming = min(ming, g.min())
        if j % sub == 0:
            Dp = l * deriv(yy, p)[0]
            De = l * deriv(yy, e)[0]
            V = 0.5 * (e + p)
            # use only points where e is well above the discretisation error
            ok = e > 1e-6
            rDp = max(rDp, np.max(np.abs(Dp[ok]) / e[ok]))
            rDV = max(rDV, np.max(np.abs(0.5 * (Dp + De))[ok] / V[ok]))
            rpe = max(rpe, np.max(p[ok] / e[ok]))
            if R.idx[j].size == R.idx[j - 1].size:
                e1 = R.geom(j - 1)[4]
                rdne = max(rdne, np.max(np.abs((e - e1)[ok]) / dn / e[ok]))
    print(f'{name:34s} pts {y.size:6d}  max alpha {maxal:.4f} min alpha {minal:.2e} (at n={where[0]:.2f}, y={where[1]:.3e}, e={where[2]:.3f})'
          f'  min p {minp:.2e} min e {mine:.2e} min gamma {ming:.2e}  p/e {rpe:.3f} |Dp|/e {rDp:.3f} |d_n e|/e {rdne:.3f} |DV|/V {rDV:.3f}  [{time.time() - t0:.0f}s]')
    sys.stdout.flush()
    return R


if __name__ == '__main__':
    # period 1; clusters around 0
    stats('uniform + 1 bump', [0.0], [0.05], [1.0], 0.3, -14, 4)
    stats('1 bump, gap 1e-12', [0.0], [0.01], [1.0], 1e-12, -34, 4)
    stats('2 equal bumps', [0.0, 0.5], [1e-3, 1e-3], [1, 1], 1e-14, -40, 4)
    stats('2 bumps 1e-3 apart', [-5e-4, 5e-4], [1e-7, 1e-7], [1, 1], 1e-14, -58, 4)
    stats('2 bumps masses 1:1e-6', [0.0, 0.3], [1e-5, 1e-5], [1, 1e-6], 1e-14, -50, 4)
    stats('4 scales, equal masses', [0.0, 1e-9, 1e-6, 1e-3], [1e-12] * 4, [1, 1, 1, 1], 1e-12, -80, 4)
    stats('4 scales, masses = scale', [0.0, 1e-9, 1e-6, 1e-3], [1e-12] * 4, [1e-9, 1e-9, 1e-6, 1e-3], 1e-12, -80, 4)
    stats('4 scales, masses decreasing', [0.0, 1e-9, 1e-6, 1e-3], [1e-12] * 4, [1, 1e-3, 1e-6, 1e-9], 1e-12, -80, 4)
