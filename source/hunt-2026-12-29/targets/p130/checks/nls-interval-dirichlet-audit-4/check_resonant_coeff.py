#!/usr/bin/env python3
"""Coefficient of the resonant monomials |q_l|^2 q_a q_b conj(q_c q_d) (a^2+b^2=c^2+d^2) in the sextic normal form, exact.
(1) f = b y: contribution of (1/2){Q,F}, Q = nonresonant quartic part: must be 0 (integrability of the cubic equation).
(2) f = f2 y^2: (f2/3) avg|u|^6 gives directly  (f2/3)*mult*avg(...): does not decay for a -> infinity."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
def cc(p, r):
    p, r = abs(p), abs(r)
    return F(0) if p != r else (F(1) if p == 0 else F(1, 2))
def T(i, j, k, l): return cc(i-j, k-l)-cc(i-j, k+l)-cc(i+j, k-l)+cc(i+j, k+l)
def coeff_cubic(Q1, Q2):
    """monomial prod_{x in Q1} q_x prod_{y in Q2} conj q_y, |Q1|=|Q2|=3; -(1/2) sum_n (conj(G_n) G_n^D + cc)"""
    tot = F(0)
    seen = set()
    for i3 in range(3):                    # G^D_n: q_x q_x' conj(q_y); conj(G_n): conj(q_y' q_y'') q_x''
        for j1 in range(3):
            x2 = Q1[i3]; pair = tuple(sorted(Q1[:i3]+Q1[i3+1:])); y = Q2[j1]; yp = tuple(sorted(Q2[:j1]+Q2[j1+1:]))
            if (x2, pair, y, yp) in seen: continue
            seen.add((x2, pair, y, yp))
            for n in range(1, sum(Q1)+sum(Q2)+1):
                t1 = T(pair[0], pair[1], y, n); t2 = T(yp[0], yp[1], x2, n)
                if t1 == 0 or t2 == 0: continue
                m1 = 1 if pair[0] == pair[1] else 2; m2 = 1 if yp[0] == yp[1] else 2
                D1 = n*n+y*y-pair[0]**2-pair[1]**2; D2 = n*n+x2*x2-yp[0]**2-yp[1]**2
                if D1 == 0 or D2 == 0: continue      # not in Q
                tot -= F(1, 2)*m1*m2*t1*t2*(F(1, D1)+F(1, D2))
    return tot
def avg6(ms):
    """avg of prod sqrt2 sin(m x), six factors"""
    s = F(0)
    for e in product((1, -1), repeat=6):
        if sum(x*y for x, y in zip(e, ms)) == 0:
            p = 1
            for x in e: p *= x
            s += p
    return -s/8                            # (sqrt 2)^6/(2i)^6 = 8/(-64)
def coeff_f2(Q1, Q2):
    def mult(Q):
        c = Counter(Q); r = 6
        for v in c.values():
            for k in range(2, v+1): r //= k
        return r
    return F(1, 3)*mult(Q1)*mult(Q2)*avg6(list(Q1)+list(Q2))
quads = [(1, 8, 4, 7), (1, 7, 5, 5), (2, 9, 6, 7), (2, 11, 5, 10), (10, 35, 13, 34), (7, 23, 17, 17)] + [(a, 3*a+5, a+3, 3*a+4) for a in (100, 1000)]
allz = True
for (a, b, c, d) in quads:
    row = []
    for l in (1, 2, 3):
        cu = coeff_cubic((l, a, b), (l, c, d)); allz &= cu == 0
        row.append(f"l={l}: cubic {cu}, f2: {coeff_f2((l, a, b), (l, c, d))}")
    print((a, b, c, d), "; ".join(row), flush=True)
print("all cubic coefficients vanish:", allz)

# (3) near-diagonal entries: coefficient of I_i I_j I_h (different modes) in (1/3) avg|u|^6 is 12 - 3*[one mode is the sum of the other two];
#     12 I_i I_j I_h belongs to a multiple of m^3.  So d^2 h_0/dI_i dI_j contains -3 f2 (I_|i-j| + I_(i+j)): no decay along the diagonal.
ok = True
for i in range(1, 10):
    for j in range(i+1, 10):
        for h in range(j+1, 19):
            ok &= coeff_f2((i, j, h), (i, j, h)) == 12-3*(h == i+j)
print("coefficient of I_i I_j I_h in (1/3) avg|u|^6 = 12 - 3*[h = i+j] for i<j<h, i,j<=9:", ok)
ok = all(coeff_f2((l, l, h), (l, l, h)) - coeff_f2((1, 1, 7), (1, 1, 7)) == (F(-3, 4) if h == 2*l else 0) for l in range(1, 8) for h in range(1, 20) if h != l)
print("coefficient of I_l^2 I_h: additional term -3/4 exactly for h = 2l:", ok)
