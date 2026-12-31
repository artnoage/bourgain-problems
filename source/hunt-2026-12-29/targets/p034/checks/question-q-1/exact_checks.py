#!/usr/bin/env python3
"""Exact checks for the audited version of NOTE-QUESTION-Q.md, Steps 1 and 2 and (B.1).  Own program of the first auditor.

Groups: products of Z (modulus 0) and Z/n.  All numbers are integers or fractions.
f(chi) = sum over x in Z^m with pi(x)=chi of 2^(-|x|^2) is enclosed: every coordinate is cut at |x_i|<=CUT;
f_lo = the truncated sum (exact), f_hi = f_lo + tau, tau = theta_hi^m - theta_lo^m (rigorous).
(B.2) is called "proved" if it follows from the enclosures, "equal up to tails" if only the necessary condition holds.
Numerical evidence for other sets is not a proof; for the listed pairs the word "proved" is meant literally.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from math import log, comb

CUT = 7
SH = CUT * CUT                      # 2^(-k^2) = 2^(SH-k^2)/2^SH
W = {k: 1 << (SH - k * k) for k in range(-CUT, CUT + 1)}
TH_LO = Fr(sum(W.values()), 1 << SH)
TH_HI = TH_LO + Fr(2, 1 << ((CUT + 1) ** 2)) * Fr(1 << 10, (1 << 10) - 1)

def add(a, b, k, mod):
    return tuple((x + k * y) % n if n else x + k * y for x, y, n in zip(a, b, mod))

def neg(a, mod):
    return tuple((-x) % n if n else -x for x, n in zip(a, mod))

def closure(Q, mod):
    """all sums n_b b with n_b in {-1,0,1}"""
    D = {tuple(0 for _ in mod)}
    for b in Q:
        D = D | {add(x, b, 1, mod) for x in D} | {add(x, b, -1, mod) for x in D}
    return D

def qdim(T, mod, limit=None):
    """largest quasi-independent subset (exhaustive); t is allowed iff t not in closure(Q)"""
    zero = tuple(0 for _ in mod)
    reps = []
    for t in T:
        if t != zero and neg(t, mod) not in reps and t not in reps:
            reps.append(t)
    best = [0, []]
    def rec(D, Q, cand):
        if len(Q) > best[0]:
            best[0], best[1] = len(Q), list(Q)
        if len(Q) + len(cand) <= best[0]:
            return
        for i, t in enumerate(cand):
            if len(Q) + len(cand) - i <= best[0]:
                return
            D2 = D | {add(x, t, 1, mod) for x in D} | {add(x, t, -1, mod) for x in D}
            rec(D2, Q + [t], [s for s in cand[i + 1:] if s not in D2])
    rec({zero}, [], reps)
    return best

def step(f, t, mod):
    g = {}
    for chi, v in f.items():
        for k, w in W.items():
            c = add(chi, t, k, mod)
            g[c] = g.get(c, 0) + v * w
    return g

def sums(T0, m, mod):
    S = {tuple(0 for _ in mod)}
    for _ in range(m):
        S = {add(x, t, 1, mod) for x in S for t in T0}
    return S

def run(name, T, mod, rng, qknown=None, npairs=300, maxM=8, verbose=True):
    zero = tuple(0 for _ in mod)
    q, Q = (qknown, None) if qknown else qdim(T, mod)
    assert q >= 1
    T0 = sorted(set(T) | {neg(t, mod) for t in T} | {zero})
    f, m, Y = {zero: 1}, 0, []           # f scaled by 2^(SH*m)
    SY = Fr(1)
    first = True
    while True:
        tau = TH_HI ** m - TH_LO ** m
        sc = 1 << (SH * m)
        lo = lambda c: Fr(f.get(c, 0), sc)
        f0 = lo(zero)
        # an upper bound of rho(t) below 1/2 : append.  (undecided cases are treated as >= 1/2 only if lower bound >= 1/2)
        cand = []
        for t in T:
            up = (lo(t) + tau) / f0
            dn = lo(t) / (f0 + tau)
            if up < Fr(1, 2):
                cand.append(t)
            else:
                assert dn >= Fr(1, 2) or up - dn < Fr(1, 10 ** 9), "undecided"
        # (ii) S(Y) <= (theta/2)^m B(m), S(Y) = theta^m/f(0)
        B = sum(comb(m, j) for j in range(q + 1))
        assert f0 >= Fr(2 ** m, B), "(ii) violated"
        if not cand:
            break
        t = rng.choice(cand)
        f = step(f, t, mod)
        m += 1
        Y.append(t)
        assert m < 20 * q, "m >= 20q"
        f0new = Fr(f[zero], 1 << (SH * m))
        # (i): f_{Y'}(0) < f_Y(0)(theta-1/2)
        assert f0new < (f0 + tau) * (TH_HI - Fr(1, 2)), "(i) violated"
    tau = TH_HI ** m - TH_LO ** m
    sc = 1 << (SH * m)
    f0 = Fr(f[zero], sc)
    a_hi = log(TH_HI ** m / f0)
    assert a_hi <= 5.25 * q
    assert max(f.values()) == f[zero], "rho>1 ?"
    assert len(T0) <= 2 * TH_HI ** m / f0
    # (B.2)
    supp = sorted(f, key=lambda c: -f[c])
    top = supp[:min(len(supp), 400)]
    proved = equal = 0
    worst = None
    for _ in range(npairs):
        c1, c2 = rng.choice(top), rng.choice(top)
        s, d = add(c1, c2, 1, mod), add(c1, c2, -1, mod)
        A, Bv, C1, C2 = (Fr(f.get(c, 0), sc) for c in (s, d, c1, c2))
        if A * Bv * f0 ** 2 >= (C1 + tau) ** 2 * (C2 + tau) ** 2:
            proved += 1
        else:
            assert (A + tau) * (Bv + tau) * (f0 + tau) ** 2 >= C1 ** 2 * C2 ** 2, "(B.2) VIOLATED"
            equal += 1
    # (B.1)
    M, S, rows = 1, set(T0), []
    while M <= maxM and len(S) < 400000:
        rows.append((M, len(S)))
        assert log(len(S)) <= 14 * a_hi + log(2) + 16 * log(2) * M
        if M * 2 <= maxM and len(S) ** 2 < 4 * 10 ** 7:
            S = {add(x, y, 1, mod) for x in S for y in S}
            M *= 2
        else:
            break
    if verbose:
        print("%-34s |T|=%3d q=%2d m=%2d a=%.3f a/q=%.3f  (B.2): %d proved, %d equal up to tails;  log|MT0|: %s" % (
            name, len(T), q, m, a_hi, a_hi / q, proved, equal, " ".join("%d:%.2f" % (M, log(n)) for M, n in rows)))
    return m / q, a_hi / q, proved, equal

if __name__ == "__main__":
    rng = random.Random(20261231)
    res = []
    # T={-1,0,1}^n
    for n in (1, 2, 3):
        T = [t for t in itertools.product((-1, 0, 1), repeat=n)]
        for rep in range(3):
            res.append(run("{-1,0,1}^%d in Z^%d" % (n, n), T, (0,) * n, rng))
    # {1..N} in Z : rank 1, large q
    for N in (7, 13, 24):
        T = [(j,) for j in range(1, N + 1)]
        res.append(run("{1..%d} in Z" % N, T, (0,), rng))
    res.append(run("{1,2,4,..,2^9} in Z", [(2 ** j,) for j in range(10)], (0,), rng))
    # Z/2^k : all elements, q=k
    for k in (1, 2, 3, 5, 7):
        T = [(j,) for j in range(1, 2 ** k)]
        res.append(run("Z/2^%d, all elements" % k, T, (2 ** k,), rng, qknown=k))
    for k in (4, 6, 8):
        for rep in range(3):
            T = [(j,) for j in rng.sample(range(1, 2 ** k), min(14, 2 ** k - 1))]
            res.append(run("Z/2^%d, random" % k, T, (2 ** k,), rng))
    # F_2^n
    for n in (1, 2, 4, 7):
        T = [t for t in itertools.product((0, 1), repeat=n) if any(t)]
        res.append(run("F_2^%d, all elements" % n, T, (2,) * n, rng, qknown=n))
    for n in (5, 8):
        for rep in range(3):
            els = [t for t in itertools.product((0, 1), repeat=n) if any(t)]
            T = rng.sample(els, 12)
            res.append(run("F_2^%d, random" % n, T, (2,) * n, rng))
    # mixed groups
    for mod in ((2, 4, 0), (2, 2, 3), (6, 0), (4, 4), (2, 8, 3)):
        for rep in range(3):
            T = list({tuple(rng.randrange(n) if n else rng.randrange(-4, 5) for n in mod) for _ in range(10)} - {tuple(0 for _ in mod)})
            res.append(run("mixed %s, random" % (mod,), T, mod, rng))
    # T containing 0, t and -t
    res.append(run("T with 0 and t,-t in Z", [(0,), (3,), (-3,), (5,), (-5,), (8,)], (0,), rng))
    print("sets:", len(res), " max m/q=%.3f  max a/q=%.3f  pairs proved %d, equal up to tails %d" % (
        max(r[0] for r in res), max(r[1] for r in res), sum(r[2] for r in res), sum(r[3] for r in res)))
