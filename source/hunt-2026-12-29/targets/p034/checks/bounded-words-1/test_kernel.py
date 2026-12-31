#!/usr/bin/env python3
# Tests of Section 3 (Steps 1 to 4), of the proof of Corollary 2 and of the second derivation
# in the report. Coefficients are computed exactly (Fractions); not proofs.
from fractions import Fraction as Fr
from itertools import product, combinations
from math import cosh, exp, log, cos, pi, sqrt, e
import cmath
import random

random.seed(7)


class Grp:
    """finite abelian group Z_{n1} x ... x Z_{nk}, written as tuples"""

    def __init__(self, *n):
        self.n = n

    def add(self, a, b):
        return tuple((x + y) % k for x, y, k in zip(a, b, self.n))

    def neg(self, a):
        return tuple((-x) % k for x, k in zip(a, self.n))

    def mul(self, c, a):
        return tuple((c * x) % k for x, k in zip(a, self.n))

    def zero(self):
        return tuple(0 for _ in self.n)

    def elements(self):
        return list(product(*[range(k) for k in self.n]))

    def ch(self, a, g):
        return cmath.exp(2j * pi * sum(x * y / k for x, y, k in zip(a, g, self.n)))


def lin(G, n, B):
    s = G.zero()
    for c, b in zip(n, B):
        if c:
            s = G.add(s, G.mul(c, b))
    return s


def small_doubling_data(G, A):
    E = {G.add(a, b) for a in A for b in A}
    J = {}
    for x in E:
        for y in E:
            d = G.add(x, G.neg(y))
            J[d] = J.get(d, 0) + 1
    J = {d: Fr(c, len(E)) for d, c in J.items()}      # = |E cap (E+d)|/|E|
    F = {G.add(a, G.neg(b)) for a in A for b in A}
    D = Fr(len(E), len(A))
    assert all(J[f] >= 1 / D for f in F) and J[G.zero()] == 1
    return E, J, F, D


def quasi_mod(G, B, V):
    return all(lin(G, n, B) not in V for n in product((-1, 0, 1), repeat=len(B)) if any(n))


def random_B(G, V, size, tries=4000):
    els = G.elements()
    B = []
    for _ in range(tries):
        if len(B) == size:
            break
        b = random.choice(els)
        if b not in B and quasi_mod(G, B + [b], V):
            B.append(b)
    return B


print("A. kernel of Step 3: mass 1, influences >= 2^-r/D (exact)")
cases = 0
order2 = 0
for G, As in [
    (Grp(4096), [[(i,) for i in range(0, 5)], [(3 * i,) for i in range(0, 4)]]),
    (Grp(2, 2, 2, 2, 2, 9), [[(0, 0, 0, 0, 0, i) for i in (0, 1)], [(0, 0, 0, 0, 0, 3 * i) for i in range(3)]]),
    (Grp(2, 2, 2, 2, 2, 2, 2), [[(0,) * 7], [(i, 0, 0, 0, 0, 0, 0) for i in (0, 1)]]),
    (Grp(8, 8, 16), [[(0, i, 0) for i in (0, 1)], [(0, 4 * i, 0) for i in (0, 1)]]),
]:
    for A in As:
        E, J, F, D = small_doubling_data(G, A)
        V = {d for d, c in J.items() if c}
        assert V == {G.neg(v) for v in V}
        for rep in range(3):
            B = random_B(G, V, 5)
            if len(B) < 2:
                continue
            order2 += sum(1 for b in B if G.mul(2, b) == G.zero())
            nx = random.randint(1, len(B))
            X, Y = B[:nx], B[nx:]
            BB = X + Y
            allw = list(product((-1, 0, 1), repeat=len(BB)))
            # mass: only n = 0 contributes, for all w
            zero_terms = [n for n in allw if J.get(G.neg(lin(G, n, BB)), 0) != 0]
            assert zero_terms == [tuple([0] * len(BB))]
            for r in (1, 2, 3):
                beta = Fr(1, 2 ** r) / D
                for xi in range(nx):
                    for ny in product((-1, 0, 1), repeat=len(Y)):
                        if sum(map(abs, ny)) <= r - 1:
                            for h in F:
                                nn = tuple(1 if i == xi else 0 for i in range(nx)) + ny
                                chi = G.add(lin(G, nn, BB), h)
                                # influence of x on chi: sum over n with n_x=1, other x' zero
                                a = Fr(0)
                                for my in product((-1, 0, 1), repeat=len(Y)):
                                    mm = tuple(1 if i == xi else 0 for i in range(nx)) + my
                                    c = J.get(G.add(chi, G.neg(lin(G, mm, BB))), Fr(0))
                                    a += Fr(1, 2 ** sum(map(abs, mm))) * c
                                assert a >= beta
                                cases += 1
print("   %d (chi, x) pairs checked, letters of order two used: %d" % (cases, order2))

print("B. Lemma 1: sup on the torus <= 2^(l/2) * maximum on the grid {1,i,-1,-i}^N (random samples)")
worst = 0
for rep in range(60):
    N = random.randint(1, 4)
    l = random.randint(1, N)
    mons = [S for k in range(0, l + 1) for S in combinations(range(N), k)]
    co = {S: complex(random.gauss(0, 1), random.gauss(0, 1)) for S in mons if random.random() < .7}

    def R(z):
        s = 0
        for S, c in co.items():
            p = c
            for i in S:
                p *= z[i]
            s += p
        return abs(s)

    grid = max(R(z) for z in product((1, 1j, -1, -1j), repeat=N))
    if grid == 0:
        continue
    sup = max(R([cmath.exp(2j * pi * random.random()) for _ in range(N)]) for _ in range(1500))
    assert sup <= 2 ** (l / 2) * grid + 1e-9
    worst = max(worst, sup / grid / 2 ** (l / 2))
