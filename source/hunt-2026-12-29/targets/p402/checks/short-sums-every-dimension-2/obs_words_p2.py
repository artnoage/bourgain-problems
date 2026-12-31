"""OBS, formula (3) and Proposition 2, for spheres of dimension p=2 (d=8, three orthogonal 3-dimensional subspaces of R^9).
Exact rational matrices g_i in SO+(1,3) acting on R e_0 + P_k.  Checks: <g1 g2 g3 e0,e0> = product of the cosh d_{g_i} (exact);
|log<iota(y),g e0> - sum log cosh d_{g_i}| <= 40 q / M^2 for words of length 3q, all cosh d_{g_i} >= M >= 4, y in C_0."""
from fractions import Fraction as F
import random, math
random.seed(11)
p = 2; n = 1+3*(p+1)
def I(m): return [[F(int(i == j)) for j in range(m)] for i in range(m)]
def mul(A, B): return [[sum(a*b for a, b in zip(r, c)) for c in zip(*B)] for r in A]
def rot():
    """random rational rotation of R^3 from an integer quaternion"""
    while True:
        a, b, c, d = [random.randint(-5, 5) for _ in range(4)]; N = a*a+b*b+c*c+d*d
        if N: break
    return [[F(x, N) for x in r] for r in [[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]]]
def elem(k, M):
    """random element of SO+(1,3) on R e0 + P_k with cosh d(o,go) between M and 4M"""
    e = F(random.randint(2*M, 8*M))+F(random.randint(0, 9), 10); ch, sh = (e+1/e)/2, (e-1/e)/2
    B = I(4); B[0][0] = B[1][1] = ch; B[0][1] = B[1][0] = sh
    def emb(R): return [[F(1), F(0), F(0), F(0)]]+[[F(0)]+r for r in R]
    g = mul(mul(emb(rot()), B), emb(rot()))
    G = I(n); idx = [0]+[1+3*k+j for j in range(3)]
    for a in range(4):
        for b in range(4): G[idx[a]][idx[b]] = g[a][b]
    assert g[0][0] == ch
    return G, ch
def form(x, y): return x[0]*y[0]-sum(a*b for a, b in zip(x[1:], y[1:]))
e0 = [F(1)]+[F(0)]*(n-1)
def ap(G, v): return [sum(a*b for a, b in zip(r, v)) for r in G]
worst = 0
for q in (1, 2, 3):
    for _ in range(60):
        M = random.choice((4, 6, 10, 30, 100))
        L = [elem((i+1) % 3, M) for i in range(3*q)]           # letters in Gamma_{i mod 3}, i=1,...,3q
        v = e0
        for G, _c in reversed(L): v = ap(G, v)
        prod = F(1)
        for _G, c in L: prod *= c
        if q == 1: assert form(v, e0) == prod
        R = rot(); z = R[0]                                    # unit vector of P_0
        iota = [F(1)]+z+[F(0)]*(n-4)
        dev = abs(math.log(form(iota, v)/prod)); bound = 40*q/min(c for _G, c in L)**2
        assert dev <= bound; worst = max(worst, float(dev/bound))
print('OBS (3) for p=2: exact identity for q=1; deviation/bound at most %.3f in 180 random words' % worst)
