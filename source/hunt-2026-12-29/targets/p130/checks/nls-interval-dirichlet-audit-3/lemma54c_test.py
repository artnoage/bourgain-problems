#!/usr/bin/env python3
"""Lemma 5.4(c), Lemma 5.5: exact tests (integers / fractions).
 1  the combinatorial identity behind the grouping of the four modes of a quadruple:
    if lambda' has no letter of the modes +-j, then the coefficient of X^{lambda'} in d h_0/d I_j is
       (1/2) r(r-1) N(lambda') [ P(l'+(j,+-)) + P(l'+(-j,+-)) - P(l'+{(j,+),(-j,-)}) - P(l'+{(-j,+),(j,-)}) ],
    with a prefactor that does not depend on j;  in general  d X^lambda/d I_j = (1/(2 t_j)) sum over the t_j^2 pairs of +- X^{lambda - pair}.
 2  second derivatives in the same way
 3  worst case of Lemma 3.11(b): the largest value of the sum which is allowed by (3.6), c_0 = 0, |P| <= B, against 40 B q^8 kappa.z
 4  the explicit terms of degree 6 (3.19) against (5.x): sum_j kappa_j G_l(j^2)
"""
import itertools, random, math
from fractions import Fraction as F
from collections import Counter, defaultdict
random.seed(7)
fact = math.factorial
def orderings(c):
    x = fact(sum(c.values()))
    for v in c.values(): x //= fact(v)
    return x
def key(c): return tuple(sorted(c.items()))
def folded_t(c, N):
    """t_j = number of letters (+-j,+); None if the folded index is not 0"""
    t = []
    for j in range(1, N+1):
        p = c[(j, 1)]+c[(-j, 1)]; m = c[(j, -1)]+c[(-j, -1)]
        if p != m: return None
        t.append(p)
    return tuple(t)
def sign(c):
    """X^lambda at an odd point = sign * prod (I_j/2)^{t_j}: u_{-j} = -u_j"""
    return -1 if sum(v for (m, s), v in c.items() if m < 0) % 2 else 1

def part12(N, r):
    lets = [(m, s) for m in range(-N, N+1) if m for s in (1, -1)]
    P = {}
    H = defaultdict(F)                                      # polynomial in x_j = I_j/2 : exponent tuple -> coefficient
    mirr = 0
    for c in itertools.combinations_with_replacement(lets, r):
        if sum(s for _, s in c) or sum(m*s for m, s in c): continue
        cc = Counter(c); t = folded_t(cc, N)
        if t is None: continue
        a = F(random.randint(-10**6, 10**6), random.randint(1, 1000)); P[key(cc)] = a
        k = Counter()
        for (m, s), v in cc.items(): k[m] += s*v
        mirr += any(k.values())
        H[t] += orderings(cc)*a*sign(cc)
    n1 = n2 = 0
    for j in range(1, N+1):
        dH = defaultdict(F)                                 # d/dI_j = (1/2) d/dx_j
        for t, a in H.items():
            if t[j-1]:
                u = list(t); u[j-1] -= 1; dH[tuple(u)] += F(t[j-1], 2)*a
        # all lambda' with r-2 letters
        R = defaultdict(F); G = defaultdict(F)
        for c in itertools.combinations_with_replacement(lets, r-2):
            if sum(s for _, s in c): continue
            cc = Counter(c); t = folded_t(cc, N)
            if t is None: continue
            for q_, (pair, sg) in enumerate(((((j, 1), (j, -1)), 1), (((-j, 1), (-j, -1)), 1), (((j, 1), (-j, -1)), -1), (((-j, 1), (j, -1)), -1))):
                lam = Counter(cc); lam.update(pair); a = P.get(key(lam))
                if a is None: continue
                # general formula: N(lambda) mult_+ mult_- /(2 t_j)
                tj = t[j-1]+1
                G[t] += F(orderings(lam)*lam[pair[0]]*lam[pair[1]], 2*tj)*a*sg*sign(cc)
                assert orderings(lam)*lam[pair[0]]*lam[pair[1]] == r*(r-1)*orderings(cc)*1
                if t[j-1] == 0: R[t] += F(r*(r-1), 2)*orderings(cc)*a*sg*sign(cc)
            n1 += 1
        for t in set(dH) | set(G): assert dH.get(t, F(0)) == G.get(t, F(0)), ("general", j, t)
        for t in set(dH) | set(R):
            if t[j-1] == 0: assert dH.get(t, F(0)) == R.get(t, F(0)), ("special", j, t); n2 += 1
    return len(P), mirr, n1, n2
print("1  identity for the first derivative (N=3, r=4,6,8):", [part12(3, r) for r in (4, 6, 8)])
print("   (N=5, r=6):", part12(5, 6), "= (#lambda with kappa=0, of these with k != 0, #lambda', #coefficients)")
# Remark: N(lambda) mult_+ mult_- = r(r-1) N(lambda') holds for every pair, so the prefactor in the general formula is r(r-1)N(lambda')/(2 t_j).

# ---------------------------------------------------------------- 3
def quadruples(B):
    for b in range(2, B+1):
        for c in range(1, b):
            for dd in range(max(c, int((b*b-c*c)**0.5)), b):
                a2 = c*c+dd*dd-b*b
                if a2 <= 0: continue
                a = math.isqrt(a2)
                if a*a == a2 and a < c: yield a, b, c, dd
Q = list(quadruples(400))
worst = (F(0),)
for (a, b, c, dd) in Q:
    kz = F(1, a*a)+F(1, b*b)-F(1, c*c)-F(1, dd*dd)
    k4 = F(1, a**4)+F(1, b**4)-F(1, c**4)-F(1, dd**4)
    k6 = F(1, a**6)+F(1, b**6)+F(1, c**6)+F(1, dd**6)
    for q in range(4, 41):
        up = min(F(8), 2*q**4*kz+2*q**8*k4+2*q**12*k6)           # |2 c_2 .| + |2 c_4 .| + remainders (3.18); and 8B trivially
        rat = up/(q**8*kz)
        if rat > worst[0]: worst = (rat, a, b, c, dd, q)
print("3  Lemma 3.11(b), worst ratio of what (3.6) allows to q^8 kappa.z: %.4f (text: 40) at" % worst[0], worst[1:], "; quadruples:", len(Q))
assert worst[0] <= 40

# ---------------------------------------------------------------- 4
w = F(0); cnt = 0
for (a, b, c, dd) in Q[:4000]:
    kz = F(1, a*a)+F(1, b*b)-F(1, c*c)-F(1, dd*dd)
    for l in list(range(1, 30))+[a-1, a+1, b+1, c+1]:
        if l < 1 or l in (a, b, c, dd): continue
        G = lambda j: F(1, (j-l)**2)+F(1, (j+l)**2)
        S = G(a)+G(b)-G(c)-G(dd)
        if l < a: assert S >= 2*kz                              # (3.20)
        assert abs(S) <= 40*(6*l)**8*kz; w = max(w, abs(S)/(kz*l**8)); cnt += 1
print("4  explicit terms of degree 6:", cnt, "cases; max |sum kappa_j G_l(j^2)|/(l^8 kappa.z) = %.4f" % w)
