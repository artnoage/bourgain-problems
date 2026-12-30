"""Radial test of Theorem A, N = 8, final-data problem with the decomposition of Section 6:
   eta = zeta + varpi + w,  zeta = U_0 g + zeta_r,  varpi = varpi_c - P_0 U_0 g.
   hat g = eps c0 |xi|^s exp(-a|xi|^2), ||g||_{L2} = eps.
   d/dtau zeta_r  = A_0 zeta_r + i|zeta|^2 zeta                       (value at tau_1 from z_r)
   d/dtau varpi_c = A varpi_c + chi(tau) P_c[ i V U_0 g ],            varpi_c(tau_1) = 0
   d/dtau w       = A w + chi(tau) S,  S = S_1 + S_2 + S_3 of (6.2),  w(tau_1) = 0
   chi smooth, = 1 for tau <= tau_1 - L.  For tau <= tau_1 - L eta solves (1.3) exactly.
   Several values of eps are computed at once (varpi is linear in eps)."""
import sys, time, json
import numpy as np
from math import gamma, pi
from radial import *

cfg = dict(R=400., n=2200, tau1=40., L=12., h=0.01, s=7.2, a=2.0, eps=[0.3, 0.15, 0.075], Rz=30., nz=1200, out='runs/C.npz')
for arg in sys.argv[1:]:
    k, v = arg.split('=', 1); cfg[k] = json.loads(v) if k != 'out' else v
R, n, tau1, L, h, s, a, EPS = (cfg[k] for k in ('R', 'n', 'tau1', 'L', 'h', 's', 'a', 'eps'))
EPS = np.array(EPS, float); m = len(EPS)
times = sorted(set([0., .5] + [float(i) for i in range(1, int(tau1) + 1)]))
I = pi * gamma(s + 1) / (2 * a) ** (s + 1)
c0 = np.sqrt((2 * pi) ** 2 / I) * np.exp(0.7j)
gh = lambda k: c0 * k ** s * np.exp(-a * k ** 2)            # eps = 1
t0 = time.time()

def ap(T, a):                                                # real symmetric matrix times complex block
    x = T @ np.concatenate([a.real, a.imag], axis=1); q = a.shape[1]
    return x[:, :q] + 1j * x[:, q:]

# ---------- z_r on [-1,0] :  d/dt z_r = i Lap z_r + i |z|^2 z,  z = e^{it Lap} z* + z_r,  z_r(0) = 0
Gz = Radial(cfg['Rz'], cfg['nz'])
azst = Gz.hat(Gz.to_c(np.exp(1j) / (4j * pi) * np.exp(1j * Gz.r ** 2 / 4) * gh(Gz.r / 2)))
def rk(E, Em, E1, hh, y, rhs, t):
    K = []
    for i in range(12):
        x = y
        for j in range(i):
            if A8[i, j] != 0: x = x + hh * A8[i, j] * K[j]
        K.append(Em[i] * rhs(E[i] * x, t + C8[i] * hh))
    for i in range(12):
        if B8[i] != 0: y = y + hh * B8[i] * K[i]
    return E1 * y
def props(Lop, hh):
    E = [np.exp(c * hh * Lop)[:, None] for c in C8]
    return E, [np.conj(e) for e in E], np.exp(hh * Lop)[:, None]
Lz = -1j * Gz.k ** 2
def rhs_z(y, t):
    zz = ap(Gz.T, y + (azst * np.exp(t * Lz))[:, None] * EPS[None, :])
    return ap(Gz.T, 1j * np.abs(zz / Gz.sq[:, None]) ** 2 * zz)
y = np.zeros((Gz.n, m), complex); tp = 0.0; zr = {}
for tau in sorted(times, reverse=True):
    tg = -1 / (1 + tau); q = max(1, int(np.ceil((tp - tg) / 0.0025))); hh = (tg - tp) / q; P = props(Lz, hh)
    for i in range(q): y = rk(*P, hh, y, rhs_z, tp + i * hh)
    zr[tau] = y.copy(); tp = tg
print('z_r done', round(time.time() - t0, 1), '||z_r(-1)||', np.linalg.norm(y, axis=0), 'tail k', np.abs(y[-5:]).max(), flush=True)

