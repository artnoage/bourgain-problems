#!/usr/bin/env python3
"""Exact (rational) check of the inequalities between exponents that are used in
Sections 8 and 9 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md and in the inputs 5.1, 5.6(b), 6.1, 6.4.

All exponents are piecewise linear in (m0, x', x-, x).  An inequality "L >= R" between
such functions on a polyhedral cone is checked on the extreme rays (after adding the
break points of the piecewise linear functions), in units m0 = 1 or x = 1.
Constants (rounding of the numbers m_n, factors C) are allowed where the text has them;
here they are represented by the relations  x- >= x/1.001  (up to -1).
"""
from fractions import Fraction as F

ok_all = True


def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name + ("   " + info if info else ""))


s = F(1, 10)
mu = F(1, 1000)
g = F(1, 10000)
q = 10 ** 8
M = 10 ** 15


def Sstar(x, m0=F(1)):
    return max(F(6, 10) * m0 + F(11, 10) * x, F(14, 10) * x)


def SV(x, m0=F(1)):
    return F(159998, 100000) * x + F(98, 100) * m0


def SE(x, m0=F(1)):
    return 2 * Sstar(x, m0) - F(108, 100) * x


def fl(z):
    return "%.6f" % float(z)


lam = F(1001, 1000)  # m_{n+1}/m_n (up to +1)

# --------------------------------------------------------------- numbers of 5.1
check("sigma_n - sigma_{n+1} = 32 delta_n",
      all(F(1, 2 ** (n + 1)) - F(1, 2 ** (n + 2)) == 32 * F(1, 2 ** (n + 7)) for n in range(50)))
check("chi_{n+1} exponent <= 1.0009 and >= 1.0008",
      F(10008, 10000) <= (1 - mu / 8) * lam <= F(10009, 10000), fl((1 - mu / 8) * lam))
check("Y_n^{1/16} >= 2^{1.1 m/M}", F(3, 16 * q) >= F(11, 10 * M))
check("|j|^q <= 2^{2e-7 m} for close modes", F(11, 10) * q / M <= F(2, 10 ** 7))

# points for piecewise linear functions of x in units of m0
XS = sorted(set([F(1), F(2), F(21, 10), F(2103, 1000)] + [F(k, 100) for k in range(100, 1000, 7)] +
                [F(10 ** k) for k in range(1, 7)]))

# --------------------------------------------------------------- (6.6)
check("(6.6) S_E >= 1.72x, 1.6x+0.24m0, 2.32m0",
      all(SE(x) >= max(F(172, 100) * x, F(16, 10) * x + F(24, 100), F(232, 100)) for x in XS))
check("(6.6) S_* - 1.032 x >= 0.368 x", all(Sstar(x) - F(1032, 1000) * x >= F(368, 1000) * x for x in XS))
check("(6.6) S_V >= S_* + 0.18 x", all(SV(x) >= Sstar(x) + F(18, 100) * x for x in XS))

# --------------------------------------------------------------- (8.1)
# first case: a_j < 2^{-0.99 x-}, a_j >= 2^{-(1.01+g+2e-7)x'}
check("(8.1) case 1: 0.495x- - 0.505x' <= 1e-4 x'",
      (F(101, 100) + g + F(2, 10 ** 7)) / 2 - F(505, 1000) <= g)
check("(8.1) case 2: 0.505(x-x') >= 0.495x- - 0.505x'", F(505, 1000) >= F(495, 1000))

# close-unit exponent
cl = F(101, 100) + 2 * g + F(2, 10 ** 7)
check("exponent of a close unit = 1.0102002", cl == F(10102002, 10 ** 7), str(cl))

# --------------------------------------------------------------- (8.2)
# x = 1 normalisation for the worst case x- = x/1.001


def G(xm, xp):
    return max(F(0), F(495, 1000) * xm - F(505, 1000) * xp)


worst = {}
for nu in (4, 6):
    for nameS, S in (("S_E", SE), ("S_V", SV)):
        best = None
        for x in XS:
            if x < lam:            # n >= 1 : x >= 1.001 m0
                continue
            if nu == 4 and x > F(2103, 1000):
                continue
            xm = x / lam
            # break points of G and S' in x' in [1, x-]
            pts = set([F(1), xm, F(2), F(495, 505) * xm] + [1 + (xm - 1) * F(k, 40) for k in range(41)])
            for xp in pts:
                if not (1 <= xp <= xm):
                    continue
                S1 = S(xp) + (nu - 2) * G(xm, xp)
                S2 = S(xp) + F(101, 100) * xp - cl * x + nu * G(xm, xp)
                val = min(S1, S2) - Sstar(x) - F(5, 100) * x
                r = val / x
                if best is None or r < best[0]:
                    best = (r, x, xp)
        worst[(nu, nameS)] = best
        check("(8.2) nu=%d %s: min(S1,S2) - S_*(x) - 0.05x > 0" % (nu, nameS), best[0] > 0,
              "min of (difference)/x = %s at x=%s m0, x'=%s m0" % (fl(best[0]), fl(best[1]), fl(best[2])))

# the intermediate claims of the text
check("text: 0.98 x- - 1.0102002 x >= -0.0313 x (up to const)", F(98, 100) / lam - cl >= -F(313, 10000),
      fl(F(98, 100) / lam - cl))
check("text: 1.98 x- - 1.0102002 x >= 0.967 x (up to const)", F(198, 100) / lam - cl >= F(967, 1000),
      fl(F(198, 100) / lam - cl))
