"""Exact checks (integers, fractions) for two points of the report.

(1) Optional remark after Corollary 11.4: in a torsion group of unbounded exponent one can choose
    y_1, y_2, ... such that n*y_m is not in <y_1..y_{m-1}> for 1 <= n <= 2R_m; then k -> sum k_m y_m
    is injective on the box |k_m| <= R_m.  Groups: the Pruefer group Z(2^oo) and the direct sum of Z/p.
(2) Finding 1: with uniqueness only for sums of at most r = 1 summands, EVERY set of integers without 0
    satisfies the hypothesis of the informal sentence in Section 1.2 (B_x = {0, x, -x}).
"""
from fractions import Fraction
from itertools import product
import random

def pruefer(R):
    ys, h = [], 1                      # <y_1..y_{m-1}> is cyclic of order h
    for r in R:
        o = 1
        while o <= 2*r*h: o *= 2
        y = Fraction(1, o)
        for n in range(1, 2*r+1):      # n*y in (1/h)Z/Z ?
            assert (n*y*h).denominator != 1
        ys.append(y); h = max(h, o)
    seen = set(); cnt = 0
    for k in product(*[range(-r, r+1) for r in R]):
        s = sum(a*b for a, b in zip(k, ys)); s -= s.__floor__()
        assert s not in seen; seen.add(s); cnt += 1
    return ys, cnt

def direct_sum(R):
    ps, p = [], 2                      # y_m = unit of Z/p_m, p_m > 2R_m, different primes
    def isp(n): return n > 1 and all(n % d for d in range(2, int(n**.5)+1))
    for r in R:
        p = max(p, 2*r+1)
        while not isp(p) or p in ps: p += 1
        ps.append(p)
    seen = set(); cnt = 0
    for k in product(*[range(-r, r+1) for r in R]):
        v = tuple(a % q for a, q in zip(k, ps))
        assert v not in seen; seen.add(v); cnt += 1
    return ps, cnt

for R in ([1, 1, 1, 1, 1, 1], [3, 5, 7, 2], [10, 4, 9]):
    print('R =', R, 'Pruefer:', [str(y) for y in pruefer(R)[0]], pruefer(R)[1], '| direct sum:', *direct_sum(R))

random.seed(1)
for _ in range(200):
    L = set(random.sample([n for n in range(-60, 61) if n], random.randint(1, 60)))
    reps = {abs(x) for x in L}         # one representative for {x,-x}
    sums = [0] + [s*x for x in reps for s in (1, -1)]
    assert len(sums) == len(set(sums)) and L <= set(sums)
print('finding 1: the weak reading of the hypothesis holds for 200 random sets (and trivially for all sets)')
