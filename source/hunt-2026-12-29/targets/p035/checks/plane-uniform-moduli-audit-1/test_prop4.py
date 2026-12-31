"""
Proposition 4, Theorem 7(b) for densities with many separated scales.
All quantities are computed by backward equations, so ALL starting points (y,n_0) (Dirac measures) are tested at once:
   J :  -d_n J = L J - v J,                      J(nbar) = psi
   A :  -d_n A = L A - d A + alpha J,            A(nbar) = 0     ( = int int rho alpha  for the start at (y,n_0))
   E :  -d_n E = L E - d E + (e + d) J,          E(nbar) = 0     ( = int int rho (e+d) )
With v = delta V, d = c_d delta V  (c_d = 0 or 2): for c_d >= 1 the mass int rho(n) is nonincreasing, sup = J(y,n_0).
For v = d = 0 the mass is constant = J(y,n_0).
ratio4 = A / (J + E)   is a lower bound for the constant of Proposition 4,   ratio7 = A / J  for Theorem 7(b).
"""
import numpy as np, sys, time
from numba import njit
from fd import *
from test_lemmas123 import density


@njit(cache=True)
def prolong(yc, fc, yf):
    """4-point Lagrange interpolation, periodic, from coarse nodes yc to fine nodes yf (sorted, contains yc)"""
    n = yc.size
    out = np.empty(yf.size)
    j = 0
    for i in range(yf.size):
        while j < n - 1 and yc[j + 1] <= yf[i]:
            j += 1
        if yf[i] == yc[j]:
            out[i] = fc[j]
            continue
        X = np.empty(4)
        F = np.empty(4)
        for q in range(4):
            jj = j - 1 + q
            sh = 0.0
            if jj < 0:
                jj += n; sh = -1.0
            elif jj >= n:
                jj -= n; sh = 1.0
            X[q] = yc[jj] + sh
            F[q] = fc[jj]
        val = 0.0
        for q in range(4):
            w = 1.0
            for r in range(4):
                if r != q:
                    w *= (yf[i] - X[r]) / (X[q] - X[r])
            val += w * F[q]
        out[i] = val
    return out


def arc(y, l):
    h = np.diff(np.append(y, y[0] + 1))
    li = 0.5 * (l + np.roll(l, -1))
    th = np.concatenate([[0], np.cumsum(h / li)])
    return th[:-1], th[-1]


def backward(R, jbar, psi_log, delta, cd, jmin=2, kappa_src=None):
    """returns arrays over j (time index of n_0): max over y of A/(J+E) and A/J, with positions"""
    dn = R.dn
    yc = R.y0[R.idx[jbar]]
    lj = psi_log.copy()
    lj -= lj.max()
    J = np.exp(lj); Jo = J.copy()
    A = np.zeros_like(J); Ao = A
    E = np.zeros_like(J); Eo = E
    res = []
    for j in range(jbar - 1, jmin, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            J = np.exp(prolong(yc, np.log(J), yf)); Jo = np.exp(prolong(yc, np.log(Jo), yf))
            A = np.maximum(prolong(yc, A, yf), 0); Ao = np.maximum(prolong(yc, Ao, yf), 0)
            E = np.maximum(prolong(yc, E, yf), 0); Eo = np.maximum(prolong(yc, Eo, yf), 0)
            yc = yf
        y, l, a, k, e, p = R.geom(j)
        V = 0.5 * (e + p)
        al = R.al[j]
        first = (j == jbar - 1)
        Jn = step_back(y, R.Lam[j], delta * V, np.zeros_like(V), J, Jo, dn, first)
        An = step_back(y, R.Lam[j], cd * delta * V, al * Jn, A, Ao, dn, first)
        En = step_back(y, R.Lam[j], cd * delta * V, (e + cd * delta * V) * Jn, E, Eo, dn, first)
        Jo, J = J, Jn
        Ao, A = A, An
        Eo, E = E, En
        r4 = A / (J + E)
        r7 = A / J
        i4 = r4.argmax(); i7 = r7.argmax()
        sc = J.max()
        res.append((R.n[j], r4[i4], y[i4], r7[i7], y[i7]))
        if sc < 1e-100:
            J /= sc; Jo /= sc; A /= sc; Ao /= sc; E /= sc; Eo /= sc
    return np.array(res)


def family(R, jbar, R0):
    """end weights psi with |D log psi| <= R0 at the time nbar"""
    y = R.y0[R.idx[jbar]]
    l = np.sqrt(R.Lam[jbar])
    th, tot = arc(y, l)
    out = [('one', np.zeros_like(y))]
    for frac in np.linspace(0, 1, 25)[:-1]:
        d = np.abs(th - frac * tot); d = np.minimum(d, tot - d)
        d = np.minimum(d, 200.0 / R0)      # keeps |D log psi| <= R0, avoids underflow
        out.append((f'peak at y={y[np.argmin(d)]:.2e}', -R0 * d))
        out.append((f'dip at y={y[np.argmin(d)]:.2e}', +R0 * d))
    return out, tot


if __name__ == '__main__':
    t0 = time.time()
    print('two equal bumps at distance 1/2, width b; nbar varies')
    for b in (1e-2, 1e-4, 1e-6, 1e-8, 1e-10, 1e-12):
        cs = np.array([0.0, 0.5]); W = np.array([b, b]); M = np.array([1.0, 1.0])
        nmin = 2 * np.log(b) + np.log(1e-7)
        eps = 0.06
        y = make_grid(cs, W, eps)
        lam0 = density(y, cs, W, M, 1e-12)
        R = Run(y, lam0, nmin, 3, 0.04, 2.0 * eps)
        best = {}
        for nb in np.arange(np.log(b) * 1.5 - 1, 1.1, max(1.0, -np.log(b) * 1.5 / 8)):
            jb = int(round((nb - nmin) / R.dn))
            for R0 in (1.0, 4.0):
                fam, tot = family(R, jb, R0)
                for nm, pl in fam:
                    for (delta, cd, key) in ((0.0, 0.0, 'P4 v=d=0'), (1.0, 2.0, 'T7b delta=1'), (0.1, 2.0, 'T7b delta=.1')):
                        res = backward(R, jb, pl, delta, cd, jmin=int(round((-nmin + 2 * np.log(b) - 5) / R.dn)) if False else 5)
                        i = res[:, 1].argmax() if key.startswith('P4') else res[:, 3].argmax()
                        val = res[i, 1] if key.startswith('P4') else res[i, 3]
                        kk = (key, R0)
                        if kk not in best or val > best[kk][0]:
                            best[kk] = (val, nm, round(R.n[jb], 2), round(res[i, 0], 2), res[i, 2] if key.startswith('P4') else res[i, 4])
        print(f'b={b:.0e} pts {y.size}  [{time.time() - t0:.0f}s]')
        for kk in sorted(best):
            v = best[kk]
            print(f'    {kk[0]:14s} R0={kk[1]:.0f}  max ratio {v[0]:8.3f}   psi: {v[1]:24s} nbar={v[2]:7.2f}  start n0={v[3]:7.2f} y={v[4]:.3e}')
        sys.stdout.flush()