G = Radial(R, n); S = Soliton(G); print(polish(G, S), 'K', G.K, flush=True)
sq = G.sq[:, None]; Q = S.Q[:, None]; Q2 = Q ** 2; nc = S.nc.T; Minv = np.linalg.inv(S.M)
def P0(c): return nc @ (Minv @ np.imag(np.conj(nc).T @ c)) if False else nc @ (Minv @ np.imag((c.T @ np.conj(nc)).T))
def zeta_from(az_, tau):
    lam = 1 / (1 + tau); x = lam * G.r; v = np.zeros((G.n, az_.shape[1]), complex); ins = x < Gz.R
    v[ins] = j0(np.outer(x[ins], Gz.k)) @ (az_ * Gz.phin[:, None])
    return sq * (np.exp(-1j - 1j * tau) * lam * v * np.exp(1j * lam * G.r ** 2 / 4)[:, None])
Lop = -1j * (G.k ** 2 + 1); u0 = G.coef_from_ft(gh)
def step01(x):                                               # smooth: 1 for x <= 0, 0 for x >= 1
    if x <= 0: return 1.0
    if x >= 1: return 0.0
    f = lambda t: np.exp(-1 / t)
    return f(1 - x) / (f(x) + f(1 - x))
chi = lambda tau: step01((tau - (tau1 - L)) / L)
V = lambda e: Q2 * (2 * e + np.conj(e))
def rhs(y, tau):
    c = ap(G.T, np.concatenate([(u0 * np.exp(tau * Lop))[:, None], y], axis=1)) / sq        # physical values
    ug = c[:, :1]; vc = c[:, 1:2]; zr_ = c[:, 2:2 + m]; w = c[:, 2 + m:]
    x = chi(tau); vp = vc - P0(sq * ug) / sq
    z = ug * EPS + zr_; d = vp * EPS + w; e = z + d
    F1 = 1j * V(ug); F1 = F1 - P0(sq * F1) / sq
    S1 = 1j * V(zr_); S2 = 1j * Q * (2 * np.abs(e) ** 2 + e ** 2)
    S3 = 1j * (2 * np.abs(z) ** 2 * d + z ** 2 * np.conj(d) + 2 * z * np.abs(d) ** 2 + np.conj(z) * d ** 2 + np.abs(d) ** 2 * d)
    out = np.concatenate([1j * V(vc) + x * F1, 1j * np.abs(z) ** 2 * z, 1j * V(w) + x * (S1 + S2 + S3)], axis=1)
    return ap(G.T, sq * out)
y = np.zeros((n, 1 + 2 * m), complex)
y[:, 1:1 + m] = ap(G.T, zeta_from(zr[tau1], tau1))
snap = {tau1: ap(G.T, y)}; tp = tau1
for tau in sorted(times, reverse=True)[1:]:
    q = int(np.ceil((tp - tau) / h - 1e-9)); hh = (tau - tp) / q; P = props(Lop, hh)
    for i in range(q): y = rk(*P, hh, y, rhs, tp + i * hh)
    snap[tau] = ap(G.T, y); tp = tau
    if abs(tau - round(tau / 5) * 5) < 1e-9 or tau < 5:
        zc = zeta_from(zr[tau], tau)
        print('tau', tau, 'time', round(time.time() - t0, 1), '|varpi_c|', np.linalg.norm(snap[tau][:, 0]), '|w|', np.linalg.norm(snap[tau][:, 1 + m:], axis=0),
              'zeta_r: ode against (5.3)', np.linalg.norm(zc - snap[tau][:, 1:1 + m]), 'edge', np.abs(snap[tau][-3:] / sq[-3:]).max(), flush=True)
ts = np.array(times); D = np.array([snap[t] for t in times])
U0 = np.array([G.T @ (u0 * np.exp(t * Lop)) for t in times])
P0u = np.array([P0(x[:, None])[:, 0] for x in U0])
np.savez(cfg['out'], times=ts, U0g=U0, varpi=D[:, :, 0] - P0u, zeta_r=D[:, :, 1:1 + m], w=D[:, :, 1 + m:], eps=EPS, R=R, n=n, tau1=tau1, L=L, s=s, a=a, h=h)
print('done', round(time.time() - t0, 1))
