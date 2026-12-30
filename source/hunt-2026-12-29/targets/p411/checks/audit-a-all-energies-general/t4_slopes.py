"""Test 4: the slopes g_a and the cluster function (Lemma 4.3 (d), (4.4), and the second derivation).
For eigenpairs (e_a, psi_a) of h(x) on a large box:
 g_a = sum v'(x+nw) psi_a(n)^2   versus
 (i)  finite difference of the eigenvalue in x (box),
 (ii) -F_z/F_e for the cluster function F(z,e) = <w, M_Lambda(z,e) u>, Lambda=[-l,r] around n_a, with unit vectors w,u that are
      NOT adapted to psi_a,
 (iii) -P_z/P_e, P = product of (z - zeta) over the n0 zeros of F(.,e) next to theta = x+n_a w.
All with mpmath, 60 digits."""
import mpmath as mp
import numpy as np
from scipy.linalg import eigh_tridiagonal
from common import *
from t2_zeros import POT_C

mp.mp.dps = 60
OM = (mp.sqrt(5) - 1) / 2


def vmp(pot, z, d=0):
    s = mp.mpf(0)
    for k, c in pot.c.items():
        c = mp.mpc(c)
        f = (2j * mp.pi * k) ** d
        s += c * f * mp.expjpi(2 * k * z) + mp.conj(c) * mp.conj(f) * mp.expjpi(-2 * k * z)
    return s


def cluster(pot, z, e, l, r, w, u, deriv=True):
    """F, F_z, F_e with F = w^T M_[-l,r](z,e) u, by forward products with derivatives"""
    a, b = mp.mpc(u[0]), mp.mpc(u[1])
    az = bz = ae = be = mp.mpc(0)
    for n in range(-l, r + 1):
        t = e - vmp(pot, z + n * OM)
        if deriv:
            tz = -vmp(pot, z + n * OM, 1)
            az, bz = tz * a + t * az - bz, az
            ae, be = a + t * ae - be, ae
        a, b = t * a - b, a
    F = w[0] * a + w[1] * b
    if not deriv:
        return F
    return F, w[0] * az + w[1] * bz, w[0] * ae + w[1] * be


def refine(pot, x, e, n0, R):
    """high precision eigenpair of the box [n0-R,n0+R] by inverse iteration / Newton on the Sturm ratios"""
    v = [mp.re(vmp(pot, x + (n0 + n) * OM)) for n in range(-R, R + 1)]
    e = mp.mpf(e)
    for it in range(8):
        # left and right ratios
        L = [None] * (2 * R + 1)
        t = mp.mpf(0)
        for i in range(0, R):
            t = 1 / (e - v[i] - t)
            L[i] = t
        s = mp.mpf(0)
        Rr = [None] * (2 * R + 1)
        for i in range(2 * R, R, -1):
            s = 1 / (e - v[i] - s)
            Rr[i] = s
        # psi(centre)=1, psi(i-1)=L[i-1] psi(i), psi(i+1)=Rr[i+1] psi(i)
        psi = [None] * (2 * R + 1)
        psi[R] = mp.mpf(1)
        for i in range(R - 1, -1, -1):
            psi[i] = L[i] * psi[i + 1]
        for i in range(R + 1, 2 * R + 1):
            psi[i] = Rr[i] * psi[i - 1]
        nn = mp.fsum(p * p for p in psi)
        res = (e - v[R]) - L[R - 1] - Rr[R + 1]
        e = e - res / nn
        if abs(res) < mp.mpf(10) ** (-55):
            break
    nr = mp.sqrt(nn)
    psi = [p / nr for p in psi]
    g = mp.fsum(mp.re(vmp(pot, x + (n0 + n) * OM, 1)) * psi[n + R] ** 2 for n in range(-R, R + 1))
    return e, psi, g


