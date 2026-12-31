"""Lemma 3.2 of NOTE-BEYOND-THE-ENERGY-EXPONENT.md: exact checks (sympy / rational arithmetic).

1. symbolic identities for the exponents, for symbolic n and eps_w
2. thresholds for eps_w(n)
3. (b): exact random test with rational kappa_m of both signs, n = 4..9;
   also the sharpness: how large can kappa_max / eps_6 be
4. (a): quadratic form inequality  sum p|X|^2 - |sum p X|^2 >= eps_a sum p|X|^2
"""
from fractions import Fraction as Fr
import random
import sympy as sp

n, e = sp.symbols('n epsilon_w', positive=True)
w = (1 - e) / (n - 2)
ea = e / 2
eb = (n - 1) * e / (2 - e)
p_other = (1 - ea) * eb / (n - 1)
p_j = (1 - ea) * (eb / (n - 1) + 1 - eb)
print('sum of exponents - (1-eps_a):', sp.simplify((n - 2) * p_other + p_j - (1 - ea)))
print('(1-eps_a) eps_b/(n-1) - eps_w/2:', sp.simplify(p_other - e / 2))
wp = w - e / 2
print('(1-eps_a)(1-eps_b)-(n-2)w\':', sp.simplify((1 - ea) * (1 - eb) - (n - 2) * wp))
print('q_1 = (n-1) w = q_0 (1-eps_w):', sp.simplify((n - 1) * w - (n - 1) / (n - 2) * (1 - e)))
print('threshold for w\' >= 1/(2n): eps_w <=', sp.factor(sp.solve(sp.Eq(wp, 1 / (2 * n)), e)[0]))
print('threshold for eps_b < 1:     eps_w <', sp.factor(sp.solve(sp.Eq(eb, 1), e)[0]))
print('threshold for q_1 > 1:       eps_w <', sp.factor(sp.solve(sp.Eq((n - 1) * w, 1), e)[0]))

random.seed(1)
worst = {}
viol = 0
trials = 0
for nn in range(4, 10):
    for _ in range(60000):
        ew = Fr(random.randint(1, 1000), 1000) * Fr(1, nn - 1) * Fr(9, 10)
        W = (1 - ew) / (nn - 2)
        EA = ew / 2
        EB = (nn - 1) * ew / (2 - ew)
        mode = random.random()
        if mode < 0.4:
            kap = [Fr(random.randint(-300, 300), 100) for _ in range(nn - 1)]
        elif mode < 0.8:
            base = Fr(random.randint(-300, 300), 100)
            kap = [base + Fr(random.randint(0, 40), 1000) for _ in range(nn - 1)]
        else:
            base = Fr(random.randint(-300, 300), 100)
            kap = [base] * (nn - 2) + [base + Fr(random.randint(0, 200), 100)]
        e6 = Fr(random.randint(1, 300), 1000)
        sig = sum(kap)
        phi = -W * sig
        psi = [-(1 - EA) * (EB / (nn - 1) * sig + (1 - EB) * k) for k in kap]
        # outside Y_B: Phi > alpha^{-e6} * sum Phi^(j) implies the exponent inequality for the max
        if phi > -e6 + max(psi):
            trials += 1
            wpr = W - ew / 2
            if wpr >= Fr(1, 2 * nn):
                if not max(kap) < 2 * nn * e6:
                    viol += 1
            r = max(kap) / e6 * wpr
            worst[nn] = max(worst.get(nn, Fr(-10**9)), r)
print('points outside Y_B:', trials, ' violations of (b):', viol)
print('sup of w\' kappa_max/eps_6 (theory: < 1):', {k: float(v) for k, v in worst.items()})

mn = 10**9
for nn in range(4, 9):
    for _ in range(20000):
        ew = Fr(random.randint(1, 1000), 1000) * Fr(1, nn - 1)
        EA = ew / 2
        EB = (nn - 1) * ew / (2 - ew)
        P = [(1 - EA) * EB / (nn - 1)] * (nn - 1)
        P[0] += (1 - EA) * (1 - EB)
        assert min(P) > 0 and sum(P) == 1 - EA
        X = [[Fr(random.randint(-9, 9)) for _ in range(nn)] for _ in range(nn - 1)]
        if random.random() < 0.5:
            X = [X[0]] * (nn - 1)
        s2 = sum(p * sum(a * a for a in x) for p, x in zip(P, X))
        v = [sum(p * x[c] for p, x in zip(P, X)) for c in range(nn)]
        q = s2 - sum(a * a for a in v)
        assert q >= EA * s2
        if s2 > 0:
            mn = min(mn, float(q / s2 / EA))
print('min of [sum p|X|^2-|sum pX|^2]/(eps_a sum p|X|^2) (theory: >= 1):', mn)
