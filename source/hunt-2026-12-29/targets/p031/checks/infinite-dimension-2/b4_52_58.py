"""(5.2), its two-line variant (C), and 5.8 (tests, not proofs)."""
from fractions import Fraction as F
from math import log, pi

import numpy as np


def sig(b, c, x):
    return F(1) if x <= b else F(0) if x >= c else F(c - x, c - b)


# (5.2): SJ = id on every monomial, supports, norms of the multipliers (exact identities)
for n in range(8, 400):
    a = -(-n // 4)
    assert 4 * a >= n and 4 * (a - 1) < n and 2 * a <= F(3 * n, 4)
    assert F(3 * a, a) == 3 and F(n + 2 * a, n - 2 * a) <= 7 and F(2 * n - a, a) <= 7
    for j in range(n):
        s = sig(a, 2 * a, j)
        assert s == 0 or j < 2 * a
        assert (1 - s) == 0 or j > a
        r = n - 1 - j
        assert (1 - s) == 0 or 0 <= r < n - a
        # coefficient of z^j in S(f_1, f_2^sharp)
        tot = sig(2 * a, n, j) * s + sig(n - a, n, r) * (1 - s)
        assert tot == 1
print("(5.2): SJ = id, supports and the bounds 3, 7, 7 hold for 8 <= n < 400;",
      "for n = 5: 2a = %d > 3n/4 (so n >= 8, or at least n >= 6, is needed)" % (2 * -(-5 // 4)))
# (C)
for n in range(2, 400):
    K = [F(n - 1 - j, n - 1) for j in range(n)]
    assert all(K[j] + K[n - 1 - j] == 1 for j in range(n)) and K[n - 1] == 0
print("(C): the weights of the Fejer mean at j and n-1-j add to 1 for 2 <= n < 400")


def l1(c, over=16):
    """mean of |sum c_j e^{ij x}|"""
    m = over * len(c)
    return np.abs(np.fft.fft(np.concatenate([c, np.zeros(m - len(c))]))).mean()


print("\n5.8: m = n+1; Leb = norm of the interpolation; |g_1|_1|g_2|_1/(log n)^2 >= pi^-2 = %.4f" % (1 / pi ** 2))
for n in [2, 3, 5, 9, 17, 65, 257, 1025, 4097]:
    m = n + 1
    th = 2 * pi * (np.arange(0, 33) / 32) / m
    Leb = 0
    for t in th:
        x = t - 2 * pi * np.arange(m) / m
        s = np.sin(x / 2)
        small = np.abs(s) < 1e-13
        D = np.where(small, m, np.abs(np.sin(m * x / 2)) / np.where(small, 1, np.abs(s)))
        Leb = max(Leb, D.sum() / m)
    g1 = np.ones(n + 1)
    g2 = np.array([1.0 if j <= n else (2 * n - j) / n for j in range(2 * n)])
    a, b = l1(g1), l1(g2)
    H = (1 / np.arange(1, n + 2)).sum() / pi
    print("n = %5d: Leb %.3f, Leb/log n %.3f; |g_1|_1 = %.3f, |g_2|_1 = %.3f, Hardy bound %.3f; product/(log n)^2 = %.4f; log(dim Q)/log n = %.2f"
          % (n, Leb, Leb / log(n), a, b, H, a * b / log(n) ** 2, log(2 * n * (n + 1)) / log(n)))
    assert a >= H and b >= H

print("\nthird way: |P f|_p/|f|_p for f = conj. sign of the Dirichlet kernel, p = log n (a lower bound for the norm of the projection)")
for n in [8, 32, 128, 1024, 8192, 65536]:
    p = log(n)
    M = 32 * n
    x = 2 * pi * (np.arange(M) + 0.5) / M
    D = np.sin((n + 1) * x / 2) / np.sin(x / 2) * np.exp(1j * n * x / 2)
    f = np.conj(D) / np.abs(D)
    f = f[::-1]
    c = np.fft.fft(f) / M * np.exp(-1j * np.fft.fftfreq(M, 1 / M) * pi / M)
    k = np.fft.fftfreq(M, 1 / M)
    c[(k < 0) | (k > n)] = 0
    g = np.fft.ifft(c * np.exp(1j * k * pi / M)) * M
    val = (np.abs(g) ** p).mean() ** (1 / p)
    print("n = %6d, p = %.2f: %.3f, divided by log n: %.3f; sup norm of P f %.3f" % (n, p, val, val / log(n), np.abs(g).max()))
