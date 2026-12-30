# Exact checks of the arithmetic in the parts of [R1] outside Section 7.
# Tests only, not a proof.
import random
from fractions import Fraction as Fr
from math import comb, isqrt

import sympy as sp

random.seed(1561)

# --- Lemma 9: sum alpha_j = 0, sum alpha_j k_j = 0, sum alpha_j k_j^2 = -P, P even
for _ in range(20000):
    k1, k2, k3 = sorted(random.sample(range(0, 5000), 3))
    al = (k2 - k3, k3 - k1, k1 - k2)
    ks = (k1, k2, k3)
    P = (k2 - k1) * (k3 - k2) * (k3 - k1)
    assert sum(al) == 0
    assert sum(a * k for a, k in zip(al, ks)) == 0
    assert sum(a * k * k for a, k in zip(al, ks)) == -P
    assert P % 2 == 0 and P >= 2
    assert sum(abs(a) for a in al) == 2 * (k3 - k1)
print("Lemma 9: identities ok (20000 triples)")

# --- 8.3: weights, e_2(n_1), and kappa * e_2(n_1) >= sum w + 1
def e2(n0):
    s, h, left = 0, 0, n0
    while left > 0:
        t = min(left, h + 1)
        s += t * h
        left -= t
        h += 1
    return s

for d1 in (1, 2, 3, 7, 12):
    w = sum(a + b + 2 * c for a in range(d1 + 1) for b in range(d1 + 1 - a)
            for c in range(d1 + 1 - a - b))
    assert w == 4 * comb(d1 + 3, 4)
worst = None
for d1 in list(range(100, 1200, 7)) + [5000, 20000, 100000, 2304 * 16, 36 * 320 ** 2]:
    n1 = comb(d1 + 3, 3)
    W = 4 * comb(d1 + 3, 4)
    # complete levels only (lower bound used in the text)
    K1 = (isqrt(8 * n1 + 1) - 1) // 2
    assert K1 * (K1 + 1) // 2 <= n1 < (K1 + 1) * (K1 + 2) // 2
    low = (K1 - 1) * K1 * (K1 + 1) // 3
    assert low <= (e2(n1) if n1 < 10 ** 8 else low)
    # low >= 0.06 d1^{9/2}  <=>  low^2 >= 0.0036 d1^9
    assert Fr(low) ** 2 >= Fr(36, 10000) * Fr(d1) ** 9
    assert Fr(W) <= Fr(19, 100) * Fr(d1) ** 4
    # kappa with d1 >= 36/kappa^2, i.e. kappa >= 6/sqrt(d1): kappa*low >= W+1 <=> 36 low^2 >= d1 (W+1)^2
    assert 36 * Fr(low) ** 2 >= Fr(d1) * Fr(W + 1) ** 2
    r = float(6 * low / (d1 ** 0.5) / (W + 1))
    worst = r if worst is None else min(worst, r)
print("8.3: weights ok, min of kappa*e_2/(sum w+1) at the smallest kappa =", round(worst, 3))

# --- 8.5: sum_A w <= 2 d1 n2 and kappa (n2-1)/2 >= 9 d1 for kappa d1 >= 36
for d1 in range(100, 3000, 13):
    n2 = comb(d1 + 2, 2)
    kap = Fr(36, d1)
    assert kap * (n2 - 1) / 2 >= 9 * d1
print("8.5: ok")

# --- Lemma 14: recursion for U_r, checked on implicit functions
s, w = sp.symbols("s w")
P0 = w ** 3 + s * w - 2 + s ** 2 * w ** 2 / 3
Wd = sp.diff(P0, w)
Ps = sp.diff(P0, s)
D = sp.Poly(P0, s, w).total_degree()
U = -Ps
xi1 = -Ps / Wd
cur = xi1
for r in range(1, 6):
    diff = sp.simplify(cur - U / Wd ** (2 * r - 1))
    assert diff == 0
    assert sp.Poly(U, s, w).total_degree() <= (2 * r - 1) * D
    cur = sp.diff(cur, s) + sp.diff(cur, w) * xi1
    U = sp.expand(Wd * (Wd * sp.diff(U, s) - Ps * sp.diff(U, w))
                  - (2 * r - 1) * U * (Wd * sp.diff(Wd, s) - Ps * sp.diff(Wd, w)))
print("Lemma 14: recursion and degrees ok for r <= 5")

# --- exponents in Propositions A, B, C
for _ in range(20000):
    M = random.randint(1, 30)
    c0 = Fr(1, 16 * M)
    Nb = Fr(random.randint(12 * M + 1, 10 ** 6))
    # A: (t-2a) log K / (4a) with a=3M, t=N^b/2, K=lambda^{c0/2}
    a, t = Fr(3 * M), Nb / 2
    assert (t - 2 * a) * (c0 / 2) / (4 * a) == c0 * (Nb - 12 * M) / (48 * M)
    assert 4 * a / (c0 / 2) == Fr(24 * M) / c0
    # B: K=lambda, a=H, t=N^b/2
    H = Fr(random.randint(1, 10 ** 4))
    assert (Nb / 2 - 2 * H) / (4 * H) == Nb / (8 * H) - Fr(1, 2)
    # C, Step 4: a=q^2/20, t=q^3/2
    q = Fr(random.randint(2, 10 ** 5))
    a, t = q ** 2 / 20, q ** 3 / 2
    assert (t - 2 * a) / (4 * a) == Fr(5, 2) * q - Fr(1, 2)
    assert 4 * a == q ** 2 / 5
print("Propositions A, B, C: exponents ok")

# --- (6.1): (6 D1)^{1/3} <= 5D and 5D+3 <= 5 D1+2 for D1 = ceil((10D)^{1/sigma}), sigma >= 33/40
import math
for D_ in (10 ** 4, 10 ** 5, 10 ** 7, 10 ** 12):
    for sig in (33 / 40, 0.9, 0.99):
        D1 = math.ceil((10 * D_) ** (1 / sig))
        assert (6 * D1) ** (1 / 3) <= 5 * D_ and 5 * D_ + 3 <= 5 * D1 + 2 and D1 >= 10 * D_
print("(6.1): ok for the tested D")

# --- collecting (8.6), (8.8), (8.9), (8.11): exponents of the calligraphic D
e6 = 3
e5 = e6
e4 = 17 + e5 + 1
e3 = e4 + 1
e1 = e3 + 1
e0 = 7 + e1 + 1
assert (e4, e3, e1, e0) == (21, 22, 23, 31)
print("8.5, last lines: exponents 21, 22, 23, 31 ok")
