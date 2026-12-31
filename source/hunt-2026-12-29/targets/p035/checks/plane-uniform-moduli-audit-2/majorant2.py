"""Numerical test (no proof) of the pointwise estimate (10.8) of Section 10: E<Du>_1 <= C u~ at every place, where
u~ = sum_m E[e^{-1/4 int V} bbar(Y_{n+m},n+m)], bbar = Win(eps_1 <Z>_1 + kappa M <Delta>_1), R_0 = 6  (integral over n instead of the sum)."""
import sys, time, math
import numpy as np
from law import *
from law import psi1, eta1
from test_law import bumps, haar_h
from linear_ops import backward


@njit(cache=True, parallel=True)
def law_Du(V, LAM, AL, GG, QB, sgrid, dy, xi, wts, A, K1, kap, k0, lgrid, newton=8):
    """E|u| (half points) and E|Du| (grid points, D = l d_y) at all times >= k0"""
    K, n = V.shape; nu = GG.shape[1]; Nx = xi.shape[0]; A1 = K1 * A
    nthr = nb.get_num_threads()
    Eu = np.zeros((nthr, K, n)); Ed = np.zeros((nthr, K, n))
    for ix in prange(Nx):
        th = nb.get_thread_id()
        u = np.zeros(n); Fnew = np.empty(n); rhs = np.empty(n)
        a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
        sol = np.empty(n); w1 = np.empty(n); w2 = np.empty(n); p = np.empty(n); Q = np.empty(n)
        for kk in range(K - 1, k0 - 1, -1):
            for j in range(n):
                pp = 0.0; q = 0.0
                for i in range(nu):
                    pp += xi[ix, i] * GG[kk, i, j]; q += GG[kk, i, j] ** 2
                p[j] = pp / AL[kk, j]; Q[j] = q / AL[kk, j]
            if kk < K - 1:
                ds = sgrid[kk + 1] - sgrid[kk]; r = ds / dy ** 2
                for it in range(newton):
                    mx = 0.0
                    for j in range(n):
                        jp = j + 1 if j < n - 1 else 0; jm = j - 1 if j > 0 else n - 1
                        cj = 1.0 / V[kk, j]; cjp = 1.0 / V[kk, jp]
                        et, etd = eta1(u[j] / A1); ps, psd = psi1(p[j] / A)
                        F = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
                        Th = etd / A1 * AL[kk, j] * A * ps + 0.5 * kap * (Q[j] + QB[kk, j])
                        Lu = r * (cjp * (u[jp] - u[j]) - cj * (u[j] - u[jm]))
                        d[j] = -(F + u[j] - Lu - rhs[j])
                        a[j] = -r * cj; c[j] = -r * cjp; b[j] = 1.0 + Th + r * (cj + cjp)
                    cyc_tridiag(a, b, c, d, sol, w1, w2)
                    for j in range(n):
                        u[j] += sol[j]; mx = max(mx, abs(sol[j]))
                    if mx < 1e-12 * A1: break
            for j in range(n):
                jm = j - 1 if j > 0 else n - 1
                Eu[th, kk, j] += wts[ix] * abs(u[j])
                Ed[th, kk, j] += wts[ix] * abs(u[j] - u[jm]) / dy * lgrid[kk, j]
            if kk > k0:
                ds = sgrid[kk] - sgrid[kk - 1]
                for j in range(n):
                    et, etd = eta1(u[j] / A1); ps, psd = psi1(p[j] / A)
                    Fnew[j] = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
                for j in range(n):
                    jp = j + 1 if j < n - 1 else 0; jpp = jp + 1 if jp < n - 1 else 0; jm = j - 1 if j > 0 else n - 1
                    PhiR = (V[kk, jpp] * Fnew[jp] - V[kk, j] * Fnew[j]) / LAM[kk - 1, jp]
                    PhiL = (V[kk, jp] * Fnew[j] - V[kk, jm] * Fnew[jm]) / LAM[kk - 1, j]
                    rhs[j] = Fnew[j] + u[j] - ds / dy ** 2 * (PhiR - PhiL)
    return Eu.sum(axis=0), Ed.sum(axis=0)


@njit(cache=True, parallel=True)
def window(f, l, dy, R0):
    K, n = f.shape; out = np.zeros((K, n))
    for kk in prange(K):
        w = dy / l[kk]
        # two sweeps of the exponential filter on the circle (3 turns are enough for the periodic images)
        q = np.exp(-R0 * w)
        for sweep in range(2):
            s = 0.0
            for rep in range(3):
                for jj in range(n):
                    j = jj if sweep == 0 else n - 1 - jj
                    jprev = (j - 1) % n if sweep == 0 else (j + 1) % n
                    s = s * math.exp(-R0 * 0.5 * (w[j] + w[jprev])) + f[kk, j] * w[j]
                    if rep == 2:
                        out[kk, j] += s if sweep == 0 else s - f[kk, j] * w[j]
    return out


