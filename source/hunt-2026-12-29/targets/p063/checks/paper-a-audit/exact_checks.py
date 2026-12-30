"""Exact / symbolic checks for the audit of p063-paper-a (sympy, integers, fractions).

1  signs: gamma_ij' = +-kappa_k; pi_k = q + beta(p-q), beta' = -kappa_i/kappa_k, 1-beta' = -kappa_j/kappa_k
2  Section 9: logistic relation, u_1' = a u_1 (1-u_1), a = a', final relation A = A_2, B = A_2/A_1
3  test functions of Section 3: identity of the phases, local frequencies are in the ratio kappa_1:kappa_2:kappa_3
4  curvature of the 3-web of x+alpha(y), x+y, x equals kappa' up to a factor without zeros
5  Lemma 3: the 16 products cover every triple with maximum m and two entries >= m-1 exactly once
6  Lemma 4: number of pairs, exponents of the tail and of the truncation
7  Lemma 8: the numerical constants
8  Proposition 10: |C| = 5/6, step 2^(k-1) 8^(-k) fits, sum in the staircase estimate, alpha'' = c alpha'(1-alpha')
9  P063 criterion: relation (iii) gives alpha''/(alpha'(alpha'-1)) = -c
"""
from fractions import Fraction as Fr
from itertools import permutations, product
import sympy as sp

y, x, t, c, A, B, a, b = sp.symbols('y x t c A B a b', real=True)
al = sp.Function('alpha')(y)
ap = al.diff(y)
pi = {1: x + al, 2: x + y, 3: x}
ka = {1: sp.Integer(1), 2: -ap, 3: ap - 1}

print("1. signs")
assert sp.simplify(sum(ka.values())) == 0
for i, j, k in permutations((1, 2, 3)):
    gij = (pi[i] - pi[j]).diff(y)
    gkj = (pi[k] - pi[j]).diff(y)
    cyc = (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2))
    assert sp.simplify(gij - (ka[k] if cyc else -ka[k])) == 0
    db = gkj / gij
    assert sp.simplify(db + ka[i] / ka[k]) == 0
    assert sp.simplify(1 - db + ka[j] / ka[k]) == 0
    # Jacobian determinant of (x,y) -> (pi_i, pi_j)
    det = sp.Matrix([[pi[i].diff(x), pi[i].diff(y)], [pi[j].diff(x), pi[j].diff(y)]]).det()
    assert sp.simplify(det**2 - ka[k]**2) == 0
print("   ok for all 6 permutations: gamma_ij' = +kappa_k (cyclic) / -kappa_k, |Jacobian| = |kappa_k|,",
      "beta' = -kappa_i/kappa_k, 1-beta' = -kappa_j/kappa_k")

print("2. Section 9")
A1, A2, a1 = sp.symbols('A1 A2 a1', nonzero=True, real=True)
s = sp.Symbol('s')  # value of alpha' at the point
u1 = A1 * sp.exp(a * y) / (1 + A1 * sp.exp(a * y))
assert sp.simplify(u1.diff(y) - a * u1 * (1 - u1)) == 0
assert sp.simplify(u1 / (1 - u1) - A1 * sp.exp(a * y)) == 0
u2 = A2 * sp.exp(a1 * (y - al))
assert sp.simplify(u2.diff(y) - a1 * (1 - ap) * u2) == 0
# alpha' = A2 e^{c(y-alpha)}, alpha'/(1-alpha') = A1 e^{cy}  =>  e^{c alpha} = A2 e^{cy} + A2/A1
ex = A2 * sp.exp(c * y) / u1.subs(a, c)
assert sp.simplify(ex - (A2 * sp.exp(c * y) + A2 / A1)) == 0
print("   ok: u1' = a u1(1-u1), u2' = a'(1-alpha')u2, e^{c alpha} = A2 e^{cy} + A2/A1")

print("3. Section 3")
R = sp.exp(c * al) - A * sp.exp(c * y) - B
ph = sp.exp(c * (x + al)) - A * sp.exp(c * (x + y)) - B * sp.exp(c * x)
assert sp.simplify(ph - R * sp.exp(c * x)) == 0
al0 = sp.log(A * sp.exp(c * y) + B) / c
d0 = sp.simplify(al0.diff(y))
f1 = c * t * sp.exp(c * (x + al0)); f2 = -c * t * A * sp.exp(c * (x + y)); f3 = -c * t * B * sp.exp(c * x)
assert sp.simplify(f2 / f1 + d0) == 0 and sp.simplify(f3 / f1 - (d0 - 1)) == 0 and sp.simplify(f1 + f2 + f3) == 0
print("   ok: phases cancel; local frequencies of f_t, g_t, h_t are in the ratio 1 : -alpha' : alpha'-1")

