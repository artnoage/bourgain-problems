"""Checks of the two second derivations of the report, and a model example for Theorem 3.

(A) Lemma 4.3: E[g_u 1{a not in Q_u}] = - d/du [ (K-u) P(a not in Q_u) ] as an identity of polynomials (exact).
(B) Lemma 4.1 by backward induction: with D_i(S1), N_i(S1), G_i(S1) as in the report, N_i/D_i <= G_i for all i
    and all S1 inside {b_1..b_i}; the weight q = t_b D_{i+1}(S1+b)/D_i(S1) is at most 2t_b/(1+t_b) (exact).
(C) Theorem 3 is not void: N = 2, A = union of m cosets gamma_i + V, |V| = 2^k, gamma_i independent modulo V.
"""
import itertools
import math
import random
from fractions import Fraction

import mpmath as mp
import sympy as sp

from abgroup import AbGroup, signed_zero_sums


def derivation_A(rng):
    u = sp.symbols("u")
    bad = cases = 0
    for orders in ([2, 2, 2], [3, 3], [5], [2, 2, 2, 2]):
        g = AbGroup(orders)
        for _ in range(8):
            n = rng.randint(2, 7)
            im = [rng.randint(1, g.size - 1) for _ in range(n)]
            k = n - 1
            f = left = sp.Integer(0)
            for mask in range(1 << k):
                T = [im[i + 1] for i in range(k) if mask >> i & 1]
                span = g.span(T)
                if im[0] in span:
                    continue
                big = g.span(T + [im[0]])
                gg = sum(1 for x in im if x in big and x not in span)
                pr = u ** len(T) * (1 - u) ** (k - len(T))
                f += pr
                left += gg * pr
            cases += 1
            bad += sp.expand(left + sp.diff((1 - u) * f, u)) != 0
    print(f"(A) identity E[g 1] = -((K-u) P)' : {cases} polynomials, failures: {bad}")


def derivation_B(rng):
    bad = cases = 0
    for orders in [[4, 2], [12], [9], [8], [2, 2, 2], [6, 2], [3, 3], [16]]:
        g = AbGroup(orders)
        for _ in range(12):
            n = rng.randint(2, min(7, g.size - 1))
            A = rng.sample(range(1, g.size), n)
            a, B = A[0], A[1:]
            k = len(B)
            t = [Fraction(rng.randint(0, 10), 20) for _ in B]

            def moments(S1, i):
                """D_i(S1), N_i(S1): weights 1 on S1 (b_1..b_i), t_b on b_{i+1}.., 0 on the others of b_1..b_i."""
                w = [Fraction(1) if j in S1 else (t[j] if j >= i else Fraction(0)) for j in range(k)]
                D = N = Fraction(0)
                for mask in range(1 << k):
                    pr = Fraction(1)
                    for j in range(k):
                        if mask >> j & 1:
                            pr *= w[j]
                    if pr == 0:
                        continue
                    S = [B[j] for j in range(k) if mask >> j & 1]
                    D += pr * Fraction(signed_zero_sums(g, S), 2 ** len(S))
                    N += pr * Fraction(signed_zero_sums(g, S + [a]), 2 ** (len(S) + 1))
                return D, N

            def G(S1, i):
                rest = range(i, k)
                tot = Fraction(0)
                for sub in itertools.product((0, 1), repeat=k - i):
                    pr = Fraction(1)
                    S = [B[j] for j in S1]
                    for j, s in zip(rest, sub):
                        pr *= 2 * t[j] if s else 1 - 2 * t[j]
                        if s:
                            S.append(B[j])
                    if pr and a in g.span(S):
                        tot += pr
                return tot

            ok = True
            for i in range(k + 1):
                for r in range(i + 1):
                    for S1 in itertools.combinations(range(i), r):
                        D, N = moments(S1, i)
                        ok &= D >= 1 and 0 <= N / D <= G(S1, i)
                        if i < k:
                            q = t[i] * moments(S1 + (i,), i + 1)[0] / D
                            ok &= q <= 2 * t[i] / (1 + t[i])
            cases += 1
            bad += not ok
    print(f"(B) backward induction for Lemma 4.1: {cases} cases (exact), failures: {bad}")


def model_example():
    mp.mp.dps = 40
    s0 = 1 / (64 * mp.log(2))
    k, m = 14, 10 ** 6
    ell = (m + k) * mp.log(2)
    K = mp.mpf(m) * 2 ** k / ell
    # phi_A = (2^k/K) 1_{V^perp} sum gamma_i, and sum gamma_i is a sum of m independent signs on V^perp
    F = mp.log(1 - mp.mpf(2) ** (-k) + mp.mpf(2) ** (-k) * mp.cosh(s0 * 2 ** k / K) ** m)
    rho = F / ell
    print(f"(C) k = {k}, m = {m}: K = {mp.nstr(K, 8)}, F_A(s0)/l = {mp.nstr(rho, 6)}, 1/rho = {mp.nstr(1 / rho, 6)}; K >= 1/rho: {K >= 1 / rho}")
    # (1.1): for U the maximum of |A cap U| is j 2^i for U = V' + (j cosets), dim U = i + j; check j 2^i <= K (i+j) log 2
    ok = all(j * 2 ** i <= K * (i + j) * mp.log(2) for i in range(k + 1) for j in [1, 2, 3, 10, 1000, m - 1, m])
    print("    (1.1) for U = V' + span of j elements gamma_i (dim V' = i):", ok, " log|V|/m =", mp.nstr(k * mp.log(2) / m, 4), " |A cap (gamma_i+V)|/K =", mp.nstr(2 ** k / K, 6))


if __name__ == "__main__":
    r = random.Random(2)
    derivation_A(r)
    derivation_B(r)
    model_example()
