"""Exact second order normal form coefficient of the resonant six-letter monomials (index k != 0, D(k)=0) for
   H = sum n^2|u_n|^2 + (b/2) mean|u|^4 + (f2/3) mean|u|^6 .     Rational arithmetic.
   Bracket {G,F} = -i sum (G_u F_ubar - G_ubar F_u).  Test: for f2=0 (integrable equation) the coefficients must vanish."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict, Counter
from math import factorial

R = range(-9, 10)
# monomials: (sorted tuple of u-modes, sorted tuple of ubar-modes) -> coefficient (complex rational as pair re,im)


def addto(d, key, c):
    d[key] = (d[key][0] + c[0], d[key][1] + c[1])


def quartic():
    P = defaultdict(lambda: (F(0), F(0)))
    for a, b, c in product(R, repeat=3):
        d = a + b - c
        if d in R:
            addto(P, (tuple(sorted((a, b))), tuple(sorted((c, d)))), (F(1, 2), F(0)))
    return P


def Dl(key):
    return sum(n * n for n in key[1]) - sum(n * n for n in key[0])      # D = sum n^2 k_n, k = #ubar - #u


def index(key):
    k = Counter()
    for n in key[1]: k[n] += 1
    for n in key[0]: k[n] -= 1
    return {n: v for n, v in k.items() if v}


def bracket(G, Fz):
    out = defaultdict(lambda: (F(0), F(0)))
    for (u1, v1), c1 in G.items():
        for (u2, v2), c2 in Fz.items():
            for n in set(u1) & set(v2):
                m = u1.count(n) * v2.count(n)
                a = list(u1); a.remove(n); b = list(v2); b.remove(n)
                key = (tuple(sorted(a + list(u2))), tuple(sorted(list(v1) + b)))
                re, im = c1[0] * c2[0] - c1[1] * c2[1], c1[0] * c2[1] + c1[1] * c2[0]
                addto(out, key, (m * im, -m * re))                       # times -i
            for n in set(v1) & set(u2):
                m = v1.count(n) * u2.count(n)
                a = list(v1); a.remove(n); b = list(u2); b.remove(n)
                key = (tuple(sorted(list(u1) + b)), tuple(sorted(a + list(v2))))
                re, im = c1[0] * c2[0] - c1[1] * c2[1], c1[0] * c2[1] + c1[1] * c2[0]
                addto(out, key, (-m * im, m * re))
    return out


P4 = quartic()
nonres = {k: c for k, c in P4.items() if index(k)}
assert all(Dl(k) != 0 for k in nonres)                                   # Lemma 3.2(a)
res = {k: c for k, c in P4.items() if not index(k)}
# F = sum P/(i D) X ;  {N,F} = -P_nonres ;  second order: {P_res,F} + (1/2){P_nonres,F}
Fz = {k: (c[1] / Dl(k), -c[0] / Dl(k)) for k, c in nonres.items()}
B1 = bracket(res, Fz); B2 = bracket(nonres, Fz)
S = defaultdict(lambda: (F(0), F(0)))
for k, c in B1.items(): addto(S, k, c)
for k, c in B2.items(): addto(S, k, (c[0] / 2, c[1] / 2))
seen = 0
tests = [((0, 0, 3), (-1, 2, 2)), ((-3, 0, 0), (-2, -2, 1)), ((-1, -1, 2), (-2, 1, 1)), ((0, 0, 0), None)]
for key in S:
    if len(key[0]) == 3 and index(key) and Dl(key) == 0 and len(set(key[0]) & set(key[1])) == 0:
        # all intermediate modes must be inside R for an exact value:
        u, v = key
        if max(abs(n) for n in u + v) <= 3:
            seen += 1
            sext = F(1, 3) * F(factorial(3), 1)**2 / (F(1) * __import__('math').prod(factorial(c) for c in Counter(u).values())
                                                   * __import__('math').prod(factorial(c) for c in Counter(v).values()))
            if seen <= 12 or S[key] != (0, 0):
                print(key, ' cubic, second order: b^2 *', S[key][0], '+ i', S[key][1], '   quintic, first order: f2 *', sext)
print('resonant reduced six-letter monomials with modes |n|<=3:', seen)
