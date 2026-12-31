"""Numerical test (no proof) of the linear ingredients of Section 10 of NOTE-FLOWS-ARBITRARY-SLICES.md:
 (c)  sum_j E[e^{-1/2 int V} (alpha*J)(Y_{n+j})] <= C J(y,n),  J = E[e^{-1/4 int_n^{nbar} V} psi(Y_nbar)]
 (d)  E int alpha(Y_t) e^{-1/4 int V} dt <= C
 (a)  int int w alpha J <= C int w(nbar) psi,  w = law of Y started at a point, killed at the rate kappa*Delta
for measures lambda_0 with very different masses and gaps.  Integrals over n in place of sums, alpha in place of phi_M."""
import sys, time
import numpy as np
from law import *
from test_law import bumps, haar_h


@njit(cache=True)
def backward(cg, Vg, src, sgrid, dy, term, delta, kbar, out):
    """-d_n J = L J - delta V J + src ; J(kbar) = term ; fills out[0..kbar]"""
    n = cg.shape[1]
    a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
    w1 = np.empty(n); w2 = np.empty(n); sol = np.empty(n)
    for j in range(n):
        out[kbar, j] = term[j]
    for kk in range(kbar - 1, -1, -1):
        ds = sgrid[kk + 1] - sgrid[kk]; dn = np.log(sgrid[kk + 1] / sgrid[kk]); r = ds / dy ** 2
        for j in range(n):
            jp = j + 1 if j < n - 1 else 0
            jm = j - 1 if j > 0 else n - 1
            cp = 0.5 * (cg[kk, j] + cg[kk, jp]); cm = 0.5 * (cg[kk, j] + cg[kk, jm])
            a[j] = -r * cm; c[j] = -r * cp
            b[j] = 1.0 + r * (cp + cm) + dn * delta * Vg[kk, j]
            d[j] = out[kk + 1, j] + dn * src[kk, j]
        cyc_tridiag(a, b, c, d, sol, w1, w2)
        for j in range(n):
            out[kk, j] = sol[j]


@njit(cache=True)
def forward_law(cg, kill, sgrid, dy, w0, k0, kbar, out):
    """d_n w = L w - kill w, w(k0) = w0"""
    n = cg.shape[1]
    a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
    w1 = np.empty(n); w2 = np.empty(n); sol = np.empty(n)
    for j in range(n):
        out[k0, j] = w0[j]
    for kk in range(k0 + 1, kbar + 1):
        ds = sgrid[kk] - sgrid[kk - 1]; dn = np.log(sgrid[kk] / sgrid[kk - 1]); r = ds / dy ** 2
        for j in range(n):
            jp = j + 1 if j < n - 1 else 0
            jm = j - 1 if j > 0 else n - 1
            cp = 0.5 * (cg[kk - 1, j] + cg[kk - 1, jp]); cm = 0.5 * (cg[kk - 1, j] + cg[kk - 1, jm])
            a[j] = -r * cm; c[j] = -r * cp
            b[j] = 1.0 + r * (cp + cm) + dn * kill[kk - 1, j]
            d[j] = out[kk - 1, j]
        cyc_tridiag(a, b, c, d, sol, w1, w2)
        for j in range(n):
            out[kk, j] = sol[j]


def psi_window(l, dy, j0, R0):
    w = dy / l
    th = np.concatenate([[0], np.cumsum(w)]); per = th[-1]; mid = 0.5 * (th[1:] + th[:-1])
    d = np.abs(mid - mid[j0]); d = np.minimum(d, per - d)
    return np.exp(-R0 * d) + 1e-250


