"""Exact checks (integers and fractions) for Lemma 2(b), 4.3, 4.6, Lemma 5, 5.6, (5.2)
and for the plane step of the second derivation of Theorem H(b), d = 3."""
import random
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

random.seed(20261231)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(n) if M[0][j])


def rk(rows, s):
    for k in range(min(len(rows), s), 0, -1):
        for R in combinations(rows, k):
            for C in combinations(range(s), k):
                if det([[r[c] for c in C] for r in R]):
                    return k
    return 0


def prim(v):
    g = 0
    for a in v:
        g = gcd(g, a)
    return tuple(a // g for a in v) if g else tuple(v)


def rand_lam(s, n, m, zero=.15):
    """rows lambda_1..lambda_n (functionals on Z^s), injective; fat vector c in a box or None"""
    while True:
        L = [tuple(random.randint(-m, m) for _ in range(s)) if random.random() > zero else tuple([0] * s)
             for _ in range(n)]
        if rk(L, s) < s:
            continue
        best = None
        for c in product(range(-6, 7), repeat=s):
            if all(dot(l, c) > 0 for l in L if any(l)):
                best = c
                break
        return L, best


def incone(L, x):
    return all(dot(l, x) >= 0 for l in L)


# ---- Lemma 2(b)
cnt = 0
while cnt < 400:
    s = random.choice([1, 2, 3])
    n = random.randint(s, s + 2)
    L, c = rand_lam(s, n, 3)
    if c is None:
        continue
    N = random.randint(1, 4)
    b = tuple(random.randint(-5, 5) for _ in range(s))
    j = 0
    while not incone(L, b):
        b = tuple(x + N * y for x, y in zip(b, c))
        j += 1
        assert j < 100
    I = [l for l in L if any(l)]
    B = {1: 60, 2: 25, 3: 10}[s]
    for x in product(range(-B, B + 1), repeat=s):
        if not incone(L, x) or any((p - q) % N for p, q in zip(x, b)):
            continue
        y = tuple((p - q) // N for p, q in zip(x, b))
        left = not incone(L, y)                                     # x in S \ (b+N C)
        right = any(0 <= dot(l, x) < dot(l, b) for l in I)          # x in C cap R'
        assert left == right
    cnt += 1
print("Lemma 2(b): S \\ (b+NC) = C cap R' in", cnt, "random cases")


# ---- 4.3
def edges2(L):
    """integer edge vectors of a fat cone in the plane"""
    E = set()
    for l in L:
        if any(l):
            for w in ((-l[1], l[0]), (l[1], -l[0])):
                if incone(L, w):
                    E.add(prim(w))
    return sorted(E)


cnt = 0
while cnt < 400:
    n = random.randint(2, 5)
    L, c = rand_lam(2, n, 4)
    if c is None:
        continue
    w = edges2(L)
    assert len(w) == 2, (L, w)
    D = w[0][0] * w[1][1] - w[0][1] * w[1][0]
    seen = {}
    B = 30
    for x in product(range(-B, B + 1), repeat=2):
        b1 = F(x[0] * w[1][1] - x[1] * w[1][0], D)
        b2 = F(w[0][0] * x[1] - w[0][1] * x[0], D)
        inside = incone(L, x)
        assert inside == (b1 >= 0 and b2 >= 0)
        fr = (b1 - (b1.numerator // b1.denominator), b2 - (b2.numerator // b2.denominator))
        # b' = fr_1 w_1+fr_2 w_2; x in C iff x = b'+j_1 w_1+j_2 w_2 with j_1, j_2 >= 0
        assert inside == (b1 - fr[0] >= 0 and b2 - fr[1] >= 0)
        seen[fr] = 1
    assert len(seen) <= abs(D)
    cnt += 1
print("4.3, s = 2: two integer edges, classes are quadrants in", cnt, "random cases")


# ---- 4.6: relation, sign pattern, number of edges of the real cone
def relation(L):
    g = []
    for i in range(4):
        M = [list(L[j]) for j in range(4) if j != i]
        g.append((-1) ** i * det(M))
    return prim(g)


def edges3(L):
    E = set()
    for a, b in combinations([l for l in L if any(l)], 2):
        v = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        if not any(v):
            continue
        for w in (v, tuple(-t for t in v)):
            if incone(L, w):
                E.add(prim(w))
    return E


stat = {}
cnt = 0
while cnt < 3000:
    L, c = rand_lam(3, 4, 3)
    if c is None:
        continue
    g = relation(L)
    assert any(g) and all(sum(g[i] * L[i][k] for i in range(4)) == 0 for k in range(3))
    p, m = sum(v > 0 for v in g), sum(v < 0 for v in g)
    e = len(edges3(L))
    if p == 2 and m == 2:
        assert e == 4
        K = [tuple(abs(g[i]) * t for t in L[i]) for i in range(4)]
        P = [i for i in range(4) if g[i] > 0]
        M = [i for i in range(4) if g[i] < 0]
        assert all(K[P[0]][k] + K[P[1]][k] == K[M[0]][k] + K[M[1]][k] for k in range(3))
    else:
        assert e == 3
        if p > 1:
            g = tuple(-v for v in g)
        P = [i for i in range(4) if g[i] > 0]
        if P:
            h = P[0]
        else:
            Z = [i for i in range(4) if g[i]]
            assert len(Z) == 1 and not any(L[Z[0]])
            h = Z[0]
        rest = [L[i] for i in range(4) if i != h]
        assert det([list(r) for r in rest]) != 0
        for x in product(range(-4, 5), repeat=3):
            assert incone(L, x) == incone(rest, x)
    key = (max(p, m), min(p, m), e)
    stat[key] = stat.get(key, 0) + 1
    cnt += 1
print("4.6: (max,min) of the numbers of positive and negative gamma_i, edges : cases", stat)

# G-cosets: ell = {k1+k2 = k3+k4}: faces used at the end of 4.6
B = 12
G0 = {k for k in product(range(B + 1), repeat=4) if k[0] + k[1] == k[2] + k[3]}
assert {k for k in G0 if k[0] == 0} == {(0, i + j, i, j) for i in range(B + 1) for j in range(B + 1) if i + j <= B}
assert {k for k in G0 if k[0] == k[3] == 0} == {(0, i, i, 0) for i in range(B + 1)}


# ---- Lemma 5
def sigma(b, c, x):
    if x <= b:
        return F(1)
    if x >= c:
        return F(0)
    return (c - x) / (c - b)


def rho(x):
    if x <= 0 or x >= 4:
        return F(0)
    if x < F(1, 6):
        return 6 * x
    if x <= 3:
        return F(1)
    return 4 - x


tested = {"g3>0": 0, "g3=0": 0, "g3<0": 0}
while min(tested.values()) < 150:
    g = (random.randint(1, 6), random.randint(1, 6), random.randint(-6, 6))
    N = random.randint(1, 40)
    key = "g3>0" if g[2] > 0 else "g3=0" if g[2] == 0 else "g3<0"
    if tested[key] >= 150:
        continue
    b = lambda i, k: F(g[i] * k[i], N)
    R = range(-45, 46)

    def third(k1, k2, i):
        """k in H with two given coordinates"""
        return None

    # points of H with two nonnegative coordinates in a box
    H = set()
    for i in range(3):
        if g[i] == 0:
            continue
        o = [j for j in range(3) if j != i]
        for u in range(0, 46):
            for v in range(0, 46):
                r = N - g[o[0]] * u - g[o[1]] * v
                if r % g[i] == 0:
                    k = [0, 0, 0]
                    k[o[0]], k[o[1]], k[i] = u, v, r // g[i]
                    H.add(tuple(k))
    nonempty = False
    for k in H:
        assert b(0, k) + b(1, k) + b(2, k) == 1
        Hi = [all(k[j] >= 0 for j in range(3) if j != i) for i in range(3)]
        inS = min(k) >= 0
        mult = [None] * 3
        for i in (0, 1):
            mult[i] = rho(b(i, k))
        if g[2] > 0:
            mult[2] = rho(b(2, k))
        elif g[2] < 0:
            mult[2] = 1 - sigma(1, 2, abs(b(0, k) + b(1, k)))
        for i in range(3):
            if mult[i] is not None and Hi[i] and mult[i] != 0:
                assert inS                                    # R_i maps X(H_i) into X(S)
        if inS:
            nonempty = True
            u = [1 - sigma(F(1, 6), F(1, 3), abs(b(i, k))) for i in (0, 1)]
            th = sigma(1, 2, abs(b(2, k))) if g[2] < 0 else F(1)
            c = (th * u[0], th * (1 - u[0]) * u[1], 1 - th + th * (1 - u[0]) * (1 - u[1]))
            assert sum(c) == 1
            for i in range(3):
                if c[i] != 0:
                    assert not (i == 2 and g[2] == 0)
                    assert mult[i] == 1                       # R_i f_i = f_i
    if nonempty:
        tested[key] += 1
print("Lemma 5: partition of unity, R_i into S, R_i f_i = f_i:", tested)

# ---- (5.2)
for n in range(8, 3000):
    a = -(-n // 4)
    assert 2 * a <= F(3 * n, 4) and 2 * a < n and n - a < n
    assert F(3 * a, a) == 3 and F(n + 2 * a, n - 2 * a) <= 7 and F(2 * n - a, a) <= 7
for n in range(8, 80):
    a = -(-n // 4)
    for j in range(n):
        f1 = sigma(a, 2 * a, F(j))
        f2 = 1 - f1
        # (S J z^j): first part keeps the coefficient f1 iff sigma_{2a,n}(j) = 1; second part at n-1-j
        assert f1 * sigma(2 * a, n, F(j)) + f2 * sigma(n - a, n, F(n - 1 - j)) == 1
print("(5.2): SJ = id and the norm bounds 3, 4, 7+7 for all n checked")

# ---- 5.6: the coset D in N^3; and the second derivation (plane sections of N^3)
cnt = cnt2 = 0
types = {}
while cnt < 400:
    L, c = rand_lam(2, 3, 3)
    if c is None:
        continue
    a = tuple(random.randint(0, 6) for _ in range(3))
    w = edges2(L)
    w1, w2 = w
    gg = [i for i in range(3) if dot(L[i], w1) == 0 < dot(L[i], w2)]
    hh = [i for i in range(3) if dot(L[i], w2) == 0 < dot(L[i], w1)]
    assert gg and hh
    gi, hi = gg[0], hh[0]
    p = random.choice([2, 3, 5])
    b = tuple(random.randint(-3, 3) for _ in range(2))
    while not incone(L, b):
        b = tuple(x + p * y for x, y in zip(b, c))
    K = p
    while not (K > a[gi] + dot(L[gi], b) and K > a[hi] + dot(L[hi], b)):
        K += p
    for j1, j2 in product(range(-6, 7), repeat=2):
        x = tuple(b[i] + j1 * K * w1[i] + j2 * K * w2[i] for i in range(2))
        y = [a[i] + dot(L[i], x) for i in range(3)]
        assert (min(y) >= 0) == (j1 >= 0 and j2 >= 0)
    cnt += 1
    # second derivation: in every class of Zw1+Zw2 the set {x : lambda_i(x) >= -a_i} is empty or
    # a quadrant minus a finite set
    D = abs(w1[0] * w2[1] - w1[1] * w2[0])
    if D > 40:
        continue
    reps, seen = [], set()
    for x in product(range(0, D + 1), repeat=2):
        s1 = (x[0] * w2[1] - x[1] * w2[0]) % D
        s2 = (w1[0] * x[1] - w1[1] * x[0]) % D
        if (s1, s2) not in seen:
            seen.add((s1, s2))
            reps.append(x)
    assert len(reps) == D
    third = [i for i in range(3) if i not in (gi, hi)][0]
    for x0 in reps:
        P = lambda j1, j2: all(a[i] + dot(L[i], (x0[0] + j1 * w1[0] + j2 * w2[0], x0[1] + j1 * w1[1] + j2 * w2[1])) >= 0
                               for i in range(3))
        # j2 >= m2 from lambda_g, j1 >= m1 from lambda_h (the two conditions involve one variable each)
        num2, den2 = a[gi] + dot(L[gi], x0), dot(L[gi], w2)
        num1, den1 = a[hi] + dot(L[hi], x0), dot(L[hi], w1)
        m2, m1 = -(num2 // den2), -(num1 // den1)
        # third form: A+alpha j1+beta j2 >= 0 with alpha, beta >= 0
        A = a[third] + dot(L[third], x0)
        al, be = dot(L[third], w1), dot(L[third], w2)
        assert al >= 0 and be >= 0
        val = A + al * m1 + be * m2
        if val >= 0:
            t = "quadrant"
        elif al > 0 and be > 0:
            t = "quadrant minus a finite set"
        elif al > 0 or be > 0:
            t = "smaller quadrant"
        else:
            t = "empty"
        types[t] = types.get(t, 0) + 1
        R0 = 25
        for j1, j2 in product(range(m1 - 3, m1 + R0), range(m2 - 3, m2 + R0)):
            q = j1 >= m1 and j2 >= m2
            assert P(j1, j2) == (q and A + al * j1 + be * j2 >= 0)
        cnt2 += 1
print("5.6: N^3 cap D = quadrant in", cnt, "random cases; plane sections, classes:", cnt2, types)
