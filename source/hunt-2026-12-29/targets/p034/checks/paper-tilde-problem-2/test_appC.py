"""Lemma C.1 (union of quasi-independent sets): own program for the counts.
(A) item (3): the exact number of z in Z^N with |z|_1 <= d by dynamic programming, compared with the sum formula and with the
    two bounds in the paper, for all N, d <= 40.
(B) item (3) at the true sizes n_1 = 300, n_{j+1} = 1000 n_j (s = 4), and for other admissible sizes: logarithm of the number of
    all families (z_k)_{k != j}, compared with 2 sigma n_j and with n_j log(2)/20.
(C) items (1), (2), (4), (6) by brute force for small quasi-independent sets in small groups with many relations.
(D) item (5): the expected number of the j-relations with |eps| >= n/10 and the variance, with exact binomials."""
import itertools
import math
from fractions import Fraction

import numpy as np
from scipy.special import gammaln, logsumexp

rng = np.random.default_rng(7)

# (A)
D = 40
cnt = [[0] * (D + 1) for _ in range(D + 1)]                             # cnt[N][d] = #{z in Z^N : |z| <= d}
cnt[0] = [1] * (D + 1)
for N in range(1, D + 1):
    for d in range(D + 1):
        cnt[N][d] = cnt[N - 1][d] + 2 * sum(cnt[N - 1][d - v] for v in range(1, d + 1))
for N in range(1, D + 1):
    for d in range(1, D + 1):
        a, b = min(N, d), max(N, d)
        s = sum(2 ** i * math.comb(N, i) * math.comb(d, i) for i in range(a + 1))
        assert s == cnt[N][d]
        m = 2 ** a * math.comb(a + b, a)
        assert s <= m
        assert sum(math.comb(a, i) * math.comb(b, i) for i in range(a + 1)) == math.comb(a + b, a)
        assert math.log(m) <= a * math.log(2 * math.e * (a + b) / a) + 1e-9 <= a * math.log(4 * math.e * b / a) + 2e-9
print("(A) formula and bounds correct for all 1 <= N, d <= %d;  e.g. N=3, d=2: %d" % (D, cnt[3][2]))


def logcount(N, d):
    """log #{z in Z^N : |z| <= d}  (floating point, sum over the size i of the support)"""
    a = min(N, d)
    if a == 0:
        return 0.
    i = np.arange(a + 1, dtype=float)
    lc = lambda n: gammaln(n + 1.) - gammaln(i + 1) - gammaln(n - i + 1.)
    if max(N, d) > 1e9:                                                 # avoid cancellation in gammaln for large arguments
        big = max(N, d)
        # log C(big, i) = sum_{l < i} log(big - l) - log i!
        lb = np.concatenate([[0.], np.cumsum(np.log(big - np.arange(a, dtype=float)))]) - gammaln(i + 1)
        return float(logsumexp(i * math.log(2) + lc(min(N, d)) + lb))
    return float(logsumexp(i * math.log(2) + lc(N) + lc(d)))


assert abs(logcount(17, 29) - math.log(cnt[17][29])) < 1e-9 and abs(logcount(33, 12) - math.log(cnt[33][12])) < 1e-9
R = 1000
sig2 = 2 * math.log(4 * math.e) / (R - 1) + 4 * R * math.log(R) / (R - 1) ** 2
direct = 2 * sum(R ** -t * math.log(4 * math.e * float(R) ** (2 * t)) for t in range(1, 40))
print("(B) 2 sigma = %.7f, as a series %.7f, log(2)/20 = %.7f" % (sig2, direct, math.log(2) / 20))
for sizes in ([300, 300 * R, 300 * R ** 2], [300, 300 * R], [317, 317 * R + 1, (317 * R + 1) * R + 13], [1000, 10 ** 6]):
    for j, n in enumerate(sizes):
        tot = 0.
        for k, nk in enumerate(sizes):
            if k != j:
                d = n * n // nk
                if min(nk, d) > 5e7:
                    raise SystemExit("too large")
                tot += logcount(nk, d)
        print("    sizes", sizes, " j = %d:  log(number)/n = %.6f  <= 2 sigma: %s" % (j + 1, tot / n, tot <= sig2 * n))
        assert tot <= sig2 * n