def test(name, lam0, h0, nmin, nmax, dn, R0, nbars, pts, kap=0.1):
    Ny = lam0.shape[0]; dy = 1.0 / Ny
    sg = make_sgrid(nmin, nmax, dn); ng = np.log(sg)
    k1 = 5
    V, LAM, AL, GG, QB, XX = forward(lam0, h0, sg, dy, 24.0, k1)
    geo = geometry(V, sg, dy)
    al = 0.5 * (AL + np.roll(AL, 1, 1))
    Vg = np.maximum(geo['V'], 0.0)
    Q = (GG ** 2).sum(1) / AL
    g = GG / AL[:, None, :]
    lh = 0.5 * (geo['l'] + np.roll(geo['l'], -1, 1))
    Dg = (np.roll(g, -1, 2) - np.roll(g, 1, 2)) / (2 * dy) * lh[:, None, :]
    Z = 2 * AL * (Dg ** 2).sum(1)
    Delta = 0.5 * (Z + 24.0 * np.maximum(QB - Q, 0)); Delta[:k1] = 0
    Delta = 0.5 * (Delta + np.roll(Delta, 1, 1))
    zero = np.zeros_like(Vg); K = len(sg)
    # (d)
    out = np.zeros((K, Ny)); backward(geo['c'], Vg, al, sg, dy, np.zeros(Ny), 0.25, K - 1, out)
    rd = out.max()
    # without any killing: the same integral
    out0 = np.zeros((K, Ny)); backward(geo['c'], zero, al, sg, dy, np.zeros(Ny), 0.0, K - 1, out0)
    rc = 0; ra = 0; ra_k = 0
    for nb_ in nbars:
        kb = int(np.searchsorted(ng, nb_ - 1e-9))
        for y0 in pts:
            j0 = int(round(y0 * Ny)) % Ny
            psi = psi_window(geo['l'][kb], dy, j0, R0)
            J = np.zeros((K, Ny)); backward(geo['c'], Vg, zero, sg, dy, psi, 0.25, kb, J)
            W = np.zeros((K, Ny)); backward(geo['c'], Vg, al * J, sg, dy, np.zeros(Ny), 0.5, kb, W)
            rat = (W[:kb] / J[:kb])
            rc = max(rc, rat.max())
            # (a): start points
            for ystart in pts:
                js = int(round(ystart * Ny)) % Ny
                w0 = np.zeros(Ny); w0[js] = 1.0 / dy
                for kill, tag in ((zero, 0), (kap * Delta, 1)):
                    w = np.zeros((K, Ny)); forward_law(geo['c'], kill, sg, dy, w0, k1, kb, w)
                    dnv = np.diff(ng)[k1:kb]
                    I = (((w * al * J)[k1:kb]).sum(1) * dy * dnv).sum()
                    den = (w[kb] * psi).sum() * dy
                    if tag == 0: ra = max(ra, I / den)
                    else: ra_k = max(ra_k, I / den)
    print('%-34s scales(e-folds)=%5.1f  int alpha: free %.3f, killed (d) %.3f | (c) %.3f | Thm 7(a): %.3f, with killing %.1f*Delta: %.3f'
          % (name, ng[-1] - ng[0], out0.max(), rd, rc, ra, kap, ra_k), flush=True)
    return geo, al


if __name__ == '__main__':
    t0 = time.time()
    Ny = 2048
    rng = np.random.default_rng(5)
    h0 = haar_h(Ny, 5, 1)
    y = np.arange(Ny) / Ny
    pts = [0.25, 0.27, 0.29, 0.4, 0.6, 0.77]
    test('uniform', np.ones(Ny), h0, np.log(1e-9), 2.0, 0.1, 6.0, [-12, -6, -2, 1], pts)
    for rat in (1e-2, 1e-4, 1e-8):
        lam0 = bumps(Ny, [0.25, 0.29], [1.0, rat], 0.0015, 1e-10)
        for dn in (0.1,):
            test('two masses .04 apart, ratio %.0e' % rat, lam0, h0, np.log(1e-12), 2.0, dn, 6.0, [-20, -14, -9, -6, -2, 1], pts)
    lam0 = bumps(Ny, [0.25, 0.27, 0.4, 0.77], [1.0, 1e-6, 1e-3, 1e-9], 0.0015, 1e-13)
    test('four masses 1,1e-6,1e-3,1e-9', lam0, h0, np.log(1e-14), 2.0, 0.1, 6.0, [-24, -18, -12, -9, -6, -2, 1], pts)
    # Cantor-like, random masses
    c = [0.0]
    for lev in range(1, 6):
        c = [x + e * 0.75 * 4.0 ** (-(lev - 1)) for x in c for e in (0, 1)]
    c = np.array(c) * 0.9 + 0.02
    m = 10.0 ** (-10 * rng.random(len(c)))
    lam0 = bumps(Ny, c, m, 0.0012, 1e-14)
    p2 = [c[0], c[3], c[10], c[17], 0.5, c[-1]]
    test('Cantor 5 levels, masses 1..1e-10', lam0, h0, np.log(1e-14), 2.0, 0.1, 6.0, [-24, -18, -12, -9, -6, -2, 1], p2)
    lam0 = bumps(Ny, c, np.ones(len(c)), 0.0012, 1e-14)
    test('Cantor 5 levels, equal masses', lam0, h0, np.log(1e-14), 2.0, 0.1, 6.0, [-24, -18, -12, -9, -6, -2, 1], p2)
    print('time', time.time() - t0)
