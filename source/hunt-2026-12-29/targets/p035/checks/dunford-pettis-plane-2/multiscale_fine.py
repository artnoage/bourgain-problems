"""Illustration (no proof): the law (G.13) for s=1 and uniform density (lambda=1, c=1, alpha=1, a=k=0), in the variables x=y/sqrt(s), n=log s, under the condition i_1=l.
Label 1, value l (probability -> 0): slope f'(y) = a1 cos(om log|y|)          -> g1(x,n) = a1 Re e^{i om n/2} E|x-sqrt2 xi|^{i om}: active at ALL scales.
Label 2, values i=1..M, probability p each (else 0): slope a2 chi((log|y|-c_i)/w), sum_i chi <= 1, slowly varying in log|y|, consecutive windows of scales.
(G.1) holds with eta_1 -> 0 and eta_2 = p a2, so etabar^2 = p a2.   Phat_J = g1 + g2,  F = eta(u) Psi(Phat_J) + (kappa/2) u (Q_J + barQ_J).
The windows are translates of each other by a multiple of the period of g1, so ONE equation is solved, and
E[|u| | i_1=l](x,n_0) = p * sum_j |u(x, n_0 + j*per)|  (sum over the windows above n_0).   Printed: this divided by etabar^2, for the clock of Q and for the clock of Q_J.
Equation (conservative form of (9.3)):  d_tau V = (u-F)_xx - (x/2) V_x,  V = u+F,  tau = -n."""
import sys
import numpy as np
from phi_lib import r0_, r1_, zz

import mpmath as mp
from scipy.interpolate import CubicSpline
om = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
per1 = 4 * np.pi / om                       # period of g1 in n
mult = int(sys.argv[1]) if len(sys.argv) > 1 else 4
per = mult * per1                           # distance of the windows in n
nw = int(sys.argv[2]) if len(sys.argv) > 2 else 8      # number of windows followed after the active one
A = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
kappa = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
K1 = float(sys.argv[5]) if len(sys.argv) > 5 else 20.0
a1, a2, NN = 0.95, 0.95, 24.0
A1 = K1 * A
import os
X, dx = 9.0, float(os.environ.get('DX', '0.1'))
x = np.arange(-X, X + dx / 2, dx)
m = len(x)
gh, gw = np.polynomial.hermite_e.hermegauss(120)
gw = gw / gw.sum()
# E|x-sqrt2 xi|^{i om} = 2^{i om} Gamma((1+i om)/2)/sqrt(pi) 1F1(-i om/2; 1/2; -x^2/4)
_c = mp.mpc(0, om)
psi = np.array([complex(mp.power(2, _c) * mp.gamma((1 + _c) / 2) / mp.sqrt(mp.pi) * mp.hyp1f1(-_c / 2, 0.5, -mp.mpf(float(t)) ** 2 / 4)) for t in x])


def smooth(t):
    t = np.clip(t, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0); b = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + b)


# chi: partition of unity in n = 2 log|y|: chi_i = step up over [0, per/2], equal to 1 - next one ...
def chi(nn):                                 # nn = 2 log|y| - (start of the window); support (0, 1.5 per), sum over translates by per = 1
    up = smooth(nn / (per / 2)); down = 1 - smooth((nn - per) / (per / 2))
    return up * down


# table of g2(x, n - start): int [p(x-r)+p(x+r)] chi(2 log r + t) dr with r = e^rho (trapezoidal rule, smooth integrand), p = density of N(0,2)
tn = np.arange(-25, 1.5 * per + 25, 0.05)
rh = np.arange(-18, np.log(26.0), 0.005)
rr = np.exp(rh)
KK = (np.exp(-(x[:, None] - rr[None, :]) ** 2 / 4) + np.exp(-(x[:, None] + rr[None, :]) ** 2 / 4)) / np.sqrt(4 * np.pi) * rr[None, :] * 0.005
G2 = np.empty((len(tn), m))
for i0 in range(0, len(tn), 200):
    tt_ = tn[i0:i0 + 200]
    G2[i0:i0 + 200] = (KK @ chi(2 * rh[:, None] + tt_[None, :])).T * a2


SP = CubicSpline(tn, G2, axis=0)


def g2(rel):
    if rel <= tn[0] or rel >= tn[-1]:
        return np.zeros(m)
    return SP(rel)


def g1(n):
    return a1 * (np.exp(1j * om * n / 2) * psi).real


