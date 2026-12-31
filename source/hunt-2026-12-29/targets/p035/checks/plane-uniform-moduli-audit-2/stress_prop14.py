"""Stress test of Proposition 14 (rarity): sup over places of E<u>_1 against eps_1(A)=E[zeta^2 1_{|zeta|>A}]."""
import numpy as np, sys, time
from math import erf, exp, pi, sqrt, log
from test_law import *

def eps1(A):
    phi = exp(-A * A / 2) / sqrt(2 * pi)
    return 2 * (A * phi + 0.5 * (1 - erf(A / sqrt(2))))

def cantor_points(levels, ratio=0.25):
    pts = np.array([0.0])
    L = 1.0
    for j in range(levels):
        pts = np.concatenate([pts, pts + L * (1 - ratio)])
        L *= ratio
    return pts * 0.6 + 0.1

def gauss_sample(nu, m, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((m, nu))
    return np.concatenate([x, -x]), np.full(2 * m, 1 / (2 * m))

rows = []
def test(name, lam0, h0, A_list, kap_list, K1, n0, nmin, nmax=log(0.5), dn=0.05, nsamp=2000, Nreg=24.0):
    nu = h0.shape[0]
    if nu == 1:
        x = np.linspace(0, 6.5, 131); w = np.exp(-x ** 2 / 2); w[0] *= 0.5; w /= w.sum(); xi = x[:, None]
    else:
        xi, w = gauss_sample(nu, nsamp // 2)
    for A in A_list:
        for kap in kap_list:
            r = run(lam0, h0, nmin, nmax, dn, n0, A, K1, kap, xi, w, verbose=False, Nreg=Nreg)
            k0 = r['k0']
            g2 = r['Q'] / r['AL']
            cell = r['cell'][k0:]
            sup = np.nanmax(cell)
            ij = np.unravel_index(np.nanargmax(cell), cell.shape)
            print('%-34s A=%.1f kap=%.2f K1=%.0f: supE<u>=%.3e ratio/eps1=%.4f |u|max/A=%.2f alpha_max=%.2f min(p)=%.1e min(gam)=%.1e max|g|=%.3f  at n=%.1f' % (
                name, A, kap, K1, sup, sup / eps1(A), r['maxu'].max() / A, r['AL'].max(), r['geo']['p'].min(), r['geo']['gam'].min(), sqrt(g2.max()), r['ng'][k0 + ij[0]]), flush=True)
            rows.append((name, A, kap, K1, sup, sup / eps1(A)))

if __name__ == '__main__':
    t0 = time.time()
    Ny = 2048
    y = np.arange(Ny) / Ny
    # 1. uniform density, Rademacher slopes on nu scales
    for nu in (2, 4, 7):
        test('uniform, %d Rademacher' % nu, np.ones(Ny), haar_h(Ny, nu, 0), (2.0, 3.0), (0.0, 0.05, 0.3), 6.0, log(1e-6), log(1e-8))
    # 2. two point masses at a small distance, tiny background
    lam = bumps(Ny, [0.5 - 0.02, 0.5 + 0.02], [1, 1], 1.0 / Ny, 1e-8)
    test('two masses, gap .04', lam, haar_h(Ny, 1, 0), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-6), log(1e-9))
    test('two masses, gap .04, 7 Rad', lam, haar_h(Ny, 7, 0), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-6), log(1e-9))
    # 3. masses of very different size
    lam = bumps(Ny, [0.2, 0.3, 0.36, 0.7], [1, 1e-6, 1e-3, 1e-9], 1.0 / Ny, 1e-13)
    test('4 masses 1,1e-6,1e-3,1e-9', lam, haar_h(Ny, 1, 1), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-9), log(1e-12))
    test('4 masses, 6 Rad', lam, haar_h(Ny, 6, 0), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-9), log(1e-12))
    # 4. Cantor
    pts = cantor_points(5)
    lam = bumps(Ny, pts, np.ones(len(pts)) / len(pts), 1.0 / Ny, 1e-9)
    test('Cantor 5 levels, 7 Rad', lam, haar_h(Ny, 7, 0), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-7), log(1e-10))
    rng = np.random.default_rng(5)
    lam = bumps(Ny, pts, 10.0 ** (-10 * rng.random(len(pts))), 1.0 / Ny, 1e-13)
    test('Cantor 5 lev, random mass, 7 Rad', lam, haar_h(Ny, 7, 0), (2.0, 3.0), (0.0, 0.05), 6.0, log(1e-9), log(1e-12))
    print('total time %.0f s' % (time.time() - t0))
