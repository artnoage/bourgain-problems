"""Does u - S stay small in H^8?  || grad^b (u - S - z)(t) ||_{L^2} = lambda^{-b} || grad^b ( e^{-i lambda |y|^2/4} (varpi + w) ) ||_{L^2}, b = 3, 4, 5, 6, 8 (radial runs)."""
import sys, numpy as np
from radial import *
D = np.load(sys.argv[1]); R, n = float(D['R']), int(D['n']); EPS = D['eps']; ts = D['times']; tau1, L = float(D['tau1']), float(D['L'])
G = Radial(R, n); S = Soliton(G); polish(G, S); r, k = G.r, G.k; e = 0
print(sys.argv[1], 'eps', EPS[e]); print('   tau    b=3        b=4        b=5        b=6        b=8     (smooth cut-off exp(-(k/kc)^12) with kc = 8, then b=8 with kc = 7 and 9.5)')
for i, t in enumerate(ts):
    if t > tau1 - L or t not in (2, 4, 6, 8, 10, 15, 20, 25, 28, 35, 40, 45, 50): continue
    lam = 1 / (1 + t); h = (EPS[e] * D['varpi'][i] + D['w'][i][:, e]) * np.exp(-1j * lam * r ** 2 / 4); A = G.T @ h
    f = lambda b, kc: lam ** -b * np.sqrt((np.abs(A) ** 2 * k ** (2 * b) * np.exp(-2 * (k / kc) ** 12)).sum())
    print('%6.1f' % t, ' '.join('%.3e ' % f(b, 8.) for b in (3, 4, 5, 6, 8)), '| %.3e %.3e' % (f(8, 7.), f(8, 9.5)))
