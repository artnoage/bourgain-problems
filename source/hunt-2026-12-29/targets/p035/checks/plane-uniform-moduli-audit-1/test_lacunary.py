"""
Does the constant of Proposition 4 / Theorem 7 grow with the NUMBER of well separated scales?   (numerical evidence only)

Asymptotically self-similar densities:  bumps at x_k = 0.3 (+-1)^k q^k, k = 0..K-1, of width 0.05|x_k|, and one bump at 0;
masses 1, 2^{-k} or 2^{k}; between the bumps the density is ~1e-22 times smaller than the density of the bumps ("gaps").
Everything near 0 is computed with relative precision, so K = 12 scales with ratio 1e-2 (24 decimal orders) are possible.

For a fixed end time nbar in the coarsest scale the ratios are recorded as functions of the starting time n_0, which
passes through all scales; bounded constants <=> the curves saturate.

usage: test_lacunary.py K q masses
"""
import sys, time
import numpy as np
from fd import *
from test_prop4 import prolong, arc

t0 = time.time()
K = int(sys.argv[1]); q = float(sys.argv[2]); which = sys.argv[3]
sg = -1.0 if len(sys.argv) > 4 and sys.argv[4] == 'alt' else 1.0
w = 0.05
eps = float(sys.argv[5]) if len(sys.argv) > 5 else 0.07
xk = np.array([0.3 * (sg ** k) * q ** k for k in range(K)])
c = np.append(xk, 0.0)
b = np.append(w * np.abs(xk), w * abs(xk[-1]))
if which == 'equal':
    M = np.ones(K + 1)
elif which == 'in':        # the mass increases inwards
    M = np.append(2.0 ** np.arange(K), 2.0 ** (K - 1))
else:                      # 'out': the inner clusters have the same mass as the next outer bump
    M = np.append(2.0 ** -np.arange(K), 2.0 ** -(K - 1))


def spacing(y):
    d = np.abs(y - c)
    core = 14.0
    dd = np.maximum(d - core * b, 0.0)
    return eps * min(0.05, np.min(np.sqrt(0.25 * dd ** 2 + b ** 2)))


def march(sign):
    out = []
    y = 0.0
    while True:
        y = y + sign * spacing(y)
        if abs(y) >= 0.5 - 1e-3:
            break
        out.append(y)
    return out


y = np.array(march(-1.0)[::-1] + [0.0] + march(1.0) + [0.5])
lam0 = np.zeros_like(y)
for ci, bi, Mi in zip(c, b, M):
    d = np.abs(y - ci)
    lam0 += Mi / (bi * np.sqrt(2 * np.pi)) * np.exp(-0.5 * np.minimum((d / bi) ** 2, 1400.0))
# a background proportional to the local density of a scale: 1e-16 M/|y| (gaps), smooth
bg = 1e-16 * M[-1] / np.sqrt(y ** 2 + b[-1] ** 2)
lam0 += bg
nmin = np.log(b.min() ** 1.5) - 36.0      # early enough: see check_gamma_neg.py
nmax = 2.0
dn = 0.05 if eps > 0.05 else 0.025
R = Run(y, lam0, nmin, nmax, dn, 2.0 * eps)
print(f'K={K} q={q} masses={which} sign={sg:+.0f}: pts {y.size}, n from {nmin:.1f} to {nmax}, max alpha {max(a.max() for a in R.al):.4f}, '
      f'min gamma {min((g[4] - g[5] / 2).min() for g in (R.geom(j) for j in range(5, len(R.n), 7))):.2e}  [{time.time() - t0:.0f}s]')
sys.stdout.flush()