print("4. curvature")
# coordinates (p,q) = (x+y, x): third function x+alpha(y) = q + alpha(p-q). Blaschke curvature of the web
# dp=0, dq=0, d(u)=0 is, up to normalization, d^2/dp dq log(u_p/u_q).
p, q = sp.symbols('p q', real=True)
F = sp.Function('alpha')
u = q + F(p - q)
K = sp.log(u.diff(p) / u.diff(q)).diff(p).diff(q)
K = sp.simplify(K.subs(p, y + q).doit())
kap = al.diff(y, 2) / (ap * (ap - 1))
print("   d_p d_q log(u_p/u_q) - kappa' =", sp.simplify(K - kap.diff(y)), "  sum:", sp.simplify(K + kap.diff(y)))

print("5. Lemma 3")
for m in range(1, 9):
    triples = [tr for tr in product(range(m + 1), repeat=3) if max(tr) == m and sum(v >= m - 1 for v in tr) >= 2]
    kinds = [K for K in product(('m', 'm-1', 'low'), repeat=3) if 'm' in K and K.count('low') <= 1]
    assert len(kinds) == 16
    def cls(v):
        return 'm' if v == m else ('m-1' if v == m - 1 else 'low')
    cnt = {}
    for K0 in kinds:
        for tr in product(range(m + 1), repeat=3):
            if tuple(cls(v) for v in tr) == K0:
                cnt[tr] = cnt.get(tr, 0) + 1
    assert set(cnt) == set(triples) and all(v == 1 for v in cnt.values())
    # excluded triples have xi_1+xi_2+xi_3 != 0: other two are < 2^{m-2} in modulus each, biggest >= 2^{m-1}
print("   ok for m = 1..8: 16 kinds, every admissible triple covered exactly once")

print("6. Lemma 4")
for d in range(1, 30):
    assert sum(1 for i in range(-d, d + 1) for j in range(-d, d + 1) if max(abs(i), abs(j)) == d) == 8 * d
for m0 in range(1, 50):
    assert (2 * m0 - 1)**2 < 4 * m0**2
assert Fr(-8 + 1, 2) == Fr(-7, 2) and Fr(-7, 2) <= -3
assert Fr(2, 3) * Fr(-1, 2) == Fr(-1, 3) and Fr(2, 3) - Fr(1, 2) == Fr(1, 6)
print("   ok: 8d pairs, (2m0-1)^2 < 4 m0^2, tail exponent -7/2 <= -3, truncation exponents -1/3 and 1/6")

print("7. Lemma 8")
d0 = Fr(1, 100); bad = 2 * d0; half = Fr(1, 2)
assert bad == Fr(1, 50) and bad / half == Fr(1, 25)
assert half - Fr(1, 25) > Fr(1, 4) > Fr(1, 25) and Fr(1, 4) > 3 * Fr(1, 25)
assert Fr(1, 25) * half == Fr(1, 50) and Fr(1, 50) / half == Fr(1, 25)
print("   final measure >=", half - Fr(1, 25) - Fr(1, 100), "; variant of the audit: 1/2-2/25-2/100 =",
      half - Fr(2, 25) - Fr(2, 100))

print("8. Proposition 10")
tot = sp.summation(sp.Rational(1, 2) * sp.Rational(1, 4)**sp.Symbol('k'), (sp.Symbol('k'), 1, sp.oo))
assert tot == sp.Rational(1, 6)
L = Fr(1)
for k in range(1, 40):
    comp = L / 2**(k - 1)
    assert comp > Fr(1, 8**k) and comp >= Fr(5, 6) / 2**(k - 1)
    L -= 2**(k - 1) * Fr(1, 8**k)
print("   removed length 1/6, |C| = 5/6, |C_39| - 5/6 =", float(L - Fr(5, 6)))
for m in range(1, 6):
    s0 = sum(Fr(2**(k - 1) * 2**(m**3), 2**(k**3)) for k in range(m + 1, m + 6))
    print("   m =", m, " bound for dist(q_m b(y), Z) on C:", float(s0))
X = A * sp.exp(c * y)
da = X / (X + B)
assert sp.simplify(da.diff(y) - c * da * (1 - da)) == 0
print("   ok: relation (iii) => alpha'' = c alpha'(1-alpha')")

print("9. P063 criterion")
al2 = da
assert sp.simplify(al2.diff(y) / (al2 * (al2 - 1)) + c) == 0
print("   ok: relation (iii) => alpha''/(alpha'(alpha'-1)) = -c")
