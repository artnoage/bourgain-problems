#!/usr/bin/env python3
"""The Heisenberg example E2 of heisenberg_squares.py, compared with an exact formula.

g(t) = (alpha t, alpha t, alpha^2 t^2/2 + lambda t),  F(a,b,c)=e(c) sum_m phi(b+m)e(ma), phi(u)=exp(-pi u^2).
On the line (a,a,a^2/2) one has G(a+1) = -G(a) for G(a)=F(a,a,a^2/2), hence
   N(t) = F(g(t)Gamma) = sum_j c_j e((lambda + (j+1/2) alpha) t),
   c_j = int_R phi(u) e(u^2/2) e(-(j+1/2)u) du,   |c_j| = 2^(-1/4) exp(-pi (j+1/2)^2 / 2).
So a large mean of N(x+n^2)e(theta n^2) forces  theta = -lambda-(j+1/2)alpha + a/q + O(1/L), for every x and I the same centres,
and at theta = -lambda-(j+1/2)alpha + a/q the mean over [1,N] is about |c_j| |S(q,a)|/q,  S(q,a)=sum_{n mod q} e(a n^2/q).
"""
import math
import numpy as np
from heisenberg_squares import nil, irr, fx, M64

al = irr(0)
la = irr(3)
half_sq = (al * al) >> 65
A, B, C = [0, al], [0, al], [0, la, half_sq]

# 1. check of the Fourier expansion of N(t) at random integers t
rng = np.random.default_rng(3)
ts = [int(v) for v in rng.integers(-10**6, 10**6, 200)]
lhs = nil(ts, A, B, C)
js = np.arange(-6, 6)
cj = np.array([np.exp(-np.pi * (j + .5) ** 2 / (1 - 1j)) / np.sqrt(1 - 1j) for j in js])
rhs = np.zeros(len(ts), complex)
for j, c in zip(js, cj):
    # (lambda + (j+1/2) alpha) t mod 1 with exact arithmetic (units 2^-65)
    ph = np.array([(((2 * la + (2 * int(j) + 1) * al) * t) % (2 * M64)) / (2 * M64) for t in ts])
    rhs += c * np.exp(2j * np.pi * ph)
print(f"1. |N(t) - sum c_j e(...)| at 200 random t: max {np.abs(lhs - rhs).max():.2e}")
print("   |c_j| for j=0,1,2:", [f"{2**-.25*math.exp(-math.pi*(j+.5)**2/2):.4f}" for j in range(3)])

# 2. means at the predicted centres, several x and intervals
N = 4096
print(f"2. N={N}: |mean of N(x+n^2) e(theta n^2)| at theta = -lambda-(j+1/2)alpha+a/q  (prediction |c_j||S(q,a)|/q)")
for j, q, a in ((0, 1, 0), (-1, 1, 0), (0, 3, 1), (0, 4, 1), (0, 5, 2), (-1, 8, 3), (1, 1, 0)):
    pred = 2**-.25 * math.exp(-math.pi * (j + .5) ** 2 / 2) * abs(sum(np.exp(2j * np.pi * a * n * n / q) for n in range(q))) / q
    th2 = -(2 * la + (2 * j + 1) * al)  # units 2^-65, without a/q
    vals = []
    for x in (0, 1, 12345, -N * N + 7, N * N // 3):
        for (u, v) in ((1, N), (N // 2, N), (-N // 3, N // 2)):
            ns = [int(n) for n in range(u, v + 1)]
            w = nil([x + n * n for n in ns], A, B, C)
            ph = np.array([((th2 * n * n) % (2 * M64)) / (2 * M64) + (a * n * n % q) / q for n in ns])
            vals.append(abs((w * np.exp(2j * np.pi * ph)).mean()))
    print(f"   j={j:2d} a/q={a}/{q}: prediction {pred:.4f}, observed over 5 x and 3 intervals: "
          f"min {min(vals):.4f} max {max(vals):.4f}")
