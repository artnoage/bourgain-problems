"""Exact (rational) check of every exponent in Sections 7-11. Exponents are in units of D (e^{x D}).
Additive absolute constants (44, 50, log C) are absorbed since D >= N^{1/10} is large; each strict margin is printed."""
from fractions import Fraction as F
import math
ok = True


def chk(name, lhs, rhs):
    """assert lhs <= rhs, print margin"""
    global ok
    good = lhs <= rhs
    ok &= good
    print(("ok  " if good else "BAD ") + "%-78s %10s <= %-10s margin %s" % (name, lhs, rhs, rhs - lhs))


b, s = 1000, 22020
print("--- Section 7")
chk("t < -D/10 => some sin < e^{-D/440}; prob e^{-(10/11)/440} vs e^{-1/500}", F(1, 500), F(10, 11) * F(1, 440))
chk("(7.1) prob exponent (10/11)/20 = 1/22", F(1, 22), F(10, 11) * F(1, 20))
chk("low |eta|: 1/2 - 1.4 <= -1/500", F(1, 2) - F(7, 5), F(-1, 500))
j = 8
chk("high |eta|: 12j - 14(j-1), j=8, claimed <= -1", F(12 * j - 14 * (j - 1)), F(-1))
chk("middle: Hoelder part of the norm 12 - 26/2 <= 0", F(12) - F(26, 2), F(0))
chk("middle: 70*14 <= b/D", F(70 * 14), F(b))
chk("middle: 11 * 2/11 = 2 powers of |eta|, integral from e^{D/2}: -1/2 <= -1/500", F(1, 2) * (1 - F(22, 11)), F(-1, 500))
print("--- Section 6 (powers of |eta|; e^b >= |eta|^70)")
chk("e^{-9b/22}|eta|^26 <= |eta|^{1/2}", 26 - F(9, 22) * 70, F(1, 2))
chk("|eta|^{-26} (|eta|^{1/2}) <= |eta|^{-25}", F(1, 2) - 26, F(-25))
chk("variation of F(Bz) on I: 26 - 35 + 1/2 <= -1", 26 - F(70, 2) + F(1, 2), F(-1))
chk("1/(|eta| delta) = |eta|^{-1/2} <= |eta|^{-5/11}", F(-1, 2), F(-5, 11))
chk("t*L2 bound 1/11 - 5/11 <= -4/11", F(1, 11) - F(5, 11), F(-4, 11))
chk("nu_2 part: -10/11 <= -4/11", F(-10, 11), F(-4, 11))
print("--- Section 8")
chk("|v_B|: 22b - s <= -20", F(22 * b - s), F(-20))
lo, hi = s + F(9, 2) - 22 * b, s + F(11, 2) - 22 * b
print("     N - u(G0) - 22b in [%s, %s] D" % (lo, hi))
chk("(8.2) lower: 24 <= 24.5", F(24), lo)
chk("(8.2) upper: 25.5 + 1/10 + 2/5 <= 27", hi + F(1, 10) + F(2, 5), F(27))
chk("linearisation error 27 - 40 <= -1", F(27 - 40), F(-1))
chk("smoothing error 27 - 28 <= -1", F(27 - 28), F(-1))
chk("low: 23 + (-24-10) <= -11", F(23 - 34), F(-11))
chk("low: 20 - 24 - 10 <= -11", F(20 - 34), F(-11))
chk("low, summed over J: -11 + 20/2 <= -1", F(-11 + 10), F(-1))
chk("high: -20 + 28 - 11*(29-28) <= -3", F(-20 + 28 - 11), F(-3))
chk("middle prefactor: -10 + 20/2 <= 0", F(-10 + 10), F(0))
chk("Q lower: 1 <= 23 - 1 - 20", F(1), F(23 - 1 - 20))
chk("Q upper: 29 - 20 <= 12", F(29 - 20), F(12))
chk("nu regular at scale 28D <= M (1000 D <= M)", F(28), F(1000))
chk("u(G0) > 0: s + 5.5 <= 30000", s + F(11, 2), F(30000))
print("--- Section 9")
chk("30000 D <= 2 s", F(30000, 22020), F(2))
chk("1000 D <= N/2 with s <= N/20 (units N)", F(1000, 22020) * F(1, 20), F(1, 2))
chk("s_{I_n} <= 2.1 Gamma n^3 <= N/20", F(21, 10) / 50, F(1, 20))
chk("beta_0 * 2 <= 2.1", 2 * (1 + F(1, 22020)), F(21, 10))
chk("|N-u(PV0)-s-5D| : 0.1 + 0.001 <= 0.5", F(101, 1000), F(1, 2))
print("     I_{k+1} below s^(k): e^{-1}(1+5.1/22020) = %.4f < 1" % (math.exp(-1) * (1 + 5.1 / 22020)))
print("--- Section 10 (numerical constants)")
chk("pi^2/2 <= 5 (upper bound 9.8697/2)", F(98697, 20000), F(5))
chk("pi^2 (3 pi/2)^2 = 9 pi^4/4 <= 220", F(9, 4) * F(974092, 10000), F(220))
chk("6*16*20 <= 2000", F(6 * 16 * 20), F(2000))
print("--- Section 4/11: exponents of 1/lambda")
C0 = 2410
C2 = 3 * C0 + 1
print("     C_2 = 3 C_0 + 1 =", C2, "; ||f||_2 <= C lambda^{-C_2/2}, C_2/2 =", C2 / 2, "; Lipschitz constant <= C lambda^{-C_2}")
print("ALL OK" if ok else "SOMETHING FAILS")