def zeros_near(pot, e, th, l, r, w, u, rad=mp.mpf('0.02')):
    """number of zeros of F(.,e) in D(th,rad) by the argument principle, and the zeros by Newton with deflation"""
    M = 96
    tot = mp.mpc(0)
    mom = mp.mpc(0)
    for q in range(M):
        z = th + rad * mp.expjpi(2 * mp.mpf(q) / M)
        F, Fz, Fe = cluster(pot, z, e, l, r, w, u)
        tot += Fz / F * (z - th)
        mom += Fz / F * (z - th) ** 2
    cnt = mp.re(tot) / M
    n = int(mp.nint(cnt))
    zs = []
    guess = [th + mp.mpc('1e-9', '1e-9'), th + mom / M - 0, th - rad / 3, th + rad / 3, th + rad / 7j]
    for g0 in guess:
        if len(zs) == n:
            break
        z = g0
        for it in range(60):
            F, Fz, Fe = cluster(pot, z, e, l, r, w, u)
            d = Fz / F - sum(1 / (z - y) for y in zs)
            step = 1 / d
            z = z - step
            if abs(step) < mp.mpf(10) ** (-50):
                break
        if abs(z - th) < rad and all(abs(z - y) > mp.mpf(10) ** (-30) for y in zs):
            zs.append(z)
    return cnt, zs


if __name__ == "__main__":
    for pot in (POT_A, POT_B, POT_C):
        x = 0.31830988618
        R = 700
        n = np.arange(-R, R + 1)
        ev, U = eigh_tridiagonal(pot.v(x + n * OMEGA), np.ones(2 * R))
        cen = n[np.argmax(np.abs(U), axis=0)]
        sl = (pot.dv(x + n * OMEGA)[:, None] * U ** 2).sum(axis=0)
        ii = np.where(np.abs(cen) <= 400)[0]
        order = ii[np.argsort(np.abs(sl[ii]))]
        pick = list(order[:4]) + [order[len(order) // 2], order[-1]]
        print("==", pot.name, "x =", x, "(four smallest slopes with |n_a|<=400, a median one, the largest one)")
        xm = mp.mpf(repr(x))
        for i in pick:
            n0 = int(cen[i])
            e, psi, g = refine(pot, xm, ev[i], n0, 90)
            h = mp.mpf(10) ** (-15)
            ep = refine(pot, xm + h, e, n0, 90)[0]
            em = refine(pot, xm - h, e, n0, 90)[0]
            fd = (ep - em) / (2 * h)
            th = xm + n0 * OM
            th = th - mp.nint(th)
            w = (mp.cos('0.4'), mp.sin('0.4'))
            u = (mp.cos('1.1'), mp.sin('1.1'))
            l, r = 40, 47
            F, Fz, Fe = cluster(pot, th, e, l, r, w, u)
            cnt, zs = zeros_near(pot, e, th, l, r, w, u)
            Pz = Pe = None
            if zs:
                P = mp.mpf(1)
                for z in zs:
                    P *= th - z
                Pz = mp.fsum(mp.fprod(th - y for y in zs if y is not z) for z in zs)
                # dzeta/de = -F_e/F_z at the zero
                Pe = mp.mpc(0)
                for z in zs:
                    _, Fz0, Fe0 = cluster(pot, z, e, l, r, w, u)
                    dz = -Fe0 / Fz0
                    Pe += -dz * mp.fprod(th - y for y in zs if y is not z)
                q = -Pz / Pe
            else:
                q = mp.nan
            print(" n_a=%5d e=%s g_a=%s | fd-g: %s | -F_z/F_e-g: %s | zeros in D(theta,0.02): %s, theta-zeta: %s | -P_z/P_e-g: %s | |P_z|=%s"
                  % (n0, mp.nstr(e, 9), mp.nstr(g, 8), mp.nstr(fd - g, 2), mp.nstr(mp.re(-Fz / Fe) - g, 2), mp.nstr(cnt, 5), [mp.nstr(th - z, 3) for z in zs], mp.nstr(mp.re(q) - g, 2), mp.nstr(abs(Pz), 3) if zs else None), flush=True)
