#!/usr/bin/env python3
"""Constants of Lemma 3.5 (text proposed in CHECK-OF-SECTIONS-5-6.md), with interval arithmetic,
and the second moment bound E I^2 <= exp(beta^2 M/2 + F(beta^2/2)) on small examples."""
import itertools
import numpy as np
from mpmath import iv, mpf

iv.dps = 40
one = iv.mpf(1)
b2max = one / 288          # beta^2 <= 1/288
bM = iv.mpf(500)           # beta^2 M = s/288 >= 500  (s >= 144000); all conditions are monotone in beta^2 M
c1 = one / 4 - b2max / 32 - iv.log(2) / bM - one / 6
c2 = bM * (one / 288 - b2max / 16 - one / 2304) - iv.log(4)
print("X >= beta M/6      :", c1, "ok" if c1.a > 0 else "FAIL")
print("contradiction      :", c2, "ok" if c2.a > 0 else "FAIL")
print("F(beta^2/2)/(beta^2 M) = beta^2 M/(8 s) = 1/(8*288) =", 1 / (8 * 288), "; d(A_0) >= s/%d, d(A) >= s/%d" % (288 * 144, 2 * 288 * 144))
assert 2 * 288 * 144 <= 144000

# d(A_0) >= c s for unions of quasi-independent sets: F_{A_0}(tau) <= tau^2 M^2/(2 s) for all tau (exact, F_2^n and Z)
rng = np.random.default_rng(3)


def dissociate_mod2(vs):
    """linearly independent over F_2 (then quasi-independent in F_2^n)"""
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v == 0:
            return False
        basis.append(v)
    return True


worst = 0
cases = 0
for n in (4, 5, 6, 7, 8, 9, 10):
    X = np.arange(2 ** n)
    par = np.array([bin(x).count("1") & 1 for x in range(2 ** n)])
    for _ in range(12):
        s = int(rng.integers(2, n + 1))
        pool = list(rng.permutation(np.arange(1, 2 ** n)))
        blocks = []
        used = set()
        for _t in range(60):
            cand = []
            for v in rng.permutation(np.arange(1, 2 ** n)):
                v = int(v)
                if v in used:
                    continue
                if dissociate_mod2(cand + [v]):
                    cand.append(v)
                    if len(cand) == s:
                        break
            if len(cand) < s:
                break
            blocks.append(cand)
            used |= set(cand)
        t = len(blocks)
        if t == 0:
            continue
        S = np.zeros(2 ** n)
        for b in blocks:
            for v in b:
                S += 1 - 2 * par[X & v]
        M = t * s
        for tau in np.geomspace(1e-3, 3, 25):
            mx = (tau * S).max()
            F = mx + np.log(np.mean(np.exp(tau * S - mx)))
            worst = max(worst, F / (tau ** 2 * M ** 2 / (2 * s)))
            cases += 1
print("F(tau) <= tau^2 M^2/(2s): %d cases in F_2^n, n=4..10, largest quotient %.3f" % (cases, worst), "ok" if worst <= 1 else "VIOLATION")

# second moment: exact double integral against the bound, integer sets
def I0(t):
    return np.i0(t)


worst = 0
for _ in range(60):
    M = int(rng.integers(3, 25))
    A = rng.choice(np.arange(1, 80), size=M, replace=False)
    L = 512
    x = np.arange(L) / L
    C = np.cos(2 * np.pi * np.outer(A, x))      # Re a(x-y) depends on x-y only
    for beta in (0.1, 0.3, 0.6, 1.0):
        EI2 = np.mean(np.exp(np.sum(np.log(I0(beta * np.sqrt(np.maximum(0, 2 + 2 * C)))), axis=0)))
        F = np.log(np.mean(np.exp(beta ** 2 / 2 * C.sum(axis=0))))
        worst = max(worst, np.log(EI2) - (beta ** 2 * M / 2 + F))
        lower = 2 * M * np.log(I0(beta)) - (beta ** 2 * M / 2 - beta ** 4 * M / 16)
        assert lower >= -1e-12
print("log E I^2 - (beta^2 M/2 + F(beta^2/2)) <= %.3e" % worst, "ok" if worst <= 1e-9 else "VIOLATION")