# rho functions with t_m: t_1 -> 0 : rho_1^0 = 0, rho_1^1 = z^2 (limit);  t_2 = 1/16
def rho(tab, z, tm):
    q = np.abs(z) / tm
    return tm ** 2 * np.interp(q, zz, tab)


# E max(s1 r1, s2 r2) by quadrature (homogeneous: r1*M(r2/r1))
from phi_lib import f as fden, F as Fdis
WX, WW = np.polynomial.legendre.leggauss(300)


def Mfun(q):                                 # E max(s1, q s2), q<=1
    lo, hi = max(1.0, q), 2.0
    u = (lo + hi) / 2 + (hi - lo) / 2 * WX
    cdf = Fdis(u) * Fdis(u / max(q, 1e-12))
    return lo + ((1 - cdf) * WW).sum() * (hi - lo) / 2


qg = np.linspace(0, 1, 2001)
Mt = np.array([Mfun(q) for q in qg])


def ups(r1, r2):
    mx = np.maximum(r1, r2); mn = np.minimum(r1, r2)
    return np.where(mx > 0, mx * np.interp(mn / np.maximum(mx, 1e-300), qg, Mt), 0.0)


b = 1 / 6


def D1(v):
    w = np.empty_like(v)
    w[..., 2:-2] = (v[..., :-4] - 8 * v[..., 1:-3] + 8 * v[..., 3:-1] - v[..., 4:]) / (12 * dx)
    for i in (0, 1):
        w[..., i] = (-3 * v[..., i] + 4 * v[..., i + 1] - v[..., i + 2]) / (2 * dx)
        w[..., -1 - i] = (3 * v[..., -1 - i] - 4 * v[..., -2 - i] + v[..., -3 - i]) / (2 * dx)
    return w


def D2(v):
    w = np.zeros_like(v)
    w[..., 2:-2] = (-v[..., :-4] + 16 * v[..., 1:-3] - 30 * v[..., 2:-2] + 16 * v[..., 3:-1] - v[..., 4:]) / (12 * dx ** 2)
    w[..., 1] = (v[..., 0] - 2 * v[..., 1] + v[..., 2]) / dx ** 2
    w[..., -2] = (v[..., -1] - 2 * v[..., -2] + v[..., -3]) / dx ** 2
    return w                                  # second derivative 0 at the two end points (outflow)


def regs(n, start):
    """old register Q (all windows) and new register Q_J at the time n;  the active window of J begins at `start`"""
    k0 = int(np.floor((n - start + 25) / per))
    q = np.zeros(m)
    for k in range(k0 - 6, k0 + 7):
        g = g2(n - start - k * per)
        q += g ** 2
    Q = 0.5 * q / a2                         # (1/2) beta_2 p |g2_i|^2, beta_2 p = 1/a2;  weight of label 1 -> 0
    gg1, gg2 = g1(n), g2(n - start)
    ph = rho(r0_, gg2, 1 / 16) + ups(gg1 ** 2, rho(r1_, gg2, 1 / 16))
    return Q, 0.5 * Q + b * ph


