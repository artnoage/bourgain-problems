#!/usr/bin/env python3
"""Check of Step 3 of Section 7: (4.2) for chi_1(Phi), Phi = sum sigma_j^2 y_j^2 / sum y_j^2, uniformly in sigma_j.

(1) symbolic: y_j d/dy_j maps P_l = sigma_l^2 y_l^2/|y|^2, p_l = y_l^2/|y|^2, Phi into polynomials in P, p, Phi (exact identities);
(2) numerical: sup over random sigma (22 orders of magnitude) and random y of |y^gamma d^gamma chi_1(Phi)|, gamma in {0,1}^d.
"""
import itertools
import math
import random
import sympy as sp

# (1)
for d in (2, 3, 4):
    y = sp.symbols(f'y1:{d+1}', positive=True)
    s = sp.symbols(f's1:{d+1}', positive=True)
    r2 = sum(t ** 2 for t in y)
    P = [s[l] ** 2 * y[l] ** 2 / r2 for l in range(d)]
    p = [y[l] ** 2 / r2 for l in range(d)]
    Phi = sum(P)
    for j in range(d):
        D = lambda f: y[j] * sp.diff(f, y[j])
        for l in range(d):
            dl = 1 if j == l else 0
            assert sp.simplify(D(P[l]) - (2 * dl * P[l] - 2 * p[j] * P[l])) == 0
            assert sp.simplify(D(p[l]) - (2 * dl * p[l] - 2 * p[j] * p[l])) == 0
        assert sp.simplify(D(Phi) - (2 * P[j] - 2 * p[j] * Phi)) == 0
print("identities for y_j d_j on P_l, p_l, Phi: exact, d = 2, 3, 4")


# (2) polynomials in P_1..P_d, p_1..p_d, Phi and the derivatives chi^(k)(Phi)
def build(d):
    P = sp.symbols(f'P1:{d+1}')
    p = sp.symbols(f'p1:{d+1}')
    F = sp.symbols('F')
    c = sp.symbols(f'c0:{d+2}')               # c_k = chi_1^{(k)}(Phi)
    def D(e, j):
        r = sum(sp.diff(e, P[l]) * (2 * (j == l) * P[l] - 2 * p[j] * P[l]) for l in range(d))
        r += sum(sp.diff(e, p[l]) * (2 * (j == l) * p[l] - 2 * p[j] * p[l]) for l in range(d))
        dF = 2 * P[j] - 2 * p[j] * F
        r += sp.diff(e, F) * dF
        r += sum(sp.diff(e, c[k]) * c[k + 1] * dF for k in range(d + 1))
        return sp.expand(r)
    out = []
    for g in itertools.product((0, 1), repeat=d):
        e = c[0]
        for j in range(d):
            if g[j]:
                e = D(e, j)
        out.append((g, sp.lambdify([P, p, F, c], e, 'math')))
    return out


# chi_1(x) = 1 for x <= 1, 0 for x >= 4, smooth step in between; derivatives by exact series of sympy
x = sp.symbols('x')
u = (x - 1) / 3
f = lambda t: sp.exp(-1 / t)
step = f(1 - u) / (f(1 - u) + f(u))
ders = [sp.lambdify(x, sp.diff(step, x, k), 'math') for k in range(6)]


def chi(k, v):
    if v <= 1.02:
        return 1.0 if k == 0 else 0.0
    if v >= 3.98:
        return 0.0
    return ders[k](v)


rnd = random.Random(7)
for d in (2, 3, 4):
    L = build(d)
    for rng in (1, 5, 11):
        best = 0.0
        for _ in range(60000 if d < 4 else 15000):
            sg = [10 ** rnd.uniform(-rng, rng) for _ in range(d)]
            # choose y so that Phi is of order one in many cases: |y_j| ~ 1/sigma_j or ~ 1
            yy = [rnd.choice((1.0, 1 / sg[j], 10 ** rnd.uniform(-rng, rng))) * math.exp(rnd.gauss(0, .7)) for j in range(d)]
            r2 = sum(t * t for t in yy)
            P = [(sg[j] * yy[j]) ** 2 / r2 for j in range(d)]
            p = [yy[j] ** 2 / r2 for j in range(d)]
            F = sum(P)
            if F > 4:
                continue
            c = [chi(k, F) for k in range(d + 1)] + [0.0]
            for g, fn in L:
                best = max(best, abs(fn(P, p, F, c)))
        print(f"d={d} sigma in 10^[-{rng},{rng}]: max |y^g d^g chi_1(Phi)| = {best:.2f}", flush=True)
