#!/usr/bin/env python3
"""First agent, Section 30.7: exact test of formula (30.10) by polynomial brackets (d = 1, G = 1, lambda = 1).
Brackets: {P,Q} = -i sum_l (d_{u_l}P d_{ubar_l}Q - d_{ubar_l}P d_{u_l}Q); then {u,Lambda} = -i n^2 u, i.e. (1.3) of Part 1, and u' = {u,H}.
All polynomials are stored as dictionaries (sorted n, sorted m) -> (re, im) with rational numbers. The outer modes are 0,...,8;
the inner modes run over all integers which can occur."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
from collections import defaultdict
modes = list(range(0, 9))
R = range(-14, 22)                      # contains all n1+n2-m1 with outer modes
def add(D, k, c):
    a = D[k]; D[k] = (a[0]+c[0], a[1]+c[1])
def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
H4 = {}                                  # full coefficient of each monomial in (1/2) sum v v vb vb
for n in cwr(R, 2):
    for m in cwr(R, 2):
        if sum(n) == sum(m):
            H4[(n, m)] = (Fr(1, 2)*(1 if n[0] == n[1] else 2)*(1 if m[0] == m[1] else 2), Fr(0))
def Om(n, m): return sum(x*x for x in n)-sum(x*x for x in m)
chi = {k: mul((Fr(0), Fr(1, Om(*k))), c) for k, c in H4.items() if Om(*k) != 0}     # i c / Omega
Z4 = {k: c for k, c in H4.items() if Om(*k) == 0}
def rem(t, x): t = list(t); t.remove(x); return tuple(t)
def bracket6(P, Q, target_ok):
    """{P,Q} for quartic P, Q; only monomials with outer indices accepted by target_ok."""
    byu, byb = defaultdict(list), defaultdict(list)
    for (n, m), c in Q.items():
        for l in set(n): byu[l].append((rem(n, l), m, (c[0]*n.count(l), c[1]*n.count(l))))
        for l in set(m): byb[l].append((n, rem(m, l), (c[0]*m.count(l), c[1]*m.count(l))))
    out = defaultdict(lambda: (Fr(0), Fr(0)))
    for (n, m), c in P.items():
        for l in set(n):                 # -i d_{u_l}P d_{ub_l}Q
            n1 = rem(n, l)
            if not (target_ok(n1) and target_ok(m)): continue
            for (n2, m2, c2) in byb[l]:
                if target_ok(n2) and target_ok(m2):
                    add(out, (tuple(sorted(n1+n2)), tuple(sorted(m+m2))), mul((Fr(0), Fr(-n.count(l))), mul(c, c2)))
        for l in set(m):                 # +i d_{ub_l}P d_{u_l}Q
            m1 = rem(m, l)
            if not (target_ok(n) and target_ok(m1)): continue
            for (n2, m2, c2) in byu[l]:
                if target_ok(n2) and target_ok(m2):
                    add(out, (tuple(sorted(n+n2)), tuple(sorted(m1+m2))), mul((Fr(0), Fr(m.count(l))), mul(c, c2)))
    return out
S = set(modes); ok = lambda t: all(x in S for x in t)
A = bracket6(H4, chi, ok); B = bracket6(Z4, chi, ok)
res = {}
for D in (A, B):
    for k, c in D.items():
        if Om(*k) == 0:
            r = res.get(k, (Fr(0), Fr(0))); res[k] = (r[0]+c[0]/2, r[1]+c[1]/2)
nonzero = {k: c for k, c in res.items() if c != (0, 0)}
pred = {}
for a in modes:
    for b in modes:
        if a != b: pred[(tuple(sorted((a, a, b))),)*2] = (-Fr(1, 2)/(a-b)**2, Fr(0))
print("resonant sextic monomials with outer modes", modes, ":", len(res), " non-zero:", len(nonzero))
print("equal to (30.10):", nonzero == pred, "; resonant part of {Z4,chi} zero:", all(c == (0, 0) for k, c in B.items() if Om(*k) == 0))
print("phase-dependent resonant monomials which were tested:", sorted({(k[0], k[1]) for k in res if k[0] != k[1]})[:8])
print("example |w0|^4|w1|^2:", res[((0, 0, 1), (0, 0, 1))][0], " |w0|^2|w1|^2|w2|^2:", res[((0, 1, 2), (0, 1, 2))][0], " |w0|^6:", res.get(((0, 0, 0), (0, 0, 0)), (0, 0))[0])
