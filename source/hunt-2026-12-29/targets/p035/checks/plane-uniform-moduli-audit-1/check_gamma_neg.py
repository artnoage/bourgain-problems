"""
The lacunary runs with masses 2^{-k}, K=12 report min gamma = -2.30, which would contradict Lemma 1.
Hypothesis: artefact of the start.  The code starts with Lam = s*c_0 at s = s_min, i.e. it assumes that lambda has not moved
up to s_min.  That is wrong if l(s_min) is already comparable with the width of the smallest gap.
Test: where and when is gamma < 0, how large is l(s_min) relative to the local grid scale, and does it vanish for smaller s_min?
"""
import numpy as np, sys
from fd import *


def setup(K, q, which, eps, sg=1.0, w=0.05):
    xk = np.array([0.3 * (sg ** k) * q ** k for k in range(K)])
    c = np.append(xk, 0.0)
    b = np.append(w * np.abs(xk), w * abs(xk[-1]))
    M = {'equal': np.ones(K + 1), 'in': np.append(2.0 ** np.arange(K), 2.0 ** (K - 1)),
         'out': np.append(2.0 ** -np.arange(K), 2.0 ** -(K - 1))}[which]

    def spacing(y):
        d = np.abs(y - c)
        dd = np.maximum(d - 14.0 * b, 0.0)
        return eps * min(0.05, np.min(np.sqrt(0.25 * dd ** 2 + b ** 2)))

    def march(sign):
        out = []; y = 0.0
        while True:
            y = y + sign * spacing(y)
            if abs(y) >= 0.5 - 1e-3:
                return out
            out.append(y)
    y = np.array(march(-1.0)[::-1] + [0.0] + march(1.0) + [0.5])
    lam0 = np.zeros_like(y)
    for ci, bi, Mi in zip(c, b, M):
        lam0 += Mi / (bi * np.sqrt(2 * np.pi)) * np.exp(-0.5 * np.minimum((np.abs(y - ci) / bi) ** 2, 1400.0))
    lam0 += 1e-16 * M[-1] / np.sqrt(y ** 2 + b[-1] ** 2)
    return y, lam0, b


for K, which in ((12, 'out'), (12, 'equal'), (6, 'out')):
    for eps, dn, shift in ((0.07, 0.05, 22.0), (0.07, 0.05, 30.0), (0.07, 0.05, 38.0), (0.04, 0.025, 38.0)):
        y, lam0, b = setup(K, 1e-2, which, eps)
        nmin = np.log(b.min() ** 1.5) - shift
        R = Run(y, lam0, nmin, 2.0, dn, 2.0 * eps)
        l0 = np.sqrt(np.exp(nmin) * lam0 ** -0.5)
        h = np.diff(np.append(y, y[0] + 1.0))
        worst = (9, 0, 0); neg = []
        for j in range(2, len(R.n)):
            yy, l, a, k, e, p = R.geom(j)
            g = e - p / 2
            i = int(g.argmin())
            if g[i] < worst[0]:
                worst = (g[i], R.n[j], yy[i])
            if g[i] < 0:
                neg.append(R.n[j])
        print(f'K={K} {which:5s} eps={eps} dn={dn} nmin={nmin:.1f}: max_y l(s_min)/h = {np.max(l0 / h):8.2f}  min gamma = {worst[0]:+.3e} at n={worst[1]:.2f} y={worst[2]:+.2e}'
              + (f'   negative for n in [{min(neg):.2f},{max(neg):.2f}]' if neg else '   never negative'))
        sys.stdout.flush()
