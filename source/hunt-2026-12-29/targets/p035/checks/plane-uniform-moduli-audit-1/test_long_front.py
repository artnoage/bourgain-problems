"""
One stationary front between two poles, which lives for a very long time T (numerical evidence only; exact limits are known).
Two bumps of mass 1/2 at -1/4 and 1/4, constant background B = 1e-16 ... 1e-96; the fronts at 0 and 1/2 live from n = -3.9 + (1/2) log B to n = -3.4.
On the stationary front gamma = 0, so e = p/2, and with respect to the invariant measure dy:  <alpha> = 1, <p> = 2/3, <e> = 1/3, <V> = 1/2.
Hence the ratio of Proposition 4 with psi = 1 tends to 3 as T -> infinity, and the ratio of Theorem 7(b) to about 2/delta_0 for small delta_0.

usage: test_long_front.py log10B [eps [width of the bumps]]
"""
import sys, time
import numpy as np
from fd import *
from test_prop4 import prolong, arc

t0 = time.time()
lB = float(sys.argv[1]); eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
B = 10.0 ** lB
b0 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-4
cs = np.array([0.25, -0.25])
core = np.sqrt(-2 * np.log(B)) + 4.0


def spacing(y):
    d = np.abs(y - cs)
    dd = np.maximum(d - core * b0, 0.0)
    return eps * min(0.05, np.min(np.sqrt(0.25 * dd ** 2 + b0 ** 2)))


def march(sign):
    out = []; y = 0.0
    while True:
        y = y + sign * spacing(y)
        if abs(y) >= 0.5 - 1e-3:
            break
        out.append(y)
    return out


y = np.array(march(-1.0)[::-1] + [0.0] + march(1.0) + [0.5])
lam0 = B * np.ones_like(y)
for ci in cs:
    d = np.abs(y - ci)
    lam0 += 0.5 / (b0 * np.sqrt(2 * np.pi)) * np.exp(-0.5 * np.minimum((d / b0) ** 2, 1400.0))
nmin = np.log(b0 ** 2) + 0.5 * np.log(B) - 12.0
nmax = 2.0
dn = 0.05 if eps > 0.03 else 0.025
R = Run(y, lam0, nmin, nmax, dn, 2.0 * eps)
gm = min((g[4] - g[5] / 2).min() for g in (R.geom(j) for j in range(5, len(R.n), 7)))
print(f'log10 B={lB:g} eps={eps}: pts {y.size}, n from {nmin:.1f} to {nmax}, max alpha {max(a.max() for a in R.al):.4f}, min gamma {gm:.2e}  [{time.time() - t0:.0f}s]')
nform = -3.87 + 0.5 * np.log(B)
nm = -3.4
# averages with respect to dy in the middle of the front phase
j = int(round((0.5 * (nform + nm) - nmin) / dn))
yy, l, a, k, e, p = R.geom(j)
h = np.diff(np.append(yy, yy[0] + 1)); vol = 0.5 * (h + np.roll(h, 1))
print(f'  front from n={nform:.1f} to {nm}: T={nm - nform:.1f}; averages dy at n={R.n[j]:.1f}: alpha {np.sum(vol * R.al[j]):.4f} (exact 1), e {np.sum(vol * e):.4f} (1/3), p {np.sum(vol * p):.4f} (2/3)')
sys.stdout.flush()


