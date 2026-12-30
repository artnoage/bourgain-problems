"""Parameter bookkeeping of the paper in exact integer and rational arithmetic.

What is checked: the inequalities between exponents (of N, q, lambda, cD) that the proofs use,
for sample values of the parameters. For statements "for large N / large lambda" the strict
inequality between the exponents is checked, not a threshold. This is a check of the arithmetic
only; it is not a proof of any statement of the paper.
"""
from fractions import Fraction as F
from math import comb, isqrt

checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))


# ------------------------------------------------------------------ Section 4.1
# Affine functions of eps' in (0, 1/40]: enough to look at both ends.
ENDS = (F(0), F(1, 40))


def affine(name, f, strict=False):
    """f >= 0 on (0,1/40]; with strict=True f > 0 on (0,1/40]."""
    assert f(F(1, 80)) == (f(ENDS[0]) + f(ENDS[1])) / 2, name
    ok(name, f(ENDS[0]) >= 0 and (f(ENDS[1]) > 0 if strict else f(ENDS[1]) >= 0))


def beta(e):
    return 1 - 4 * e


def sigma(e):
    return 1 - 7 * e


affine("beta >= 9/10", lambda e: beta(e) - F(9, 10))
affine("sigma >= 33/40", lambda e: sigma(e) - F(33, 40))
affine("sigma < beta", lambda e: beta(e) - sigma(e), True)
affine("beta - 2e' >= sigma + e'", lambda e: beta(e) - 2 * e - sigma(e) - e)
affine("beta - 2e' <= sigma + e'", lambda e: sigma(e) + e - beta(e) + 2 * e)
affine("6 beta >= 5.4", lambda e: 6 * beta(e) - F(54, 10))
affine("6 sigma >= 4.95", lambda e: 6 * sigma(e) - F(495, 100))
affine("beta + e' >= 1/2", lambda e: beta(e) + e - F(1, 2))
ok("1/sigma <= 40/33", 1 / sigma(F(1, 40)) == F(40, 33))
ok("7e' < eps if eps' = eps/10", F(7, 10) < 1)
ok("7e' < eps if eps' = 1/40 (then eps >= 1/4)", F(7, 40) < F(1, 4))

# ------------------------------------------------------------------ Section 6
affine("6 N^e' D D_1 << N^{2e'} (D <= D_1 <= N^{e'/8})", lambda e: 2 * e - (e + 2 * e / 8), True)
ok("(1/4)D^{-1/2} - 10/D >= (1/8)D^{-1/2} iff D >= 6400", 80 * F(1, 8) == 10 and 80 * 80 == 6400)

# ------------------------------------------------------------------ Section 7, powers of q
affine("nu <= q^{1/4}: 6e' <= 0.15 < 1/4", lambda e: F(15, 100) - 6 * e)
ok("0.15 < 1/4", F(15, 100) < F(1, 4))
ok("b^beta/(4 nu) >= q^4", F(54, 10) - F(1, 4) > 4)
ok("q^2/(20 nu) >= q^{3/2}", 2 - F(1, 4) > F(3, 2))
for qq in range(1, 200):
    eta, etap = F(qq**2, 20), F(qq**3, 2)
    ok(f"q={qq}: 4 eta/theta = q^2/5", 4 * eta == F(qq**2, 5))
    ok(f"q={qq}: (eta'-2eta)/(4eta) = 5q/2 - 1/2", (etap - 2 * eta) / (4 * eta) == F(5 * qq, 2) - F(1, 2))
ok("(6D_1)^{1/3} << D: 40/99 < 1", F(40, 33) / 3 < 1)

