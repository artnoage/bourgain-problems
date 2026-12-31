"""Numerical look at Proposition 5: ratio log N(eta)/q(T) for several families (N = size of a greedy maximal
eta-separated set for rho_T, a lower bound for the maximal size; q exact or a lower bound)."""
import itertools
import math
import random

import numpy as np

rng = np.random.default_rng(3)


def qi_extend_bruteforce(vectors, limit=16, tries=200, mod=None):
    """lower bound for q: random greedy, keeping the set of all signed sums (exact arithmetic on integer tuples)"""
    best = 0
    vecs = [tuple(v) for v in vectors]
    for t in range(tries):
        order = list(range(len(vecs)))
        random.Random(t).shuffle(order)
        # sums = {sum n_b b}: b can be added iff b not in sums, for sums closed under - : b + S not containing 0
        S = {tuple([0] * len(vecs[0]))}
        cnt = 0
        for i in order:
            b = vecs[i]
            if mod is not None:
                b = tuple(x % mod for x in b)
            if b in S:
                continue
            new = set(S)
            for s in S:
                if mod is None:
                    new.add(tuple(x + y for x, y in zip(s, b)))
                    new.add(tuple(x - y for x, y in zip(s, b)))
                else:
                    new.add(tuple((x + y) % mod for x, y in zip(s, b)))
                    new.add(tuple((x - y) % mod for x, y in zip(s, b)))
            S = new
            cnt += 1
            if len(S) > 400000:
                break
        best = max(best, cnt)
    return best


def greedy_packing(vals, eta):
    """vals: M x k complex matrix (chi_i(x_m)); greedy eta-separated subset in normalised l2"""
    M, k = vals.shape
    alive = np.ones(M, bool)
    count = 0
    for m in range(M):
        if not alive[m]:
            continue
        count += 1
        d2 = (np.abs(vals - vals[m]) ** 2).mean(1)
        alive &= d2 >= eta ** 2
    return count


print("--- interval {1..L} in Z (G = circle), exact 1-dim. scan on a grid of 64 L points")
for L in (4, 16, 64, 256, 1024, 4096):
    row = []
    M = 64 * L
    j = np.arange(1, L + 1)
    # rho^2(x,0) = 2-2Re D_L(x); translation invariant, so greedy along the circle using the profile
    f = np.zeros(M, complex)
    f[1:L + 1] = 1.0 / L
    D = np.fft.fft(f)
    prof = 2 - 2 * D.real
    for eta in (1.0, .5, .25):
        good = prof >= eta ** 2
        chosen = [0]
        alive = good.copy()
        cnt = 1
        pos = 0
        while True:
            nxt = np.argmax(alive[pos + 1:]) + pos + 1 if pos + 1 < M else M
            if nxt >= M or not alive[nxt]:
                break
            cnt += 1
            alive &= np.roll(good, nxt)
            pos = nxt
            if cnt > 20000:
                break
        row.append((eta, cnt, round(math.log(cnt) / (math.floor(math.log2(L)) + 1), 3)))
    print(L, "q >= ", math.floor(math.log2(L)) + 1, row)

print("--- F_2^n, all characters: rho^2 = 2 for x != y, N = 2^n, q = n, ratio log 2 =", round(math.log(2), 3))
print("--- F_3^n, all characters: N = 3^n, q = n, ratio log 3 =", round(math.log(3), 3))

print("--- F_2^n, random subset T of size k; q = rank")
for n, k in ((8, 8), (8, 20), (10, 15), (10, 60), (12, 12), (12, 40)):
    T = rng.integers(0, 2, size=(k, n))
    X = np.array(list(itertools.product((0, 1), repeat=n)))
    V = (1 - 2 * ((X @ T.T) % 2)).astype(complex)
    # rank over F_2
    A = T.copy() % 2
    r = 0
    for c in range(n):
        p = [i for i in range(r, k) if A[i, c]]
        if not p:
            continue
        A[[r, p[0]]] = A[[p[0], r]]
        for i in range(k):
            if i != r and A[i, c]:
                A[i] ^= A[r]
        r += 1
    print(n, k, "q=rank", r, [(eta, greedy_packing(V, eta), round(math.log(greedy_packing(V, eta)) / r, 3)) for eta in (1.0, .5)])

print("--- lacunary {3^j}, j<k (random points on the circle), q = k")
for k in (1, 2, 3, 4, 5):
    M = 60000
    x = rng.random(M)
    V = np.exp(2j * np.pi * np.outer(x, 3.0 ** np.arange(k)))
    out = []
    for eta in (1.0, .5) if k > 3 else (1.0, .5, .25):
        c = greedy_packing(V, eta)
        out.append((eta, c, round(math.log(c) / k, 3)))
    print(k, out)

print("--- cube {-1,0,1}^d minus 0, up to sign, in Z^d (G = T^d, random points)")
for d in (1, 2, 3, 4):
    T = [n for n in itertools.product((-1, 0, 1), repeat=d) if any(n) and next(x for x in n if x) > 0]
    q = qi_extend_bruteforce(T, tries=60)
    M = 40000
    x = rng.random((M, d))
    V = np.exp(2j * np.pi * (x @ np.array(T, float).T))
    out = []
    for eta in (1.0, .5) if d > 2 else (1.0, .5, .25):
        c = greedy_packing(V, eta)
        out.append((eta, c, round(math.log(c) / q, 3)))
    print(d, "|T| =", len(T), " q >=", q, out)

print("--- random subsets of Z_p, all points of the dual group")
for p, k in ((101, 5), (101, 20), (1009, 10), (1009, 100), (4001, 30), (4001, 400)):
    T = rng.choice(np.arange(1, p), size=k, replace=False)
    V = np.exp(2j * np.pi * np.outer(np.arange(p), T) / p)
    q = qi_extend_bruteforce([(int(t),) for t in T], tries=30, mod=p)
    print(p, k, "q >=", q, [(eta, greedy_packing(V, eta), round(math.log(greedy_packing(V, eta)) / q, 3)) for eta in (1.0, .5, .25)])
