#!/usr/bin/env python3
"""Own program of the first auditor.
Part 1 (integers, exact): Step 2 (ii) for arbitrary sequences WITH repetitions, also with elements of order 2, with 0 and with t,-t:
   number of subset sums <= B(m);  #{(I,J): equal sums} = sum over x in ker pi, x in {-1,0,1}^m, of 2^(m-|x|^2) >= 4^m/B(m).
Part 2 (floating point; f(0) is a truncated sum, so a is an upper bound up to rounding): {-1,0,1}^4 and sets in Z/2^10.
"""
import itertools, random
from math import comb, log
from collections import Counter
import numpy as np
from exact_checks import qdim, add, neg, closure

rng = random.Random(5)
cases = rept = eq = 0
for mod in ((0,), (2,), (2, 2), (4,), (2, 0), (0, 0), (3,), (2, 4), (12,), (2, 2, 2)):
    for _ in range(40):
        T = [tuple(rng.randrange(n) if n else rng.randrange(-5, 6) for n in mod) for _ in range(rng.choice((1, 2, 3, 4, 5)))]
        q, _Q = qdim(T, mod)
        if q == 0:
            continue
        m = rng.choice((1, 3, 5, 7, 9))
        Y = [rng.choice(T) for _ in range(m)]
        zero = tuple(0 for _ in mod)
        cnt = Counter({zero: 1})
        for y in Y:
            c2 = Counter(cnt)
            for k, v in cnt.items():
                c2[add(k, y, 1, mod)] += v
            cnt = c2
        B = sum(comb(m, j) for j in range(q + 1))
        assert len(cnt) <= B, (mod, T, Y)
        pairs = sum(v * v for v in cnt.values())
        ker = Counter({(zero, 0): 1})                    # (value, number of nonzero coordinates) -> count
        for y in Y:
            k2 = Counter()
            for (s, w), v in ker.items():
                k2[(s, w)] += v; k2[(add(s, y, 1, mod), w + 1)] += v; k2[(add(s, y, -1, mod), w + 1)] += v
            ker = k2
        assert pairs == sum(v * 2 ** (m - w) for (s, w), v in ker.items() if s == zero)
        assert pairs * B >= 4 ** m
        cases += 1; rept += len(set(Y)) < m; eq += len(cnt) == B
print("Part 1: %d sequences (%d with repetitions): count of subset sums, identity for the pairs and lower bound hold; equality in the count: %d" % (cases, rept, eq))

theta = sum(2.0 ** (-k * k) for k in range(-9, 10))
# {-1,0,1}^4
n, H = 4, 18
T = [t for t in itertools.product((-1, 0, 1), repeat=n) if any(t)]
# an explicit quasi-independent set with 8 elements (found by random greedy search, then verified)
best = []
for trial in range(4000):
    D = {(0,) * n}; Q = []
    cand = T[:]; rng.shuffle(cand)
    for t in cand:
        if t not in D:
            D = D | {add(x, t, 1, (0,) * n) for x in D} | {add(x, t, -1, (0,) * n) for x in D}; Q.append(t)
    if len(Q) > len(best):
        best = Q
sums = {tuple(sum(e * b[i] for e, b in zip(eps, best)) for i in range(n)) for eps in itertools.product((0, 1), repeat=len(best))}
assert len(sums) == 2 ** len(best)
q0 = len(best)
print("Part 2: {-1,0,1}^4: quasi-independent subset with %d elements: %s" % (q0, best))
for rep in range(2):
    f = np.zeros((2 * H + 1,) * n); f[(H,) * n] = 1.0; m = 0
    while True:
        c = [t for t in T if f[tuple(H + v for v in t)] < 0.5 * f[(H,) * n] * (1 - 1e-12)]
        if not c:
            break
        t = rng.choice(c); g = f.copy()
        for k in range(1, 6):
            for s in (k, -k):
                src = tuple(slice(max(0, -s * v), 2 * H + 1 - max(0, s * v)) for v in t)
                dst = tuple(slice(max(0, s * v), 2 * H + 1 - max(0, -s * v)) for v in t)
                g[dst] += 2.0 ** (-k * k) * f[src]
        f = g; m += 1
    a = m * log(theta) - log(f[(H,) * n])
    assert m < 20 * q0 and a <= 5.25 * q0
    M = 1
    while M <= 1024:
        assert n * log(2 * M + 1) <= 14 * a + log(2) + 16 * log(2) * M; M *= 2
    print("   m=%d a=%.3f  a/%d=%.3f;  (B.1) holds for M<=1024 (|MT_0|=(2M+1)^4);  log|q T_0|/q at q=%d: %.3f" % (m, a, q0, a / q0, q0, n * log(2 * q0 + 1) / q0))

# Z/2^10 : q <= 10, because 2^q <= 2^10
N = 1024
def greedyN(T, order):
    f = np.zeros(N); f[0] = 1; m = 0
    while True:
        c = [t for t in T if f[t] < 0.5 * f[0] * (1 - 1e-12)]
        if not c:
            return m, m * log(theta) - log(f[0]), f
        t = order(c); g = f.copy()
        for k in range(1, 8):
            g += 2.0 ** (-k * k) * (np.roll(f, k * t) + np.roll(f, -k * t))
        f = g; m += 1
for name, T, q in (("all elements", list(range(1, N)), 10), ("odd elements", list(range(1, N, 2)), None), ("2^i+-2^j", sorted({(2 ** i + s * 2 ** j) % N for i in range(10) for j in range(10) for s in (1, -1)} - {0}), None)):
    # lower bound for q by greedy choice
    ql = 0
    for trial in range(300):
        D = {0}; Q = 0; cand = T[:]; rng.shuffle(cand)
        for t in cand:
            if t not in D:
                D = D | {(x + t) % N for x in D} | {(x - t) % N for x in D}; Q += 1
        ql = max(ql, Q)
    if q is None:
        q = ql
    m, a, f = greedyN(T, rng.choice)
    assert m < 20 * ql and a <= 5.25 * ql
    # (B.2) on all pairs, floating point
    r = f / f[0]; i = np.arange(N)
    bad = min(float((r[(i + s) % N] * r[(i - s) % N] - r[i] ** 2 * r[s] ** 2).min()) for s in range(N))
    print("   Z/1024, %s: |T|=%d, %d<=q<=10, m=%d, a=%.3f, a/q<=%.3f, min over all pairs of (left-right) in (B.2): %.1e" % (name, len(T), ql, m, a, a / ql, bad))