# range of n: the active window of J is [0, 1.5 per]; start above it, end nw*per below
ntop, nbot = 1.5 * per + 12, -nw * per
dt = float(os.environ.get('DT', '0.0025'))
every = int(os.environ.get('EVERY', '4'))
nst = int(round((ntop - nbot) / dt)); nst += (-nst) % every
# registers forward in n: B = barQ - Q solves d_n B|_x = B_xx + (x/2) B_x - N B + Z, Z = R[Q] = Q_xx + (x/2)Q_x - Q_n (computed by differences)
ns = nbot + dt * every * np.arange(nst // every + 1)
Qs = np.empty((len(ns), 2, m))
for i, n in enumerate(ns):
    Qs[i] = regs(n, 0.0)
h = dt * every
Zs = D2(Qs) + (x / 2) * D1(Qs) - np.gradient(Qs, h, axis=0)
Bs = np.empty_like(Qs); Bs[0] = Zs[0] / NN
B = Bs[0].copy()
sub = int(os.environ.get('SUB', '4'))
for i in range(len(ns) - 1):
    for j in range(sub):
        Z = Zs[i] + (Zs[i + 1] - Zs[i]) * (j + .5) / sub
        k1 = D2(B) + (x / 2) * D1(B) - NN * B + Z
        Bm = B + h / sub / 2 * k1
        k1 = D2(Bm) + (x / 2) * D1(Bm) - NN * Bm + Z
        B = B + h / sub * k1
        B[:, [0, 1, -2, -1]] = Z[:, [0, 1, -2, -1]] / NN
    Bs[i + 1] = B
Del = 0.5 * (Zs + NN * Bs)
Reg = Qs + Bs / 2                            # (Q + barQ)/2
inner = np.abs(x) <= 1
print(f"om={om} a1={a1} a2={a2} A={A} kappa={kappa} K1={K1}; windows of length 1.5*{per:.1f} at distance {per:.1f} scales; {nw} windows below the active one")
print("dx =", dx, "dt =", dt, "; min Z old, Z new, B old, B new, |x|<=6:", Zs[:, 0][:, np.abs(x) <= 6].min(), Zs[:, 1][:, np.abs(x) <= 6].min(), Bs[:, 0][:, np.abs(x) <= 6].min(), Bs[:, 1][:, np.abs(x) <= 6].min(), " max Q:", Qs[:, 0].max(), Qs[:, 1].max())
low = ns < -10
print(f"mean of the clock over |x|<=1 below the active window: old {Del[low][:, 0][:, inner].mean():.4f}, new {Del[low][:, 1][:, inner].mean():.4f}")


# Psi: |Psi|<=2A, Psi=p on [-A,A]; eta
def Psi(p):
    q = np.abs(p) / A
    # Psi' = 1-smooth((q-1)/2) on q in (1,3): integral over (1,3) is 1 -> Psi(inf) = 2A
    return np.sign(p) * A * np.interp(q, PQ, PV)


PQ = np.linspace(0, 4, 40001)
pd = 1 - smooth((PQ - 1) / 2)
PV = np.concatenate([[0], np.cumsum((pd[1:] + pd[:-1]) / 2) * (PQ[1] - PQ[0])])


def eta(u):
    return 1 - smooth(2 * np.abs(u) / A1 - 1)


def inv(V, P, R_, u):
    for _ in range(4):
        u = (V - eta(u) * P) / (1 + R_)
    return u


def state(n):
    i = (n - nbot) / h; j = min(int(i), len(ns) - 2); th = i - j
    P = Psi(g1(n) + g2(n))
    return P, kappa * ((1 - th) * Reg[j] + th * Reg[j + 1])


n = ntop
P, R_ = state(n)
u = np.zeros((2, m))
V = u + eta(u) * P + u * R_
rec_n, rec_u = [], []
umax = np.zeros(2)
for it in range(nst):
    P0, R0 = state(n)
    u = inv(V, P0, R0, u)
    if it % int(round(0.1 / dt)) == 0:
        rec_n.append(n); rec_u.append(np.abs(u[:, inner]).max(1)); umax = np.maximum(umax, np.abs(u[:, inner]).max(1))
    F = V - u
    k = D2(u - F) - (x / 2) * D1(V)
    Vm = V + dt / 2 * k
    Pm, Rm = state(n - dt / 2)
    um = inv(Vm, Pm, Rm, u)
    V = V + dt * (D2(um - (Vm - um)) - (x / 2) * D1(Vm))
    n -= dt
rec_n = np.array(rec_n); rec_u = np.array(rec_u)
print("max |u| (|x|<=1), old and new:", umax, "; A_1/2 =", A1 / 2)
print("  windows used   scales   E[|u| | l]/etabar^2: old clock   clock of Q_J     |u| after that many windows (old, new)")
# one full mean over the last period for the value at the place n_0: use max over one period of g1
for k in range(1, nw + 1):
    tot = np.zeros(2)
    lo = -(k) * per                          # n_0 relative to the top active window
    val = []
    for off in np.linspace(0, per1, 9)[:-1]:
        s_ = np.zeros(2)
        for j in range(0, k + 1):
            nn = lo + off + j * per
            if nn > ntop:
                continue
            s_ += np.array([np.interp(-nn, -rec_n, rec_u[:, c]) for c in (0, 1)])
        val.append(s_)
    tot = np.max(val, axis=0) / a2
    print(f"   {k + 1:6d}      {(k + 1) * per:7.0f}        {tot[0]:10.3f}          {tot[1]:10.3f}          {np.interp(-lo, -rec_n, rec_u[:, 0]):.2e}  {np.interp(-lo, -rec_n, rec_u[:, 1]):.2e}")