# ------------------------------------------------------------------ Section 8, powers of lambda
for M in range(1, 40):
    for d in (1, 2, 3, 4, 100, 4 * 10**6, 4 * (36 * 320**2) ** 2):
        for r0 in (1, 2, 7, 1000):
            d3 = d * (3 * M + 1)
            d4 = d3 + 3 * M * d3
            # an admissible c_0 in (8.1), 1% below the last bound where that one is active
            c0 = min(
                F(1, 20 * M),
                F(1, 16 * M),
                min(F(1, 2), F(1, 8 * M), F(1, 4 * M * d3)) / (20 * M * M),
                F(99, 100) * F(1, 64 * M * M * r0),
            )
            c2 = 20 * M * M * c0
            eta1 = 2 * d3 + 3
            tag = f"M={M}, d={d}, r0={r0}: "
            ok(tag + "(8.1)", 5 * M * c0 <= F(1, 4) and c0 <= F(1, 16 * M)
               and c2 <= min(F(1, 2), F(1, 8 * M), F(1, 4 * M * d3)) and 8 * M * c0 < F(1, 8 * M * r0))
            ok(tag + "|I_0|: (5M+1)c0 < 7Mc0", (5 * M + 1) * c0 < 7 * M * c0)
            ok(tag + "|X| << |I_0|: c2/M = 20Mc0 > 7Mc0", c2 / M == 20 * M * c0 > 7 * M * c0)
            ok(tag + "error of (8.6): -2+3c2 <= -1/(2M)", -2 + 3 * c2 <= -F(1, 2 * M))
            ok(tag + "X -> zeta: 2c2-1/M <= -1/(2M)", 2 * c2 - F(1, M) <= -F(1, 2 * M))
            ok(tag + "Taylor remainder: 2-(3M+1)/M <= -1", 2 - F(3 * M + 1, M) <= -1)
            ok(tag + "right side of (8.11): 2d3+1-eta1 = -2", 2 * d3 + 1 - eta1 == -2)
            ok(tag + "powers of T: c2 d3-1/(2M) <= -1/(4M)", c2 * d3 - F(1, 2 * M) <= -F(1, 4 * M))
            ok(tag + "contradiction: 8Mc0 < 1/(8Mr0) < 1/(4Mr0)", 8 * M * c0 < F(1, 8 * M * r0) < F(1, 4 * M * r0))
            ok(tag + "d(d4+1) = d3^2+d < (d3+1)^2", d * (d4 + 1) == d3 * d3 + d < (d3 + 1) ** 2)

# dimension of the quotient space, every d_hat <= d
for M in (1, 2, 3, 5):
    for d in range(1, 41):
        d3 = d * (3 * M + 1)
        d4 = d3 * (3 * M + 1)
        good = all(
            comb(d4 + 2, 2) - comb(d4 - dh + 2, 2) == F(dh * (2 * d4 + 3 - dh), 2) <= d * (d4 + 1)
            for dh in range(1, d + 1)
        )
        ok(f"quotient dimension M={M}, d={d}", good)

# ------------------------------------------------------------------ Section 9.3 and 9.5
for kinv in (320, 321, 400, 800, 1000, 8000, 12345):  # kappa = 1/kinv <= 1/320
    d1 = 36 * kinv * kinv  # = ceil(36/kappa^2)
    n1 = comb(d1 + 3, 3)
    star = 4 * comb(d1 + 3, 4)
    dbar = (isqrt(8 * n1 + 1) - 1) // 2
    tag = f"kappa=1/{kinv}: "
    ok(tag + "definition of dbar", dbar * (dbar + 1) // 2 <= n1 < (dbar + 1) * (dbar + 2) // 2)
    full = (dbar - 1) * dbar * (dbar + 1) // 3  # sum_{i<dbar} i(i+1)
    w2 = full + (n1 - dbar * (dbar + 1) // 2) * dbar  # the exact value of w_2(n_1)
    ok(tag + "w_2(n_1) >= 0.06 d_1^{9/2}", 10000 * full * full >= 36 * d1**9)
    ok(tag + "sum |alpha|_* <= 0.19 d_1^4", 100 * star <= 19 * d1**4)
    ok(tag + "kappa w_2(n_1) >= sum |alpha|_* + 1", full >= kinv * (star + 1) and w2 >= full)
    ok(tag + "(kappa/2)(n_2-1) >= 9 d_1", F(comb(d1 + 2, 2) - 1, 2 * kinv) >= 9 * d1)
    ok(tag + "9 d_1 > 2 d_1 and deg Q_2 <= (4 d_1) d_1 = d", 9 * d1 > 2 * d1 and 4 * d1 * d1 == 4 * d1**2)

ok("N^C delta small: 6 sigma >= 4.95 > 4.9 > 3", F(495, 100) > F(49, 10) > 3)

# Powers (a, b) of N^{a kappa} cD^b. Constants and factors log N cost one power of cD at most.
J5 = (1, 3)
J4 = (J5[0], J5[1] + 17 + 1)
J3 = (J4[0], J4[1] + 1)
J1 = (J3[0] + 2, J3[1] + 1)
J = (J1[0], J1[1] + 7 + 1)
ok("ledger J_4, J_3, J_1, J", (J4, J3, J1, J) == ((1, 21), (1, 22), (3, 23), (3, 31)))
ok("4 kappa = eps'/2 <= eps'", 4 * F(1, 8) == F(1, 2) <= 1)

# ------------------------------------------------------------------ Section 10
ok("(1/4)(N/4) = N/16, squared: N/8", F(1, 4) * F(1, 4) == F(1, 16))
ok("log(1/h)/(16 log lambda): 4*2*2", 4 * 2 * 2 == 16)

bad = [n for n, c in checks if not c]
print(f"checks: {len(checks)}, failed: {len(bad)}")
for n in bad:
    print("  FAILED", n)
