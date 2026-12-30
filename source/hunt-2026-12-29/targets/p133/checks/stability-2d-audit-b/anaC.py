"""Analysis of the final-data runs expC.py: exponents of Theorem A, (3.10), (3.11), (6.4), (0.8)."""
import sys
import numpy as np
from radial import *
np.set_printoptions(linewidth=220, precision=3, suppress=False)
D = np.load(sys.argv[1]); R, n = float(D['R']), int(D['n']); EPS = D['eps']; ts = D['times']; tau1, L = float(D['tau1']), float(D['L'])
kc = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
G = Radial(R, n); S = Soliton(G); polish(G, S)
r, k = G.r, G.k; e = 0; eps = EPS[e]; a = float(D['a'])
T = np.sqrt(1 + ts ** 2); ad = a * 2                                   # natural variable (width of g)
ok = ts <= tau1 - L + 1e-9; idx = np.where(ok)[0]
w1 = np.exp(-np.sqrt(1 + r ** 2)); cut = (k <= kc)
def proj(c):
    p = S.P0coef(c); return p
def HN(c, m=8):
    A = G.T @ c; return np.sqrt((np.abs(A[cut]) ** 2 * (1 + k[cut] ** 2) ** m).sum())
def der(c, m):                                                         # (-Laplace)^{m/2} c for even m
    A = (G.T @ c) * np.exp(-(k / kc) ** 12); return G.T @ (A * k ** m)
rows = []
for i in idx:
    t = ts[i]; ug = D['U0g'][i]; vp = D['varpi'][i]; zr = D['zeta_r'][i][:, e]; w = D['w'][i][:, e]
    p0 = proj(w); wc = S.P0(w); wc = w - wc; far = r >= np.sqrt(t)
    lam = 1 / (1 + t); h = eps * vp + w; hq = h * np.exp(-1j * lam * r ** 2 / 4); A = G.T @ hq
    x3 = np.linalg.norm(hq) + lam ** -3 * np.linalg.norm((A * k ** 3)[cut]) + lam ** 3 * np.linalg.norm(r ** 3 * hq)
    rows.append([t, np.linalg.norm(w1 * ug), np.linalg.norm(w1 * (ug + vp)), np.linalg.norm(vp), HN(vp), np.linalg.norm(r ** 8 * vp), np.linalg.norm((r ** 8 * vp)[far]),
                 np.linalg.norm(der(vp, 8)[far]), np.linalg.norm((r ** 4 * der(vp, 4))[far]), np.linalg.norm(w1 * zr), np.linalg.norm(wc), HN(wc), np.linalg.norm(r ** 8 * wc), *np.abs(p0), x3, np.linalg.norm(w1 * wc)])
rows = np.array(rows)
names = ['tau', 'loc U0g', 'loc UWg', '|varpi|', '|varpi|_H8', '|y^8 varpi|', 'same r>sqrt', '|D^8 varpi| r>', '|y^4D^4vp| r>', 'loc zeta_r', '|Pc w|', '|Pc w|_H8', '|y^8 Pc w|', 'iQ', 'Q1', 'i|y|2Q', 'rho', '(0.8) X_3', 'loc Pcw']
bound = [None, -4.5, -4.5, None, -4, 0, 0, -8, -4, -9, -8.5, -8.5, -.5, -4.5, -4.5, -4.5, -4.5, 1, None]
sel = [j for j in range(len(idx)) if ts[idx[j]] in (0, 1, 2, 3, 4, 6, 8, 10, 12, 15, 18, 20, 22, 25, 28, 30, 35, 40, 45, 50)]
print('run', sys.argv[1], 'eps', eps, 'k-cut', kc)
print(' '.join('%14s' % s for s in names))
for j in sel: print(' '.join('%14.3e' % v for v in rows[j]))
print('local slopes  d log / d log (ad^2+tau^2)^(1/2), ad =', ad)
X = np.log(np.sqrt(ad ** 2 + rows[:, 0] ** 2))
for j0, j1 in zip(sel[:-1], sel[1:]):
    if rows[j0, 0] < 4: continue
    print('%6.1f-%-7.1f' % (rows[j0, 0], rows[j1, 0]) + ' '.join('%14.2f' % ((np.log(rows[j1, c]) - np.log(rows[j0, c])) / (X[j1] - X[j0])) for c in range(1, len(names))))
print('bound in text  ' + ' '.join('%14s' % ('' if b is None else ('%.1f' % (-b if i == 17 else b))) for i, b in enumerate(bound) if i > 0))
print('products T^x * norm (T = <tau>):  T^4|varpi|_H8 / T^8.5|Pcw|_H8 / T^.5|y^8 Pcw| / T^4.5|P0 w| / T^8|D^8varpi|_far / T*(0.8)')
for j in sel:
    t = np.sqrt(1 + rows[j, 0] ** 2); print('%6.1f' % rows[j, 0], '%.3e %.3e %.3e %.3e %.3e %.3e' % (t ** 4 * rows[j, 4], t ** 8.5 * rows[j, 11], t ** .5 * rows[j, 12], t ** 4.5 * rows[j, 13:17].max(), t ** 8 * rows[j, 7], t * rows[j, 17]))
print('quadratic scaling: |Pc w|/eps^2, |P0 w|/eps^2 for eps =', EPS)
for j in sel:
    i = idx[j]; W = D['w'][i]; p = [np.abs(proj(W[:, q])).max() / EPS[q] ** 2 for q in range(len(EPS))]; c = [np.linalg.norm(W[:, q] - S.P0(W[:, q])) / EPS[q] ** 2 for q in range(len(EPS))]
    print('%6.1f' % ts[i], np.array(c), np.array(p))
