"""Exact rational checks of the exponents and constants in Sections 6, 7, 8.
All quantities are exponents of rho (Section 6), of varsigma = 1/M (Section 7) or of r (Section 8)."""
from fractions import Fraction as F
from math import ceil

bad = []


def ok(cond, name):
    if not cond:
        bad.append(name)


# ---------- Section 6 ----------
for d in range(1, 301):
    L = d + 3
    a = F(1, 16 * L)
    a2 = a / 4
    ok(a2 == F(1, 64 * L), "a2")
    # lengths in units of xi_1, rho = r^(64 L xi_1)
    rho = 64 * L
    ok(rho * a2 == 1 and rho * a == 4 and 2 * rho == 128 * L, "lengths")
    ok(6 * rho - 128 * L - 4 * L == 252 * L, "length b3")
    ok(6 - 2 - L * a == F(63, 16) and F(63, 16) >= 3, "size of lambda_b3")
    # determinant
    main = 2 * a2 * L
    other = 1 - 2 * a2 - 2 * (L - 2) * a
    ok(main == F(1, 32), "main product")
    ok(other == F(7, 8) + F(7, 32 * L), "other terms")
    ok(other > F(7, 8) > main, "determinant")
    # (E): lower bound 2 a2, competitor 6 a2 at the same power of varsigma
    ok(2 * a - 2 * a2 == 6 * a2, "(E)")
    # second derivation: weights rho^(-3 a2 j)
    for J in range(1, L + 1):
        for j in range(1, L + 1):
            if j > J:
                ratio = 3 * a2 * (j - J) - 2 * a2
                ok(ratio >= a2, "second derivation, j>J")
            if j < J:  # row i = J-1 >= j
                ratio = 1 - 2 * a2 + 2 * a * (j - J + 1) - 3 * a2 * (J - j) - 2 * a2
                ok(ratio >= 1 - a2 * (11 * L - 15), "second derivation, j<J")
                ok(ratio > 1 - F(11, 64), "second derivation, j<J, 11/64")

# ---------- Section 7, Lemma 7.3 ----------
for d in range(1, 41):
    for s in range(1, 201):
        ok(max(3 * s, s * s + 2 * s + s) <= 6 * s * s, "D1, D2")
        ok(s * 6 * s * s + s + 6 * s * s <= 17 * s ** 3, "G H_i")
        ok(s * s + 2 * s + 17 * (d * d + 1) * s ** 3 <= 20 * (d * d + 1) * s ** 3, "s'")
ok(26 * F(1, 26) ** 2 <= F(1, 26), "26 t0^2 <= t0")

# ---------- Section 7, Proposition 7.1 ----------
for num in range(1, 200):
    c = F(num, 200)
    j = 0
    while 2 ** j * c < 2:
        j += 1
    ok(2 ** j < 4 / c, "2^j < 4/c_n")
    ok(4 ** j * c * c / 16 < 1, "4^j c_n^2/16 < 1")
ok(2 ** 1 * F(1) >= 2 and 2 < 4, "c_n = 1")

# ---------- Section 7, Lemma 7.6 and Theorem 2 ----------
for d in range(1, 9):
    for kap in (F(1), F(1, 2), F(1, 100)):
        for epsp in (F(1, 4), F(1, 40)):
            e3 = epsp / (4 * d + 4)
            ell = ceil((d + 1) / e3)
            ok(ell * e3 >= d + 1, "ell eps_3 >= d+1")
            e0 = kap * e3 / (8 * 4 ** ell)
            ok(3 * e3 < 1, "rho_1 in range")
            for i in (0, 1, ell // 2, ell - 1):
                ai = 2 * 4 ** i * e0
                ai1 = 2 * 4 ** (i + 1) * e0
                ok(2 * e0 + 2 * ai <= 3 * ai and 3 * ai < ai1, "theta^2 against a_i, a_{i+1}")
                ok(3 * ai < 2 * kap * e3, "norms differ")
                ok(4 * ai <= kap * e3 / 4 and kap * e3 < epsp, "final probability")
            ok(e0 + e3 + 4 * d * e3 < (4 * d + 3) * e3 < epsp, "final inclusion")
            # second derivation
            ok(2 ** ell * e0 < 2 * kap * e3 and 2 ** ell * e0 < epsp, "second derivation, probability")
            ok(e0 + (3 * d + 1) * e3 < epsp, "second derivation, inclusion")
            e2 = e0 / 10
            ok(-e2 + F(7, 2) * e2 > 2 * e2 and 7 * e2 < e0 and 2 * e2 < e0, "Theorem 2, e2")

# ---------- Section 8 ----------
for d in range(1, 30):
    for k in (1, 2, 5, 50, 1000):
        for eps5 in (F(1, 2), F(1, 1000)):
            K = ceil(1000 * (d + 3) / eps5)
            N0 = 100 * k * K
            for Kp in (K, 2 * K, 3 * K):
                ok((12 * k + 6) * Kp <= N0 - Kp, "splitting exists")
                ok(6 * Kp <= 9 * N0, "K_1 <= 9 N_0")
                ok(64 * (d + 3) <= Kp * eps5 / 10, "loss r^(-64(d+3))")
            ok(eps5 / 10 + eps5 / 8 < eps5, "non-concentration of X_h")

print("failed:", sorted(set(bad)) if bad else "none")