def backward_all(jbar, psi_log, delta, mode, kill_a=None, Phi=None, every=20, nstop=None):
    """mode 'P4'  : v = d = 0,      ratio max_y A/(J+E)
       mode '7b'  : d = 2 v,        ratio max_y A/J
       mode '7a'  : d = kill_a*Phi, ratio max_y A/B,  A = int int w Phi J,  B = int w(nbar) psi"""
    yc = R.y0[R.idx[jbar]]
    lj = psi_log - psi_log.max()
    J = np.exp(lj); Jo = J.copy()
    B = J.copy(); Bo = B.copy()
    A = np.zeros_like(J); Ao = A.copy()
    E = np.zeros_like(J); Eo = E.copy()
    out = []
    for j in range(jbar - 1, 5, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            J, Jo, B, Bo = (np.exp(prolong(yc, np.log(f), yf)) for f in (J, Jo, B, Bo))
            A, Ao, E, Eo = (np.maximum(prolong(yc, f, yf), 0) for f in (A, Ao, E, Eo))
            yc = yf
        yy, l, a, k, e, p = R.geom(j)
        V = np.maximum(0.5 * (e + p), 0.0)
        al = R.al[j]
        first = (j == jbar - 1)
        Lam = R.Lam[j]
        if mode == 'P4':
            Jn = step_back(yy, Lam, 0 * V, 0 * V, J, Jo, dn, first)
            An = step_back(yy, Lam, 0 * V, al * Jn, A, Ao, dn, first)
            En = step_back(yy, Lam, 0 * V, e * Jn, E, Eo, dn, first)
            Eo, E = E, En
            rat = An / (Jn + En)
        elif mode == '7b':
            Jn = step_back(yy, Lam, delta * V, 0 * V, J, Jo, dn, first)
            An = step_back(yy, Lam, 2 * delta * V, al * Jn, A, Ao, dn, first)
            rat = An / Jn
        else:
            ph = Phi[j]
            Jn = step_back(yy, Lam, delta * V, 0 * V, J, Jo, dn, first)
            An = step_back(yy, Lam, kill_a * ph, ph * Jn, A, Ao, dn, first)
            Bn = step_back(yy, Lam, kill_a * ph, 0 * V, B, Bo, dn, first)
            Bo, B = B, Bn
            rat = An / Bn
        Jo, J = J, Jn
        Ao, A = A, An
        i = int(np.argmax(rat))
        out.append((R.n[j], rat[i], yy[i]))
        # all quantities are homogeneous of degree one in psi: rescale to avoid underflow
        sc = J.max()
        if sc < 1e-60:
            J /= sc; Jo /= sc; A /= sc; Ao /= sc; E /= sc; Eo /= sc; B /= sc; Bo /= sc
    return np.array(out)


def show(name, res, L=1.5 * np.log(1 / q)):
    """running maximum over n_0, sampled once per scale"""
    n = res[:, 0]; r = np.maximum.accumulate(res[:, 1])
    marks = np.arange(res[0, 0] - L, n.min(), -L)
    vals = [r[np.argmin(np.abs(n - mm))] for mm in marks]
    i = int(np.argmax(res[:, 1]))
    print(f'  {name:46s} max {res[i, 1]:8.3f} at n0={res[i, 0]:8.2f} y={res[i, 2]:+.2e} | running max per scale: ' + ' '.join(f'{v:.3f}' for v in vals))
    sys.stdout.flush()


def weights(jb, R0):
    yb = R.y0[R.idx[jb]]
    l = np.sqrt(R.Lam[jb])
    th, tot = arc(yb, l)
    out = [('psi=1', np.zeros_like(yb))]
    i0 = int(np.argmin(np.abs(yb)))
    for frac in (0.0, 0.25, 0.5, 0.75):
        d = np.abs(th - ((th[i0] + frac * tot) % tot)); d = np.minimum(d, tot - d); d = np.minimum(d, 150.0 / max(R0, 1e-9))
        out.append((f'peak(+{frac:.2f}) R0={R0:g}', -R0 * d))
        out.append((f'dip(+{frac:.2f}) R0={R0:g}', R0 * d))
    return out


def log_lipschitz_majorant(Mc):
    """phi_M on the space-time grid: smallest majorant of alpha with |log phi| Lipschitz (constant Mc) for |dy|/l + |dn|; alternating sweeps"""
    nt = len(R.n)
    Lg = [np.log(np.maximum(a, 1e-300)) for a in R.al]
    ths = [arc(R.y0[R.idx[j]], np.sqrt(R.Lam[j])) for j in range(nt)]

    def space(f, th, tot):
        f = f.copy()
        n = f.size
        for rep in range(2):
            for i in range(1, n):
                f[i] = max(f[i], f[i - 1] - Mc * (th[i] - th[i - 1]))
            f[0] = max(f[0], f[-1] - Mc * (tot - th[-1]))
            for i in range(n - 2, -1, -1):
                f[i] = max(f[i], f[i + 1] - Mc * (th[i + 1] - th[i]))
            f[-1] = max(f[-1], f[0] - Mc * (tot - th[-1]))
        return f
    from numba import njit

    @njit
    def space_nb(f, th, tot, Mc):
        f = f.copy()
        n = f.size
        for rep in range(2):
            for i in range(1, n):
                f[i] = max(f[i], f[i - 1] - Mc * (th[i] - th[i - 1]))
            f[0] = max(f[0], f[n - 1] - Mc * (tot - th[n - 1]))
            for i in range(n - 2, -1, -1):
                f[i] = max(f[i], f[i + 1] - Mc * (th[i + 1] - th[i]))
            f[n - 1] = max(f[n - 1], f[0] - Mc * (tot - th[n - 1]))
        return f
    for sweep in range(3):
        ch = 0.0
        for j in range(nt):
            if j > 0:
                prev = Lg[j - 1]
                if prev.size != Lg[j].size:
                    pos = np.searchsorted(R.idx[j - 1], R.idx[j]); prev = prev[pos]
                f = np.maximum(Lg[j], prev - Mc * dn)
            else:
                f = Lg[j]
            f = space_nb(f, ths[j][0], ths[j][1], Mc)
            ch = max(ch, np.max(f - Lg[j])); Lg[j] = f
        for j in range(nt - 2, -1, -1):
            nxt = Lg[j + 1]
            if nxt.size != Lg[j].size:
                nxt = np.interp(R.y0[R.idx[j]], R.y0[R.idx[j + 1]], nxt)
            f = np.maximum(Lg[j], nxt - Mc * dn)
            f = space_nb(f, ths[j][0], ths[j][1], Mc)
            ch = max(ch, np.max(f - Lg[j])); Lg[j] = f
        if ch < 1e-3:
            break
    return [np.exp(f) for f in Lg]


if __name__ == '__main__':
    best = {}
    for nb in (0.0, -3.0):
        jb = int(round((nb - nmin) / dn))
        fam = weights(jb, 3.0)
        for nm, pl in fam:
            for key, delta, mode in (('Prop. 4', 0.0, 'P4'), ('Thm 7(b) delta=0.3', 0.3, '7b'), ('Thm 7(b) delta=0.1', 0.1, '7b')):
                res = backward_all(jb, pl, delta, mode)
                m = res[:, 1].max()
                if key not in best or m > best[key][0]:
                    best[key] = (m, f'{key}, nbar={nb:g}, {nm}', res)
    for key in best:
        show(best[key][1], best[key][2])
    print(f'  [{time.time() - t0:.0f}s]')
    Mc = 8.0
    Phi = log_lipschitz_majorant(Mc)
    print(f'  phi_M with M={Mc}: max {max(p.max() for p in Phi):.3f}  [{time.time() - t0:.0f}s]')
    for kap in (0.003, 0.01, 0.03, 0.1):
        bst = None
        for nb in (0.0, -3.0):
            jb = int(round((nb - nmin) / dn))
            for nm, pl in weights(jb, 3.0):
                res = backward_all(jb, pl, 0.3, '7a', kill_a=kap, Phi=Phi)
                if bst is None or res[:, 1].max() > bst[0]:
                    bst = (res[:, 1].max(), f'Thm 7(a) delta=.3 kill={kap:g}*phi, nbar={nb:g}, {nm}', res)
        show(bst[1], bst[2])
    print(f'  [{time.time() - t0:.0f}s]')
