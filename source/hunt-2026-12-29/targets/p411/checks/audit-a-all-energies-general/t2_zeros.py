"""Test 2: zeros in z of the Dirichlet determinant det(e - h_[0,N)(z)) for complex e.
Predictions of [V2 13.5], (3.2) and Lemma 3.2 of the object:
 - for each type s=+-1 the zeros near height y_s(e) are  zeta_s(e) - j w (mod 1), one for each site j (up to
   exponentially small errors away from the ends) ;
 - zeta_s(e2)-zeta_s(e1) = theta_s(e2)-theta_s(e1) mod (Z + wZ), i.e. c_s does not depend on e ;
 - zeta_+(e)+zeta_-(e) - 2 a(e) is constant mod (Z + wZ); in the symmetric case = c_r - 2a_0 + 2 a_0.
"""
import numpy as np
from common import *

POT_C = Pot({1: LAM, 2: 0.2 * np.exp(1j * 1.0)}, "C: 4cos(2pi x)+0.4cos(4pi x+1)", cr=None)
YM = 0.24


def zeros(pot, e, N):
    n = np.arange(N)
    c1, c2 = pot.c[1], pot.c[2]
    D2 = np.diag(-c2 * np.exp(4j * np.pi * n * OMEGA))
    D1 = np.diag(-c1 * np.exp(2j * np.pi * n * OMEGA))
    Dm1 = np.diag(-np.conj(c1) * np.exp(-2j * np.pi * n * OMEGA))
    Dm2 = np.diag(-np.conj(c2) * np.exp(-4j * np.pi * n * OMEGA))
    D0 = e * np.eye(N) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
    # D2 t^4 + D1 t^3 + D0 t^2 + Dm1 t + Dm2 = 0,  t = exp(2 pi i z)
    inv = np.diag(1 / np.diag(D2))
    C = np.zeros((4 * N, 4 * N), dtype=complex)
    for k in range(3):
        C[k * N:(k + 1) * N, (k + 1) * N:(k + 2) * N] = np.eye(N)
    C[3 * N:, 0:N] = -inv @ Dm2
    C[3 * N:, N:2 * N] = -inv @ Dm1
    C[3 * N:, 2 * N:3 * N] = -inv @ D0
    C[3 * N:, 3 * N:] = -inv @ D1
    t = np.linalg.eigvals(C)
    z = np.log(t) / (2j * np.pi)
    # Newton refinement on the determinant via recursion of p'/p
    for it in range(3):
        z = z - 1.0 / dlog(pot, e, z, N)
    return np.mod(z.real, 1) + 1j * z.imag


def dlog(pot, e, z, N):
    # derivative of log det(e-h) in z, by the recursion of the ratio r_k = p_k/p_{k-1} and its log derivative
    p0 = np.ones_like(z)
    p1 = e - pot.v(z)
    d0 = np.zeros_like(z)
    d1 = -pot.dv(z)
    for k in range(1, N):
        t = e - pot.v(z + k * OMEGA)
        dt = -pot.dv(z + k * OMEGA)
        p2 = t * p1 - p0
        d2 = dt * p1 + t * d1 - d0
        s = np.abs(p2) + np.abs(p1)
        p0, p1, d0, d1 = p1 / s, p2 / s, d1 / s, d2 / s
    return d1 / p1


def dW(pot, e, y, nx=1024, nit=300):
    return green_avg(pot, e, y, nx=nx, nit=nit)[0]


def dtheta(pot, e, s):
    w1 = dW(pot, e, 0.0, nx=768, nit=200)
    if s > 0:
        return (1j / (2 * np.pi)) * (w1 - dW(pot, e, YM, nx=256, nit=60))
    return -(1j / (2 * np.pi)) * (w1 - np.conj(dW(pot, np.conj(e), YM, nx=256, nit=60)))


