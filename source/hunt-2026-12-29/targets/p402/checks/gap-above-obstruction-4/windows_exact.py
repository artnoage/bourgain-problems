"""Exact check of the arithmetic of 3.2-3.4 of NOTE-GAP-ABOVE-OBSTRUCTION.md:
choice of N0, K_*, s1, s2, s1', s2', L; the splittings; the three windows in the proof of Proposition 3.1
from Claims 1 and 2; the ranges of the linking pairs. Integers only, no rounding.

Free choices that are tested: d = 5..14, k in {1,2,7}, exponents a1 < a1' < a2 < a2' of 1/(2m) in the four sigma,
K_* = the smallest and a larger admissible integer; all extremal positions of the linking pairs.
"""
from itertools import product


def check(d, k, exps, mult):
    p = (d + 1) // 3                      # ceil((d-1)/3)
    assert p == -(-(d - 1) // 3) and p - 1 == (d - 2) // 3 and d <= 3 * p + 1 and p >= 2
    D = (d + 1) * (d + 2) // 2
    m = 2 * D
    a1, a1p, a2, a2p = exps               # sigma_1 > sigma_1' > sigma_2 > sigma_2'
    assert a1 < a1p < a2 < a2p
    K = mult * (2 * m) ** a2p             # K_*, an integer multiple of 1/sigma for all four sigma
    N0 = 10 ** 4 * k * K
    s1, s1p, s2, s2p = (K // (2 * m) ** a for a in exps)
    for s, a in zip((s1, s1p, s2, s2p), exps):
        assert s * (2 * m) ** a == K and s >= 1
    L = 10 * m * s1
    n_ineq = 0

    def ok(c):
        nonlocal n_ineq
        n_ineq += 1
        assert c, (d, k, exps, mult)

    ok(100 * L <= K)                      # L <= K_*/100 (sigma_1 <= 1/(1000 m))
    ok(N0 % s1 == 0 and K % s1 == 0)
    ok(s1 % (2 * m * s2) == 0)            # s_1 is a multiple of 2 l_2
    ok(s1 % (m * s1p) == 0)               # s is a multiple of l' (both main families)
    ok(s2 % (m * s2p) == 0)
    ok(K % (m * s1) == 0)                 # so v is a grid time, and u + (multiples of l) are block ends
    ok(6 * K + 1 <= N0)                   # [X, 7.3]
    ok((d + 3) * s1 <= L and 2 * m * s1 + (d + 1) * s1 <= L)   # 6.4

    def window(u, v):
        ok(u % s1 == 0 and v % s1 == 0)
        ok(2 * u >= N0 and u < v and v <= 4 * N0)
        Kp = N0 - (v - u)
        ok(K <= Kp <= 3 * K)
        # splitting: k intervals of length 6K' with distances >= 6K' from each other and from u and v
        ok((2 * k + 1) * 6 * Kp <= v - u)
        ok((k + 1) * 18 * Kp <= N0 // 2)
        ok(2 * L < 6 * Kp)                # a range of length <= 2L meets at most one of the k+2 sets
        ok(2 * (v - u) >= N0)             # window in the sense of [X, 3.3]
        return Kp

    u0, v0 = N0, 2 * N0 - K
    window(u0, v0)

    def pairs(u, v):
        """extremal linking pairs (j, j') lying in (u-L, v+L]: j >= u-L, j'+s1 <= v+L, j+s1 <= j' <= j+L"""
        out = set()
        lo, hi = u - L, v + L - 2 * s1
        for j in (lo, lo + s1, (lo + hi) // 2 // s1 * s1, hi - s1, hi):
            for jp in (j + s1, min(j + L, v + L - s1)):
                if j + s1 <= jp <= j + L and jp + s1 <= v + L:
                    out.add((j, jp))
        return out

    for j0, j0p in pairs(u0, v0):
        ok(4 * j0 >= N0 and j0p + s1 <= 5 * N0)
        u1 = j0 + 4 * L
        v1 = u1 + N0 - 3 * K
        window(u1, v1)
        for j1, j1p in pairs(u1, v1):
            ok(4 * j1 >= N0 and j1p + s1 <= 5 * N0)
            u2 = j0 - L
            v2 = u2 + N0 - K
            window(u2, v2)
            # both pairs lie in (u2+s1, v2-s1], and j0'+2 s1 <= j1
            ok(j0 >= u2 + s1)
            ok(j1p + s1 <= v2 - s1)
            ok(j0p + 2 * s1 <= j1)
    return n_ineq


tot = 0
for d in range(5, 15):
    for k, exps, mult in product((1, 2, 7), ((3, 4, 5, 6), (3, 5, 8, 10), (4, 6, 7, 9)), (1, 3)):
        tot += check(d, k, exps, mult)
print("windows, splittings, ranges: all", tot, "inequalities and divisibilities hold (exact integers)")

# which powers a of 1/(2m) are possible for sigma_1:  10 m sigma_1 <= 1/100  <=>  (2m)^a >= 1000 m
for d in range(5, 40):
    m = (d + 1) * (d + 2)
    a = next(a for a in range(1, 9) if (2 * m) ** a >= 1000 * m)
    assert a == (3 if 2 * m < 500 else 2)
print("L <= K_*/100 means sigma_1 <= 1/(1000 m): a >= 3 for 5 <= d <= 14, a >= 2 for d >= 15 (contained in sigma_1 << b_0)")
