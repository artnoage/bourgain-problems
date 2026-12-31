"""Numerical test (no proof) of Proposition 14 for non-Gaussian vectors xi (labels, two-point laws, fixed vectors) and with an
active cut-off eta (small K_1):  M = sup E<u>_1   against   eps_1 = sup_places E[X]/Z,
X = alpha <xi,Dg>^2 (1[alpha|<xi,Dg>| > A abar] + 1[|p|>A])   (C_2 := 1), abar = sup of alpha over the past unit cylinder."""
import itertools, sys, time
import numpy as np
from law import *
from test_law import bumps


@njit(cache=True, parallel=True)
def past_sup(AL, l, ng, dy):
    K, n = AL.shape
    out = np.empty((K, n))
    for kk in prange(K):
        k2 = int(np.searchsorted(ng, ng[kk] - 1.0 - 1e-9))
        for j in range(n):
            w = int(l[kk, j] / dy)
            if w >= n // 2: w = n // 2
            m = 0.0
            for q in range(k2, kk + 1, 2):
                st = max(1, w // 24)
                for i in range(-w, w + 1, st):
                    v = AL[q, (j + i) % n]
                    if v > m: m = v
            v = AL[kk, j]
            out[kk, j] = max(m, v)
    return out


@njit(cache=True, parallel=True)
def eps_field(AL, GG, l, abar, xi, wts, A, k0, dy):
    K, nu, n = GG.shape; Nx = xi.shape[0]
    EX = np.zeros((K, n)); ZZ = np.zeros((K, n))
    for kk in prange(k0, K):
        for j in range(n):
            jp = j + 1 if j < n - 1 else 0; jm = j - 1 if j > 0 else n - 1
            z = 0.0
            for i in range(nu):
                dg = (GG[kk, i, jp] / AL[kk, jp] - GG[kk, i, jm] / AL[kk, jm]) / (2 * dy) * l[kk, j]
                z += dg * dg
            ZZ[kk, j] = 2 * AL[kk, j] * z
            e = 0.0
            for ix in range(Nx):
                p = 0.0; dp = 0.0
                for i in range(nu):
                    if xi[ix, i] != 0.0:
                        p += xi[ix, i] * GG[kk, i, j] / AL[kk, j]
                        dp += xi[ix, i] * (GG[kk, i, jp] / AL[kk, jp] - GG[kk, i, jm] / AL[kk, jm]) / (2 * dy) * l[kk, j]
                c = 0.0
                if AL[kk, j] * abs(dp) > A * abar[kk, j]: c += 1.0
                if abs(p) > A: c += 1.0
                if c > 0: e += wts[ix] * AL[kk, j] * dp * dp * c
            EX[kk, j] = e
    return EX, ZZ


def one(name, lam0, h0, xi, wts, A, K1, kap, nmin=np.log(1e-11), nmax=1.0, dn=0.05, n0=np.log(1e-7)):
    Ny = len(lam0); dy = 1.0 / Ny
    sg = make_sgrid(nmin, nmax, dn); ng = np.log(sg)
    k1 = np.searchsorted(ng, n0 - 3 - 1e-9); k0 = np.searchsorted(ng, n0 - 1e-9)
    V, LAM, AL, GG, QB, XX = forward(lam0, h0, sg, dy, 24.0, k1)
    geo = geometry(V, sg, dy); lh = 0.5 * (geo['l'] + np.roll(geo['l'], -1, 1))
    ab = past_sup(AL, lh, ng, dy)
    EX, ZZ = eps_field(AL, GG, lh, ab, xi, wts, A, k0, dy)
    good = ZZ > 1e-13
    e1 = (EX[good] / ZZ[good]).max() if good.any() else 0
    # ratio of cell averages is what is used in the proof
    Eu, Eu2, maxu, res = law(V, LAM, AL, GG, QB, sg, dy, xi, wts, A, K1, kap, k0, 12)
    cell = cell_average(Eu, lh, ng, dy); M = np.nanmax(cell[k0:])
    pend = np.abs(np.einsum('ki,ij->kj', xi, GG[-1] / AL[-1])).max()
    print('%-58s A=%.2f K1=%.1f kap=%.2f: eps1=%.3e  M=%.3e  M/eps1=%.4f  max|u|/A1=%.3f  (|p| at S %.1e, res %.1e)' % (
        name, A, K1, kap, e1, M, M / e1 if e1 > 0 else np.nan, maxu.max() / (K1 * A), pend, res.max()), flush=True)
    return e1, M


def tents(Ny, centers, width):
    """h^i with derivative +1 on [c-w, c], -1 on [c, c+w]  (tent functions)"""
    y = np.arange(Ny) / Ny; out = []
    for c in centers:
        d = np.abs((y - c + 0.5) % 1.0 - 0.5); out.append(np.maximum(width - d, 0.0))
    return np.array(out)


if __name__ == '__main__':
    t0 = time.time(); Ny = 1024; rng = np.random.default_rng(0)
    c5 = [0.0]
    for lev in range(1, 5): c5 = [x + e * 0.75 * 4.0 ** (-(lev - 1)) for x in c5 for e in (0, 1)]
    c5 = np.array(c5) * 0.9 + 0.02
    measures = [('uniform', np.ones(Ny)),
                ('two masses 1,1e-4', bumps(Ny, [0.25, 0.29], [1.0, 1e-4], 0.003, 1e-9)),
                ('Cantor 1..1e-8', bumps(Ny, c5, 10.0 ** (-8 * rng.random(len(c5))), 0.0025, 1e-11))]
    # 1. labels: N0 tents with overlaps, J = random 3-subset, xi_J = sqrt(N0) 1_J, h = N0^{-1/2}(h^1..)
    for mname, lam0 in measures:
        for N0 in (8, 12, 16):
            H = tents(Ny, np.arange(N0) / N0 + 0.013, 2.2 / N0)
            subs = list(itertools.combinations(range(N0), 3))
            xi = np.zeros((len(subs), N0))
            for k, s in enumerate(subs): xi[k, list(s)] = np.sqrt(N0)
            one('labels N0=%d n=3, %s' % (N0, mname), lam0, H / np.sqrt(N0), xi, np.full(len(subs), 1.0 / len(subs)), 1.2, 6.0, 0.05)
    # 2. few-valued random vectors, Haar-like h of several frequencies, small K_1
    y = np.arange(Ny) / Ny
    fr = [1, 2, 4, 8]
    h0 = np.array([np.minimum((y * f) % 1, 1 - (y * f) % 1) / f for f in fr]) / 2.0
    signs = np.array(list(itertools.product([-1, 1], repeat=4)), float)
    # (theta_0 = C_0(kappa+1/K_1) must be small: for K_1 <= 2 the numbers |Theta| exceed 1 and (9.3) is not parabolic)
    for mname, lam0 in measures:
        for K1, kap in ((6.0, 0.05), (60.0, 0.02), (60.0, 0.0), (200.0, 0.005)):
            for amp in (1.5, 4.0, 40.0):
                if K1 == 6.0 and amp > 2: continue
                one('signs xi in {+-%g}^4, %s' % (amp, mname), lam0, h0, amp * signs, np.full(16, 1 / 16), 1.0, K1, kap)
    print('time %.0f' % (time.time() - t0))
