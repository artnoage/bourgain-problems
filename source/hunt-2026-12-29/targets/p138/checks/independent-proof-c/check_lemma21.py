"""Exact test of Lemma 2.1: (1/2pi) int |u|^{2r} -> frozen-mass form.
Polynomials: dict {(kpow, m tuple): Fraction} for each fixed k (tuple over modes -N..N)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial
from collections import defaultdict
import sys, itertools

def padd(A, B, c=1):
    for key, v in B.items():
        A[key] = A.get(key, 0) + c * v
        if A[key] == 0: del A[key]
    return A
def pmul(A, B):
    R = defaultdict(F)
    for (ka, ma), va in A.items():
        for (kb, mb), vb in B.items():
            R[(ka + kb, tuple(x + y for x, y in zip(ma, mb)))] += va * vb
    return {k: v for k, v in R.items() if v != 0}

def esym_from_power(t, s):
    """Newton: e_t in terms of polynomials s[1..t]"""
    d = len(next(iter(s[1]))[1]) if s.get(1) else 0
    e = [None] * (t + 1)
    e[0] = {(0, (0,) * NM): F(1)}
    for q in range(1, t + 1):
        acc = {}
        for j in range(1, q + 1):
            acc = padd(acc, pmul(e[q - j], s[j]), F((-1) ** (j - 1)))
        e[q] = {k: v / q for k, v in acc.items()}
    return e[t]

def run(N, r):
    global NM
    modes = list(range(-N, N + 1)); NM = len(modes)
    comb = defaultdict(list)
    for tup in combinations_with_replacement(range(NM), r):
        comb[sum(modes[j] for j in tup)].append(tup)
    # original polynomial: for each k: dict m -> coefficient
    orig = defaultdict(lambda: defaultdict(F))
    for s, L in comb.items():
        for a in L:
            al = [0] * NM
            for j in a: al[j] += 1
            fa = 1
            for x in al: fa *= factorial(x)
            for b in L:
                be = [0] * NM
                for j in b: be[j] += 1
                fb = 1
                for x in be: fb *= factorial(x)
                k = tuple(x - y for x, y in zip(al, be)); m = tuple(min(x, y) for x, y in zip(al, be))
                orig[k][m] += F(factorial(r) ** 2, fa * fb)
    frozen = {}
    maxc = 0
    for k, pol in orig.items():
        # group by m0 = m minus indicator of S={k_n=0,m_n=1}
        groups = {}
        for m, c in pol.items():
            m0 = tuple(0 if (kn == 0 and mn == 1) else mn for kn, mn in zip(k, m))
            if m0 in groups: assert groups[m0] == c, "coefficient depends on S"
            groups[m0] = c
        tot = {}
        for m0, c in groups.items():
            W = [j for j in range(NM) if k[j] != 0 or m0[j] != 0]
            t = r - sum(abs(x) for x in k) // 2 - sum(m0)
            assert t >= 0
            s = {}
            for j in range(1, max(t, 1) + 1):
                P = {}
                if j == 1:
                    P[(1, (0,) * NM)] = F(1)      # kappa
                else:
                    for q in range(NM):
                        mm = [0] * NM; mm[q] = j; P[(0, tuple(mm))] = F(1)
                for q in W:
                    mm = [0] * NM; mm[q] = j
                    padd(P, {(0, tuple(mm)): F(1)}, -1)
                s[j] = P
            e = esym_from_power(t, s) if t > 0 else {(0, (0,) * NM): F(1)}
            tot = padd(tot, pmul(e, {(0, m0): c}))
        frozen[k] = tot
        for (kp, m), c in tot.items():
            maxc = max(maxc, abs(c))
            for kn, mn in zip(k, m):
                assert not (kn == 0 and mn == 1), ("(0,1) occurs", k, m, c)
        # substitute kappa = sum I_n and compare
        back = {}
        for (kp, m), c in tot.items():
            P = {(0, m): c}
            S1 = {}
            for q in range(NM):
                mm = [0] * NM; mm[q] = 1; S1[(0, tuple(mm))] = F(1)
            for _ in range(kp): P = pmul(P, S1)
            back = padd(back, P)
        assert {m: c for (_, m), c in back.items()} == {m: c for m, c in pol.items() if c != 0}, "identity fails"
    k0 = tuple([0] * NM)
    low = {}
    for (kp, m), c in frozen[k0].items():
        if sum(m) == 1: raise AssertionError("degree 2 term left")
        if sum(m) == 2: low[(kp, tuple(sorted(m, reverse=True)[:2]))] = low.get((kp, tuple(sorted(m, reverse=True)[:2])), set()) | {c}
    return maxc, low

for N, r in [(1, 2), (2, 2), (3, 2), (5, 2), (1, 3), (2, 3), (3, 3), (4, 3), (1, 4), (2, 4), (3, 4), (1, 5), (2, 5)]:
    mc, low = run(N, r)
    print(f"N={N} r={r}: identity OK, no (0,1) monomial, max|coef|={mc}, quadratic-in-I part (kappa-power, type): {[(k, [str(x) for x in v]) for k, v in low.items()]}", flush=True)
