"""Attempts to break Theorem 1 with quasi-independent sets; exact integers.  Not a proof.

(1) For n >= 1, R = 3^(n+2), disjoint K-element sets S_i in {0..n}, m = floor((n+1)/K):
    Lambda_n = {R^i + 3^s : 1 <= i <= m, s in S_i} is quasi-independent, X = {R^i} is quasi-independent
    modulo 2A-2A for A = {0..3^n}, and every x in X has at least K elements of Lambda_n in x + A - A.
(2) Several blocks in one set: exponents s in (a_j, a_j + n_j], R_j = 3^(a_j+n_j+2), a_{j+1} = a_j + n_j.
"""
from itertools import product
from math import log
import random

random.seed(20261231)


def val3(z):
    v = 0
    while z % 3 == 0:
        z //= 3
        v += 1
    return v


def relations(elements, bound=0):
    """number of n in {-1,0,1}^elements with |sum n_x x| <= bound"""
    sums = {0: 1}
    for e in elements:
        new = {}
        for s, c in sums.items():
            for t in (-e, 0, e):
                new[s + t] = new.get(s + t, 0) + c
        sums = new
    return sum(c for s, c in sums.items() if abs(s) <= bound)


cases = 0
for n in range(1, 12):
    for K in range(1, n + 2):
        m = (n + 1) // K
        R = 3 ** (n + 2)
        exps = list(range(n + 1))
        random.shuffle(exps)
        S = [exps[i * K:(i + 1) * K] for i in range(m)]
        Lam = [R ** (i + 1) + 3 ** s for i in range(m) for s in S[i]]
        X = [R ** (i + 1) for i in range(m)]
        N = 3 ** n
        assert len(set(Lam)) == m * K
        vals = [val3(z) for z in Lam]
        assert len(set(vals)) == len(vals)              # Rudin's argument applies
        if len(Lam) <= 11:
            assert relations(Lam) == 1                  # direct enumeration
        assert relations(X, 2 * N) == 1                 # quasi-independent modulo [-2N, 2N]
        for x in X:
            assert sum(1 for z in Lam if abs(z - x) <= N) >= K
        assert m <= log(N + 1) / (K * log(3)) + 1
        cases += 1
print(f"{cases} cases (n < 12, all K): Lambda_n quasi-independent, X quasi-independent modulo 2A-2A, "
      f"all m = floor((n+1)/K) letters have K elements")

K = 3
a, Lam, info = 0, [], []
for j in range(4):
    nj = max(a, 3)
    m = nj // K
    R = 3 ** (a + nj + 2)
    N = 3 ** (a + nj)
    X = [R ** (i + 1) for i in range(m)]
    block = [R ** (i + 1) + 3 ** (a + 1 + i * K + k) for i in range(m) for k in range(K)]
    assert relations(X, 2 * N) == 1
    for x in X:
        assert sum(1 for z in block if abs(z - x) <= N) >= K
    Lam += block
    info.append((m, round(log(N + 1) / (2 * K * log(3)), 2)))
    a += nj
vals = [val3(z) for z in Lam]
assert len(set(vals)) == len(vals) and len(set(Lam)) == len(Lam)
print(f"one set with 4 blocks, K = {K}: {len(Lam)} elements, 3-adic valuations pairwise different; "
      f"(letters, log|A|/(2K log 3)) = {info}")
print("ALL ASSERTIONS PASSED")
