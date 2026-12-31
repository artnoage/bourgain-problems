"""geometry part of test_cantor.py only: sign of gamma under grid refinement"""
"""
Proposition 4 and Theorem 7 for Cantor type densities (binary tree): bumps of width w at all points sum_k eps_k 0.3 q^k, eps in {0,1}^depth,
masses prod (p or 1-p)   (numerical evidence only).  The solver and the ratios are those of test_lacunary.py.

usage: test_cantor.py depth q p eps
"""
import sys, time
import itertools
import numpy as np
from fd import *
from test_prop4 import prolong, arc

t0 = time.time()
K = int(sys.argv[1]); q = float(sys.argv[2]); which = sys.argv[3]; pb = float(which)
eps = float(sys.argv[4])
sg = 1.0
c, M = [], []
for ee in itertools.product((0, 1), repeat=K):
    c.append(-0.2 + sum(0.3 * e_ * q ** k for k, e_ in enumerate(ee)))
    M.append(np.prod([pb if e_ else 1 - pb for e_ in ee]))
c = np.array(c); M = np.array(M)
b = np.full(c.size, 0.05 * 0.3 * q ** (K - 1))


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
bg = 1e-16 * np.ones_like(y)
lam0 += bg
nmin = np.log(b.min() ** 1.5) - 36.0      # early enough: see check_gamma_neg.py
nmax = 2.0
dn = 0.05 if eps > 0.05 else 0.025
R = Run(y, lam0, nmin, nmax, dn, 2.0 * eps)
print(f'K={K} q={q} p={which} bumps={c.size}: pts {y.size}, n from {nmin:.1f} to {nmax}, max alpha {max(a.max() for a in R.al):.4f}, '
      f'min gamma {min((g[4] - g[5] / 2).min() for g in (R.geom(j) for j in range(5, len(R.n), 7))):.2e}  [{time.time() - t0:.0f}s]')
sys.stdout.flush()


