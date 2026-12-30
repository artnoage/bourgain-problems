"""Exact rational checks of (4.9), (4.10), (5.2), (5.4), (5.6), Lemma 7 (algebra), Lemma 8, (6.6), (6.7),
and of the derivative of l.omega^B along d/dv_j at fixed g.

Polynomials in u_j, ubar_j, h_x: dict {(a, a', c): coefficient}, coefficients = complex rationals (re, im).
"""
from fractions import Fraction as Fr
import itertools, random, sys

random.seed(12345)
n = 4                      # number of sites


class Q:                    # Gaussian rationals
    __slots__ = ("r", "i")

    def __init__(self, r, i=0):
        self.r = Fr(r); self.i = Fr(i)

    def __add__(s, o): o = q(o); return Q(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __neg__(s): return Q(-s.r, -s.i)
    def __sub__(s, o): o = q(o); return Q(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return q(o) - s
    def __mul__(s, o): o = q(o); return Q(s.r * o.r - s.i * o.i, s.r * o.i + s.i * o.r)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = q(o); d = o.r * o.r + o.i * o.i
        return Q((s.r * o.r + s.i * o.i) / d, (s.i * o.r - s.r * o.i) / d)
    def conj(s): return Q(s.r, -s.i)
    def __eq__(s, o): o = q(o); return s.r == o.r and s.i == o.i
    def iszero(s): return s.r == 0 and s.i == 0
    def __repr__(s): return f"({s.r}+{s.i}i)"


def q(x): return x if isinstance(x, Q) else Q(x)
I = Q(0, 1)


def add(p, r, f=1):
    out = dict(p)
    for k, c in r.items():
        v = out.get(k, Q(0)) + q(f) * c
        if v.iszero(): out.pop(k, None)
        else: out[k] = v
    return out


def scal(p, f): return {k: q(f) * c for k, c in p.items() if not (q(f) * c).iszero()}


def mono(a=(), ap=(), c=()):
    A = [0] * n; B = [0] * n; C = [0] * n
    for j in a: A[j] += 1
    for j in ap: B[j] += 1
    for x in c: C[x] += 1
    return (tuple(A), tuple(B), tuple(C))


def bracket(G, H):
    """{G,H} = -i sum_j (dG/du_j dH/dub_j - dG/dub_j dH/du_j)"""
    out = {}
    for (a, ap, c), g in G.items():
        for (b, bp, d), h in H.items():
            for j in range(n):
                w = a[j] * bp[j] - ap[j] * b[j]
                if w == 0: continue
                k = (tuple(a[i] + b[i] - (i == j) for i in range(n)),
                     tuple(ap[i] + bp[i] - (i == j) for i in range(n)),
                     tuple(c[i] + d[i] for i in range(n)))
                v = out.get(k, Q(0)) + (-1) * I * w * g * h
                if v.iszero(): out.pop(k, None)
                else: out[k] = v
    return out


def supp(k):
    a, ap, c = k
    return frozenset(j for j in range(n) if a[j] or ap[j] or c[j])


def degree(k): return sum(k[0]) + sum(k[1]) + 2 * sum(k[2])


def rand_orth():
    """Cayley transform of a rational skew matrix: rational orthogonal matrix"""
    import sympy as sp
    M = sp.zeros(n)
    for i in range(n):
        for j in range(i):
            v = sp.Rational(random.randint(-6, 6), random.randint(2, 7)); M[i, j] = v; M[j, i] = -v
    O = (sp.eye(n) - M) * (sp.eye(n) + M).inv()
    assert O * O.T == sp.eye(n)
    return [[Fr(int(O[i, j].p), int(O[i, j].q)) for j in range(n)] for i in range(n)]


def run(trial, K1=3):
    phi = rand_orth()                # phi[x][j]
    lam = [Fr(random.randint(-30, 30), random.randint(5, 11)) for _ in range(n)]
    b = [Fr(random.randint(10, 25), 10) for _ in range(n)]
    # an arbitrary downward closed family R_1 of index sets (singletons always belong to it)
    pairs = [frozenset(p) for p in itertools.combinations(range(n), 2)]
    allowed_pairs = set(p for p in pairs if random.random() < 0.6)
    fam = set([frozenset([i]) for i in range(n)]) | allowed_pairs
    for r in (3, 4):
        for s in itertools.combinations(range(n), r):
            if all(frozenset(p) in fam for p in itertools.combinations(s, r - 1)) and random.random() < 0.7:
                fam.add(frozenset(s))
    inR1 = lambda s: frozenset(s) in fam

    # P from the definition (5.2)
    P = {}
    for x in range(n):
        for i in range(n):
            for j in range(n):
                P = add(P, {mono((i,), (j,), (x,)): q(phi[x][i] * phi[x][j])})
        for i, j, m, k in itertools.product(range(n), repeat=4):
            P = add(P, {mono((i, j), (m, k)): q(b[x] * phi[x][i] * phi[x][j] * phi[x][m] * phi[x][k] / 2)})
    # bound of the coefficients: 2 b_* sum_x |phi phi phi phi|
    bst = max(abs(t) for t in b)
    for (a, ap, c), v in P.items():
        if sum(c) == 0:
            idx = [i for i in range(n) for _ in range(a[i])] + [i for i in range(n) for _ in range(ap[i])]
            bound = 2 * bst * sum(abs(phi[x][idx[0]] * phi[x][idx[1]] * phi[x][idx[2]] * phi[x][idx[3]]) for x in range(n))
            assert abs(v.r) <= bound and v.i == 0
    Ple = {k: v for k, v in P.items() if inR1(supp(k))}
    Nl = {mono((j,), (j,)): q(lam[j]) for j in range(n) if lam[j] != 0}
    S = [[phi[x][j] ** 2 for x in range(n)] for j in range(n)]
    G = [sum(b[x] * phi[x][j] ** 4 for x in range(n)) for j in range(n)]
    B = [[(2 - (i == j)) * sum(b[x] * S[i][x] * S[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    Sle = [[S[j][x] if inR1({j, x}) else Fr(0) for x in range(n)] for j in range(n)]
    Ble = [[B[i][j] if inR1({i, j}) else Fr(0) for j in range(n)] for i in range(n)]
    # (5.6)
    Z4 = {}
    for j in range(n):
        for x in range(n):
            Z4 = add(Z4, {mono((j,), (j,), (x,)): q(Sle[j][x])})
        for i in range(n):
            Z4 = add(Z4, {mono((i, j), (i, j)): q(Ble[i][j] / 2)})
    diag = {k: v for k, v in Ple.items() if k[0] == k[1]}
    assert add(Z4, diag, -1) == {}, "(5.6) fails"
    # F_B
    FB = {}
    for k, v in Ple.items():
        a, ap, c = k
        if a != ap:
            assert sum(a) == sum(ap) and sum(a) in (1, 2)
            l = [a[i] - ap[i] for i in range(n)]
            assert sum(l) == 0 and sum(map(abs, l)) in (2, 4)
            div = sum(l[i] * lam[i] for i in range(n))
            if div == 0: return None
            FB[k] = I * v / div
    # real:
    for (a, ap, c), v in FB.items():
        assert FB[(ap, a, c)] == v.conj()
    assert add(bracket(Nl, FB), add(Z4, Ple, -1), -1) == {}, "homological equation fails"
    # Lemma 7, algebra: sum_{n<=K1} ad^n/n! (N+P<=) = N + Z4 + T1
    adN = [add(Nl, Ple)]
    for m in range(K1):
        adN.append(bracket(adN[-1], FB))
    lhs = {}; f = 1
    for m in range(K1 + 1):
        if m: f *= m
        lhs = add(lhs, adN[m], Fr(1, f))
    adP = [Ple]; adD = [add(Z4, Ple, -1)]
    for m in range(K1): adP.append(bracket(adP[-1], FB))
    for m in range(K1 - 1): adD.append(bracket(adD[-1], FB))
    T1 = {}; f = 1
    for m in range(1, K1 + 1):
        f *= m
        T1 = add(T1, adP[m], Fr(1, f))
    f = 1
    for m in range(1, K1):
        f *= (m + 1)
        T1 = add(T1, adD[m], Fr(1, f))
    assert add(lhs, add(add(Nl, Z4), T1), -1) == {}, "(5.9): T1 fails"
    assert min(degree(k) for k in T1) >= 6 and max(degree(k) for k in T1) <= 4 + 2 * K1
    T2 = bracket(adN[-1], FB)
    T2b = add(bracket(adD[-1], FB), bracket(adP[-1], FB))
    assert add(T2, T2b, -1) == {} and min(degree(k) for k in T2) >= 4 + 2 * K1
    # Lemma 8 with this arbitrary cut-off
    Del = [[Ble[i][j] + (i == j) * G[j] - 2 * sum(b[x] * Sle[i][x] * Sle[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    h = [Fr(random.randint(-20, 20), 100) for _ in range(n)]
    xi = [Fr(random.randint(1, 20), 100) for _ in range(n)]
    v = [-G[j] * xi[j] for j in range(n)]
    g = [h[x] + 2 * b[x] * sum(Sle[j][x] * xi[j] for j in range(n)) for x in range(n)]
    for i in range(n):
        lft = sum(Sle[i][x] * h[x] for x in range(n)) + sum(Ble[i][j] * xi[j] for j in range(n))
        rgt = sum(Sle[i][x] * g[x] for x in range(n)) + v[i] + sum(Del[i][j] * xi[j] for j in range(n))
        assert lft == rgt, "Lemma 8 fails"
        for j in range(n):
            if inR1({i, j}):
                assert Del[i][j] == 2 * sum(b[x] * (S[i][x] * S[j][x] - Sle[i][x] * Sle[j][x]) for x in range(n))
            else:
                assert Del[i][j] == -2 * sum(b[x] * Sle[i][x] * Sle[j][x] for x in range(n))
            assert Del[i][j] == Del[j][i]
    # the vector field X_j = d/dv_j at fixed (g, theta^0): xi_j -> -1/G_j, h_x -> 2 b_x S<=_jx/G_j
    for j in range(n):
        for i in range(n):
            d = sum(Sle[i][x] * 2 * b[x] * Sle[j][x] / G[j] for x in range(n)) - Ble[i][j] / G[j]
            assert d == (i == j) - Del[i][j] / G[j]
    # no cut-off at all: Delta = 0
    full = [[B[i][j] + (i == j) * G[j] - 2 * sum(b[x] * S[i][x] * S[j][x] for x in range(n)) for j in range(n)] for i in range(n)]
    assert all(full[i][j] == 0 for i in range(n) for j in range(n))
    # (6.6): ad_FB^m J_j consists of monomials of degree 2m+2; m=1: monomials of F_B with factor i(a_j - a'_j)
    for j in range(n):
        J = {mono((j,), (j,)): Q(1)}
        br = bracket(J, FB)
        want = {k: I * (k[0][j] - k[1][j]) * c for k, c in FB.items() if k[0][j] != k[1][j]}
        assert add(br, want, -1) == {}
        br2 = bracket(br, FB)
        assert all(degree(k) == 6 for k in br2)
    return len(Ple), len(FB), len(T1), len(T2)


cnt = 0
for t in range(12):
    r = run(t, K1=2 if t % 3 else 3)
    if r: cnt += 1; print("trial", t, "ok; #P<=, #F_B, #T1, #T2 =", r, flush=True)
print("all exact identities verified in", cnt, "trials")
