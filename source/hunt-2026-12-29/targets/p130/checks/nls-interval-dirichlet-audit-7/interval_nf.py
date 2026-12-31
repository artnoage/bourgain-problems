#!/usr/bin/env python3
"""Order-6 normal form of  i u_t = -u_xx + (b|u|^2 + f2|u|^4)u, Dirichlet on (0,pi), directly in the coordinates q_j (no reflection, no odd points),
exact rational arithmetic.  u = sqrt2 sum q_j sin jx,  H = sum j^2|q_j|^2 + <F(|u|^2)>, F(y) = b y^2/2 + f2 y^3/3,  i dq_j/dt = dH/d(conj q_j).
Z_6 = resonant part of H_6 + (1/2){H_4^nr, chi},  {H_2,chi} = -H_4^nr.
(1) compares the coefficients of I_i I_j I_l with (3.19);  (2) lists the resonant quadruple terms |q_l|^2 q_a q_b conj(q_c q_d)."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as cwr
from math import factorial
from collections import Counter, defaultdict
import sys
L = int(sys.argv[1]) if len(sys.argv) > 1 else 9

def S(ns):
    """mean value over the circle of the product of sin(n x), n in ns (even number)"""
    r = len(ns); t = 0
    for eps in product((1, -1), repeat=r):
        if sum(e*n for e, n in zip(eps, ns)) == 0:
            p = 1
            for e in eps: p *= e
            t += p
    return F(t, 2**r*(1 if r % 4 == 0 else -1))
memo = {}
def S4(a, b, c, d):
    k = tuple(sorted((a, b, c, d)))
    if k not in memo: memo[k] = S(k)
    return memo[k]
def mult(t):
    m = factorial(len(t))
    for v in Counter(t).values(): m //= factorial(v)
    return m
# H_4 = (b/2) <|u|^4> = (b/2)*4*sum_{ordered} q q qb qb S ; coefficient of the monomial q^{al} qb^{be}, al,be sorted pairs
def h4(al, be): return F(1, 2)*4*mult(al)*mult(be)*S4(*al, *be)
def h6(al, be): return F(1, 3)*8*mult(al)*mult(be)*S(al+be)
D = lambda al, be: sum(x*x for x in al)-sum(x*x for x in be)

def coeff_nf4(al, be):
    """coefficient of q^al qb^be (|al|=|be|=3) in (1/2){H_4^nr,chi}, b=1.   {F,G} = -i sum (d_q F d_qb G - d_qb F d_q G), chi = i H/D
       => (1/2) sum_j ( d_{q_j}H * d_{qb_j}(H/D) - d_{qb_j}H * d_{q_j}(H/D) )   (sums over the non-resonant monomials of H_4)"""
    tot = F(0)
    top = max(al+be)*3
    # first factor contains q_j (removed), second contains qb_j (removed)
    # monomial1 = q_j q_x | qb_y qb_z ; monomial2 = q_x' q_x'' | qb_j qb_y'  with {x,x',x''}=al, {y,z,y'}=be
    for x in set(al):
        rest = list(al); rest.remove(x); rest = tuple(sorted(rest))
        for y1 in set(be):
            rb = list(be); rb.remove(y1); rb = tuple(sorted(rb))
            for j in range(1, top+1):
                m1 = (tuple(sorted((j, x))), rb); m2 = (rest, tuple(sorted((j, y1))))
                d1, d2 = D(*m1), D(*m2)
                if d1 == 0 or d2 == 0: continue
                c1 = h4(*m1)*m1[0].count(j); c2 = h4(*m2)*m2[1].count(j)
                if c1 == 0 or c2 == 0: continue
                # d_q m1 * d_qb (m2/D2)  -  d_qb m2 * d_q (m1/D1)
                tot += F(1, 2)*c1*c2*(F(1, d2)-F(1, d1))
    return tot

def claim(i, j, l):
    """coefficient of I_i I_j I_l in (3.19), b=1"""
    c = Counter((i, j, l))
    if len(c) == 3: return F(0)
    if len(c) == 1: return F(-1, 32*i*i)
    (x, _), (y, _) = sorted(c.items(), key=lambda t: -t[1])      # x twice, y once
    return F(-1, 8)*(F(1, (y-x)**2)+F(1, (y+x)**2))

bad = 0; n = 0
for t in cwr(range(1, L+1), 3):
    n += 1
    v = coeff_nf4(t, t)
    if v != claim(*t): bad += 1; print('DIFFERENT', t, v, claim(*t))
print(f"f(y)=y: {n} coefficients of I_iI_jI_l, i<=j<=l<={L}: {bad} differences from (3.19)")

print("\nresonant terms with folded index a quadruple: coefficient of |q_l|^2 q_a q_b conj(q_c q_d) in Z_6")
print("   (a,b;c,d)   l : part of f(y)=y (times b^2), part of f2 y^2 (times f2)")
def quads(B):
    sq = defaultdict(list)
    for x in range(1, B+1):
        for y in range(x, B+1): sq[x*x+y*y].append((x, y))
    for v in sq.values():
        for i in range(len(v)):
            for k in range(i+1, len(v)):
                (a, b), (c, d) = v[i], v[k]
                yield (a, b, c, d) if a < c else (c, d, a, b)
nz = 0
for a, b, c, d in sorted(quads(max(L, 14))):
    for l in range(1, max(L, 14)+1):
        al, be = tuple(sorted((a, b, l))), tuple(sorted((c, d, l)))
        v4, v6 = coeff_nf4(al, be), h6(al, be)
        if v4 != 0: nz += 1
        if v6 != 0 or v4 != 0: print(f"   ({a},{b};{c},{d})  {l}: {v4}, {v6}")
print("non-vanishing coefficients for f(y)=y:", nz)
print("\nmirrored terms (k != 0, kappa = 0): coefficients of I_i I_j I_{i+j} in <|u|^6>/3 minus those of the k=0 part 2m^3-3m sum|u_n|^4+(4/3)sum|u_n|^6")
for i, j in ((1, 1), (1, 2), (2, 2), (1, 3), (2, 3)):
    t = tuple(sorted((i, j, i+j)))
    c = Counter(t)
    # k=0 part in terms of I: m = sum I, |u_{+-j}|^2 = I_j/2
    k0 = F(2)*mult(t)
    for x in c:                                            # -3 m * sum_n |u_n|^4 = -3 m * sum_j I_j^2/2
        if c[x] >= 2: k0 -= F(3, 2)
    if len(c) == 1: k0 += F(4, 3)*F(2, 8)
    print(f"   I_{i} I_{j} I_{i+j}: {h6(t, t)-k0}")
