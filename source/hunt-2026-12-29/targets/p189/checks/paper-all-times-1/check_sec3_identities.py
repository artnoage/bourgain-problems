"""Exact (rational) check of the identities (3.4)-(3.7), of the division rule, and of the chain of
coefficient comparisons in Step 2(b) of Lemma 4.  Exact arithmetic with sympy rationals."""
import random
from fractions import Fraction as Fr
from sympy import Poly, symbols, Rational, prod

E = symbols('E')
random.seed(1)

def rr(a, b, q=97):
    return Rational(random.randint(a * q, b * q), q)

def run(m, l, trials=5):
    W = 3
    for _ in range(trials):
        n = 14
        V = {x: rr(0, W) for x in range(-1, n)}
        Es = [rr(-3, W + 3) for _ in range(m)]
        E4 = Es + ([Rational(W + 4)] if m == 3 else [])
        psi = []
        for i in range(m):
            p = {-1: rr(-2, 2), 0: rr(-2, 2)}
            for x in range(0, n - 1):
                p[x + 1] = (Es[i] - V[x]) * p[x] - p[x - 1]
            psi.append(p)
        P = Poly(prod([(E - e) for e in E4]), E)
        Pi = [Poly(prod([(E - E4[k]) for k in range(4) if k != i]), E) for i in range(m)]
        S = lambda k, x: sum(l[i] * Es[i] ** k * psi[i][x] ** 2 for i in range(m))
        C = lambda k, x: sum(l[i] * Es[i] ** k * psi[i][x] * psi[i][x + 1] for i in range(m))
        F = lambda x: sum((Pi[i] * (l[i] * psi[i][x] ** 2) for i in range(m)), Poly(0, E))
        G = lambda x: sum((Pi[i] * (l[i] * psi[i][x] * psi[i][x + 1]) for i in range(m)), Poly(0, E))
        for x in range(1, n - 3):
            lhs = Poly(E - V[x], E) * F(x)
            rhs = G(x) + G(x - 1) + P * S(0, x)
            assert (lhs - rhs).is_zero, '3.4'
            lhs = Poly(E - V[x], E) * (G(x - 1) - G(x))
            rhs = F(x - 1) - F(x + 1) + P * (C(0, x - 1) - C(0, x))
            assert (lhs - rhs).is_zero, '3.5'
            beta = 2 * (C(0, x) - S(1, x + 1))
            betap = S(2, x + 1) - 2 * C(1, x) + S(0, x)
            assert S(0, x + 2) == V[x + 1] ** 2 * S(0, x + 1) + beta * V[x + 1] + betap, '3.6'
            assert beta == -2 * C(0, x + 1) - 2 * V[x + 1] * S(0, x + 1), '3.7'
            assert F(x).coeff_monomial(E ** 3) == S(0, x) and G(x).coeff_monomial(E ** 3) == C(0, x)
            # F_x(E_1) = l_1 psi_1(x)^2 P_1(E_1)
            assert F(x).eval(Es[0]) == l[0] * psi[0][x] ** 2 * Pi[0].eval(Es[0])
    print('ok m=%d l=%s' % (m, l))

for l in [(1, 1, -1, -1), (1, -1, 1, -1), (-1, 1, 1, -1)]:
    run(4, l)
for l in [(2, -1, -1), (-1, 2, -1), (-2, 1, 1), (1, 1, -2)]:
    run(3, l)
