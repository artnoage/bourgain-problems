#!/usr/bin/env python3
"""First agent, Part 5: exact values of the coefficients of h_2 (Lemma 28.1(ii), F = 0) in dimension ONE,
for the monomials (sextic resonance kappa) * |z_l|^2, and for octic resonances without common index.
Question: does the cancellation for d = 1 go on at the order eight for this normal form?"""
from fractions import Fraction as Fr
from itertools import permutations, combinations_with_replacement
from collections import Counter
from math import factorial
from check_p5_order8 import make
tree, A6, H2, om = make((Fr(1), Fr(0), Fr(1)))      # only vectors (k,0) are used: omega = k^2
P = lambda l: tuple(sorted((k, 0) for k in l))
def orders(l):
    r = factorial(len(l))
    for c in Counter(l).values(): r //= factorial(c)
    return r
def coeff(n, m): return H2(P(n), P(m))*orders(n)*orders(m)
print("h_1 for n=(0,4,5), m=(1,2,6):", A6(P((0, 4, 5)), P((1, 2, 6))))
for n, m in (((0, 4, 5), (1, 2, 6)), ((0, 3, 3), (1, 1, 4)), ((0, 7, 8), (2, 3, 10))):
    assert sum(n) == sum(m) and sum(k*k for k in n) == sum(k*k for k in m)
    print("kappa:", n, "->", m)
    for l in list(range(-3, 12)) + [50]:
        c = coeff(tuple(n)+(l,), tuple(m)+(l,))
        print("   coefficient of z^kappa |z_%d|^2: %s" % (l, c), "" if l not in n+m else "(l in the support)")
cnt = 0; non = []
for n in combinations_with_replacement(range(0, 8), 4):
    if n[0] != 0: continue
    for m in combinations_with_replacement(range(0, 8), 4):
        if set(n) & set(m) or sum(n) != sum(m) or sum(k*k for k in n) != sum(k*k for k in m): continue
        cnt += 1; c = coeff(n, m)
        if c: non.append((n, m, c))
print("octic resonances without common index, modes 0..7:", cnt, " non-zero coefficients:", non)
