"""Exact (rational) check of every inequality between exponents in Sections 4 and 5
of NOTE-EVEN-DIMENSIONS.md.  All inequalities are homogeneous in eta (or hold a fortiori
for eta <= 1), so they are checked with eta = 1 unless a term does not carry eta; then both
ends eta -> 0 and eta = 1 are covered by the form in which the inequality is written."""
from fractions import Fraction as F

c2, c3, c4, c5, a1 = F(1, 20000), F(1, 50), F(1, 25), F(1, 72), F(1, 800)   # c2 = eta/20000
ok = True


def chk(name, cond, val=""):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name, val)


# Section 4 (coefficients of eta on both sides, or eta-free < eta-free)
chk("4.2(a)  delta/4 >= 1/4 > c2", F(1, 4) > c2)
chk("4.2(a)  rho^4/rho^(1/2) = rho^(7/2) and rho/rho^(1/2) = rho^(1/2)", 4 - F(1, 2) == F(7, 2))
chk("(4.4)   1/2 > 1/3", F(1, 2) > F(1, 3))
chk("L5(i)   (c4-c3)/8 = 1/400", (c4 - c3) / 8 == F(1, 400))
chk("L5(i)   6c2 < 1/400", 6 * c2 < F(1, 400), (6 * c2, F(1, 400)))
chk("L5(ii)  c5*delta >= c5 > 2c2", c5 > 2 * c2)
chk("L5 C1   1/3-1/9 = 2/9 > 1/6", F(1, 3) - F(1, 9) == F(2, 9) and F(2, 9) > F(1, 6))
chk("L5 C1   1/6-c5 = 11/72, /8 = 11/576 > 2c2", F(1, 6) - c5 == F(11, 72) and F(11, 576) > 2 * c2)
chk("L5 C2   1/9-c5 = 7/72 > c4 > c3", F(1, 9) - c5 == F(7, 72) and F(7, 72) > c4 > c3)
chk("L5 C2   2c2 < 3c2 (rich)", 2 * c2 < 3 * c2)
chk("L6      c2+6c2 = 7c2", c2 + 6 * c2 == 7 * c2)
chk("L6      c3-2a1 = 7/400 > 1/100", c3 - 2 * a1 == F(7, 400) and F(7, 400) > F(1, 100))
chk("L6      7c2 < (7/400-1/100)/8", 7 * c2 < (F(7, 400) - F(1, 100)) / 8, (7 * c2, (F(7, 400) - F(1, 100)) / 8))
chk("L6      1/100-2a1 = 3/400 < 7/400, c3, 1/2", F(1, 100) - 2 * a1 == F(3, 400) and F(3, 400) < min(F(7, 400), c3, F(1, 2)))
chk("L7      4c2 < (c3-1/100)/8", 4 * c2 < (c3 - F(1, 100)) / 8, (4 * c2, (c3 - F(1, 100)) / 8))
chk("L7      4-2 = 2 >= c3", 2 >= c3)
chk("(4.5)   1/3 > c3", F(1, 3) > c3)

# Section 5: exponents of T
for k in range(1, 2001):
    t = F(1) / (6 * k + F(3, 4))                      # tau = T^-t
    s, M = F(2, 3), t / 4                             # s = T^-s, M = T^M
    ok &= (1 - s - 2 * k * t == M)                    # T s tau^{2k} = M
    ok &= (s == (4 * k + F(1, 2)) * t)                # s = tau^{4k+1/2}
    rho = M / 16                                      # rho = T^-rho
    ok &= (t == 64 * rho)                             # tau = rho^64
    ok &= (s + 2 * k * t == (384 * k + 32) * rho)     # r = rho^{384k+32}
    ok &= (F(1, 2) >= M / 2 and s >= M * F(7, 24) and s >= M / 2)   # T^-1/2, s <= M^-1/2
    ok &= (t == 4 * M)                                # tau = M^-4
chk("5.1     scales, k = 1..2000", ok)

om = c2 / 1000                                        # omega <= c2/1000 (coefficient of eta)
chk("(5.2)   c2/32 - 4 omega > c2/64", c2 / 32 - 4 * om > c2 / 64)
chk("(5.6)   1/3-7/24 = 1/24, /8 = 1/192 > 4 omega", F(1, 3) - F(7, 24) == F(1, 24) and F(1, 192) > 4 * om)
chk("(5.8)   1/2 > 1/3 > 7/24 > 1/4 = 4/16", F(1, 2) > F(1, 3) > F(7, 24) > F(1, 4) == F(4, 16))
chk("5.4     1/13 > 1/16", F(1, 13) > F(1, 16))
chk("(5.5)   c2/16 - 5 omega > c2/32", c2 / 16 - 5 * om > c2 / 32)
for k in range(1, 2001):
    eg = om / (k + 2)
    ok &= ((k + 1) * eg <= om and om + eg < 2 * om)
chk("5.4     (k+1) eps_g <= omega, omega+eps_g < 2 omega", ok)

print("\nALL OK" if ok else "\nPROBLEM")
