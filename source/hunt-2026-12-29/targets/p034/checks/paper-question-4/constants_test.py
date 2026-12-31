"""Checks of elementary inequalities between constants in Sections 5-9 (auditor 4).

Exact rational arithmetic, or rational bounds for e and log 2 which are proved by
the series. This checks only the arithmetic; it is not a proof of the lemmas.
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, factorial

E_LO = sum(Fr(1, factorial(k)) for k in range(25))
E_HI = E_LO + Fr(2, factorial(25))
L2_LO = sum(Fr(1, k * 2**k) for k in range(1, 80))
L2_HI = L2_LO + Fr(1, 2**79)

bad = []


def check(name, ok):
    if not ok:
        bad.append(name)


# 5.3, 5.5: k <= (a-1)/2 for k < l, k + l = a; a/3 <= (a-1)/2 for a >= 3
for a in range(3, 200):
    check("5.5 a/3", Fr(a, 3) <= Fr(a - 1, 2))
for a in range(2, 60):
    for k in range(1, a):
        if k < a - k:
            check("5.3", 2 * k <= a - 1)

# 5.4, step 2: number of histories
for k in range(1, 8):
    for nu in range(0, 40):
        s = sum(comb(i + j, i) for i in range(k + 1) for j in range(nu + 1))
        check("histories", s <= (k + nu + 1) ** (k + 1))

# 5.4, step 3: 2k^3 s + 2 s k^2 (1+k) <= 6 k^3 s, and s = eta/(96 k^3) gives eta/16
for k in range(1, 50):
    check("5.4 sum", 2 * k**3 + 2 * k * (k + k * k) <= 6 * k**3)
    check("5.4 eta/16", Fr(6 * k**3, 96 * k**3) == Fr(1, 16))
    check("5.4 m", 2 * (k + 1) <= 4 * (2 * k) + 2)

# 5.5: 2^{s'} p + 2 <= 2^s a + 2 for s' <= s-1, p <= 2a
for a in range(3, 12):
    for s in range(3, a + 1):
        for s1 in range(2, s):
            for p in range(s1, 2 * a + 1):
                check("5.5 m", 2**s1 * p + 2 <= 2**s * a + 2)

# Lemma 6.3: 1/32 > 1/33; Proposition 7.1: 1/16 > (1/32)(4/3) = 1/24
check("6.3", Fr(1, 32) > Fr(1, 33))
check("7.1 end", Fr(1, 32) * Fr(4, 3) == Fr(1, 24) and Fr(1, 24) < Fr(1, 16))
# e/8 < 1/e, that is e^2 < 8; log 5 - 4 <= -log 4, that is 20 <= e^4
check("e/8", E_HI**2 < 8)
check("7.1 norm", 20 <= E_LO**4)
# Markov: (1/16)/(1/4) = 1/4
check("Markov", Fr(1, 16) / Fr(1, 4) == Fr(1, 4))

# Section 9, N = 2: s_0 = 1/(64 log 2) < 0.023, kappa^2 = s_0/3 < 0.0081, 2 log 2 > 1
check("s_0", 1 / (64 * L2_LO) < Fr(23, 1000))
check("kappa", 1 / (64 * L2_LO) / 3 < Fr(81, 10000))
check("Lemma 8.1", 2 * L2_LO > 1)

# Corollary 11.2: q^{2r+1} >= 2*4^r > 4r
for r in range(1, 60):
    check("11.2", 2 ** (2 * r + 1) == 2 * 4**r and 2 * 4**r > 4 * r)
    check("11.2 L", 2 * r * r < 2 * r * r + 1)

# Remark 2 after Theorem 5, for a 2m-free set of integers (powers of a large base):
# H, 2H are m-free, ov(H, 2H) = 1, and 2h - g = 0 has d solutions
m, d = 2, 5
H = [(4 * m + 1) ** j for j in range(d)]
H2 = [2 * h for h in H]


def free(S, m):
    return all(
        any(c) is False or sum(x * y for x, y in zip(c, S)) != 0
        for c in product(range(-m, m + 1), repeat=len(S))
    )


check("H 2m-free", free(H, 2 * m))
check("H, 2H m-free", free(H, m) and free(H2, m))
ov = 0
for e in (1, -1):
    T = {e * g for g in H2}
    for h in H:
        for g in T:
            v = g - h
            ov = max(ov, sum((x + v) in T for x in H))
check("ov = 1", ov == 1)
check("d solutions", sum(2 * h == g for h in H for g in H2) == d)

print("failures:", bad if bad else "none")
