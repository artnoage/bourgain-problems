"""
Exact check (coefficients in Q(i) modulo a 62-bit prime, both embeddings) of the algebra of Section 5 and
of (4.5), (4.6), (6.6), (6.7) for 3 or 4 modes and a NON gauge invariant real P with terms of degree 4,5,6.
"""
import random, sys, time
from math import factorial
from gfpoly import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
p = int(sys.argv[3]) if len(sys.argv) > 3 else 6
random.seed(seed)
R = Ring(["u%d" % i for i in range(n)] + ["w%d" % i for i in range(n)])     # w = ubar
u, w = R.gens[:n], R.gens[n:]


def bracket(G, H):
    r = R.zero
    for j in range(n):
        r = r + G.diff(j) * H.diff(n + j) - G.diff(n + j) * H.diff(j)
    return r * (-IM)


def ad(F, G):
    return bracket(G, F)


def conj(G):
    return R.from_dict({m[n:] + m[:n]: c.conj() for m, c in G.terms()})


def rand_real(deg, count):
    d = {}
    for _ in range(count):
        m = [0] * (2 * n)
        for _ in range(deg):
            m[random.randrange(2 * n)] += 1
        d[tuple(m)] = ratc()
    G = R.from_dict(d)
    return G + conj(G)


lam = [Q.make(random.randint(-10 ** 6, 10 ** 6), 999983) for _ in range(n)]
Nlam = R.zero
for j in range(n):
    Nlam = Nlam + u[j] * w[j] * lam[j]


def dv(m):
    s = ZERO
    for j in range(n):
        s = s + Q(m[j] - m[n + j]) * lam[j]
    return s


for _ in range(50):
    m = tuple(random.randint(0, 3) for _ in range(2 * n))
    t = R.from_dict({m: ONE})
    assert bracket(Nlam, t) == t * (IM * dv(m))
print("(4.6) ok")

# (4.5): d/dt G(u(t)) for i u' = dH/dubar, H real:  u' = -i dH/dw,  w' = +i dH/du
G0, H0 = rand_real(4, 4), rand_real(5, 4)
lhs = R.zero
for j in range(n):
    lhs = lhs + G0.diff(j) * (H0.diff(n + j) * (-IM)) + G0.diff(n + j) * (H0.diff(j) * IM)
assert lhs == bracket(G0, H0)
assert conj(bracket(G0, H0)) == bracket(G0, H0)
print("(4.5) ok, bracket of real functions is real")

isdiag = lambda m: m[:n] == m[n:]
B = [[None] * n for _ in range(n)]
for i in range(n):
    for j in range(i, n):
        B[i][j] = B[j][i] = Q.make(random.randint(1, 9), 7 if i == j else 97)
P4 = rand_real(4, 5).filter(lambda m: not isdiag(m))
for i in range(n):
    for j in range(n):
        P4 = P4 + u[i] * w[i] * u[j] * w[j] * (B[i][j] * Q.make(1, 2))
Pd = {4: P4, 5: rand_real(5, 3), 6: rand_real(6, 3)}
D = 6


def compositions(total, parts, hi):
    if parts == 0:
        if total == 0:
            yield ()
        return
    for a in range(4, hi + 1):
        if a - 2 <= total:
            for rest in compositions(total - (a - 2), parts - 1, hi):
                yield (a,) + rest


F, Z = {}, {}


def chain(ns, G):
    for a in reversed(ns):
        G = ad(F[a], G)
    return G


for nn in range(4, p + 1):
    Y = R.zero
    for k in range(2, nn):
        for ns in compositions(nn - 2, k, p):
            Y = Y + chain(ns, Nlam) * Q.make(1, factorial(k))
    for k in range(0, nn):
        for mm in range(4, D + 1):
            for ns in compositions(nn - mm, k, p):
                Y = Y + chain(ns, Pd[mm]) * Q.make(1, factorial(k))
    Z[nn] = Y.filter(isdiag)
    F[nn] = R.from_dict({m: IM * c * dv(m).inv() for m, c in Y.terms() if not isdiag(m)})
    assert ad(F[nn], Nlam) == Z[nn] - Y
    assert conj(F[nn]) == F[nn] and conj(Z[nn]) == Z[nn]
    print("degree", nn, " #Y", Y.nterms(), " #F", F[nn].nterms(), " #Z", Z[nn].nterms())

FB, ZB, Pt = R.zero, R.zero, R.zero
for k in F:
    FB, ZB = FB + F[k], ZB + Z[k]
for k in Pd:
    Pt = Pt + Pd[k]
assert Z[5].iszero() if 5 in Z else True
K = (p - 2 + 1) // 2 + 0          # smallest K for which all terms of degree <= p are contained
S, term = R.zero, Nlam + Pt
t0 = time.time()
for k in range(0, K + 1):
    S = S + term * Q.make(1, factorial(k))
    term = ad(FB, term)
    print("   ad^%d: %d terms, degrees %s  (%.1fs)" % (k + 1, term.nterms(), term.degs(), time.time() - t0))
low = S.filter(lambda m: sum(m) <= p)
assert low == Nlam + ZB
print("terms of degree <= %d of the finite Taylor sum (K=%d) = N_lambda + Z_B : ok" % (p, K))
assert min(term.degs()) >= 2 + 2 * (K + 1)
print("min degree of ad^{K+1}: %d >= %d ok" % (min(term.degs()), 2 + 2 * (K + 1)))

for j in range(n):
    for nn in F:
        rhs = R.from_dict({m: c * IM * Q(m[j] - m[n + j]) for m, c in F[nn].terms() if m[j] != m[n + j]})
        assert bracket(u[j] * w[j], F[nn]) == rhs
print("{J_j,F_n} = i(a_j-a'_j) x monomials containing j: ok")

K1 = 2
xi = []
for j in range(n):
    t, s = u[j] * w[j], R.zero
    for k in range(K1 + 1):
        s = s + t * Q.make((-1) ** k, factorial(k))
        if k < K1:
            t = ad(FB, t)
    xi.append(s)
    assert conj(s) == s
RJ = Ring(["J%d" % i for i in range(n)])
ZJ = {nn: RJ.from_dict({m[:n]: c for m, c in Z[nn].terms()}) for nn in Z}


def subsJ(f, vals):
    r = R.zero
    for m, c in f.terms():
        t = R.const(c)
        for i in range(n):
            if m[i]:
                t = t * vals[i] ** m[i]
        r = r + t
    return r


for j in range(n):
    om = R.const(lam[j])
    for nn in ZJ:
        om = om + subsJ(ZJ[nn].diff(j), xi)
    rj = R.zero
    for m in range(n):
        rj = rj + (xi[m] - u[m] * w[m]) * B[j][m]
    for nn in ZJ:
        if nn >= 5:
            rj = rj + subsJ(ZJ[nn].diff(j), xi)
    rhs = R.const(lam[j]) + rj
    for m in range(n):
        rhs = rhs + u[m] * w[m] * B[j][m]
    assert om == rhs
    print("j=%d (6.7) ok; lowest degree of xi'_j-J_j: %d, of r_j: %d (both should be >= 4)" % (
        j, min((xi[j] - u[j] * w[j]).degs()), min(rj.degs())))
print("ALL OK  seed=%d n=%d p=%d" % (seed, n, p))
