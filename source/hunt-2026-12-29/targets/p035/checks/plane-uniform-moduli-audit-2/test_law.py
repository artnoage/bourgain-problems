import numpy as np, time, sys
from law import *

def bumps(Ny, centers, masses, width, background):
    y = (np.arange(Ny)) / Ny
    lam = np.full(Ny, background)
    for c0, m in zip(centers, masses):
        d = (y - c0 + 0.5) % 1.0 - 0.5
        b = np.exp(-0.5 * (d / width) ** 2)
        lam += m * b / (b.sum() / Ny)
    return lam

def haar_h(Ny, nu, i0=0):
    """h_i with h_i' = nu^{-1/2} * sign(sin(2 pi 2^{i0+i} y)), values at grid points"""
    y = np.arange(Ny) / Ny
    hs = []
    for i in range(nu):
        fr = 2 ** (i0 + i)
        z = (y * fr) % 1.0
        hs.append(np.minimum(z, 1 - z) / fr)
    return np.array(hs) / np.sqrt(nu)

def run(lam0, h0, nmin, nmax, dn, n0, A, K1, kap, xi, wts, verbose=True, Nreg=24.0):
    Ny = lam0.shape[0]; dy = 1.0 / Ny
    sg = make_sgrid(nmin, nmax, dn); ng = np.log(sg)
    k1 = np.searchsorted(ng, n0 - 3 - 1e-9); k0 = np.searchsorted(ng, n0 - 1e-9)
    V, LAM, AL, GG, QB, XX = forward(lam0, h0, sg, dy, Nreg, k1)
    geo = geometry(V, sg, dy)
    Q = (GG ** 2).sum(1) / AL
    absG = np.sqrt((GG ** 2).sum(1))
    if verbose:
        print('alpha max %.3f min %.3e; max(|G|-alpha) %.2e; min(Qb-Q) %.2e (n>=n1), max(Qb-alpha) %.2e' % (
            AL.max(), AL.min(), (absG - AL).max(), (QB - Q)[k1:].min(), (QB - AL)[k1:].max()))
        print('Lemma 1: min p %.3e  min gamma %.3e  max|a| %.4f (2/sqrt3=1.1547) ; |m-y|/l max %.3f' % (
            geo['p'].min(), geo['gam'].min(), np.abs(geo['a']).max(), (np.abs(XX) / geo['l']).max()))
        smax = np.abs(np.sqrt((GG[-1] ** 2).sum(0)) / AL[-1]).max()
        print('at S: max|g| = %.2e' % smax)
    t = time.time()
    Eu, Eu2, maxu, res = law(V, LAM, AL, GG, QB, sg, dy, xi, wts, A, K1, kap, k0)
    lh = 0.5 * (geo['l'] + np.roll(geo['l'], -1, 1))
    cell = cell_average(Eu, lh, ng, dy)
    if verbose:
        print('law: %.1fs, max|u|=%.3f (A1=%.2f), newton residual %.1e; sup_cells E<u>_1 = %.4e' % (
            time.time() - t, maxu.max(), K1 * A, res.max(), np.nanmax(cell[k0:])))
    return dict(V=V, LAM=LAM, AL=AL, GG=GG, QB=QB, Q=Q, geo=geo, sg=sg, ng=ng, k0=k0, k1=k1, Eu=Eu, Eu2=Eu2, cell=cell, maxu=maxu, lh=lh)

if __name__ == '__main__':
    Ny = 1024
    lam0 = 1 + 0.9 * np.sin(2 * np.pi * np.arange(Ny) / Ny)
    h0 = haar_h(Ny, 1, 1)
    xs, ws = np.polynomial.hermite_e.hermegauss(64)
    ws = ws / ws.sum()
    # use uniform grid in xi instead (positive half by symmetry)
    x = np.linspace(0, 6, 121); w = np.exp(-x ** 2 / 2); w /= w.sum()
    xi = x[:, None]
    for A in (1.5, 2.0, 3.0):
        r = run(lam0, h0, np.log(1e-7), np.log(0.5), 0.05, np.log(1e-5), A, 6.0, 0.05, xi, w)