print("   largest ratio sup / (2^(l/2) max_grid) seen: %.3f" % worst)

print("C. removal of rare letters, choice of X (Steps 1 and 2) on random word systems")
for rep in range(200):
    nb = random.randint(3, 12)
    r = random.randint(1, 3)
    K = random.randint(1, 6)
    els = set()
    for _ in range(random.randint(5, 150)):
        k = random.randint(1, r)
        S = random.sample(range(nb), k)
        els.add(tuple(sorted((s, random.choice((-1, 1))) for s in S)))
    B0 = set(range(nb))
    E0 = set(els)
    removed = 0
    while True:
        rare = [b for b in B0 if sum(1 for e_ in E0 if any(s == b for s, _ in e_)) < K]
        if not rare:
            break
        b = rare[0]
        gone = {e_ for e_ in E0 if any(s == b for s, _ in e_)}
        assert len(gone) < K
        removed += len(gone)
        E0 -= gone
        B0.discard(b)
    assert removed <= K * (nb - len(B0))
    assert all(s in B0 for e_ in E0 for s, _ in e_)
    assert not B0 or r * len(E0) >= K * len(B0)          # Remark 1
    if B0:
        sg = {}
        for b in B0:
            p = sum(1 for e_ in E0 if (b, 1) in e_)
            q = sum(1 for e_ in E0 if (b, -1) in e_)
            sg[b] = 1 if p >= q else -1
            assert 2 * max(p, q) >= K
        k = -(-K // 2)
        Eb = {b: random.sample(sorted(e_ for e_ in E0 if (b, sg[b]) in e_), k) for b in B0}
        # exact expectation over the random set X_0 (each letter with probability 1/r)
        exp_cnt = Fr(0)
        lst = sorted(B0)
        if len(lst) <= 9:
            for bits in product((0, 1), repeat=len(lst)):
                X0 = {b for b, t in zip(lst, bits) if t}
                p = Fr(1)
                for t in bits:
                    p *= Fr(1, r) if t else 1 - Fr(1, r)
                if p == 0:
                    continue
                c = 0
                for x in X0:
                    Ax = [e_ for e_ in Eb[x] if all(s == x or s not in X0 for s, _ in e_)]
                    if len(Ax) >= k / (2 * e):
                        c += 1
                exp_cnt += p * c
            assert exp_cnt >= len(lst) / (2 * e * r) - 1e-12
print("   ok")

print("D. Corollary 2: Riesz product and the second derivation, finite groups")
for G in (Grp(2, 2, 2, 2, 9), Grp(243), Grp(4, 8, 5)):
    els = G.elements()
    for rep in range(4):
        Q = random_B(G, {G.zero()}, 5)
        q = len(Q)
        eps = {c: cmath.exp(2j * pi * random.random()) for c in Q}
        # integral of P for one choice of eps
        tot = 0
        for g in els:
            P = 1
            for c in Q:
                P *= 1 + (eps[c] * G.ch(c, g)).real
            tot += P
        assert abs(tot / len(els) - 1) < 1e-9
        # exponential moment of f = sum Re gamma: at most cosh(lam)^q
        for lam in (0.1, 0.5, 1.0, 2.0):
            mom = sum(exp(lam * sum(G.ch(c, g).real for c in Q)) for g in els) / len(els)
            assert mom <= cosh(lam) ** q + 1e-9
# mean of xi(1+xi) for xi = Re of a uniform unimodular variable
n = 1000
assert abs(sum(cos(2 * pi * k / n) * (1 + cos(2 * pi * k / n)) for k in range(n)) / n - .5) < 1e-12
print("   integral of P = 1, E xi(1+xi) = 1/2, exponential moments <= cosh^q: ok")

print("E. second derivation, inequality (1/2) delta^2 q <= log D + log|A| + |B_0| log 2, in Z")
worst = 0
for rep in range(300):
    m = random.randint(1, 4)
    N = (3 ** m - 1) // 2
    b0 = random.randint(0, max(0, int(m * log(3))))
    if b0 == 0:
        continue
    B0 = [3 ** (m + i) for i in range(b0)]
    r = random.randint(1, 3)
    Q = []
    sums = {0}
    for _ in range(300):
        w = [0] * b0
        for i in random.sample(range(b0), random.randint(1, min(r, b0))):
            w[i] = random.choice((-1, 1))
        x = sum(a * b for a, b in zip(w, B0)) + random.randint(-N, N)
        if x in sums or -x in sums:
            continue
        Q.append(x)
        sums = sums | {s + x for s in sums} | {s - x for s in sums}
        if len(sums) > 200000:
            break
    q = len(Q)
    D = 2
    delta = 2.0 ** (-r) / D
    rhs = log(D) + log(N + 1) + b0 * log(2)
    assert 0.5 * delta ** 2 * q <= rhs
    worst = max(worst, 0.5 * delta ** 2 * q / rhs)
print("   largest ratio seen: %.3f" % worst)
print("all assertions passed")
