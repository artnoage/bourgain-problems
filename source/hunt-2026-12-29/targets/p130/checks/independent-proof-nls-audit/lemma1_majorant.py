"""Own second derivation of Lemma 1: the family Lambda (sum over all configurations with l vertices, no factorial) is the
coefficient of lam^l in u(Y), where Y_xi = z_xi + lam * (d_{bar xi} f)(Y), f = sum phi_m z^m, u = sum pi_m z^m.
Exact test: |((1/l!) ad_F^l U)_m| <= [lam^l] u(Y)_m for s=1, and  |.|^s <= [lam^l]u(Y)_m with phi=|F|^s, pi=|U|^s for s=2/5."""
import random
from fractions import Fraction as Fr
from collections import defaultdict
from math import factorial
random.seed(11)
J = 2; Z = 2*J; LMAX = 4
def bracket_noi(G, F):
    R = defaultdict(Fr)
    for a, x in G.items():
        for b, y in F.items():
            for s in range(Z):
                t = s ^ 1; sg = 1 if s % 2 == 0 else -1
                if a[s] and b[t]:
                    m = [u+v for u, v in zip(a, b)]; m[s] -= 1; m[t] -= 1
                    R[tuple(m)] += sg*a[s]*b[t]*x*y
    return {k: v for k, v in R.items() if v != 0}
def rnd(degs, n):
    G = {}
    for _ in range(n):
        d = random.choice(degs)//2; m = [0]*Z
        for _ in range(d): m[2*random.randrange(J)] += 1; m[2*random.randrange(J)+1] += 1
        G[tuple(m)] = Fr(random.randint(-9, 9), random.randint(1, 5))
    return {k: v for k, v in G.items() if v}
# polynomials in z and lam (truncated at lam^LMAX): dict (m, l) -> coefficient
def mul(A, B):
    R = defaultdict(float)
    for (a, i), x in A.items():
        for (b, j), y in B.items():
            if i+j <= LMAX: R[(tuple(p+q for p, q in zip(a, b)), i+j)] += x*y
    return R
def compose(coefs, Y):              # sum coefs_m * prod Y^m
    R = defaultdict(float); one = {((0,)*Z, 0): 1.0}
    for m, c in coefs.items():
        P = one
        for s in range(Z):
            for _ in range(m[s]): P = mul(P, Y[s])
        for k, v in P.items(): R[k] += c*v
    return R
def d(coefs, s):
    R = defaultdict(float)
    for m, c in coefs.items():
        if m[s]: q = list(m); q[s] -= 1; R[tuple(q)] += m[s]*c
    return R
worst = 0; nt = 0
for trial in range(25):
    F = rnd([2, 4], 3); U = rnd([2, 4], 2)
    for s in (1.0, .4):
        f = {m: float(abs(c))**s for m, c in F.items()}; u = {m: float(abs(c))**s for m, c in U.items()}
        unit = [{(tuple(int(i == k) for i in range(Z)), 0): 1.0} for k in range(Z)]
        Y = [dict(x) for x in unit]
        for _ in range(LMAX):
            G = [compose(d(f, k ^ 1), Y) for k in range(Z)]
            Y = []
            for k in range(Z):
                y = defaultdict(float, unit[k])
                for (m, l), v in G[k].items():
                    if l+1 <= LMAX: y[(m, l+1)] += v
                Y.append(y)
        T = compose(u, Y)
        A = dict(U)
        for l in range(1, LMAX+1):
            A = bracket_noi(A, F)
            for m, c in A.items():
                lhs = float(abs(c)/factorial(l))**s; rhs = T.get((m, l), 0.0); nt += 1
                worst = max(worst, lhs/rhs if rhs > 0 else float("inf"))
print("coefficients compared:", nt, " max ratio |(1/l!)ad^l U|^s / majorant:", worst, "(must be <= 1)")
