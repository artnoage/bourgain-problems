#!/usr/bin/env python3
"""Exact Birkhoff normal form of KdV up to degree 4 on modes |k|<=N (intermediate modes unrestricted), from scratch.
u=sum_{k!=0} c_k e^{2 pi i k x},  H=1/2 int u_x^2 + int u^3,  dot c_k = 2 pi i k dH/dc_{-k}.
We put w=2 pi and factor powers of w out exactly:
  H2 = (w^2/2) sum k^2 c_k c_-k ,  H3 = sum c_k c_l c_n (k+l+n=0)
  {F,G} = sum_j i w j F_{c_j} G_{c_-j},  dF/dt={F,G} for the flow of G.
A polynomial is a dict: sorted tuple of modes -> Fraction; prefactors in i and w are tracked by hand below.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from collections import defaultdict
import sys

def poly_add(P, mon, c):
    mon = tuple(sorted(mon)); P[mon] += c
    if P[mon] == 0: del P[mon]

def H3(K):
    P = defaultdict(Fr)
    for k in range(-K, K+1):
        for l in range(-K, K+1):
            n = -k-l
            if k and l and n and abs(n) <= K: poly_add(P, (k, l, n), Fr(1))
    return P
def deriv(P):
    """dict mode -> polynomial dP/dc_mode"""
    D = defaultdict(lambda: defaultdict(Fr))
    for mon, c in P.items():
        for k in set(mon):
            mult = mon.count(k); m = list(mon); m.remove(k)
            D[k][tuple(m)] += c*mult
    return D

def run(N):
    K = 2*N                                # intermediate mode j=l+n of two modes <=N is <=2N
    h3 = H3(K)
    # chi = H3-coefficients / ( i w^3 (k^3+l^3+n^3) )  so that {chi,H2}=H3.  (flow of H2: c_k -> e^{i w^3 k^3 t} c_k)
    chi = {m: c/Fr(sum(x**3 for x in m)) for m, c in h3.items()}       # true chi = (1/(i w^3)) * this
    assert all(sum(x**3 for x in m) == 3*m[0]*m[1]*m[2] for m in h3)
    dh, dchi = deriv(h3), deriv(chi)
    # 1/2 {H3,chi} = 1/2 sum_j i w j H3_{c_j} chi_{c_-j} ;  i w/(i w^3) = 1/w^2
    Q = defaultdict(Fr)
    for j in range(-K, K+1):
        if j == 0: continue
        for m1, a in dh[j].items():
            if max(map(abs, m1)) > N: continue
            for m2, b in dchi[-j].items():
                if max(map(abs, m2)) > N: continue
                poly_add(Q, m1+m2, Fr(j, 2)*a*b)
    # average over the flow of H2: keep only sum k^3 = 0
    res = {m: c for m, c in Q.items() if sum(x**3 for x in m) == 0}
    # all resonant monomials must be products |c_a|^2|c_b|^2
    nonint = [m for m in res if sorted(abs(x) for x in m)[0:1]*0 or sorted(m) != sorted([-x for x in m])]
    diag, mixed = {}, {}
    for a in range(1, N+1):
        for b in range(a, N+1):
            key = tuple(sorted((a, -a, b, -b)))
            c = res.get(key, Fr(0))
            # |c_a|^2|c_b|^2 = w^2 a b I_a I_b ; so coefficient of I_a I_b is c*a*b (times w^2/w^2=1)
            (diag if a == b else mixed)[(a, b)] = c*a*b
    others = [m for m in res if m not in {tuple(sorted((a, -a, b, -b))) for a in range(1, N+1) for b in range(1, N+1)}]
    return diag, mixed, nonint, others

for N in (1, 2, 3, 5, 8, 12):
    diag, mixed, nonint, others = run(N)
    print("N=%2d: diagonal coefficients of I_k^2:" % N, sorted(set(diag.values())),
          "| mixed coefficients of I_a I_b:", sorted(set(mixed.values())),
          "| other resonant monomials:", len(others), "| not of the form |c|^2|c|^2:", len(nonint))
    assert set(diag.values()) == {Fr(-3)} and set(mixed.values()) <= {Fr(0)} and not others and not nonint
print("quartic normal form = -3 sum I_k^2, no mixed terms: exact, for |k|<=12")