def test(name, lam0, h0, A, kap, K1=6.0, nmin=math.log(1e-12), n0=math.log(1e-8), nmax=1.0, dn=0.05, M=1500, seed=0):
    Ny = len(lam0); dy = 1.0 / Ny; nu = h0.shape[0]
    xi = np.random.default_rng(seed).standard_normal((M, nu)); w = np.full(M, 1.0 / M)
    sg = make_sgrid(nmin, nmax, dn); ng = np.log(sg)
    k1 = np.searchsorted(ng, n0 - 3 - 1e-9); k0 = np.searchsorted(ng, n0 - 1e-9)
    V, LAM, AL, GG, QB, XX = forward(lam0, h0, sg, dy, 24.0, k1)
    geo = geometry(V, sg, dy); l = geo['l']; lh = .5 * (l + np.roll(l, -1, 1)); Vg = np.maximum(geo['V'], 0)
    Eu, Ed = law_Du(V, LAM, AL, GG, QB, sg, dy, xi, w, A, K1, kap, k0, l)
    g = GG / AL[:, None, :]; Dg = (np.roll(g, -1, 2) - np.roll(g, 1, 2)) / (2 * dy) * lh[:, None, :]
    Z = 2 * AL * (Dg ** 2).sum(1); Q = (GG ** 2).sum(1) / AL
    Delta = .5 * (Z + 24 * np.maximum(QB - Q, 0)); Delta[:k1] = 0
    e1 = 2 * (A * math.exp(-A * A / 2) / math.sqrt(2 * math.pi) + .5 * math.erfc(A / 2 ** .5))
    cu = cell_average(Eu, lh, ng, dy); cd = cell_average(Ed, l, ng, dy)
    Mst = np.nanmax(cu[k0:])
    cZ = cell_average(Z, lh, ng, dy); cD = cell_average(Delta, lh, ng, dy)
    b = e1 * cZ + kap * Mst * cD; b = np.nan_to_num(b)
    bb = window(b, lh, dy, 6.0); bb = .5 * (bb + np.roll(bb, 1, 1))          # to the grid points
    K = len(sg); ut = np.zeros((K, Ny)); backward(geo['c'], Vg, bb, sg, dy, np.zeros(Ny), 0.25, K - 1, ut)
    ut = ut + bb                                                                # the term m = 0
    sel = slice(k0, K - int(1.5 / dn))
    R = np.where(ut[sel] > 1e-14, cd[sel] / np.maximum(ut[sel], 1e-14), 0)
    kk, jj = np.unravel_index(np.nanargmax(R), R.shape)
    print('   max ratio at n=%.2f y=%.3f: E<Du>=%.2e ut=%.2e  E|Du| there %.2e  l=%.4f' % (ng[k0 + kk], jj * dy, cd[k0 + kk, jj], ut[k0 + kk, jj], Ed[k0 + kk, jj], l[k0 + kk, jj]))
    for th in (1e-10, 1e-8, 1e-6, 1e-4):
        q = R[ut[sel] > th]; print('      ut>%.0e: sup ratio %.4f' % (th, np.nanmax(q)), end='')
    for nn in (-0.5, -1, -1.5, -2, -3, -4, -6):
        k = np.searchsorted(ng, nn) - k0
        if k < R.shape[0]: print(' | n=%.1f: %.3g (ut min %.1e, Du max %.1e)' % (nn, np.nanmax(R[k]), ut[k0 + k].min(), np.nanmax(cd[k0 + k])), end='')
    print()
    good = ut[sel] > 1e-6
    rat = (cd[sel][good] / ut[sel][good])
    print('%-36s A=%.1f kap=%.2f: M=%.2e  sup E<Du>_1=%.2e  sup u~=%.2e  sup E<Du>_1/u~ = %.4f  (eps1+kap*M=%.2e)' % (
        name, A, kap, Mst, np.nanmax(cd[k0:]), ut[k0:].max(), np.nanmax(rat), e1 + kap * Mst), flush=True)


if __name__ == '__main__':
    t0 = time.time(); Ny = 1024
    c = [0.0]
    for lev in range(1, 5): c = [x + e * 0.75 * 4.0 ** (-(lev - 1)) for x in c for e in (0, 1)]
    c = np.array(c) * 0.9 + 0.02; rng = np.random.default_rng(3)
    ms = [('uniform', np.ones(Ny)), ('two masses 1,1, .04 apart', bumps(Ny, [.25, .29], [1, 1], .003, 1e-9)),
          ('two masses 1,1e-5', bumps(Ny, [.25, .29], [1, 1e-5], .003, 1e-10)),
          ('Cantor 4, equal', bumps(Ny, c, np.ones(16), .0025, 1e-9)), ('Cantor 4, 1..1e-8', bumps(Ny, c, 10. ** (-8 * rng.random(16)), .0025, 1e-12))]
    for nm, lam0 in ms:
        for nu, i0 in ((1, 1), (5, 0)):
            for A, kap in ((2.0, 0.05), (3.0, 0.05), (2.0, 0.3)):
                test(nm + ', nu=%d' % nu, lam0, haar_h(Ny, nu, i0), A, kap)
    print('time %.0f' % (time.time() - t0))
