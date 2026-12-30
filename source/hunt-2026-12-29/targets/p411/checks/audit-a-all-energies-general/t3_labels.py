"""Test 3 (real energies, real phases): for typical x compute all eigenpairs of h(x) on a large box and test
  x + n_a w - s (N(e_a)-1)/2 - a(e_a) - c_s  in  Z + j w, |j| small, for one of the signs s             [(3.4), (2.1)]
with the constants c_s taken from the complex zeros at ONE complex energy (t2_zeros.py), so there is no free parameter.
Also: decay (4.2), spacing, slopes g_a."""
import ctypes
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *
from t2_zeros import zeros, dtheta, da, integ, modlat, POT_C, YM

lib = ctypes.CDLL("./ids.so")
dp = ctypes.POINTER(ctypes.c_double)


def ids(pot, e, N=2_000_000, nph=8):
    e = np.ascontiguousarray(e, dtype=float)
    out = np.zeros_like(e)
    c1, c2 = pot.c.get(1, 0), pot.c.get(2, 0)
    lib.ids(e.ctypes.data_as(dp), len(e), ctypes.c_double(c1.real), ctypes.c_double(c1.imag), ctypes.c_double(c2.real),
            ctypes.c_double(c2.imag), ctypes.c_double(OMEGA), ctypes.c_long(N), nph, out.ctypes.data_as(dp))
    return out


def constants(pot, e1=0.3 + 0.3j, N=40):
    """c_+, c_- with the normalisation a(e0)=0, e0 = min Sigma - 0.3"""
    dv = pot.v(0.1234567 + OMEGA * np.arange(6765))
    from scipy.linalg import eigvalsh_tridiagonal
    emin = eigvalsh_tridiagonal(dv, np.ones(6764), select='i', select_range=(0, 0))[0]
    e0 = emin - 0.3
    L0 = green_avg(pot, e0, 0.0)[1]
    ell0 = green_avg(pot, e0, YM)[1] - 2 * np.pi * YM
    l0 = L0 - ell0
    # path e0 -> e0+0.5i -> Re e1 + 0.5i -> e1
    pts = [e0, e0 + 0.5j, e1.real + 0.5j, e1]
    c = {}
    z = zeros(pot, e1, N)
    for s in (1, -1):
        th = -s / 2 + 1j * s * l0 / (2 * np.pi)
        for p, q in zip(pts[:-1], pts[1:]):
            th = th + integ(lambda e: dtheta(pot, e, s), p, q)
        zz = z[np.abs(z.imag - th.imag) < 0.012]
        k = np.argsort(np.abs(zz.imag - np.median(zz.imag)))[0]
        c[s] = zz[k] - th
    return e0, emin, l0, c


def a_real(pot, e0, es):
    """a(e) for real e by integration of a' along the real axis from e0 (a is holomorphic across R)"""
    grid = np.linspace(e0, max(es) + 0.01, 401)
    ap = np.array([da(pot, g).real for g in grid])
    from scipy.interpolate import CubicSpline
    I = CubicSpline(grid, ap).antiderivative()
    return I(es) - I(e0)


if __name__ == "__main__":
    R = 1500
    for pot, x in ((POT_A, 0.31830988618), (POT_B, 0.31830988618), (POT_C, 0.31830988618), (POT_A, 0.7071067811), (POT_B, 0.7071067811), (POT_C, 0.7071067811)):
        print("==", pot.name, " x =", x)
        e0, emin, l0, c = constants(pot)
        print("  e0=%.4f  l(e0)=%.4f  c_+=%s  c_-=%s" % (e0, l0, np.round(c[1], 10), np.round(c[-1], 10)))
        n = np.arange(-R, R + 1)
        ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
        cen = n[np.argmax(np.abs(U), axis=0)]
        sl = (pot.dv(x + n * OMEGA)[:, None] * U ** 2).sum(axis=0)
        sel = np.where(np.abs(cen) <= 300)[0]
        E = ev[sel]
        Nn = ids(pot, E)
        A = a_real(pot, e0, E)
        best = []
        for k, i in enumerate(sel):
            r = {}
            for s in (1, -1):
                r[s] = modlat(x + cen[i] * OMEGA - s * (Nn[k] - 1) / 2 - A[k] - c[s], 60)
            best.append((min(r[1][0], r[-1][0]), r[1][1] if r[1][0] < r[-1][0] else r[-1][1], 1 if r[1][0] < r[-1][0] else -1, max(r[1][0], r[-1][0])))
        d = np.array([b[0] for b in best])
        j = np.array([b[1] for b in best])
        s = np.array([b[2] for b in best])
        print("  eigenpairs with |n_a|<=300: %d; label defect: median %.1e, 90%% %.1e, max %.1e; |j| of the matches: median %d, 90%% %d, max %d; types +/-: %d/%d; defect of the wrong type: median %.1e"
              % (len(sel), np.median(d), np.quantile(d, 0.9), d.max(), np.median(np.abs(j)), np.quantile(np.abs(j), 0.9), np.abs(j).max(), (s == 1).sum(), (s == -1).sum(), np.median([b[3] for b in best])))
        bad = d > 3e-6
        print("  number of defects > 3e-6:", bad.sum())
        # a-term switched off
        if pot is not POT_A:
            d2 = [min(modlat(x + cen[i] * OMEGA - ss * (Nn[k] - 1) / 2 - c[ss], 60)[0] for ss in (1, -1)) for k, i in enumerate(sel)]
            print("  the same without the term a(e): median defect %.1e; range of a on the spectrum: %.4f" % (np.median(d2), A.max() - A.min()))
        # decay
        inner = np.where(np.abs(cen) <= 1000)[0]
        g = []
        for i in inner:
            dist = np.abs(n - cen[i])
            m = (dist >= 100) & (np.abs(U[:, i]) > 1e-12)
            g.append(np.max(np.where(dist >= 30, np.log(np.abs(U[:, i]) + 1e-300) / np.maximum(dist, 1), -9)))
        print("  decay: max over a (|n_a|<=1000), |n-n_a|>=30 of log|psi_a(n)|/|n-n_a| = %.3f" % max(g))
        # spacing and slopes as functions of k
        for k in (30, 100, 300, 1000):
            ii = np.where(np.abs(cen) <= k)[0]
            es = np.sort(ev[ii])
            print("  k=%4d: number %d, min spacing %.2e (k^-2=%.1e), min |g_a| = %.3e, fraction with |g_a|<0.1: %.3f" % (k, len(ii), np.diff(es).min(), k ** -2., np.abs(sl[ii]).min(), np.mean(np.abs(sl[ii]) < 0.1)))
