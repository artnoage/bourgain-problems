#!/usr/bin/env python3
"""First agent, Lemma 31.2: exact test of the coefficient of the octet
  a, a+2q, a+p+q, a+p+q ; a+q, a+q, a+p, a+p+2q      (outer variables: n's and m's of a resonant monomial of degree eight)
in Z_8 = 1/3{{H_4,chi},chi} + 1/6{{Z_4,chi},chi}, d = 2, lambda = 1, for random integer vectors a, p, q and random rational G.
The programme `make` of check_p5_order8.py computes the symmetrized coefficient H2 by brackets and, independently, the coefficient by trees;
the number of orderings of (n,n',n'',n'') and of (m,m,m',m'') is 12*12 = 144.
Prediction: the formula of Proposition 26.1(i) with the Gram matrix (A,B,C) = (<Gp,p>, <Gp,q>, <Gq,q>)."""
from fractions import Fraction as Fr
from collections import Counter
from math import factorial
import random
from check_p5_order8 import make, formula
random.seed(2026)
def orders(l):
    r = factorial(len(l))
    for c in Counter(l).values(): r //= factorial(c)
    return r
done = 0; trees = 0
while done < 40:
    p, q, a = [(random.randint(-3, 3), random.randint(-3, 3)) for _ in range(3)]
    if p[0]*q[1]-p[1]*q[0] == 0: continue
    G = tuple(Fr(random.randint(20, 90), random.randint(7, 40)) for _ in range(3))
    if random.random() < .5: G = (G[0], -G[1], G[2])
    if G[0]*G[2]-G[1]**2 <= 0: continue
    ip = lambda u, v: G[0]*u[0]*v[0]+G[1]*(u[0]*v[1]+u[1]*v[0])+G[2]*u[1]*v[1]
    A, B, C = ip(p, p), ip(p, q), ip(q, q)
    if 0 in (A*B*B*C, A*A-4*B*B, B*B-4*C*C): continue
    L = lambda s, t: (a[0]+s*p[0]+t*q[0], a[1]+s*p[1]+t*q[1])
    ns = tuple(sorted([L(0, 0), L(0, 2), L(1, 1), L(1, 1)])); ms = tuple(sorted([L(0, 1), L(0, 1), L(1, 0), L(1, 2)]))
    assert orders(ns) == 12 and orders(ms) == 12 and not set(ns) & set(ms)
    # affine invariance: sums of n, and of n(x)n, agree, so the octet is resonant for every G
    for f in (lambda n: n[0], lambda n: n[1], lambda n: n[0]**2, lambda n: n[0]*n[1], lambda n: n[1]**2):
        assert sum(map(f, ns)) == sum(map(f, ms))
    tree, A6, H2, om = make(G)
    # genericity with respect to non-zero divisors (not all G satisfy (A1); skip G with an accidental zero divisor)
    try: c = 144*H2(ns, ms)
    except ZeroDivisionError: continue
    # Z_4 in this program contains only trivial quadruples; accidental quartic resonances would give Omega = 0 above
    assert c == formula((A, B, C)) != 0
    if done < 12: assert tree(ns, ms)/4 == c; trees += 1
    done += 1
print("octets tested:", done, "(brackets), of these also with trees:", trees, "; all equal to the formula with the Gram matrix of (p,q), all non-zero")
