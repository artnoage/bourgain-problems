"""Forward evolution from data that lie on the manifold to first, second, third order.
   Reference: solution of the final-data problem (expC.py).  f = eps * W g (exactly in Y_0),  Psi(f) = zeta_r(0) + w(0) = eps^2 Psi_2 + eps^3 Psi_3 + ..."""
import sys, time, json
import numpy as np
from radial import *
src = sys.argv[1]; Tmax = float(sys.argv[2]); h = float(sys.argv[3]); out = sys.argv[4]
D = np.load(src); R, n = float(D['R']), int(D['n']); EPS = D['eps']; ts = D['times']; m = len(EPS)
G = Radial(R, n); S = Soliton(G); print(polish(G, S), flush=True)
f1 = D['U0g'][0] + D['varpi'][0]                      # W g for eps = 1
print('||W g|| =', np.linalg.norm(f1), ' P0 W g =', S.P0coef(f1))
Psi = D['zeta_r'][0] + D['w'][0]                      # n x m
B = (Psi / EPS ** 2)                                  # Psi_2 + eps Psi_3 + eps^2 Psi_4 ...
V = np.vander(EPS, m, increasing=True)
C = np.linalg.solve(V, B.T).T                         # columns Psi_2, Psi_3, ...
for j in range(m): print('Psi_%d: norm %.5f  P0-coefficients (iQ, Q1, i|y|^2Q, rho):' % (j + 2, np.linalg.norm(C[:, j])), np.round(S.P0coef(C[:, j]), 6))
print('||Psi(f)||/||f||^2 in L2:', np.linalg.norm(Psi, axis=0) / (EPS * np.linalg.norm(f1)) ** 2)
data = {'order1': f1[:, None] * EPS, 'order2': f1[:, None] * EPS + C[:, :1] * EPS ** 2, 'order3': f1[:, None] * EPS + C[:, :1] * EPS ** 2 + C[:, 1:2] * EPS ** 3, 'full': f1[:, None] * EPS + Psi}
sq = G.sq[:, None]; Q = S.Q[:, None]; Q2 = Q ** 2
def ap(T, a):
    x = T @ np.concatenate([a.real, a.imag], axis=1); q = a.shape[1]
    return x[:, :q] + 1j * x[:, q:]
def rhs(y, t):
    e = ap(G.T, y) / sq; ae = np.abs(e) ** 2
    return ap(G.T, 1j * sq * (Q2 * (2 * e + np.conj(e)) + Q * (e ** 2 + 2 * ae) + ae * e))
Lop = -1j * (G.k ** 2 + 1)
def rk(E, Em, E1, hh, y, t):
    K = []
    for i in range(12):
        x = y
        for j in range(i):
            if A8[i, j] != 0: x = x + hh * A8[i, j] * K[j]
        K.append(Em[i] * rhs(E[i] * x, t))
    for i in range(12):
        if B8[i] != 0: y = y + hh * B8[i] * K[i]
    return E1 * y
q = int(round(1 / h)); hh = 1.0 / q
E = [np.exp(c * hh * Lop)[:, None] for c in C8]; P = (E, [np.conj(e) for e in E], np.exp(hh * Lop)[:, None])
Y = ap(G.T, np.concatenate([data[k] for k in data], axis=1)); names = list(data)
idx = {float(t): i for i, t in enumerate(ts)}
res = []; rho = np.exp(-np.sqrt(1 + G.r ** 2) / 2)[:, None]
def record(t):
    i = idx[t]; ref = D['U0g'][i][:, None] * EPS + D['varpi'][i][:, None] * EPS + D['zeta_r'][i] + D['w'][i]
    c = ap(G.T, Y); row = [t]
    for j, k in enumerate(names):
        d = c[:, j * m:(j + 1) * m] - ref
        for e in range(m): row += [np.linalg.norm(rho[:, 0] * d[:, e]), *S.P0coef(d[:, e]), np.linalg.norm(rho[:, 0] * c[:, j * m + e]), np.abs(c[:, j * m + e] / G.sq).max()]
    res.append(row)
    print('%5.1f ' % t + ' | '.join(k + ': ' + ' '.join('%.2e' % row[1 + (j * m + e) * 7] for e in range(m)) for j, k in enumerate(names)), flush=True)
print('local size (weight e^{-<y>/2}) of  eta_forward - eta_reference  for eps =', EPS)
record(0.0); t = 0
while t < Tmax - 1e-9:
    for _ in range(q): Y = rk(*P, hh, Y, t)
    t += 1; record(float(t))
np.savez(out, res=np.array(res), names=names, eps=EPS, C=C)
