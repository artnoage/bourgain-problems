#!/usr/bin/env python3
"""Exact (rational) check of the exponents used in Sections 10 and 13.3 of an earlier version (v0).

Everything is written as 2^{(coefficient) * x + O(1)}, x = m_n (or m_l), with
  m_{n-1} >= 0.999 m_n - 1,   A = 2^{-0.99 m_0 - O(1)},  m_0 <= m_n.
'Upsilon' = 2^{1e-5 x} is the allowance for polynomial factors, (5.2).
"""
from fractions import Fraction as Fr

q = 10**8
M = 10**15
mu = Fr(1, 1000)
g = Fr(1, 10**4)
s = Fr(1, 10)
eps = Fr(1, 10**5)
ups = Fr(1, 10**5)
ok = True


def chk(name, lhs, rhs, note=""):
    """asserts lhs <= rhs (exact), prints the margin"""
    global ok
    good = lhs <= rhs
    ok &= good
    print(f"{'ok ' if good else 'BAD'} {name:62s} margin {float(rhs-lhs):+.3e} {note}")


# ---- (5.3) and its modification
chk("(5.3) <j> <= 2^{1.3 m/M}, original", Fr(121, 100) / (M - q), Fr(13, 10) / M)
chk("(5.3) with s: exponent M-q-0.1", Fr(121, 100) / (M - q - Fr(1, 10)), Fr(13, 10) / M)
chk("(5.3) 2^{1.3 m/M} <= Y^{1/8}", Fr(13, 10) / M, Fr(3, 8 * q))
chk("(5.3) <j>^q <= 2^{2e-7 m}", Fr(13, 10) * q / M, Fr(2, 10**7))

# ---- (13.6)
# lower bound for active modes: s_j >= A^eps <j>^{-1.1}, <j> <= 2^{m_n/M}, A^eps >= 2^{-eps(0.99 m_0+3)}
chk("(13.6)a a_j >= 2^{-0.99002 m_n}, j active",
    Fr(99, 100) + eps * Fr(99, 100) + Fr(11, 10) / M, Fr(99002, 100000))
# upper bound for modes which are not active, <j> <= Y_{n+1}, m_{n+1} <= 1.001 m_n + 1
chk("(13.6)b a_j <= 2^{-0.98999 m_n}, j not active",
    Fr(98999, 100000), Fr(99, 100) - eps * Fr(99, 100) - Fr(1, 10) * 3 * (1 + mu) / q)
chk("(13.6)c a_j <= 2^{-0.98999 m_0}, all j", Fr(98999, 100000), Fr(99, 100) * (1 - eps))
chk("(13.6)a => a_j >= 2*2^{-m_n} (5.6)", Fr(99002, 100000), Fr(1))
chk("(13.6)a => active in close", Fr(99002, 100000), Fr(12, 10) + g)

# ---- (5.5), (5.8) with s : a_i/p_{n',i} <= <i>^{0.3q + q/2 + 0.1 - M} <= <i>^{-M/2}
chk("(5.5),(5.8) with s", Fr(3, 10) * q + Fr(q, 2) + Fr(1, 10) - M, -Fr(M, 2))

# ---- Lemma 5.3 with s : C_L = A^{-2 eps} Y_n^2 2^{2 g m_n}
CL = 2 * eps * Fr(99, 100) + 2 * Fr(3, q) + 2 * g
chk("Lemma 5.3: C_L <= 2^{(2g+3eps) m_n}", CL, 2 * g + 3 * eps)
chk("Lemma 5.3: 2^{-g m}/50 * w'^{-q} >= 2^{-2 g m}", g + Fr(2, 10**7), 2 * g)
chk("Section 6.5: -0.0724 + s(2g+3eps) + Ups <= -0.0723",
    -Fr(724, 10**4) + s * (2 * g + 3 * eps) + ups, -Fr(723, 10**4))
chk("Section 6.5: flow |w|: -0.0723 + Ups <= -0.0722", -Fr(723, 10**4) + ups, -Fr(722, 10**4))

# ---- (13.7)
chk("(13.7) far l: <h>^{-(M-2.1)} <l>^{M+1.1} <= Y^4", -(M - Fr(21, 10)) + M + Fr(11, 10), Fr(4))
chk("(13.7) close l: <h>^{-M+2.1} <= Y^{-M/2}", -M + Fr(21, 10), -Fr(M, 2))
chk("(13.7) Y^{-M/2} <= 2^{-2.4 m}", Fr(24, 10), Fr(3 * M, 2 * q))
chk("6.5 end: A^{-2eps} Y^8 2^{2 g m} eps' <= 2^{-0.7 m}",
    2 * eps * Fr(99, 100) + 8 * Fr(3, q) + 2 * g + ups - Fr(72, 100), -Fr(7, 10))

# ---- Lemma 5.5 (a),(b) with s
al = Fr(494995, 10**6)
xm = Fr(999, 1000)
for name, al0 in (("original", Fr(495, 1000)), ("with s", al)):
    for n, xmm in (("n>=1", xm), ("n=0", Fr(1))):
        four = -4 * al0 * xmm
        six = -6 * al0 * xmm + Fr(120021, 10**5)
        target = -Fr(1765, 1000) if n == "n>=1" else -Fr(1769, 1000)
        chk(f"Lemma 5.5(a,b) {name} {n}: four letters", four + 10 * ups, target)
        chk(f"Lemma 5.5(a,b) {name} {n}: six letters", six + 3 * ups, target, "(allowance 3 Ups)")
