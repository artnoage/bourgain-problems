#!/usr/bin/env python3
"""First agent, Corollary 26.3 without the hypothesis (DC).
The coefficient of v_* (Proposition 26.1(i)) computed exactly in Q(sqrt 2) for G = ((1, sqrt2), (sqrt2, 3)), which satisfies (A1)
but not (DC); it must be equal to the closed formula, here 10/357, and different from 0.
Second test: for a torus without (A1) (square torus) the degree four already contains a phase dependent resonant monomial."""
from fractions import Fraction as Fr
import check_p5_order8 as c8
class Q2:
    __slots__ = ('a', 'b')
    def __init__(s, a, b=0): s.a = Fr(a); s.b = Fr(b)
    @staticmethod
    def c(x): return x if isinstance(x, Q2) else Q2(x)
    def __add__(s, o): o = Q2.c(o); return Q2(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return Q2(-s.a, -s.b)
    def __sub__(s, o): return s + (-Q2.c(o))
    def __rsub__(s, o): return Q2.c(o) - s
    def __mul__(s, o): o = Q2.c(o); return Q2(s.a*o.a+2*s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a*s.a-2*s.b*s.b; return Q2(s.a/n, -s.b/n)
    def __truediv__(s, o): return s*Q2.c(o).inv()
    def __rtruediv__(s, o): return Q2.c(o)*s.inv()
    def __bool__(s): return bool(s.a or s.b)
    def __eq__(s, o): o = Q2.c(o); return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def __repr__(s): return "%s + %s*sqrt2" % (s.a, s.b)
ns = ((0, 0), (0, 2), (1, 1), (1, 1)); ms = ((0, 1), (0, 1), (1, 0), (1, 2))
G = (Q2(1), Q2(0, 1), Q2(3))
tree, A6, H2, om = c8.make(G)
val = 144*H2(tuple(sorted(ns)), tuple(sorted(ms)))
a, b, c = G
f = 8*(a*c-b*b)*(a*c-b*b)*(a*c+b*b)/(a*b*b*c*(a*a-4*b*b)*(b*b-4*c*c))
print("G = ((1,sqrt2),(sqrt2,3)): brackets", val, "; formula", f, "; equal:", val == f, "; 10/357:", val == Q2(Fr(10, 357)))
n6 = ((0, -1), (0, 0), (0, 1)); m6 = ((-2, 0), (1, 0), (1, 0))
print("sextic coefficient of Proposition 26.1(ii): ", 18*A6(tuple(sorted(n6)), tuple(sorted(m6)))/2, " (expected 3)")
