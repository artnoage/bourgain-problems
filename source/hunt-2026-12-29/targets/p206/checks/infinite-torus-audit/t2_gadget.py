"""Lemma 2.1: triple means over s2+s3+s4=s1 of functions of G(y+s/2), all s1 at once (XOR convolution by Walsh-Hadamard).
G(y) = n^{-1/2} sum_kappa a_k cos(2 pi nu.y) + b_k sin(2 pi nu.y), nu=(1,kappa), n=2^(m-1).
Reported: sup over s1, over 30 points y (random, and special points y=0, y in (1/4)Z^m) and over test functions
  F = prod_b exp(i t_b x_b)    exact expectation exp(-|t|^2/2)
  F = prod_b min(1,max(0, 1-|x_b-c_b|/w))   (Lipschitz 1/w), expectation by quadrature
Compare with the size C 2^{-m/2} predicted by McDiarmid."""
import numpy as np
rng = np.random.default_rng(7)
def wht(v):
    v = v.copy(); n = v.shape[-1]; h = 1
    while h < n:
        v = v.reshape(*v.shape[:-1], -1, 2, h) if False else v
        w = v.reshape(-1, 2, h); a = w[:, 0, :] + w[:, 1, :]; b = w[:, 0, :] - w[:, 1, :]
        v = np.stack([a, b], 1).reshape(n); h *= 2
    return v
def popdot(a, b):
    x = a & b; c = np.zeros_like(x)
    while x.any(): c ^= x & 1; x >>= 1
    return c
for m in (8, 10, 12, 14):
    M = 1 << m; n = M // 2
    # site index s: bit 0 = coordinate 1 (s'), bits 1..m-1 = s''. nu index likewise with bit 0 = 1
    a = rng.standard_normal(n); b = rng.standard_normal(n)
    nus = np.array([[1] + [(k >> j) & 1 for j in range(m - 1)] for k in range(n)], float)
    worst_c = 0; worst_t = 0; oddmax = 0
    ys = [np.zeros(m)] + [rng.integers(0, 4, m) / 4 for _ in range(4)] + [rng.random(m) for _ in range(25)]
    x = np.linspace(-9, 9, 36001); dx = x[1] - x[0]; ga = np.exp(-x * x / 2) / np.sqrt(2 * np.pi)
    for y in ys:
        ang = 2 * np.pi * nus @ y
        h = (a * np.cos(ang) + b * np.sin(ang)) / np.sqrt(n)
        gpp = wht(h)                         # g_{s''}
        G = np.empty(M); G[0::2] = gpp; G[1::2] = -gpp   # bit0 = s'
        # direct check of the formula G(y+s/2) at a few sites
        for s in rng.integers(0, M, 3):
            sv = np.array([(s >> j) & 1 for j in range(m)]) / 2
            an = 2 * np.pi * nus @ (y + sv); oddmax = max(oddmax, abs((a * np.cos(an) + b * np.sin(an)).sum() / np.sqrt(n) - G[s]))
        for t in [(1, 1, 1), (1.7, -.6, .9), (2, 0, 0), (0, 1.5, 1.5), (3, 2, -2.5)]:
            U = [wht(np.exp(1j * tt * G)) for tt in t]
            mean = wht(U[0] * U[1] * U[2]) / M ** 3
            worst_c = max(worst_c, np.abs(mean - np.exp(-sum(tt * tt for tt in t) / 2)).max())
        for c, w in [((.3, -.5, 1.), .5), ((0., 0., 0.), .3), ((1.5, .2, -1.2), .4)]:
            U = [wht(np.clip(1 - np.abs(G - cc) / w, 0, 1)) for cc in c]
            mean = wht(U[0] * U[1] * U[2]) / M ** 3
            ex = np.prod([(np.clip(1 - np.abs(x - cc) / w, 0, 1) * ga).sum() * dx for cc in c])
            worst_t = max(worst_t, np.abs(mean - ex).max())
    print(f"m={m:2d}  sup error exponentials {worst_c:.4f}  hats {worst_t:.5f}   2^(-m/2)={2**(-m/2):.4f}   formula check {oddmax:.1e}")
