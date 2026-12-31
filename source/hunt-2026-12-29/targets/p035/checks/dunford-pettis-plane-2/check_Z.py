"""Illustration (no proof): where do the small negative values of the discretized Z_J in multiscale_fine.py come from?
Z_J = (1/2) Z + b Phi''(g_J)[Dg_J, Dg_J] is >= 0 (Lemma G6).  Here it is computed (1) by differences of Q_J as in multiscale_fine.py,
(2) by the exact formula for Phi'' from (G.9), at the places where (1) is smallest."""
import sys
import numpy as np
import mpmath as mp
from scipy.interpolate import CubicSpline
from phi_lib import r0_, r1_, r0p, r1p, r0pp, r1pp, zz, f as fden, F as Fdis

om, a1, a2, b = 1.0, 0.95, 0.95, 1 / 6
per1 = 4 * np.pi / om
per = int(sys.argv[1]) * per1
dx = float(sys.argv[2])
h = 0.01
x = np.arange(-9, 9 + dx / 2, dx)
m = len(x)
_c = mp.mpc(0, om)


def psi_fun(t):
    return complex(mp.power(2, _c) * mp.gamma((1 + _c) / 2) / mp.sqrt(mp.pi) * mp.hyp1f1(-_c / 2, 0.5, -mp.mpf(float(t)) ** 2 / 4))


def dpsi_fun(t):
    t = mp.mpf(float(t))
    return complex(mp.power(2, _c) * mp.gamma((1 + _c) / 2) / mp.sqrt(mp.pi) * (-_c / 2) / 0.5 * mp.hyp1f1(1 - _c / 2, 1.5, -t ** 2 / 4) * (-t / 2))


psi = np.array([psi_fun(t) for t in x]); dpsi = np.array([dpsi_fun(t) for t in x])


def smooth(t):
    t = np.clip(t, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0); c = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + c)


def chi(nn):
    return smooth(nn / (per / 2)) * (1 - smooth((nn - per) / (per / 2)))


tn = np.arange(-25, 1.5 * per + 25, 0.05)
rh = np.arange(-18, np.log(26.0), 0.005)
rr = np.exp(rh)
e1 = np.exp(-(x[:, None] - rr[None, :]) ** 2 / 4); e2 = np.exp(-(x[:, None] + rr[None, :]) ** 2 / 4)
KK = (e1 + e2) / np.sqrt(4 * np.pi) * rr[None, :] * 0.005
DK = (-(x[:, None] - rr[None, :]) / 2 * e1 - (x[:, None] + rr[None, :]) / 2 * e2) / np.sqrt(4 * np.pi) * rr[None, :] * 0.005
G2 = np.empty((len(tn), m)); H2 = np.empty((len(tn), m))
for i0 in range(0, len(tn), 200):
    tt_ = tn[i0:i0 + 200]
    ch = chi(2 * rh[:, None] + tt_[None, :])
    G2[i0:i0 + 200] = (KK @ ch).T * a2; H2[i0:i0 + 200] = (DK @ ch).T * a2
SP, SPd = CubicSpline(tn, G2, axis=0), CubicSpline(tn, H2, axis=0)


def g2(rel, d=False):
    if rel <= tn[0] or rel >= tn[-1]:
        return np.zeros(m)
    return (SPd if d else SP)(rel)


def g1(n, d=False):
    return a1 * (np.exp(1j * om * n / 2) * (dpsi if d else psi)).real


WX, WW = np.polynomial.legendre.leggauss(300)


def Mfun(q):
    lo, hi = max(1.0, q), 2.0
    u = (lo + hi) / 2 + (hi - lo) / 2 * WX
    return lo + ((1 - Fdis(u) * Fdis(u / max(q, 1e-12))) * WW).sum() * (hi - lo) / 2


qg = np.linspace(0, 1, 2001)
Mt = np.array([Mfun(q) for q in qg])


def ups(r1, r2):
    mx = np.maximum(r1, r2); mn = np.minimum(r1, r2)
    return np.where(mx > 0, mx * np.interp(mn / np.maximum(mx, 1e-300), qg, Mt), 0.0)


