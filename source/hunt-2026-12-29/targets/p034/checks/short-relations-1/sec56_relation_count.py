#!/usr/bin/env python3
"""Section 5 (ii): exact expected number of relations against the bound of the proof.

For independent selection of m in V with probabilities q_m = p_m/r the expected number of
(S, sigma), S subset of V nonempty, sigma in {-1,1}^S, sum sigma_m m = 0, S selected, is
        I - 1,   I = int_0^1 prod_{m in V} (1 + 2 q_m cos(2 pi m t)) dt .
Up to the sign sigma -> -sigma this is E = (I-1)/2.  I is computed exactly (up to rounding) by the
mean over the grid t = j/L with L > sum_{m in V} m (no aliasing).

Bound of the proof: B1 = sum_{k in V} q_k * qmax(k) * 2 (exp(2 Q(k)/r) - 1), Q(k) = sum_{m in V, m<k} p_m,
qmax(k) = q_k (nonincreasing p), and the coarser one with Q_j and 2 exp(2Q_j/r).

A second, independent evaluation of E for small V: brute force over all sign vectors.
"""
import itertools
import numpy as np

rng = np.random.default_rng(5)


def exact_E(V, q):
    L = 1
    while L <= sum(V):
        L *= 2
    t = np.arange(L // 2 + 1) / L
    logprod = np.ones_like(t)
    for m, qm in zip(V, q):
        logprod *= 1 + 2 * qm * np.cos(2 * np.pi * ((m * np.arange(L // 2 + 1)) % L) / L)
    w = np.full(L // 2 + 1, 2.0)
    w[0] = 1.0
    w[-1] = 1.0
    return ((w * logprod).sum() / L - 1) / 2


def brute_E(V, q):
    tot = 0.0
    for sig in itertools.product((-1, 0, 1), repeat=len(V)):
        if any(sig) and sum(s * v for s, v in zip(sig, V)) == 0:
            tot += np.prod([qi for s, qi in zip(sig, q) if s])
    return tot / 2


# 1. exact formula against brute force
worst = 0
for _ in range(30):
    n = int(rng.integers(3, 10))
    V = sorted(rng.choice(np.arange(1, 25), size=n, replace=False).tolist())
    q = np.sort(rng.random(n) * 0.9)[::-1]
    a, b = exact_E(V, q), brute_E(V, q)
    worst = max(worst, abs(a - b))
print("exact formula against brute force, 30 random sets, max difference %.2e" % worst)


# 2. blocks as in Section 5
def blocks(p, G, starts):
    """starts: numbers n_j; returns the blocks (n_j, n_j'] with n_j' the smallest number with P >= 2 P_{n_j}"""
    P = np.concatenate([[0], np.cumsum(p)])
    out = []
    for n in starts:
        nn = int(np.searchsorted(P, 2 * P[n], side="left"))
        assert P[nn] >= 2 * P[n] and P[nn - 1] < 2 * P[n]
        s = P[nn] - P[n]
        assert P[n] - 1e-12 <= s <= P[n] + 1 + 1e-12
        out.append((n, nn))
    return out, P


Nmax = 1500
idx = np.arange(1, Nmax + 1)
profiles = {
    "p=min(1,1/n)": np.minimum(1, 1.0 / idx),
    "p=min(1,2/n)": np.minimum(1, 2.0 / idx),
    "p=min(1,(log n+1)/n)": np.minimum(1, (np.log(idx) + 1) / idx),
    "steps N=16,256,65536": np.where(idx <= 16, np.log(16) / 16, np.where(idx <= 256, np.log(256) / 256, np.log(65536) / 65536)),
    "p=1 up to 5, then 1/n": np.where(idx <= 5, 1.0, 1.0 / idx),
}
print("\nprofile, r, blocks | exact E | bound with Q(k) | bound with Q_j | ratio")
maxratio = 0
for name, p in profiles.items():
    assert np.all(np.diff(p) <= 1e-15)
    for starts in ([12], [20], [6, 50], [10, 120]):
        try:
            bl, P = blocks(p, None, starts)
        except (AssertionError, IndexError):
            continue
        if any(b > Nmax - 1 for _, b in bl) or any(bl[i][1] > bl[i + 1][0] for i in range(len(bl) - 1)):
            continue
        V, jj = [], []
        for j, (a, b) in enumerate(bl):
            V += list(range(a + 1, b + 1))
            jj += [j] * (b - a)
        if sum(V) > 2 ** 19:
            continue
        pv = p[np.array(V) - 1]
        Qk = np.concatenate([[0], np.cumsum(pv)[:-1]])
        Qj = [sum(P[b] - P[a] for a, b in bl[: j + 1]) for j in range(len(bl))]
        for r in (1, 2, 4, 12):
            q = pv / r
            E = exact_E(V, q)
            B1 = np.sum(q * q * 2 * (np.exp(2 * Qk / r) - 1))
            B2 = np.sum(q * q * 2 * np.exp(2 * np.array([Qj[j] for j in jj]) / r))
            ok = E <= B1 * (1 + 1e-9) + 1e-12 and B1 <= B2 * (1 + 1e-12)
            maxratio = max(maxratio, E / B1)
            print("%-24s r=%2d %-26s E=%.4e  B1=%.4e  B2=%.4e  E/B1=%.3f %s" % (name, r, bl, E, B1, B2, E / B1, "" if ok else "VIOLATION"))
print("largest E/B1: %.3f" % maxratio)
