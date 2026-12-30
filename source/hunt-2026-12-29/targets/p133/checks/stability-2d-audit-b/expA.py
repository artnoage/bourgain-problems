"""Radial test of Theorem A, N = 8.   hat g = eps * c0 * |xi|^s exp(-a |xi|^2), s > 7 (so g is in F_8, close to the borderline).
usage: expA.py eps tau1 h kind out   (kind: full | lin)"""
import sys, time
import numpy as np
from radial import *

eps = float(sys.argv[1]); tau1 = float(sys.argv[2]); h = float(sys.argv[3]); kind = sys.argv[4]; out = sys.argv[5]
s = float(sys.argv[6]) if len(sys.argv) > 6 else 7.2
a = 4.0
R, n = (260., 2000)
times = [t for t in (0, .5, 1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 35, 40, 50, 60) if t <= tau1 + 1e-9]

from math import gamma, pi
# ||g||_{L2} = 1 for eps = 1:  (2 pi)^-2 c0^2 int |xi|^{2s} e^{-2a xi^2} = 1
I = pi * gamma(s + 1) / (2 * a) ** (s + 1)
c0 = np.sqrt((2 * pi) ** 2 / I) * np.exp(0.7j)
gh = lambda k: eps * c0 * k ** s * np.exp(-a * k ** 2)

t0 = time.time()
# regular solution z on [-1, 0]
Gz = Radial(30., 1200)
zst = np.exp(1j) / (4j * pi) * np.exp(1j * Gz.r ** 2 / 4) * gh(Gz.r / 2)
az = Gz.hat(Gz.to_c(zst))
nlz = make_nl(Gz, None, 'free_cubic')
zs = {}; zfree = {}
tprev = 0.0; cur = az.copy()
for tau in sorted(times, reverse=True):
    lam = 1 / (1 + tau); target = -lam
    m = max(1, int(np.ceil((tprev - target) / 0.0025)))
    if kind == 'full':
        fl = Flow(Gz, 0.0, (target - tprev) / m, nlz)
        for _ in range(m):
            cur = fl.step(cur)
        zs[tau] = cur.copy()
    zfree[tau] = az * np.exp(-1j * target * Gz.k ** 2)
    tprev = target
print('z done', time.time() - t0, 'tail of z in x', np.abs(Gz.fr(Gz.T @ cur))[-5:].max(), 'in k', np.abs(cur[-5:]).max(), flush=True)

G = Radial(R, n); S = Soliton(G); print(polish(G, S), flush=True)

def zeta_from(az_, tau):
    lam = 1 / (1 + tau)
    x = lam * G.r
    v = np.zeros(G.n, complex); ins = x < Gz.R
    v[ins] = Gz.evalat(az_, x[ins])
    return G.to_c(np.exp(-1j - 1j * tau) * lam * v * np.exp(1j * lam * G.r ** 2 / 4))

zeta = {tau: zeta_from(zs[tau] if kind == 'full' else zfree[tau], tau) for tau in times}
U0g = {tau: G.T @ (G.coef_from_ft(gh) * np.exp(-1j * tau * (G.k ** 2 + 1))) for tau in times}
chk = {tau: np.linalg.norm(zeta_from(zfree[tau], tau) - U0g[tau]) for tau in times}
print('(5.4): || zeta[free z] - U_0 g ||_{L2}:', {t: float('%.1e' % v) for t, v in chk.items()}, flush=True)
print('||g|| =', np.linalg.norm(U0g[times[0]]), ' sup|g| =', np.abs(G.fr(U0g[times[0]])).max(), flush=True)

e1 = zeta[tau1] - S.P0(zeta[tau1])
nl = make_nl(G, S, kind)
snaps = {tau1: e1.copy()}
cur = G.T @ e1; tprev = tau1
for tau in sorted(times, reverse=True):
    if tau == tau1:
        continue
    m = int(np.ceil((tprev - tau) / h)); fl = Flow(G, 1.0, (tau - tprev) / m, nl)
    for _ in range(m):
        cur = fl.step(cur)
    snaps[tau] = G.T @ cur; tprev = tau
    print('tau', tau, 'time', round(time.time() - t0, 1), 'norm eta', np.linalg.norm(cur), 'P0', S.P0coef(snaps[tau]), 'edge', np.abs(G.fr(snaps[tau]))[-3:].max(), flush=True)
np.savez(out, times=np.array(times), eta=np.array([snaps[t] for t in times]), zeta=np.array([zeta[t] for t in times]), U0g=np.array([U0g[t] for t in times]), eps=eps, tau1=tau1, s=s, a=a, R=R, n=n)
print('done', time.time() - t0)