def backward(jbar, lj, modes):
    """modes: list of (name, delta or None); all with the same psi"""
    yc = R.y0[R.idx[jbar]]
    st = {}
    lj = lj - lj.max()
    for nm_, dl in modes:
        J = np.exp(lj); st[nm_] = [J, J.copy(), 0 * J, 0 * J, 0 * J, 0 * J]
    best = {nm_: (0, 0, 0) for nm_, _ in modes}
    for j in range(jbar - 1, 5, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            for nm_ in st:
                s = st[nm_]
                st[nm_] = [np.exp(prolong(yc, np.log(np.maximum(f, 1e-300)), yf)) for f in s[:2]] + [np.maximum(prolong(yc, f, yf), 0) for f in s[2:]]
            yc = yf
        yy, l, a, k, e, p = R.geom(j)
        V = np.maximum(0.5 * (e + p), 0.0); al = R.al[j]; Lam = R.Lam[j]
        first = (j == jbar - 1)
        for nm_, dl in modes:
            J, Jo, A, Ao, E, Eo = st[nm_]
            if dl is None:
                Jn = step_back(yy, Lam, 0 * V, 0 * V, J, Jo, dn, first)
                An = step_back(yy, Lam, 0 * V, al * Jn, A, Ao, dn, first)
                En = step_back(yy, Lam, 0 * V, e * Jn, E, Eo, dn, first)
                rat = np.where(Jn + En > 1e-250, An / np.maximum(Jn + En, 1e-300), 0.0)
            else:
                Jn = step_back(yy, Lam, dl * V, 0 * V, J, Jo, dn, first)
                An = step_back(yy, Lam, 2 * dl * V, al * Jn, A, Ao, dn, first)
                En = E
                rat = np.where(Jn > 1e-250, An / np.maximum(Jn, 1e-300), 0.0)      # places where psi underflows are left out
            i = int(np.nanargmax(rat))
            if rat[i] > best[nm_][0]:
                best[nm_] = (rat[i], R.n[j], yy[i])
            sc = max(Jn.max(), 1e-300)
            f = 1.0 / sc if sc < 1e-60 or sc > 1e60 else 1.0
            st[nm_] = [Jn * f, J * f, An * f, A * f, En * f, E * f]
    return best


def slope(jb, R0, centre):
    """log psi = R0 * (arc length distance from the point `centre`), smoothed; R0 may be negative"""
    yb = R.y0[R.idx[jb]]; l = np.sqrt(R.Lam[jb]); th, tot = arc(yb, l)
    i0 = int(np.argmin(np.abs(yb - centre)))
    d = np.abs(th - th[i0]); d = np.minimum(d, tot - d)
    d = np.sqrt(d ** 2 + 0.16)
    # smooth also at the far end
    m = d.max()
    d = m - np.sqrt((m - d) ** 2 + 0.16)
    return R0 * d


modes = [('P4', None), ('7b .3', 0.3), ('7b .1', 0.1)]
s3 = np.sqrt(3.0)
tot = {}
for nb in (nm - 0.5, 0.5 * (nform + nm)):
    jb = int(round((nb - nmin) / dn))
    for cen in (0.0, 0.25):
        for R0 in (0.0, 0.1, 0.2, 0.5 / s3, 0.4, 1 / s3, 0.8, 1.0, 1.5, 3.0):
            for sg in ((1,) if R0 == 0 else (1, -1)):
                if R0 == 0 and cen == 0.25:
                    continue
                r = backward(jb, slope(jb, sg * R0, cen), modes)
                for m_ in r:
                    key = (m_, round(R0, 3))
                    if r[m_][0] > tot.get(key, (0,))[0]:
                        tot[key] = (r[m_][0], nb, r[m_][1], r[m_][2], sg, cen)
for m_, _ in modes:
    ks = sorted(k_[1] for k_ in tot if k_[0] == m_)
    print(f'  {m_:6s} ' + ' '.join(f'R0={k_:.2f}:{tot[(m_, k_)][0]:.3f}' for k_ in ks))
    w = max(ks, key=lambda q: tot[(m_, q)][0]); t = tot[(m_, w)]
    print(f'         largest: {t[0]:.3f} at R0={w:.2f} sign={t[4]:+d} centre={t[5]}, nbar={t[1]:.1f}, n0={t[2]:.1f}, y={t[3]:+.4f}')
print(f'  [{time.time() - t0:.0f}s]')