check("text: nu=4, 1.31m0+0.967x >= S_*+0.05x+0.29m0 on [1,2.103]",
      all(F(131, 100) + F(967, 1000) * x >= Sstar(x) + F(5, 100) * x + F(29, 100)
          for x in (F(1), F(2), F(2103, 1000))))

# --------------------------------------------------------------- 5.6(b), the critical terms P_0
for x in (lam, F(3, 2), F(2), F(21, 10), F(2103, 1000)):
    xm = x / lam
    c1 = F(198, 100) * xm
    c2 = F(198, 100) * xm + F(99, 100) - cl * x
    c3 = F(99, 100) * xm + F(99, 100)
    m = min(c1, c2, c3)
    check("5.6(b) |kappa|=4, x=%s m0: exponent %s >= S_*+0.03x = %s ; threshold for good boxes %s"
          % (fl(x), fl(m), fl(Sstar(x) + F(3, 100) * x), fl(Sstar(x) - F(3, 100) * x)),
          m >= Sstar(x) + F(3, 100) * x)
xs = F(98, 100) / F(463, 1000)
print("     5.6(b) |kappa|=4 would fail for x > %s m0 (the text needs it up to 2.103 m0)" % fl(xs))
check("5.6(b) |kappa|>=6: min(1.98x-, 2.97x- - 1.0102002x) >= 1.95x >= S_*+0.22x",
      min(F(198, 100) / lam, F(297, 100) / lam - cl) >= F(195, 100) and all(F(195, 100) * x >= Sstar(x) + F(22, 100) * x for x in XS))

# --------------------------------------------------------------- lower bound of the divisor at n_2
# A^2 a^{-4} >= 2^{-1.98 m0 - 4*3/q m_n}, needed >= 2^{-1.0008 m_n}
x = F(21, 10)
check("6.5: at m_n = 2.1 m0: 1.99 m0 + 12 m_n/q <= 1.0008 m_n",
      F(199, 100) + F(12, q) * x <= F(10008, 10000) * x)
print("     6.5: this holds for m_n >= %s m0" % fl(F(199, 100) / (F(10008, 10000) - F(12, q))))
check("6.5: own actions negligible: 0.99*2.1*(1-4/M) >= 1.99", F(99, 100) * F(21, 10) * (1 - F(4, M)) >= F(199, 100),
      fl(F(99, 100) * F(21, 10)))

# --------------------------------------------------------------- 8.2, (8.3)
for x in XS:
    D = mu * x
    lhs = SE(x) - F(17, 10) * D - Sstar(x + D) - F(2, 100) * (x + D)
    if lhs < F(29, 100) * x:
        check("(8.3) at x=%s" % fl(x), False)
        break
else:
    check("(8.3): S_E - 1.7D - S_*(x+D) - 0.02(x+D) >= 0.29x", True)
check("5.1: s*1.6 + 0.001 + (absorbed) <= 0.17", s * F(16, 10) + mu <= F(17, 100))

# --------------------------------------------------------------- 8.3
check("prob.: 0.17 - (1 - (1+mu)/8) < -0.70", F(17, 100) - (1 - (1 + mu) / 8) < -F(70, 100),
      fl(F(17, 100) - (1 - (1 + mu) / 8)))
check("psi_n/psi_{n+1} <= 2^{0.142 D}, 0.7-0.142 > 0.5", F(7, 10) - s * (F(14, 10) + F(2, 100)) > F(1, 2))
check("Chebyshev: s*(0.03+0.02) = 0.005", s * F(5, 100) == F(5, 1000))
check("A^0.004 >= 2^{-0.00396 m0 - ..}, 0.005 > 0.00396", F(5, 1000) > F(4, 1000) * F(99, 100))

# --------------------------------------------------------------- Section 9
check("(9.1): 0.59 > 0.55*0.99", F(59, 100) > F(55, 100) * F(99, 100))
import math
nn = math.log(2) / math.log(1.001)
check("(9.1): number of n with m_n < 2 m0 is <= 1000", nn < 1000, "%.1f" % nn)
check("(9.2): 0.6 m0 + 0.068x - 0.008x >= 0.66 m0", F(68, 1000) - F(8, 1000) == F(6, 100))
check("(9.2): 0.36 - 2g - 1e-6 > 0.3", F(36, 100) - 2 * g - F(1, 10 ** 6) > F(3, 10))
check("(9.2): 0.65 - 2(2g+1e-6) > 0.6", F(65, 100) - 2 * (2 * g + F(1, 10 ** 6)) > F(6, 10))
check("9.3: 1.01+0.3 = 1.31 > 1.3", F(101, 100) + F(3, 10) > F(13, 10))
check("9.3: 1.59998 - 2g - 3/q > 1.3", F(159998, 100000) - 2 * g - F(3, q) > F(13, 10))
check("9.3: S_*-0.03x >= 1.37x", all(Sstar(x) - F(3, 100) * x >= F(137, 100) * x for x in XS))
check("9.6: (1-mu/8)(1+mu) + 1/M < 1.3", (1 - mu / 8) * lam + F(1, M) < F(13, 10))
check("6.13: 1.0009 + 0.03 < 1.032", F(10009, 10000) + F(3, 100) < F(1032, 1000))
check("E_n: 2S_* - 1.062x -> 2S_* - 1.08x", F(1032, 1000) + F(3, 100) < F(108, 100))

print("\nALL OK" if ok_all else "\nSOMETHING FAILED")
