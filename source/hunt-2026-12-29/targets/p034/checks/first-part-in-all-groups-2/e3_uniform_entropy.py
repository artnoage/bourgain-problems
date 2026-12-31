#!/usr/bin/env python3
"""Uniform measure on (Z/2)^n, T = the n coordinate characters.

(1) Lower bound of the auditor: every k >= 0 with marginals 1 for which (1.2) holds with the constant c has
        int int k log k >= n (log 2 - h(c/2)),   h(p) = -p log p - (1-p) log(1-p).
(2) The kernel of Proposition 4 for S' = jT_0 (= all sets of at most j coordinates) is k(x,y) = D(x-y)^2/|S'| with
    D = sum of the characters in S'.  Its entropy is computed exactly up to rounding with Krawtchouk polynomials, and the smallest c for which (1.2)
    can hold is at least 1 - int int k chi_i(x) chi_i(y) = C(n-1,j)/|S'|  (take a = chi_i).
The program checks (entropy of this k) >= n (log 2 - h(c/2)) with this c, and prints the quotient.  Integers are exact; logarithms are
floating point.
"""
from math import comb, log
from fractions import Fraction
def h(p): return 0.0 if p in (0, 1) else -p * log(p) - (1 - p) * log(1 - p)
def kraw(n, i, x): return sum((-1) ** s * comb(x, s) * comb(n - x, i - s) for s in range(i + 1))
bad = 0; lo = 1e9
for n in (4, 6, 8, 12, 16, 24, 32, 48, 64):
    for j in range(0, n // 2 + 1):
        N = sum(comb(n, i) for i in range(j + 1))
        D = [sum(kraw(n, i, x) for i in range(j + 1)) for x in range(n + 1)]
        mass = [Fraction(comb(n, x) * D[x] ** 2, 2 ** n * N) for x in range(n + 1)]
        assert sum(mass) == 1
        ent = sum(float(m) * (2 * log(abs(d)) - log(N)) for m, d in zip(mass, D) if d)
        corr = sum(m * Fraction(n - 2 * x, n) for x, m in enumerate(mass))
        c = 1 - corr; assert c == Fraction(comb(n - 1, j), N)
        c = float(c); lb = n * (log(2) - h(c / 2)) if c < 1 else 0.0
        bad += ent < lb - 1e-9
        if lb > 0: lo = min(lo, ent / lb)
        if j in (n // 8, n // 4, 3 * n // 8, n // 2): print(f'n={n:3d} j={j:3d}  c={c:.4f}  entropy={ent:9.4f}  lower bound={lb:9.4f}  quotient={ent / lb if lb > 0 else float("nan"):.3f}  entropy/(n log(2/c))={ent / (n * log(2 / c)):.4f}')
print('violations', bad, ' smallest quotient', round(lo, 4))
