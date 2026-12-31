#!/usr/bin/env python3
"""First agent, Part 5: for d = 1 and F = 0 the part h_2 of degree eight of the resonant normal form is a function
of the actions.  Exact tests of the ingredients of a proof with the third conserved quantity
   I = sum n^3 |v_n|^2 + (3 lambda/4) sum_{a+b=c+d} (a+b) v_a v_b conj(v_c v_d):
 (1) {Lambda, I_4} + {H_4, Lambda_3} = 0   (degree 4),       (2) {H_4, I_4} = 0   (degree 6),
 (3) for resonant sextuples without common index  sum_{k,l} (2 sigma - n_l - m_k)/prod_{i != l}(m_k - n_i) = 0,
     i.e. the part of degree six of e^chi I has no resonant monomials which depend on the phases,
 (4) h_2 directly, by the brackets of check_p5_order8.py, for many sextic resonances times |z_l|^2 and all octic resonances
     without common index in a box."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, product
import random, sys
from check_p5_order8 import make
random.seed(1)
# (1): coefficient 3/2 (a+b) times Omega_2 equals Omega_3
bad = 0
for a, b, c in product(range(-12, 13), repeat=3):
    d = a+b-c
    if Fr(3, 2)*(a+b)*(a*a+b*b-c*c-d*d) != a**3+b**3-c**3-d**3: bad += 1
print("(1) failures:", bad)
# (2): labelled trees of {H_4, I_4}: sum over (k,l) of s(v1)-s(v2)
bad = 0
for t in range(20000):
    n = [random.randint(-30, 30) for _ in range(3)]; m = [random.randint(-30, 30) for _ in range(2)]; m.append(sum(n)-sum(m))
    S = 0
    for l in range(3):
        for k in range(3):
            i, j = [x for x in range(3) if x != l]; p, q = [x for x in range(3) if x != k]
            S += (n[i]+n[j])-(m[p]+m[q])
    bad += S != 0
print("(2) failures:", bad)
# (3)
res6 = []
R = 26
from collections import defaultdict
D = defaultdict(list)
for n in cwr(range(0, R), 3): D[(sum(n), sum(x*x for x in n))].append(n)
for v in D.values():
    for x in range(len(v)):
        for y in range(x+1, len(v)):
            if not set(v[x]) & set(v[y]): res6.append((v[x], v[y]))
bad = 0; bad1 = 0; zero = 0
for n, m in res6:
    sig = sum(n); S = Fr(0); S1 = Fr(0)
    for k in range(3):
        for l in range(3):
            i, j = [x for x in range(3) if x != l]
            den = (m[k]-n[i])*(m[k]-n[j])
            if den == 0: zero += 1; continue
            S += Fr(2*sig-n[l]-m[k], den); S1 += Fr(1, den)
    bad += S != 0; bad1 += S1 != 0
    assert sum(x**3 for x in n) != sum(x**3 for x in m)
print("(3) sextic resonances without common index in 0..%d: %d; failures for I: %d, for h_1: %d, zero denominators: %d" % (R-1, len(res6), bad, bad1, zero))
sys.stdout.flush()
# (4)
tree, A6, H2, om = make((Fr(1), Fr(0), Fr(1)))
P = lambda l: tuple(sorted((k, 0) for k in l))
small = [(n, m) for n, m in res6 if n[0]*m[0] == 0 and max(n+m) <= 12]
cnt = 0; bad = 0
for n, m in small:
    for l in list(range(-2, 15)):
        cnt += 1
        if H2(P(tuple(n)+(l,)), P(tuple(m)+(l,))) != 0: bad += 1; print("NON-ZERO", n, m, l)
print("(4) sextic resonances (min 0, max <= 12): %d; pairs with l = -2..14: %d; non-zero coefficients in h_2: %d" % (len(small), cnt, bad)); sys.stdout.flush()
D = defaultdict(list)
for n in cwr(range(0, 11), 4): D[(sum(n), sum(x*x for x in n))].append(n)
cnt = 0; bad = 0
for v in D.values():
    for x in range(len(v)):
        for y in range(x+1, len(v)):
            n, m = v[x], v[y]
            if set(n) & set(m) or n[0]*m[0] != 0: continue
            cnt += 1
            if H2(P(n), P(m)) != 0: bad += 1; print("NON-ZERO", n, m)
print("(4) octic resonances without common index, modes 0..10 with minimum 0: %d; non-zero coefficients in h_2: %d" % (cnt, bad))
