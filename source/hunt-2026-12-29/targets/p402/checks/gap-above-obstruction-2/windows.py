"""Brute-force test of the combinatorics of Section 3.3, 3.4 and 4.2:
(1) splittings exist and every range of length <= 2L meets at most one of the sets
    (-oo,u], I_1..I_k, (v,oo);
(2) the deduction of Proposition 3.1 from Claims 1 and 2: for all positions of the
    linking pairs that Claim 1 allows, the third window contains both pairs in
    (u+s1,v-s1], j1'+2 s1 <= j2, and all windows are admissible;
(3) 4.2: dimension sequences of length m+1, m=2D, always have a common constant step;
    for m=2D-2 there is a counterexample (so the count is sharp up to one).
All lengths are integers, unit = s1.  Written by an AI agent.
"""
import itertools
import random

random.seed(3)


def splitting(u, v, k, Kp):
    """k intervals (j_h-6K',j_h] with gaps >= 6K' (the packing of 3.3)"""
    out = []; pos = u + 6 * Kp
    for _ in range(k):
        out.append((pos, pos + 6 * Kp)); pos += 12 * Kp
    assert out[-1][1] + 6 * Kp <= v
    return out


def compatible(rng, u, v, I):
    a, b = rng                      # letters e_j, a<j<=b
    meets = int(a < u) + int(b > v) + sum(1 for (x, y) in I if a < y and b > x)
    return meets <= 1


tot = 0
for m, Kmul, k in ((4, 1, 2), (6, 1, 3), (12, 1, 2), (12, 2, 5), (20, 1, 1), (42, 1, 4)):
    # unit s1=1, L=10 m, K* >= 100 L=1000 m, N0=10^4 k K*
    L = 10 * m
    K = 1000 * m * Kmul
    N0 = 10 ** 4 * k * K
    assert 7 * L <= 2 * K and 100 * L <= K
    # (1)
    for Kp in (K, 3 * K):
        for u in (N0 // 2, N0 - 2 * L, N0, N0 + 17):
            v = u + N0 - Kp
            assert N0 // 2 <= u < v <= 4 * N0
            assert (2 * k + 1) * 6 * Kp <= (k + 1) * 18 * Kp <= N0 // 2 <= v - u
            I = splitting(u, v, k, Kp)
            ends = [u, v] + [e for J in I for e in J]
            for e in ends:                                    # critical positions
                for a in range(e - 2 * L - 1, e + 2):
                    assert compatible((a, a + 2 * L), u, v, I)
                    tot += 1
            for _ in range(2000):
                a = random.randint(N0 // 4, 5 * N0 - 2 * L)
                assert compatible((a, a + random.randint(1, 2 * L)), u, v, I)
    # (2)
    u0, v0 = N0, 2 * N0 - K
    def pairs(u, v):
        """extreme and random linking pairs in (u-L,v+L]: u-L<=j, j+1<=j'<=j+L, j'+1<=v+L"""
        js = [u - L, u - L + 1, u, v, v + L - 2] + [random.randint(u - L, v + L - 2) for _ in range(60)]
        for j in js:
            for jp in {j + 1, min(j + L, v + L - 1), random.randint(j + 1, min(j + L, v + L - 1))}:
                yield j, jp
    for j0, j0p in pairs(u0, v0):
        u1, v1 = j0 + 4 * L, j0 + 4 * L + N0 - 3 * K
        for j1, j1p in pairs(u1, v1):
            u2, v2 = j0 - L, j0 - L + N0 - K
            for (u, v, Kp) in ((u0, v0, K), (u1, v1, 3 * K), (u2, v2, K)):
                assert N0 // 2 <= u < v <= 4 * N0 and N0 - (v - u) == Kp and K <= Kp <= 3 * K
            assert u2 + 1 <= j0 and j0p + 1 <= v2 - 1            # first pair in (u2+s1,v2-s1]
            assert u2 + 1 <= j1 and j1p + 1 <= v2 - 1            # second pair
            assert j0p + 2 <= j1                                  # j1'+2 s1 <= j2
            assert N0 // 4 <= j0 and j1p + 1 <= 5 * N0
            tot += 1
print("windows: all", tot, "configurations correct")

# (3)
for D in (2, 3, 4):
    def monotone(n, up):
        for c in itertools.combinations_with_replacement(range(1, D + 1), n):
            yield c if up else c[::-1]
    m = 2 * D
    ok = all(any(a[k] == a[k + 1] and b[k] == b[k + 1] for k in range(m))
             for a in monotone(m + 1, True) for b in monotone(m + 1, False)) if D <= 3 else None
    if D == 4:      # only the jump sets matter
        ok = all(set(A) | set(Bs) != set(range(m)) for A in itertools.combinations(range(m), D - 1)
                 for Bs in itertools.combinations(range(m), D - 1))
    m2 = 2 * D - 2
    a = [1 + min(k, D - 1) for k in range(m2 + 1)]
    b = [D - max(0, k - (D - 1)) for k in range(m2 + 1)]
    sharp = not any(a[k] == a[k + 1] and b[k] == b[k + 1] for k in range(m2))
    print(f"D={D}: a persistent step exists for m=2D: {ok}; counterexample for m=2D-2: {sharp}")
