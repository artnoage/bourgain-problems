"""Lemma 3.4: exact checks.
(1) random rational metrics (also indefinite), d=1,2,3,4, random rational points with
    sum n = sum m, sum n(x)n = sum m(x)m :  sum 1/D_jl = 0.
(2) symbolic proof: D_jl depends only on the Gram matrix (A,B,C) of n_1,n_2 and on the rotation.
"""
import random
from fractions import Fraction as Fr
import itertools

def dot(G, x, y):
    d = len(x)
    return sum(G[i][j]*x[i]*y[j] for i in range(d) for j in range(d))

def outer_sum(vs):
    d = len(vs[0])
    return [[sum(v[i]*v[j] for v in vs) for j in range(d)] for i in range(d)]

def Dmat(G, n, m):
    D = [[None]*3 for _ in range(3)]
    for j in range(3):
        a, b = [i for i in range(3) if i != j]
        for l in range(3):
            x = [n[a][i]-m[l][i] for i in range(len(m[l]))]
            y = [n[b][i]-m[l][i] for i in range(len(m[l]))]
            D[j][l] = dot(G, x, y)
    return D

random.seed(1)
def rnd(k=9):
    return Fr(random.randint(-k, k), random.randint(1, 5))

cnt = {1:0, 2:0, 3:0, 4:0}
zero = 0
for d in (1, 2, 3, 4):
    while cnt[d] < 400:
        # metric: arbitrary symmetric rational matrix (the lemma claims it for every real symmetric matrix)
        G = [[Fr(0)]*d for _ in range(d)]
        for i in range(d):
            for j in range(i, d):
                G[i][j] = G[j][i] = rnd(20)
        n = [[rnd() for _ in range(d)] for _ in range(2)]
        n.append([-n[0][i]-n[1][i] for i in range(d)])
        a, b = random.randint(-7, 7), random.randint(-7, 7)
        N = a*a-a*b+b*b
        if N == 0:
            continue
        c0, c1 = Fr(a*a-b*b, N), Fr(2*a*b-b*b, N)     # (a+b z)^2/N = c0 + c1 z,  z^2=-1-z
        assert c0*c0-c0*c1+c1*c1 == 1
        if random.random() < 0.5:
            m = [[c0*n[l][i]+c1*n[(l+1) % 3][i] for i in range(d)] for l in range(3)]
        else:  # reflection
            m = [[c0*n[(-l) % 3][i]+c1*n[(-l+1) % 3][i] for i in range(d)] for l in range(3)]
        t = [rnd() for _ in range(d)]
        n = [[x+y for x, y in zip(v, t)] for v in n]
        m = [[x+y for x, y in zip(v, t)] for v in m]
        assert [sum(v[i] for v in n) for i in range(d)] == [sum(v[i] for v in m) for i in range(d)]
        assert outer_sum(n) == outer_sum(m)
        D = Dmat(G, n, m)
        if any(D[j][l] == 0 for j in range(3) for l in range(3)):
            zero += 1
            continue
        s = sum(1/D[j][l] for j in range(3) for l in range(3))
        assert s == 0, (G, n, m, s)
        cnt[d] += 1
print("random exact checks passed:", cnt, " skipped (some D=0):", zero)

# Are ALL rational solutions of the two equations of the form m = rotation/reflection of n ?  check with integer brute force, d=2
found = 0
R = 3
pts = [(x, y) for x in range(-R, R+1) for y in range(-R, R+1)]
from collections import defaultdict
tab = defaultdict(list)
for tr in itertools.combinations_with_replacement(pts, 3):
    key = (sum(p[0] for p in tr), sum(p[1] for p in tr), sum(p[0]**2 for p in tr), sum(p[1]**2 for p in tr), sum(p[0]*p[1] for p in tr))
    tab[key].append(tr)
import math
nontriv = 0
bad = 0
G = [[Fr(1), Fr(355, 1130)], [Fr(355, 1130), Fr(27183, 10007)]]
Gs = [[[Fr(random.randint(1, 10**6), random.randint(1, 10**3)) if i == j else None for j in range(2)] for i in range(2)] for _ in range(3)]
for g in Gs:
    g[0][1] = g[1][0] = Fr(random.randint(1, 10**3), random.randint(1, 10**3))
for key, L in tab.items():
    for n, m in itertools.combinations(L, 2):
        if set(n) & set(m):
            # then the monomial must be trivial after cancellation (degree four) - check
            nn, mm = list(n), list(m)
            for p in list(nn):
                if p in mm:
                    nn.remove(p); mm.remove(p)
            assert not nn, ("degree six resonance with a common index", n, m)
            continue
        nontriv += 1
        for g in [G]+Gs:
            D = Dmat(g, n, m)
            assert all(D[j][l] != 0 for j in range(3) for l in range(3))
            s = sum(1/D[j][l] for j in range(3) for l in range(3))
            if s != 0:
                bad += 1
print("integer solutions in [-3,3]^2: nontrivial pairs", nontriv, "failures", bad)

# (2) symbolic
import sympy as sp
A, B, C, a, b = sp.symbols('A B C a b')
N = a**2-a*b+b**2
c0, c1 = (a**2-b**2)/N, (2*a*b-b**2)/N
# vectors as coefficient pairs in the basis n1, n2;  Gram: A=Q(n1), B=<n1,n2>, C=Q(n2)
n = [sp.Matrix([1, 0]), sp.Matrix([0, 1]), sp.Matrix([-1, -1])]
m = [c0*n[l]+c1*n[(l+1) % 3] for l in range(3)]
Gm = sp.Matrix([[A, B], [B, C]])
D = [[None]*3 for _ in range(3)]
for j in range(3):
    p, q = [i for i in range(3) if i != j]
    for l in range(3):
        D[j][l] = sp.factor(sp.together(((n[p]-m[l]).T*Gm*(n[q]-m[l]))[0]))
for j in range(3):
    print([D[j][l] for l in range(3)])
S = sp.cancel(sp.together(sum(1/D[j][l] for j in range(3) for l in range(3))))
print("symbolic sum:", S)