def da(pot, e):
    return (dW(pot, e, YM, nx=256, nit=60) - np.conj(dW(pot, np.conj(e), YM, nx=256, nit=60))) / (4j * np.pi)


GL = np.polynomial.legendre.leggauss(24)


def integ(f, a, b):
    t = 0.5 * (GL[0] + 1)
    return 0.5 * (b - a) * sum(w * f(a + (b - a) * tt) for w, tt in zip(GL[1], t))


def modlat(z, J):
    """distance of z to Z + {j w: |j|<=J}, and the j"""
    j = np.arange(-J, J + 1)
    r = z - j * OMEGA
    r = (r.real - np.round(r.real)) + 1j * r.imag
    k = np.argmin(np.abs(r))
    return abs(r[k]), j[k]


if __name__ == "__main__":
    N = 40
    es = [0.3 + 0.3j, 1.1 + 0.35j, -1.7 + 0.4j, 2.5 + 0.5j]
    for pot in (POT_A, POT_B, POT_C):
        print("==", pot.name)
        mid = {}
        for e in es:
            z = zeros(pot, e, N)
            Lm = green_avg(pot, e, YM)[1]
            L0 = green_avg(pot, e, 0.0)[1]
            Lm2 = green_avg(pot, np.conj(e), YM)[1]
            yp = (L0 - (Lm - 2 * np.pi * YM)) / (2 * np.pi)
            ym = -(L0 - (Lm2 - 2 * np.pi * YM)) / (2 * np.pi)
            zp = z[(np.abs(z.imag - yp) < 0.012)]
            zm = z[(np.abs(z.imag - ym) < 0.012)]
            out = []
            for s, zz, yy in ((1, zp, yp), (-1, zm, ym)):
                # choose the zero that belongs to the middle site: order the zeros by the site j via lattice relation
                # start from the zero with imaginary part closest to y_s
                k = np.argmin(np.abs(zz.imag - yy))
                z0 = zz[k]
                js, errs = [], []
                for q in zz:
                    d, j = modlat(q - z0, 2 * N)
                    js.append(j)
                    errs.append(d)
                js = np.array(js)
                errs = np.array(errs)
                order = np.argsort(js)
                js, errs = js[order], errs[order]
                out.append((len(zz), js.min(), js.max(), np.median(errs), z0, yy))
            mid[e] = (out[0][4], out[1][4])
            print("e=%s  y+=%.6f y-=%.6f | n(zeros type +)=%d, j-range [%d,%d], median lattice defect %.1e, Im z0-y+=%.1e | type -: %d, [%d,%d], %.1e, %.1e"
                  % (e, yp, ym, out[0][0], out[0][1], out[0][2], out[0][3], out[0][4].imag - yp, out[1][0], out[1][1], out[1][2], out[1][3], out[1][4].imag - ym))
        e1 = es[0]
        for e2 in es[1:]:
            for s, idx in ((1, 0), (-1, 1)):
                pred = integ(lambda e: dtheta(pot, e, s), e1, e2)
                d, j = modlat(mid[e2][idx] - mid[e1][idx] - pred, 45)
                print("  type %+d  zeta(e2)-zeta(e1) - int theta' : defect %.1e (j=%d)" % (s, d, j))
            A = integ(lambda e: da(pot, e), e1, e2)
            S = (mid[e2][0] + mid[e2][1]) - (mid[e1][0] + mid[e1][1])
            d, j = modlat(S - 2 * A, 80)
            d0, j0 = modlat(S, 80)
            print("  sum of zeros: defect with 2(a(e2)-a(e1)) %.1e (j=%d); a(e2)-a(e1)=%s; defect without the a-term %.1e (j=%d)" % (d, j, np.round(A, 6), d0, j0))
        if pot.cr is not None:
            for e in es:
                d, j = modlat(mid[e][0] + mid[e][1] - pot.cr, 80)
                print("  symmetric case: zeta_+ + zeta_- - c_r in Z+wZ: defect %.1e (j=%d)" % (d, j))