tm = 1 / 16


def QJ(n):
    k0 = int(np.floor((n + 25) / per))
    q = np.zeros(m)
    for k in range(k0 - 6, k0 + 7):
        q += g2(n - k * per) ** 2
    gg2 = g2(n)
    return 0.25 * q / a2 + b * (tm ** 2 * np.interp(np.abs(gg2) / tm, zz, r0_) + ups(g1(n) ** 2, tm ** 2 * np.interp(np.abs(gg2) / tm, zz, r1_)))


def D1(v):
    w = np.zeros_like(v); w[2:-2] = (v[:-4] - 8 * v[1:-3] + 8 * v[3:-1] - v[4:]) / (12 * dx); return w


def D2(v):
    w = np.zeros_like(v); w[2:-2] = (-v[:-4] + 16 * v[1:-3] - 30 * v[2:-2] + 16 * v[3:-1] - v[4:]) / (12 * dx ** 2); return w


wq = 1.5 + WX / 2; ww = WW / 2


def exact(n, i):
    """half of Z of the old register + b Phi''[Dg,Dg], exact formulas"""
    k0 = int(np.floor((n + 25) / per))
    z = sum(g2(n - k * per, True)[i] ** 2 for k in range(k0 - 6, k0 + 7)) * 2 * 0.25 / a2
    z1, z2, v1, v2 = g1(n)[i], g2(n)[i], g1(n, True)[i], g2(n, True)[i]
    q = abs(z2) / tm
    r1, r2 = z1 ** 2, tm ** 2 * np.interp(q, zz, r1_)
    d2, dd2, dd0 = tm * np.sign(z2) * np.interp(q, zz, r1p), np.interp(q, zz, r1pp), np.interp(q, zz, r0pp)
    fw = fden(wq) * ww
    if r2 == 0:
        ph = dd0 * v2 ** 2 + (wq * fw).sum() * 2 * v1 ** 2
    else:
        U1 = (wq * fw * Fdis(r1 * wq / r2)).sum(); U2 = (wq * fw * Fdis(r2 * wq / max(r1, 1e-300))).sum()
        U11 = (wq ** 2 * fw * fden(r1 * wq / r2)).sum() / r2; U22 = (wq ** 2 * fw * fden(r2 * wq / max(r1, 1e-300))).sum() / max(r1, 1e-300)
        U12 = -(wq ** 2 * fw * fden(r1 * wq / r2)).sum() * r1 / r2 ** 2
        ph = dd0 * v2 ** 2 + U1 * 2 * v1 ** 2 + U2 * dd2 * v2 ** 2 + U11 * 4 * r1 * v1 ** 2 + 2 * U12 * 2 * z1 * d2 * v1 * v2 + U22 * d2 ** 2 * v2 ** 2
    return z + b * ph, z1, r1, r2, v1, v2


inn = np.where(np.abs(x) <= 6)[0]
res = []
for n in np.arange(0, 1.5 * per, h * 3):
    Z = D2(QJ(n)) + x / 2 * D1(QJ(n)) - (QJ(n + h) - QJ(n - h)) / (2 * h)
    i = inn[np.argmin(Z[inn])]
    res.append((Z[i], n, i))
res.sort()
print(f"mult={sys.argv[1]} dx={dx}: smallest values of Z_J by differences for 0<n<{1.5 * per:.0f}, and the exact value at the same place")
last = []
for Zd, n, i in res:
    if any(abs(n - n0) < 1 for n0 in last):
        continue
    last.append(n)
    ex, z1, r1, r2, v1, v2 = exact(n, i)
    print(f"  n={n:8.2f} x={x[i]:6.2f}  differences {Zd:10.3e}  exact {ex:10.3e}   g1={z1:9.2e} r1={r1:8.1e} r2={r2:8.1e}  Dg1={v1:9.2e}")
    if len(last) == 6:
        break
# exact values on a sample of all places
mn = min(exact(n, i)[0] for n in np.arange(0, 1.5 * per, 1.5) for i in inn[::4])
print("minimum of the exact formula on a sample of places:", mn)