chk("u_h^{-1} for close h: 1.2+2g+2e-7 <= 1.20021", Fr(12, 10) + 2 * g + Fr(2, 10**7), Fr(120021, 10**5))
chk("2.97 text 2^{-1.7667x}", -6 * al * xm + Fr(120021, 10**5), -Fr(17667, 10**4))
chk("2.97 text 2^{-1.76976 m_0}", -6 * al + Fr(120021, 10**5), -Fr(176976, 10**5))

# ---- (8.1) with s
# first case: 0.98999 x^- <= (1.2+g+2e-7) x'
chk("(8.1) case 1: 0.495x^- -0.6x' <= 0.6e-4 x",
    (g / 2 + Fr(1, 10**7)) + (Fr(495, 1000) - al), Fr(6, 10**5))
chk("(8.1) case 3", (Fr(495, 1000) - al) + Fr(1, 10**7), Fr(1, 10**4))

# ---- Lemma 8.1 conclusion (does not change)
a = Fr(825, 1000)
chk("8.1: x'=0.825x^-: -2.385x'-4G", -Fr(198, 100) + Fr(15, 1000) * a, -Fr(19676, 10**4))
chk("8.1: x'=0.825x^-: -3.585x'-6G", -Fr(297, 100) + Fr(15, 1000) * a, -Fr(29576, 10**4))
chk("8.1: final 2^{-1.75383x}", -Fr(29576, 10**4) * xm + Fr(120021, 10**5) + Fr(6, 10**4), -Fr(175383, 10**5))
chk("8.1: s-power, <= 2^{-0.1753x} with 5 Ups", -Fr(175383, 10**6) + 5 * ups, -Fr(1753, 10**4))

# ---- Lemma 6.3(a) with s
chk("6.3(a): 1/(M-0.1) <= 1.1/M", 1 / (M - Fr(1, 10)), Fr(11, 10) / M)
chk("6.3(a): K 2^{-m(1-1.1/M)} << chi", Fr(1, 2) / M + Fr(11, 10) / M + ups, mu / 8)

# ---- Section 10
chk("2^{m_n} chi_{n+1} <= 2^{-0.87 Delta_n}", -1 + Fr(1, 8) * (1 + mu), -Fr(87, 100))
chk("2^{m_n} chi_{n+1} <= 2^{-0.874 Delta_n}", -1 + Fr(1, 8) * (1 + mu), -Fr(874, 1000))
chk("e Y_{n+1} <= 2^{0.01 Delta_n}", 3 * (1 + mu) / q, Fr(1, 100) * mu)
chk("0.0027 = 0.1752-0.1725", Fr(27, 10**4), Fr(1752, 10**4) - Fr(1725, 10**4))
chk("sum 2^{-0.0026 m_1} <= A^{0.0015}/2", Fr(15, 10**4) * Fr(99, 100), Fr(26, 10**4) * (1 + mu))
chk("Prop 8.2: 2^{-0.0027 m_0} <= A^{0.002}", Fr(2, 1000) * Fr(99, 100), Fr(27, 10**4))
chk("1-A^{0.0015} >= 1-A^{0.001}", Fr(1, 1000), Fr(15, 10**4))
chk("A^{eps/2}+A^{0.0015} <= A^{1e-6}", Fr(1, 10**6), min(eps / 2, Fr(15, 10**4)))
chk("Lemma 9.6: K 2^{-1.8 m_n} << chi_{n+1}", Fr(1, 2 * M) * (1 + mu) + ups - Fr(18, 10), -(1 - mu / 8) * (1 + mu))

# ---- Section 13.1, 13.2 (exponents of A)
chk("tau_n <= C A^{1/2-eps} <n>^{-0.4} <= A^{1/3}", Fr(1, 3), Fr(1, 2) - eps)
chk("13.1: A^{1/2} A^{-1/10} <= A^{1/3}", Fr(1, 3), Fr(1, 2) - Fr(1, 10))
chk("13.1: exponents of <n>: 1 - (0.1+1.1)/2 >= 0.4", Fr(2, 5), 1 - Fr(12, 20))
chk("13.2: varpi^2 A^{-1/2} <= A^{1/3}", Fr(1, 3), 1 - eps - Fr(1, 2))
chk("13.2: theta_*: varpi^4 <= A^{3/2}", Fr(3, 2), 2 * (1 - eps))
chk("9.5(b) with s: A^{1/3} tau <= A^{2/3}", Fr(2, 3), Fr(1, 3) + Fr(1, 3))
chk("9.5(b): 2^{-0.7 m_0} <= C A^{0.7}", Fr(7, 10) * Fr(99, 100), Fr(7, 10))
chk("9.3: |m| <= C A^{1-eps} -> |omega_*| <= A^{1/4}", Fr(1, 4), 1 - eps)
chk("6.2(b): 2^{-0.047 m_0} <= A^{1/25}/8", Fr(1, 25) * Fr(99, 100), Fr(47, 1000))
print("ALL OK" if ok else "SOMETHING IS WRONG")