# (C)
def is_qi(vecs, Ns):
    vecs = np.array(vecs, dtype=np.int64).reshape(len(vecs), len(Ns))
    if len(vecs) == 0:
        return True
    E = np.array(list(itertools.product((-1, 0, 1), repeat=len(vecs))), dtype=np.int64)
    zero = (np.mod(E @ vecs, Ns) == 0).all(1)
    return zero.sum() == 1


def ball(N, d):
    """all z in Z^N with |z| <= d"""
    return [z for z in itertools.product(range(-d, d + 1), repeat=N) if sum(map(abs, z)) <= d]


checked = found = rem = 0
for trial in range(400):
    Ns = np.array([[2] * 5, [3] * 3, [31], [2, 2, 9], [4, 8], [64]][trial % 6])
    n = [int(rng.integers(1, 3)), int(rng.integers(3, 6))]
    G = np.array(list(itertools.product(*[range(x) for x in Ns])))[1:]
    # two disjoint quasi-independent sets
    for _ in range(200):
        idx = rng.permutation(len(G))[:sum(n)]
        Q = [G[idx[:n[0]]], G[idx[n[0]:]]]
        if is_qi(Q[0], Ns) and is_qi(Q[1], Ns):
            break
    else:
        continue
    rel = []                                                            # rel[j] = list of (|eps|, support) of all j-relations
    for j in (0, 1):
        k = 1 - j
        lst = {}
        for eps in itertools.product((-1, 0, 1), repeat=n[j]):
            u = sum(map(abs, eps))
            if u == 0:
                continue
            v = np.array(eps) @ Q[j]
            for z in ball(n[k], (n[j] * u) // n[k]):
                if (np.mod(v + np.array(z) @ Q[k], Ns) == 0).all():
                    lst.setdefault(eps, []).append(z)
        rel.append(lst)
        # item (4): for fixed chi at most 2^u functions eps with |eps| = u
        c4 = {}
        for eps in itertools.product((-1, 0, 1), repeat=n[j]):
            key = (tuple(np.mod(np.array(eps) @ Q[j], Ns)), sum(map(abs, eps)))
            c4[key] = c4.get(key, 0) + 1
        assert all(v <= 2 ** key[1] for key, v in c4.items())
        # item (2)
        L = list(lst)
        for e1 in L[:30]:
            for e2 in L[:30]:
                if all(a == 0 or b == 0 for a, b in zip(e1, e2)):
                    assert tuple(a + b for a, b in zip(e1, e2)) in lst
    # item (1) for all pairs of subsets
    supp = [[frozenset(i for i in range(n[j]) if e[i]) for e in rel[j]] for j in (0, 1)]
    good = [[J for r in range(n[j] + 1) for J in map(frozenset, itertools.combinations(range(n[j]), r))
             if not any(s <= J for s in supp[j])] for j in (0, 1)]
    for J0 in good[0]:
        for J1 in good[1]:
            assert is_qi(np.vstack([Q[0][sorted(J0)], Q[1][sorted(J1)]]), Ns)
            checked += 1
    found += len(rel[0]) + len(rel[1]) > 0
    # item (6): remove the support of a j-relation in J with maximal |eps|
    for j in (0, 1):
        for J in map(frozenset, itertools.chain.from_iterable(itertools.combinations(range(n[j]), r) for r in range(1, n[j] + 1))):
            inside = [s for s in supp[j] if s <= J]
            if inside:
                m = max(len(s) for s in inside)
                for s in inside:
                    if len(s) == m:
                        assert not any(s2 <= J - s for s2 in supp[j])
                        rem += 1
print("(C) pairs (Q_1', Q_2') checked:", checked, " configurations with j-relations:", found, " removals checked:", rem)

# (D)
for n in (300, 301, 305, 1000, 300000):
    u0 = -(-n // 10)
    val = 0.033 * n + math.log(2) - u0 * math.log(2)                    # log of e^{0.033 n} * sum_{u >= u0} 2^{-u}
    assert val < math.log(.25)
    assert Fraction(3 * n, 16) * Fraction(20, n) ** 2 == Fraction(75, n) <= Fraction(1, 4)
    if n <= 1000:
        p = sum(math.comb(n, i) * 3 ** (n - i) for i in range(-(-n // 5))) / 4 ** n   # P(|J| < n/5) exactly
        print("(D) n = %d: log(expected number) <= %.2f;  P(|J| < n/5) = %.4f <= %.4f" % (n, val, p, 75 / n))
