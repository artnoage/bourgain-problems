"""
Inside the proof of Proposition 4 (numerical evidence only).  For lacunary densities with K scales the law w (forward) and the
weight J (backward) are computed, then
   (3.10)  I1 = int int rho (Dr)^2                               / H
   (3.12)  I2 = int zeta int rho rh^4,  I3 = int zeta int rho (D rb)^2   / H        (rb = D log(w l), rh = r + rb)
   second moment  J2 = int zeta int rho rh^2 / H   (the text says: a logarithm of nbar-n_0; so no bound is claimed)
   (3.13)  integrated between n_0+1 and nbar: left side minus right side, relative to int int rho alpha
usage: like test_lacunary.py
"""
import sys
import numpy as np
from test_lacunary import *
from test_prop4 import prolong


def D(yy, l, f):
    return l * deriv(yy, f)[0]


def smooth_weight(jb, g, sig=0.4):
    """(1 - sig^2 d^2/dtheta^2)^{-2} applied to log psi: an average over translations in the arc length theta, so |D log psi| <= R_0 is kept;
    needed because (3.10) contains (D^2 log psi)^2 near nbar and Proposition 4 supposes that psi is smooth"""
    yy = R.y0[R.idx[jb]]; l = np.sqrt(R.Lam[jb]); th, tot = arc(yy, l)
    hp = np.diff(np.append(th, tot)); hm = np.roll(hp, 1); vol = 0.5 * (hp + hm)
    up = -sig ** 2 / hp / vol; lo = -sig ** 2 / hm / vol; di = 1.0 - up - lo
    for _ in range(2):
        g = tri_periodic(lo, di, up, g)
    return g


def integrate(yy, f):
    h = np.diff(np.append(yy, yy[0] + 1.0))
    return float(np.sum(0.5 * (h + np.roll(h, 1)) * f))


def mechanism(j0, jbar, psi_log, ystart, delta, cd, width=0.5):
    # backward: J on all levels
    Js = {jbar: np.exp(psi_log - psi_log.max())}
    yc = R.y0[R.idx[jbar]]; J = Js[jbar].copy(); Jo = J.copy()
    for j in range(jbar - 1, j0 - 1, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            J, Jo = (np.exp(prolong(yc, np.log(f), yf)) for f in (J, Jo)); yc = yf
        yy, l, a, k, e, p = R.geom(j)
        V = np.maximum(0.5 * (e + p), 0)
        Jn = step_back(yy, R.Lam[j], delta * V, 0 * V, J, Jo, dn, j == jbar - 1)
        Jo, J = J, Jn
        Js[j] = J.copy()
    # forward: w from a narrow Gaussian (width in arc length) around ystart at the time n_0
    yy = R.y0[R.idx[j0]]; l = np.sqrt(R.Lam[j0]); th, tot = arc(yy, l)
    i0 = int(np.argmin(np.abs(yy - ystart)))
    d = np.abs(th - th[i0]); d = np.minimum(d, tot - d)
    wv = np.exp(-np.minimum(0.5 * (d / width) ** 2, 600.0)) / l
    wo = wv.copy()
    H_mass = 0.0; ed = 0.0; I1 = I2 = I3 = J2 = Aint = 0.0
    lhs = [None, None]; rhs = 0.0; cdiff = []
    for j in range(j0, jbar + 1):
        yy, l, a, k, e, p = R.geom(j)
        e = np.maximum(e, 0); V = np.maximum(0.5 * (e + p), 0)
        dd = cd * delta * V; vv = delta * V
        if j > j0:
            pos = None
            if wv.size != yy.size:
                pos = np.searchsorted(R.idx[j - 1], R.idx[j]); wv = wv[pos]; wo = wo[pos]
            wn = step_back(yy, R.Lam[j], dd, 0 * V, wv, wo, dn, j <= j0 + 2)
            wn = np.maximum(wn, 1e-280 * wn.max())
            wo, wv = wv, wn
        al = R.al[j]; J = Js[j]
        rho = wv * J
        mass = integrate(yy, rho)
        r = D(yy, l, np.log(J)); rb = D(yy, l, np.log(wv)) + a / 2
        rh = r + rb
        rh = np.clip(rh, -60, 60); rb = np.clip(rb, -60, 60)
        ze = min(1.0, ((j - j0) * dn) ** 2)
        wt = dn * (0.5 if j in (j0, jbar) else 1.0)
        H_mass = max(H_mass, mass)
        ed += wt * integrate(yy, rho * (e + dd))
        I1 += wt * integrate(yy, rho * D(yy, l, r) ** 2)
        Drb = D(yy, l, rb)
        I2 += wt * ze * integrate(yy, rho * rh ** 4)
        I3 += wt * ze * integrate(yy, rho * Drb ** 2)
        J2 += wt * ze * integrate(yy, rho * rh ** 2)
        Aint += wt * integrate(yy, rho * al)
        n = R.n[j]
        if n >= R.n[j0] + 1 - 1e-9:
            F = integrate(yy, rho * al)
            G = integrate(yy, rho * al * (-4.0 / 3 + vv - dd + e / 2 + p + 2 * rh * rb + a * rh + 2 * Drb))
            if lhs[0] is None:
                lhs[0] = F; rhs += 0.5 * dn * G
            else:
                rhs += dn * G
            lhs[1] = F; lastG = G
    rhs -= 0.5 * dn * lastG
    H = H_mass + ed
    err = (lhs[1] - lhs[0] - rhs) / Aint
    return dict(T=R.n[jbar] - R.n[j0], A=Aint / H, I1=I1 / H, I2=I2 / H, I3=I3 / H, J2=J2 / H, err=err)


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    jb = int(round((-1.0 - nmin) / dn))
    fam = [(nm, smooth_weight(jb, pl)) for nm, pl in weights(jb, 3.0)]
    yb = R.y0[R.idx[jb]]; lb = np.sqrt(R.Lam[jb])
    print('  max |D log psi| of the smoothed weights: %.3f' % max(np.abs(D(yb, lb, pl)).max() for nm, pl in fam))
    L = 1.5 * np.log(1 / q)
    hdr = 'scales passed   T=nbar-n0    A/H     (3.10)   (3.12)rh^4  (3.12)(Drb)^2   2nd moment   err(3.13)   [maxima over starts and weights]'
    print(hdr)
    for sc in sorted(set([1, 2, 3, 6, K - 1])):
        if sc > K - 1:
            continue
        best = {}
        n0 = -1.0 - L * sc - 3.0
        j0 = int(round((n0 - nmin) / dn))
        if j0 < 5:
            continue
        for frac in (0.02, 0.1, 0.2, 0.5, 1.0, 1.4, 3.0):
            ys = frac * abs(xk[min(sc, K - 1)])
            for nm, pl in fam[:7:2] + fam[1:6:2]:
                for delta, cd in ((0.0, 0.0), (0.3, 2.0), (0.3, 0.0)):
                    o = mechanism(j0, jb, pl, ys, delta, cd)
                    for kk, v in o.items():
                        best[kk] = max(best.get(kk, -1), abs(v))
        print(f'{sc:8d} {best["T"]:14.1f} {best["A"]:9.3f} {best["I1"]:9.3f} {best["I2"]:10.3f} {best["I3"]:12.3f} {best["J2"]:14.3f} {best["err"]:12.2e}   [{time.time() - t0:.0f}s]')
        sys.stdout.flush()
