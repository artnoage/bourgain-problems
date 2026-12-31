#!/usr/bin/env python3
"""Independent exact check of (3.19): the part of degree 6 of the normal form of
   H(q) = sum j^2 |q_j|^2 + (b/2) avg|u|^4,  u = sqrt2 sum q_j sin(jx)      (b = 1)
which depends only on the actions I_j = |q_j|^2.  Everything is done in the q-variables (Dirichlet tensor),
not on the circle: no index k, no mirrored pairs, no mass trick are used.  Rational arithmetic.

Degree 6 resonant part = 1/2 {Q, F}, Q = nonresonant part of the quartic, F = sum Q_lambda X^lambda/(i D).
As in the text  1/2{Q,F} = - Re sum_n conj(G_n) G_n^D ,  G_n = d Q/d conj(q_n) (b = 1).
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations_with_replacement as cwr
import sys
L = int(sys.argv[1]) if len(sys.argv) > 1 else 12

def cc(p, r):          # avg cos(px) cos(rx) over the circle
    p, r = abs(p), abs(r)
    return F(0) if p != r else (F(1) if p == 0 else F(1, 2))

def T(i, j, k, l):     # avg of (sqrt2)^4 sin i sin j sin k sin l
    return cc(i-j, k-l) - cc(i-j, k+l) - cc(i+j, k-l) + cc(i+j, k+l)

# diagonal check: quartic action part (b/2)*(sum of T_{ijij} multiplicities) = m^2 - (1/4) sum I_j^2
for i in range(1, L+1):
    for j in range(1, L+1):
        t = T(i, j, i, j)
        assert t == (F(3, 2) if i == j else F(1)), (i, j, t)

# resonant quartic terms with nonzero T are trivial: check up to L
bad = 0
for (i, j) in cwr(range(1, 3*L+1), 2):
    s = i*i + j*j
    for (k, l) in cwr(range(1, 3*L+1), 2):
        if k*k + l*l == s and (i, j) != (k, l) and T(i, j, k, l) != 0: bad += 1
print("nontrivial resonant quartic terms with T != 0 (modes <= %d): %d" % (3*L, bad))

Z = defaultdict(F)
for n in range(1, 3*L+1):
    G = []             # list of ((a,a'),c,coef,D)
    for (a, a2) in cwr(range(1, L+1), 2):
        mult = 1 if a == a2 else 2
        for c in range(1, L+1):
            t = T(a, a2, c, n)
            if t == 0: continue
            D = n*n + c*c - a*a - a2*a2
            if D == 0: continue            # resonant = diagonal part, not in Q
            G.append(((a, a2), c, mult*t, D))
    # match conj(G) * G^D with zero index in the q-variables
    byKey = defaultdict(list)
    for (p, c, t, D) in G:
        idx = defaultdict(int)
        idx[p[0]] += 1; idx[p[1]] += 1; idx[c] -= 1
        key = tuple(sorted((k, v) for k, v in idx.items() if v))
        byKey[key].append((p, c, t, D))
    for lst in byKey.values():
        for (p, c, t, D) in lst:
            for (p2, c2, t2, D2) in lst:
                # monomial conj(q_p0 q_p1) q_c * q_p2.. conj(q_c2): actions
                modes = sorted([p[0], p[1], c2])
                assert modes == sorted([p2[0], p2[1], c])
                Z[tuple(modes)] -= t*t2/D2

def Z319(i, j, l):
    """coefficient of I_i I_j I_l (sorted) in (3.19), b = 1"""
    if i == j == l: return -F(1, 32*i*i)
    if i != j and j != l and i != l: return F(0)
    if i == j: a, h = i, l
    else:      a, h = j, i
    return -F(1, 8)*(F(1, (a-h)**2)+F(1, (a+h)**2))

mism = 0; cnt = 0
for key in cwr(range(1, L+1), 3):
    cnt += 1
    if Z.get(key, F(0)) != Z319(*key):
        mism += 1
        if mism < 10: print("mismatch", key, Z.get(key, F(0)), Z319(*key))
print(f"compared {cnt} coefficients I_i I_j I_l with i<=j<=l<={L}: mismatches = {mism}")
