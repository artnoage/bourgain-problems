"""Bookkeeping of the constants in [M] 3.2, 3.4 and [S] Lemmas 2, 4 (50 digits; equalities up to 1e-45, inequalities as stated)."""
import random
from decimal import Decimal as D, getcontext, ROUND_CEILING
getcontext().prec = 50
random.seed(9)
e = D(1).exp()
eps = D(10) ** -45


def fac(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def eq(a, b):
    assert abs(a - b) <= eps * (abs(a) + abs(b)), (a, b)


cnt = 0
for N in range(2, 400):
    f = fac(N)
    Om = len(f)
    lN = D(N).ln()
    s = 1 / (64 * Om * lN)
    assert 4 * s < 1 and 32 * lN > D(4) / 3
    for rho in [D(random.randrange(1, 10 ** 6)) / 10 ** 6 for _ in range(5)] + [D(1), D(10) ** -9]:
        # [M]
        assert 1 / rho >= 1
        eq(rho / (2 * s), 32 * Om * lN * rho)
        H = 32 * Om * lN / rho
        r = (8 * H / rho).to_integral_value(rounding=ROUND_CEILING)
        c = rho / (16 * e * r * N)
        C = H / (2 * c)
        assert H >= 1 and r >= 2 and C >= 1 and 0 < c < 1
        lam = 4 * Om * lN
        eq(lam * 4 * s, D(1) / 4)                         # first term of E n_2
        eq(lam * 2 / H, rho / 4)                          # second term of E n_2 (divided by KD)
        assert 2 * H / r <= rho / 4 + eps                 # long words
        eq(rho / (4 * e * r), 4 * c * N)                  # |A^3|/(KD)
        for i in range(1, 40):                            # probability of exactly one letter
            if i <= r:
                assert D(i) / r * (1 - 1 / r) ** (i - 1) >= 1 / (e * r)
        assert (1 - 1 / r) ** int(min(r - 1, 10 ** 9)) >= 1 / e if r < 10 ** 9 else True
        for p in set(f):
            assert 4 * c * N / (p - 1) >= 4 * c
        eq((4 * c - 2 * c) / H, 1 / C)                    # m >= 2cD/H = D/C
        # [S] Lemma 4
        for p in set(f):
            lp = D(p).ln()
            ss = D(random.randrange(1, 1001)) / 1000 / (8 * lp)
            HH = 16 * lp / rho
            assert 2 * ss <= 1 and HH >= 2                # so K_1 = 1 is possible
            assert 2 * ss * lp <= D(1) / 4 + eps
            eq(4 * lp / HH, rho / 4)
            k = max(D(2), (8 * ss * HH / rho).to_integral_value(rounding=ROUND_CEILING))
            assert 2 * ss * HH / k <= rho / 4 + eps
            rho1 = rho / (8 * e * k)
            eq(rho / 4 / (e * k), 2 * rho1)
            c1 = rho1 / (2 * ss)
            eq(c1 * 2 * ss, rho1)
        cnt += 1
    # [S] Lemma 2
    M = D(2) ** (Om + 1) * Om * lN / D(2).ln()
    eq(Om * lN / D(2).ln() / M, D(2) ** (-Om - 1))
    eq(lN / (M * D(2).ln()), lN / D(2).ln() / M)
print("ok", cnt)
