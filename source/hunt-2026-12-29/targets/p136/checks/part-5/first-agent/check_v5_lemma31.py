#!/usr/bin/env python3
"""First agent, Part 5: independent exact test of Lemma 31.1 and Lemma 31.2 (tests only; I also checked the proofs by hand).

Left side.  The coefficient of a monomial in (1/3){{H_4,chi},chi}+(1/6){{Z_4,chi},chi} is computed with monomials, i.e. with
multisets of indices and honest derivatives (d/dv_l of v_l^k = k v_l^(k-1)).  No labelled factors, no chains, no factor 1/nu:
     coeff_v( dP/dv_l * dQ/dvbar_l ) = sum over the splittings v = b*c into monomials of (b_l+1) p(b v_l) (c_l'+1) q(c vbar_l).
Right side.  (2 lambda^3/nu) sum over unordered pairs of disjoint triples of labelled factors of 1/(D(E) D(E')).

Part 1: octets without common index with equal second moments (S = 0), d = 1, 2, 3, random rational G, all possible nu.
Part 2: octets which are resonant only for a special G (S != 0; there (DC) fails), also with trivial and non-trivial middle quadruples.
Part 3: the octets of Lemma 31.2 with A, B, C as variables (field of rational functions): tables, S_1, S_1', S_2, result."""
import random, sys, time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement as cwr, product
from math import factorial

random.seed(20261231)
add = lambda *v: tuple(map(sum, zip(*v)))
neg = lambda v: tuple(-x for x in v)
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))

def submultisets(t, k):
    return set(combinations(t, k))                       # t sorted, so equal sub-multisets give equal tuples

def minus(t, s):
    c = Counter(t); c.subtract(Counter(s)); return tuple(sorted(c.elements()))

class Alg:
    """polynomials with Gauss coefficients; an element is a function (n,m) -> (re, im) on sorted tuples."""
    def __init__(self, om, zero, one, lam):
        self.om, self.zero, self.one, self.mu = om, zero, one, lam/2
        self.c4 = {}
        self.stat = Counter()
    def mult(self, t):
        return 1 if t[0] == t[1] else 2
    def H4(self, n, m):
        return (self.mu*(self.mult(n)*self.mult(m)), self.zero)
    def Z4(self, n, m):
        return (self.mu*(self.mult(n)*self.mult(m)), self.zero) if n == m else (self.zero, self.zero)
    def chi(self, n, m):
        if n == m: return (self.zero, self.zero)
        O = self.om(n[0]) + self.om(n[1]) - self.om(m[0]) - self.om(m[1])
        if not O: raise ZeroDivisionError
        return (self.zero, self.mu*(self.mult(n)*self.mult(m))/O)
    def bracket(self, P, dp, Q):
        """{P,Q}, P of degree 2 dp, Q quartic; {P,Q} = -i sum_l (P_{v_l} Q_{vbar_l} - P_{vbar_l} Q_{v_l})"""
        memo = {}
        def R(n, m):
            if (n, m) in memo: return memo[n, m]
            re, im = self.zero, self.zero
            # derivative of P by v_l, of Q by vbar_l: Q has the outer factors c = (2 n's, 1 m)
            for cn in submultisets(n, 2):
                for cm in submultisets(m, 1):
                    l = sub(add(*cn), cm[0])
                    bn, bm = minus(n, cn), minus(m, cm)
                    a = P(tuple(sorted(bn + (l,))), bm); b = Q(cn, tuple(sorted(cm + (l,))))
                    f = (bn.count(l) + 1)*(cm.count(l) + 1)
                    x = a[0]*b[0] - a[1]*b[1]; y = a[0]*b[1] + a[1]*b[0]
                    re, im = re + y*f, im - x*f           # times -i
            for cn in submultisets(n, 1):
                for cm in submultisets(m, 2):
                    l = sub(add(*cm), cn[0])
                    bn, bm = minus(n, cn), minus(m, cm)
                    a = P(bn, tuple(sorted(bm + (l,)))); b = Q(tuple(sorted(cn + (l,))), cm)
                    f = (bm.count(l) + 1)*(cn.count(l) + 1)
                    x = a[0]*b[0] - a[1]*b[1]; y = a[0]*b[1] + a[1]*b[0]
                    re, im = re - y*f, im + x*f           # times +i
            memo[n, m] = (re, im)
            return re, im
        return R
    def left(self, n, m):
        A = self.bracket(self.bracket(self.H4, 2, self.chi), 3, self.chi)(n, m)
        B = self.bracket(self.bracket(self.Z4, 2, self.chi), 3, self.chi)(n, m)
        assert not A[1] and not B[1]
        return A[0]/3 + B[0]/6

def nu(n, m):
    r = 1
    for c in list(Counter(n).values()) + list(Counter(m).values()): r *= factorial(c)
    return r

