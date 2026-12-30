"""Monte Carlo test of the whole chain of Case 3 with the constants of the text (lam = 0.1, edges and bulk):
 {Delta_j(I) >= 1/4} subset {m'_j >= 1/2};  P(max_{j<=n} Delta_j(I) >= 1/4) <= P(max m'_j >= 1/2) <= 2( n (N(b')-N(a')) + omega );
 P(X_n(I) >= 2) <= P(max Delta_j >= 1/4)^2."""
import sys
import numpy as np
sys.path.insert(0, '..')
from chk_common import *

rng = np.random.default_rng(11)
lam = 0.1
for e0, d, n, R in [(2.0985, 1e-6, 3000, 40000), (2.05, 1e-6, 3000, 40000), (2.0, 1e-5, 1500, 60000), (1.0, 1e-5, 3000, 40000), (0.0, 1e-5, 3000, 40000)]:
    a, b = e0 - d / 2, e0 + d / 2
    C1 = 80.0
    x = np.linspace(0, PI, 40001)
    while True:
        a1, b1 = a - C1 * d, b + C1 * d
        ha = Hfun(lam, a1, grid=1 << 17, iters=200000)
        if np.max(ha(x + 20 / C1) - ha(x)) <= .5:
            break
        C1 *= 1.5
    assert b1 <= 2 + lam and b1 - a1 <= .5
    hb = Hfun(lam, b1, grid=1 << 17, iters=200000)
    dN, om = hb.N - ha.N, np.max(np.abs(ha(x) - hb(x)))
    t = np.zeros((4, R))
    mx, mm, bad = np.zeros(R), np.zeros(R), 0
    E = np.array([a1, a, b, b1])[:, None]
    for j in range(n):
        v = lam * rng.choice([-1.0, 1.0], R)
        k = np.floor((t + PI / 2) / PI)
        t0 = t - k * PI
        t = np.arctan2(np.maximum(np.cos(t0), 0), (E - v) * np.cos(t0) - np.sin(t0)) + k * PI
        D = t[1] - t[2]
        m = ha(t[0]) - ha(t[3])
        bad += int(np.sum((D >= .25) & (m < .5 - 1e-6)))
        mx, mm = np.maximum(mx, D), np.maximum(mm, m)
    X = np.ceil(t[1] / PI - .5) - np.ceil(t[2] / PI - .5)
    p, q = np.mean(mx >= .25), np.mean(mm >= .5)
    print(f'E0={e0} |I|={d:.0e} n={n} C1={C1:.0f} |I\'|={b1-a1:.1e} (iteration error {max(ha.err, hb.err):.0e}): P(X>=2)={np.mean(X>=2):.1e} <= P(gap)^2={p**2:.1e}; '
          f'P(gap>=1/4)={p:.4f} <= P(m\'>=1/2)={q:.4f} <= {2*(n*dN+om):.4f}; inclusion violated {bad}', flush=True)
