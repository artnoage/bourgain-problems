"""Exact test (rational arithmetic) of Section 1.3: projections P_0,P_1,P_2, their products, Lemma 2(b), and of
the coefficient formulas for P_0, P_1 used in Lemma 2(a), on random polynomials in 3 modes."""
import random
from fractions import Fraction as Fr
from collections import defaultdict
random.seed(3)
J = 3
I = [Fr(1,3), Fr(2,7), Fr(5,11)]
# monomial: tuple (m(1,+),m(1,-),m(2,+),m(2,-),...)
def add(A, B, c=1):
    R = defaultdict(Fr, A)
    for k, v in B.items(): R[k] += c*v
    return {k: v for k, v in R.items() if v != 0}
def bracket_noi(G, F):       # i*{G,F} = sum_j (d_q G d_qt F - d_qt G d_q F)
    R = defaultdict(Fr)
    for a, x in G.items():
        for b, y in F.items():
            for j in range(J):
                for (s, t, sg) in ((2*j, 2*j+1, 1), (2*j+1, 2*j, -1)):
                    if a[s] and b[t]:
                        m = [u+v for u, v in zip(a, b)]; m[s] -= 1; m[t] -= 1
                        R[tuple(m)] += sg*a[s]*b[t]*x*y
    return {k: v for k, v in R.items() if v != 0}
def aa(m): return [min(m[2*j], m[2*j+1]) for j in range(J)]
def P0(G):
    R = defaultdict(Fr)
    for m, x in G.items():
        a = aa(m); w = Fr(1); r = list(m)
        for j in range(J): w *= I[j]**a[j]; r[2*j] -= a[j]; r[2*j+1] -= a[j]
        R[tuple(r)] += w*x
    return {k: v for k, v in R.items() if v != 0}
def P1(G):
    R = defaultdict(Fr)
    for m, x in G.items():
        a = aa(m); w = Fr(1); r = list(m)
        for j in range(J): w *= I[j]**a[j]; r[2*j] -= a[j]; r[2*j+1] -= a[j]
        for j in range(J):
            if a[j]:
                c = a[j]*w/I[j]*x; r2 = list(r); r2[2*j] += 1; r2[2*j+1] += 1
                R[tuple(r2)] += c; R[tuple(r)] -= c*I[j]
    return {k: v for k, v in R.items() if v != 0}
def P2(G): return add(add(G, P0(G), -1), P1(G), -1)
def strip(G): return {k: v for k, v in G.items() if any(k)}      # up to constants
def rnd(deg=4, n=8):
    G = {}
    for _ in range(n):
        d = random.choice([1, 2, 3][:deg//2+1]); m = [0]*(2*J)
        for _ in range(d): m[2*random.randrange(J)] += 1; m[2*random.randrange(J)+1] += 1
        G[tuple(m)] = Fr(random.randint(-5, 5))
    return {k: v for k, v in G.items() if v}
def P1alt(G):           # coefficient formulas of the proof of Lemma 2(a)
    R = defaultdict(Fr)
    for m, x in G.items():
        a = aa(m); red = list(m)
        for j in range(J): red[2*j] -= a[j]; red[2*j+1] -= a[j]
        w = Fr(1)
        for j in range(J): w *= I[j]**a[j]
        R[tuple(red)] -= sum(a)*w*x
        for j in range(J):
            if a[j]:
                r2 = list(red); r2[2*j] += 1; r2[2*j+1] += 1
                R[tuple(r2)] += ((a[j]-1)+1)*w/I[j]*x
    return {k: v for k, v in R.items() if v != 0}
bad = 0
for t in range(400):
    G, F = rnd(), rnd()
    Ps = [P0, P1, P2]
    for i in range(3):
        for k in range(3):
            X = Ps[i](Ps[k](G)); Y = Ps[i](G) if i == k else {}
            bad += (add(X, Y, -1) != {})
    bad += (P1(G) != P1alt(G))
    G2, G1, F1 = P2(G), add(P1(G), P2(G)), add(P1(F), P2(F))
    bad += (strip(P0(bracket_noi(G2, F))) != {})
    bad += (strip(P0(bracket_noi(G1, F1))) != {})
    B = bracket_noi(G2, F1); bad += (strip(P0(B)) != {}) + (P1(B) != {})
    # split used in Prop 10(b): P_1{S,F} = P_1{S,F0-part} if the rest of F has order >= 1
    bad += (P1(bracket_noi(G2, F)) != P1(bracket_noi(G2, P0(F))))
    # ell is preserved
    # twice lowered: P_0{{S,F0},F0} may be nonzero (k=2)
print("violations:", bad)