def right(n, m, ip, lam, zero, parts=False):
    F = [(x, 0) for x in n] + [(x, 1) for x in m]
    tri = []
    for t in combinations(range(8), 3):
        k = [F[i][1] for i in t]
        if sum(k) in (0, 3): continue
        odd = [i for i in t if k.count(F[i][1]) == 1][0]
        x, xx = [F[i][0] for i in t if i != odd]; y = F[odd][0]
        tri.append((set(t), sum(k), ip(sub(x, y), sub(xx, y))))
    S = {(1, 1): zero, (2, 2): zero, (1, 2): zero}; cnt = Counter(); triv = 0
    for a, b in combinations(tri, 2):
        if a[0] & b[0]: continue
        key = tuple(sorted((a[1], b[1]))); cnt[key] += 1
        S[key] += 1/(a[2]*b[2])
        M = [i for i in range(8) if i not in a[0] | b[0]]
    tot = S[1, 1] + S[2, 2] + S[1, 2]
    val = tot*(2*lam**3)/nu(n, m)
    return (val, S, cnt) if parts else val

def form(G):
    d = len(G)
    return lambda u, v: sum(G[i][j]*u[i]*v[j] for i in range(d) for j in range(d))

def rndG(d):
    G = [[Fr(0)]*d for _ in range(d)]
    for i in range(d):
        for j in range(i + 1):
            G[i][j] = G[j][i] = Fr(random.randint(-10**6, 10**6), random.randint(10**5, 10**6))
    return G                                              # positivity plays no role for the identity

def octets(d, R):
    pts = list(product(range(-R, R + 1), repeat=d))
    if d == 3: pts = [p for p in pts if sum(map(abs, p)) <= 2]
    D = defaultdict(list)
    for S in cwr(pts, 4):
        key = (add(*S),) + tuple(sum(x[i]*x[j] for x in S) for i in range(d) for j in range(i + 1))
        D[key].append(S)
    for L in D.values():
        for a, b in combinations(L, 2):
            if not set(a) & set(b): yield a, b

t0 = time.time()
print("Part 1: S = 0, lambda random")
for d, R, per in ((1, 9, 12), (2, 2, 14), (3, 1, 10)):
    by = defaultdict(list)
    for a, b in octets(d, R): by[nu(a, b)].append((a, b))
    res = Counter(); zero = 0
    for k, L in sorted(by.items()):
        for a, b in random.sample(L, min(per, len(L))):
            if random.random() < .5: a, b = b, a
            while True:
                G = rndG(d); lam = Fr(random.randint(1, 50), 7)*random.choice((1, -1)); ip = form(G)
                try: l = Alg(lambda x: ip(x, x), Fr(0), Fr(1), lam).left(tuple(sorted(a)), tuple(sorted(b))); break
                except ZeroDivisionError: continue
            r = right(a, b, ip, lam, Fr(0))
            res[k, l == r] += 1; zero += (l == 0)
    print(f"  d={d}: octets without common index in the box: {sum(map(len, by.values()))}, tested (nu, equal): {dict(res)}, value 0: {zero}   [{time.time()-t0:.1f} s]", flush=True)

print("Part 2: resonant only for a special G (S != 0)")
res = Counter()
while sum(res.values()) < 60:
    d = random.choice((2, 3))
    n = tuple(tuple(random.randint(-2, 2) for _ in range(d)) for _ in range(4))
    if random.random() < .5: n = (n[0], n[0], n[1], n[2])
    if random.random() < .2: n = (n[0], n[0], n[0], n[2])
    m = [tuple(random.randint(-2, 2) for _ in range(d)) for _ in range(3)]
    if random.random() < .5: m[1] = m[0]
    m.append(sub(add(*n), add(*m))); m = tuple(m)
    if set(n) & set(m): continue
    S = {(i, j): sum(x[i]*x[j] for x in n) - sum(x[i]*x[j] for x in m) for i in range(d) for j in range(d)}
    if not S[0, 0]: continue
    G = rndG(d); rest = sum(G[i][j]*S[i, j] for i in range(d) for j in range(d) if (i, j) != (0, 0))
    G[0][0] = -rest/S[0, 0]; ip = form(G); lam = Fr(3, 5)
    assert sum(ip(x, x) for x in n) == sum(ip(x, x) for x in m)
    try: l = Alg(lambda x: ip(x, x), Fr(0), Fr(1), lam).left(tuple(sorted(n)), tuple(sorted(m)))
    except ZeroDivisionError: continue
    r = right(n, m, ip, lam, Fr(0)); res[nu(n, m), l == r] += 1
print(f"  tested (nu, equal): {dict(res)}   [{time.time()-t0:.1f} s]", flush=True)

