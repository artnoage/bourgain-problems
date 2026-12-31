"""Lemma 31.2: the octet n=(o,o+2q,o+p+q,o+p+q), m=(o+q,o+q,o+p,o+p+2q).
(a) symbolic: sum over the pairs of disjoint triples (31.1) as a rational function of A=<Gp,p>, B=<Gp,q>, C=<Gq,q>
(b) S1 and S2 separately (S1: Q\\E trivial, S2: the others), compared with the statement
(c) iterated brackets for p,q in Z^2 and Z^3 with rational G (no use of (31.1))
(Proposition 26.1(ii) is tested in prop261_262.py.)
"""
import itertools, random
from fractions import Fraction as Fr
import sympy as sp
from brackets import *

A, B, C, lam = sp.symbols('A B C lambda')
Gs = sp.Matrix([[A, B], [B, C]])
V = lambda x, y: sp.Matrix([x, y])
n = [(0, 0), (0, 2), (1, 1), (1, 1)]
m = [(0, 1), (0, 1), (1, 0), (1, 2)]
fac = [(x, 0) for x in n] + [(x, 1) for x in m]


def ip(x, y):
    return A * x[0] * y[0] + B * (x[0] * y[1] + x[1] * y[0]) + C * x[1] * y[1]


D, fourth, sgn = {}, {}, {}
for E in itertools.combinations(range(8), 3):
    kinds = [fac[e][1] for e in E]
    if len(set(kinds)) == 1:
        continue
    maj = 0 if kinds.count(0) == 2 else 1
    xs = [fac[e][0] for e in E if fac[e][1] == maj]
    y = [fac[e][0] for e in E if fac[e][1] != maj][0]
    D[E] = sp.expand(ip(sub(xs[0], y), sub(xs[1], y)))
    fourth[E] = sub(add(xs[0], xs[1]), y)
    sgn[E] = maj          # 0: type (2,1): l = n+n'-m  ; 1: type (1,2)
S1 = S2 = Sm = 0
cnt = {'22': 0, '21-12': 0}
for E, F in itertools.combinations(D, 2):
    if set(E) & set(F):
        continue
    t = 1 / (D[E] * D[F])
    if sgn[E] == sgn[F]:
        S2 += t
        cnt['22'] += 1
    else:
        # one triple of type (2,1), one of type (1,2)
        S1 += t
        cnt['21-12'] += 1
S1, S2 = sp.factor(sp.together(S1)), sp.factor(sp.together(S2))
tot = sp.factor(sp.together(S1 + S2))
print('pairs:', cnt)
U, W = A**2 - 4 * B**2, 4 * C**2 - B**2
T1 = -2 / (A * C) - 4 / C**2 + 4 / U + 2 * A / (C * U) - 14 / B**2 - 6 / W
T2 = 8 / C**2 + 24 / B**2 - 24 / U + 16 * C / (A * W) + 8 / W
print('mixed pairs minus S_2 of the text:', sp.simplify(S1 - T2))
print('pairs of equal type minus 2 S_1 of the text:', sp.simplify(S2 - 2 * T1))
print('total                           :', tot)
coef = sp.factor(2 * lam**3 / 4 * tot)
print('coefficient 2 lambda^3/nu * total (nu=4):', coef)
print('numerator factors, denominator factors:', sp.factor_list(sp.numer(coef)), sp.factor_list(sp.denom(coef)))
paper = 8 * lam**3 * (A * C - B**2)**2 * (A * C + B**2) / (A * B**2 * C * (A**2 - 4 * B**2) * (B**2 - 4 * C**2))
print('coefficient minus the formula of Lemma 31.2:', sp.simplify(coef - paper))
print('example G=(1,sqrt2;sqrt2,3), p=e1, q=e2:', sp.nsimplify(sp.simplify(coef.subs({A: 1, B: sp.sqrt(2), C: 3}))))
open('coef312.txt', 'w').write(str(coef))
f = sp.lambdify((A, B, C, lam), coef, 'sympy')

random.seed(3)
ok = 0
for d in (2, 2, 2, 2, 3, 3, 3):
    while True:
        G = [[None] * d for _ in range(d)]
        for i in range(d):
            for j in range(i, d):
                G[i][j] = G[j][i] = Fr(random.randint(1, 9999), random.randint(1000, 9999)) + (4 if i == j else 0)
        p = tuple(random.randint(-3, 3) for _ in range(d))
        q = tuple(random.randint(-3, 3) for _ in range(d))
        if sp.Matrix([p, q]).rank() == 2:
            break
    T = Torus(G)
    sc = lambda s, x: tuple(s * t for t in x)
    o = tuple(random.randint(-2, 2) for _ in range(d))
    nn = tuple(add(o, x) for x in (tuple([0] * d), sc(2, q), add(p, q), add(p, q)))
    mm = tuple(add(o, x) for x in (q, q, p, add(p, sc(2, q))))
    a, nb = coefficient_order8(T, Fr(3, 5), nn, mm)
    b = f(*[sp.Rational(x.numerator, x.denominator) for x in (T.ip(p, p), T.ip(p, q), T.ip(q, q), Fr(3, 5))])
    same = sp.Rational(a.numerator, a.denominator) == b
    ok += same
    print('d =', d, 'p =', p, 'q =', q, 'modes used:', nb, 'brackets == formula:', same)
