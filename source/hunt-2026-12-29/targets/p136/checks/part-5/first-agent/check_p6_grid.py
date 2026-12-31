#!/usr/bin/env python3
"""First agent, Part 5: the second exact proof of the formula in Proposition 26.1(i) (interpolation on a grid),
repeated with my own program for the brackets (check_p5_order8.py), not with p5v2_grid.py.

1. All divisors Omega of non-trivial quadruples which occur in (1/3){{H_4,chi},chi}+(1/6){{h_0,chi},chi} for the monomial
   of 26.1(i) are recorded as primitive linear forms (S11, 2 S12, S22) up to the sign.  With the factors of the denominator
   of the formula they form the list L_1,...,L_r.
2. (coefficient - formula) * prod L_i^2 is homogeneous of degree 2r-2 (each term of the coefficient is const/(L L')).
   With g22 = 1 it is a polynomial of degree <= 2r-2 in g11 and in g12; it is 0 if it vanishes on a product set with
   2r-1 values of g11 and of g12.  The grid is different from the one in p5v2_grid.py."""
import os, sys, time
from fractions import Fraction as Fr
from math import gcd

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "check_p5_order8.py")).read()
old = "return Fr(0) if triv(ns, ms) else Fr(1, 2)/Om(ns, ms)"
assert src.count(old) == 1
new = "return Fr(0) if triv(ns, ms) else (REC(ns, ms) or Fr(1, 2)/Om(ns, ms))"
forms = set()
def REC(ns, ms):
    q = lambda f: sum(f(x) for x in ns) - sum(f(x) for x in ms)
    S = (q(lambda x: x[0]*x[0]), 2*q(lambda x: x[0]*x[1]), q(lambda x: x[1]*x[1]))
    g = gcd(gcd(S[0], S[1]), S[2]); assert g > 0
    S = tuple(t//g for t in S)
    forms.add(S if next(t for t in S if t) > 0 else tuple(-t for t in S))
    return None
ns = {"__name__": "c8", "REC": REC}
exec(compile(src.replace(old, new), "c8", "exec"), ns)
make, formula = ns["make"], ns["formula"]
n = tuple(sorted(((0, 0), (0, 2), (1, 1), (1, 1)))); m = tuple(sorted(((0, 1), (0, 1), (1, 0), (1, 2))))

def coefficient(G):
    return 144*make(G)[2](n, m)

t0 = time.time()
coefficient((Fr(97, 5), Fr(-31, 7), Fr(1)))
occ = set(forms)
forms |= {(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 0), (1, -2, 0), (0, 1, 2), (0, 1, -2)}
r = len(forms); deg = 2*r - 2
print("divisors which occur in the sum:", len(occ), sorted(occ))
print("with the factors of the formula:", r, " degree of the numerator:", deg)
A = [Fr(-40) - 3*i - Fr(2, 5) for i in range(deg + 1)]           # g11 (no positivity is needed for an identity)
B = [Fr(3, 11) + Fr(i, 13) for i in range(deg + 1)]               # g12
assert all(L[0]*a + L[1]*b + L[2] != 0 for L in forms for a in A for b in B), "a divisor vanishes on the grid"
bad = sum(coefficient((a, b, Fr(1))) != formula((a, b, Fr(1))) for a in A for b in B)
print(f"grid {len(A)} x {len(B)}: points where the coefficient differs from the formula: {bad}   [{time.time()-t0:.0f} s]")
print("divisors recorded on the whole grid are in the list:", forms == forms | occ, len(forms))