print("Part 3: Lemma 31.2 with variables A, B, C")
from sympy.polys.fields import field
from sympy import QQ
K, A, B, C = field("A,B,C", QQ)
ip = lambda u, v: A*(u[0]*v[0]) + B*(u[0]*v[1] + u[1]*v[0]) + C*(u[1]*v[1])
n = ((0, 0), (0, 2), (1, 1), (1, 1)); m = ((0, 1), (0, 1), (1, 0), (1, 2))
DA = {(i, j, k): ip(sub(n[i-1], m[k-1]), sub(n[j-1], m[k-1])) for i, j in combinations(range(1, 5), 2) for k in range(1, 5)}
DB = {(i, j, k): ip(sub(m[j-1], n[i-1]), sub(m[k-1], n[i-1])) for j, k in combinations(range(1, 5), 2) for i in range(1, 5)}
T1 = {(1, 2): (-C, -C, A-2*B, A+2*B), (3, 4): (A, A, C, C), (1, 3): (-B, -B, -B, B+2*C), (1, 4): (-B, -B, -B, B+2*C),
      (2, 3): (B, B, 2*C-B, B), (2, 4): (B, B, 2*C-B, B)}
T2 = {(1, 2): (C, C, A, A), (3, 4): (A+2*B, A-2*B, -C, -C), (1, 3): (B, 2*C-B, B, B), (2, 3): (B, 2*C-B, B, B),
      (1, 4): (B+2*C, -B, -B, -B), (2, 4): (B+2*C, -B, -B, -B)}
print("  first table:", all(DA[i, j, k] == T1[i, j][k-1] for (i, j, k) in DA), " second table:", all(DB[i, j, k] == T2[j, k][i-1] for (i, j, k) in DB))
val, S, cnt = right(n, m, ip, K(1), K(0), parts=True)
U, W = A**2 - 4*B**2, 4*C**2 - B**2
S1 = -2/(A*C) - 4/C**2 + 4/U + 2*A/(C*U) - 14/B**2 - 6/W
S2 = 8/C**2 + 24/B**2 - 24/U + 16*C/(A*W) + 8/W
print("  numbers of pairs:", dict(cnt), " S_1:", S[1, 1] == S1, " two vbar each:", S[2, 2] == S1, " S_2:", S[1, 2] == S2)
claim = 8*(A*C - B**2)**2*(A*C + B**2)/(A*B**2*C*(A**2 - 4*B**2)*(B**2 - 4*C**2))
print("  2 S_1 + S_2 = -16(AC+B^2)(AC-B^2)^2/(A B^2 C U W):", 2*S1 + S2 == -16*(A*C + B**2)*(A*C - B**2)**2/(A*B**2*C*U*W), "  (31.1) = claim:", val == claim)
left = Alg(lambda x: ip(x, x), K(0), K(1), K(1)).left(tuple(sorted(n)), tuple(sorted(m)))
print("  iterated brackets (as rational functions) = claim:", left == claim, f"  [{time.time()-t0:.1f} s]")
# the four partial sums over the mixed pairs as in the text
one = K(1)
t = lambda i, k: sum((one/DB[i, a, b] for a, b in combinations([x for x in range(1, 5) if x != k], 2)), K(0))
part = lambda i, j: sum((one/DA[i, j, k]*sum((t(ii, k) for ii in range(1, 5) if ii not in (i, j)), K(0)) for k in range(1, 5)), K(0))
print("  mixed {1,2}:", part(1, 2) == 4/C**2 - 12/U, " {3,4}:", part(3, 4) == 8*C/(A*W) + 4/U + 4/C**2 + 8/W,
      " {1,3}+{2,4}:", part(1, 3) + part(2, 4) == 12/B**2 - 8/U + 4*C/(A*W), " {1,4}+{2,3}:", part(1, 4) + part(2, 3) == 12/B**2 - 8/U + 4*C/(A*W))
k12 = sum((one/DA[i, j, k]*sum((t(ii, k) for ii in range(1, 5) if ii not in (i, j)), K(0)) for i, j in ((1, 3), (2, 4)) for k in (1, 2)), K(0))
k34 = sum((one/DA[i, j, k]*sum((t(ii, k) for ii in range(1, 5) if ii not in (i, j)), K(0)) for i, j in ((1, 3), (2, 4)) for k in (3, 4)), K(0))
print("  k=1,2:", k12 == 4/B**2 - 4/W - 8/U, " k=3,4:", k34 == 8/B**2 + 4*C/(A*W) + 4/W)
AA = lambda P, Q: sum((one/(DA[P + (k,)]*DA[Q + (l,)]) for k in range(1, 5) for l in range(1, 5) if k != l), K(0))
print("  {1,2},{3,4}:", AA((1, 2), (3, 4)) == -2/(A*C) - 4/C**2 + 4/U + 2*A/(C*U), " {1,3},{2,4}:", AA((1, 3), (2, 4)) == -7/B**2 - 3/W, " {1,4},{2,3}:", AA((1, 4), (2, 3)) == -7/B**2 - 3/W)
g = lambda a, bb, c: Fr(8)*(a*c - bb)**2*(a*c + bb)/(a*bb*c*(a*a - 4*bb)*(bb - 4*c*c))
print("  value for A=1, B^2=2, C=3:", g(1, 2, 3))
