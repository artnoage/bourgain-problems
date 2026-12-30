"""Exact tests of Section 5 (static weights): (5.1), Lemma 5.1, Lemma 5.2, (5.2), with ties and zeros."""
import random, sys
from fractions import Fraction as Fr

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
rng = random.Random(seed)
third = Fr(1, 3)


def E(P, x):
    return sum(p * v for p, v in zip(P, x))


def weight(P, n, u):
    """q_u (an attained value) and the maximizer a_u, constant on {n=q_u}"""
    vals = sorted(set(n))
    for q in vals:
        above = sum(p for p, v in zip(P, n) if v > q)
        if above <= 1 - u:
            at = sum(p for p, v in zip(P, n) if v == q)
            th = (1 - u - above) / at
            assert 0 <= th <= 1
            return q, [Fr(1) if v > q else (th if v == q else Fr(0)) for v in n]
    raise AssertionError


def Psi_lp(P, n, u):
    """max E[an], 0<=a<=1, Ea=1-u: greedy = exact optimum of the fractional knapsack"""
    rest, tot = 1 - u, Fr(0)
    for v, p in sorted(zip(n, P), reverse=True):
        x = min(rest, p)
        tot += x * v
        rest -= x
    assert rest == 0
    return tot


def data(P, n):
    q1, a1 = weight(P, n, third)
    q2, a2 = weight(P, n, 2 * third)
    b = [3 * (x - y) for x, y in zip(a1, a2)]
    pi = 3 * Psi_lp(P, n, third) - 3 * Psi_lp(P, n, 2 * third)
    return q1, a1, q2, a2, b, pi


def check51(P, n):
    q1, a1, q2, a2, b, pi = data(P, n)
    assert E(P, a1) == 2 * third and E(P, a2) == third
    assert E(P, [x * y for x, y in zip(a1, n)]) == Psi_lp(P, n, third)
    assert E(P, [x * y for x, y in zip(a2, n)]) == Psi_lp(P, n, 2 * third)
    assert q1 <= q2 and all(x >= y for x, y in zip(a1, a2))
    assert all(0 <= x <= 3 for x in b) and E(P, b) == 1
    assert E(P, [x * y for x, y in zip(b, n)]) == pi
    assert all(q1 <= v <= q2 for v, x in zip(n, b) if x != 0)
    return q1, a1, q2, a2, b, pi


def lemma52(P, n, L):
    q1, a1, q2, a2, b, pi = check51(P, n)
    inL = [i in L for i in range(len(P))]
    p = sum(P[i] * b[i] for i in range(len(P)) if inL[i])
    assert p <= Fr(1, 4)
    base = [Fr(0) if inL[i] else b[i] for i in range(len(P))]
    if p == 0:
        a = base
    else:
        z = sum(P[i] * b[i] * n[i] for i in range(len(P)) if inL[i]) / p
        assert q1 <= z <= q2
        em = [Fr(0) if inL[i] else 1 - a1[i] for i in range(len(P))]
        ep = [Fr(0) if inL[i] else a2[i] for i in range(len(P))]
        Em, Ep = E(P, em), E(P, ep)
        assert Em >= Fr(1, 4) and Ep >= Fr(1, 4)
        dm = [x / Em for x in em]
        dp = [x / Ep for x in ep]
        assert max(dm) <= 4 and max(dp) <= 4
        x = E(P, [u * v for u, v in zip(dm, n)])
        y = E(P, [u * v for u, v in zip(dp, n)])
        assert x <= z <= y
        th = Fr(1) if x == y else (y - z) / (y - x)
        assert 0 <= th <= 1
        a = [base[i] + p * (th * dm[i] + (1 - th) * dp[i]) for i in range(len(P))]
    assert all(0 <= v <= 4 for v in a)
    assert all(a[i] == 0 for i in L)
    assert E(P, a) == 1
    assert E(P, [u * v for u, v in zip(a, n)]) == pi
    return a, pi


def rand_prob(k):
    if rng.random() < 0.4:
        return [Fr(1, k)] * k
    w = [rng.randint(1, 12) for _ in range(k)]
    s = sum(w)
    return [Fr(x, s) for x in w]


def rand_n(k):
    mode = rng.random()
    if mode < 0.15:
        return [Fr(0)] * k
    if mode < 0.3:
        return [Fr(rng.choice([-1, 0, 1])) for _ in range(k)]
    if mode < 0.45:
        c = Fr(rng.randint(-3, 3))
        return [c] * k
    if mode < 0.7:
        return [Fr(rng.randint(-3, 3)) for _ in range(k)]
    return [Fr(rng.randint(-50, 50), rng.randint(1, 7)) for _ in range(k)]


worst51 = Fr(0)
worst52 = Fr(0)
maxa = Fr(0)
for r in range(runs):
    k = rng.choice([1, 2, 3, 5, 12, 13, 24, 30])
    P = rand_prob(k)
    # Lemma 5.2
    n = rand_n(k)
    idx = list(range(k)); rng.shuffle(idx)
    L, tot = set(), Fr(0)
    for i in idx:
        if tot + P[i] <= Fr(1, 12):
            L.add(i); tot += P[i]
    a, pi = lemma52(P, n, L)
    maxa = max(maxa, max(a))
    # homogeneity
    t = Fr(rng.randint(1, 9), rng.randint(1, 9))
    a_t, pi_t = lemma52(P, [t * v for v in n], L)
    assert a_t == a and pi_t == t * pi
    # (5.2)
    ns = []
    for _ in range(3):
        ns.append([v + Fr(rng.randint(-3, 3), rng.choice([5, 10, 50])) for v in n])
    eps = max(E(P, [abs(u - v) for u, v in zip(x, y)]) for x in ns for y in ns)
    L2 = set(i for i in L if rng.random() < 0.5)
    a1, p1 = lemma52(P, ns[0], L)
    a2, p2 = lemma52(P, ns[1], L2)
    lhs = abs(E(P, [(u - v) * w for u, v, w in zip(a1, a2, ns[2])]))
    assert lhs <= 14 * eps
    assert abs(p1 - p2) <= 6 * E(P, [abs(u - v) for u, v in zip(ns[0], ns[1])])
    if eps:
        worst52 = max(worst52, lhs / eps)
    # Lemma 5.1 on a random forest
    size = rng.choice([1, 2, 4, 8, 12])
    par = [None] + [rng.choice([None] + list(range(i))) if rng.random() < 0.9 else None for i in range(1, size)]
    lam = [rand_n(k) if rng.random() < 0.6 else [Fr(0)] * k for _ in range(size)]
    N = [list(x) for x in lam]
    for i in range(size - 1, 0, -1):
        if par[i] is not None:
            N[par[i]] = [u + v for u, v in zip(N[par[i]], N[i])]
    left = Fr(0)
    dat = [data(P, x) for x in N]
    for i in range(size):
        if par[i] is not None:
            b = dat[par[i]][4]
            left += abs(E(P, [u * v for u, v in zip(b, N[i])]) - dat[i][5])
    right = sum(E(P, [abs(v) for v in x]) for x in lam)
    assert left <= 12 * right
    if right:
        worst51 = max(worst51, left / right)
print('seed', seed, 'ok; worst constant Lemma 5.1: %.3f (<=12), (5.2): %.3f (<=14), max a: %.3f (<=4)' % (worst51, worst52, maxa))
