#!/usr/bin/env python3
# Checks of the elementary facts in Section 3 (C) of the report: finite sets
#   Lambda_t = { e_i + e_j + h_ij e_0 : {i,j} in a graph } in Z^(t+1)
# (small parameters, exact arithmetic; not proofs).
import random
from fractions import Fraction
from itertools import combinations, product
from math import log, sqrt

random.seed(3)


def rank(rows):
    rows = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def matching(E):
    if not E:
        return 0
    (a, b), rest = E[0], E[1:]
    return max(matching(rest), 1 + matching([e for e in rest if a not in e and b not in e]))


# 1. a graph with k edges has a star or a matching with at least sqrt(k/2) edges;
#    the corresponding elements are linearly independent
for rep in range(400):
    t = random.randint(2, 8)
    pairs = list(combinations(range(1, t + 1), 2))
    E = random.sample(pairs, random.randint(1, len(pairs)))
    nu = matching(E)
    deg = max(sum(1 for e in E if v in e) for v in range(1, t + 1))
    assert len(E) <= 2 * nu * deg
    c = max(range(1, t + 1), key=lambda v: sum(1 for e in E if v in e))
    star = [e for e in E if c in e]
    vec = []
    for i, j in star:
        v = [0] * (t + 1)
        v[i] += 1
        v[j] += 1
        v[0] = random.randint(-50, 50)
        vec.append(v)
    assert rank(vec) == len(star)
print("1. star or matching: ok")

# 2. Freiman's lemma: |A+A| >= (k+1)|A| - k(k+1)/2 >= (k/2+1)|A|, k = affine dimension
cnt = 0
for rep in range(3000):
    d = random.randint(1, 4)
    s = random.randint(1, 3)
    box = list(product(range(s + 1), repeat=d))
    A = random.sample(box, random.randint(1, min(len(box), 12)))
    k = rank([[a - b for a, b in zip(x, A[0])] for x in A[1:]]) if len(A) > 1 else 0
    S = {tuple(a + b for a, b in zip(x, y)) for x in A for y in A}
    assert len(S) >= (k + 1) * len(A) - k * (k + 1) // 2
    assert 2 * len(S) >= (k + 2) * len(A)
    cnt += 1
print("2. Freiman's lemma:", cnt, "random sets ok")

# 3. translates of A-A contain at most 2(2D-1)^2 elements of Lambda_t (small random instances)
worst = 0
for rep in range(200):
    t = random.randint(3, 6)
    pairs = list(combinations(range(1, t + 1), 2))
    N = 5
    L = []
    for i, j in pairs:
        v = [0] * (t + 1)
        v[i] = v[j] = 1
        v[0] = random.randint(-N, N)
        L.append(tuple(v))
    # A built from differences of elements of Lambda_t and an interval in direction e_0
    gens = [tuple(a - b for a, b in zip(x, y)) for x, y in [random.sample(L, 2) for _ in range(random.randint(0, 2))]]
    A = {tuple([h] + [0] * t) for h in range(0, 2 * N + 1)}
    for g in gens:
        A |= {tuple(a + b for a, b in zip(x, g)) for x in A}
    S = {tuple(a + b for a, b in zip(x, y)) for x in A for y in A}
    D = Fraction(len(S), len(A))
    H = {tuple(a - b for a, b in zip(x, y)) for x in A for y in A}
    for x in L:
        c = sum(1 for y in L if tuple(a - b for a, b in zip(y, x)) in H)
        assert c <= 2 * (2 * D - 1) ** 2
        worst = max(worst, float(c / (2 * (2 * D - 1) ** 2)))
print("3. at most 2(2D-1)^2 elements in a translate of A-A: ok, largest ratio %.3f" % worst)

# 4. from which t the union bound works for r (x = t^(2(r+1)) 3^(-sqrt(t)/2) <= 1/4)
for r in (1, 2, 3, 5, 10):
    t = 2
    while 2 * (r + 1) * log(t, 3) - sqrt(t) / 2 > -log(4, 3) or t < 100:
        t = int(t * 1.05) + 1
    print("4. r=%d: t about %d is large enough" % (r, t))

# 5. (iv): |B| + (log|A|)^2 <= 4.3 t for |A| = floor(3^sqrt t) + 1
for t in range(1, 3000):
    la = log(3) * sqrt(t) + log(2)
    assert t + la * la <= 4.3 * t
print("5. |B| + (log|A|)^2 <= 4.3 t: ok")
