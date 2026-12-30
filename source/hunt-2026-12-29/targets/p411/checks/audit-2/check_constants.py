"""Exponents and constants used in Sections 6-8 (exact / high precision)."""
from mpmath import mp, mpf, log, exp, sqrt, power
from fractions import Fraction as F
mp.dps = 40

c3 = F(20, 21) ** 48
print("c3 =", mp.mpf(c3.numerator) / c3.denominator)
c3f = mpf(c3.numerator) / c3.denominator
varpi = F(1, 960)
b = F(95, 100)
sigma = c3 / 30
sigma0 = b / 72
print("sigma =", float(sigma), " sigma0 =", float(sigma0), " sigma<sigma0:", sigma < sigma0)

# Lemma 6.3, end: exponent of b_48
e = F(4, 5) + 48 * varpi + c3 - 1
print("exponent of the count b_48 <= 2 N^e: e =", float(e))
assert e < 0
# rate loss: c3/20 >= varpi
print("c3/20 =", float(c3 / 20), ">= varpi =", float(varpi), c3 / 20 >= varpi)
assert c3 / 20 >= varpi

# (i): L^{0.9} with L <= 2 l^{21/20}: exponent of l
print("0.9*21/20 =", float(F(9, 10) * F(21, 20)))
assert F(9, 10) * F(21, 20) < 1

# Prop 7.2: M~ <= C N^{2 eps1/sigma}, eps1 <= sigma^2/12
print("2*(sigma^2/12)/sigma = sigma/6 =", float(sigma / 6), " c3/25 =", float(c3 / 25), sigma / 6 < c3 / 25)
assert sigma / 6 < c3 / 25
print("1/25+4/5+1/25 =", float(F(1, 25) + F(4, 5) + F(1, 25)))
assert F(1, 25) + F(4, 5) + F(1, 25) < F(9, 10)
print("sigma < c3/25:", sigma < c3 / 25)

# Section 8: sigma*C4 = sigma^2/(4 eps1) >= 3 when eps1 <= sigma^2/12; M0 ~ (log W)^{C4 eps1} = (log W)^{sigma/4}; M~ ~ (log W)^{1/2}
print("sigma^2/(4*(sigma^2/12)) =", (sigma ** 2) / (4 * (sigma ** 2 / 12)))
print("exponent of log W in M~: (sigma/4)*(2/sigma) =", (sigma / 4) * (2 / sigma))

# Lemma 6.1
print("Jensen: 2/log(7/6) =", 2 / log(mpf(7) / 6), "<= 13")
print("int_{-1/8}^{1/8} |s|^{-1/2} ds =", 4 * sqrt(mpf(1) / 8), "<= 2")
print("final exponent 3+26 K <= 30 K for K>=1")

# (5.1)
print("sqrt2*(1+1/4) =", sqrt(mpf(2)) * mpf(5) / 4, "<= 2")

# Lemma 7.1: exponents in (Q5) with delta0=0.01
print("3/4+3*0.01 =", 0.75 + 0.03, "< 0.8")

# epsilon_1 < c3/2, eps1*varpi < varpi_1 = min(eps1/2, varpi)
eps1 = sigma ** 2 / 12
print("eps1 (upper bound sigma^2/12) =", float(eps1), " C6 >= ", float(5 / eps1), " C4 >=", float(sigma / (4 * eps1)))

# zeros of the discriminant: total exponent of N in |Z_N|: N (values of N') * N*(N^4) * N^{-100}
print("|Z_N| exponent: 1+1+4-100 =", 6 - 100)
# (8.3): N^3 W^2 e^{-(log W)^3} <= e^{-(log W)^2}
import math
for N in (2, 10, 100):
    lw = 100 * math.log(N)
    print("N", N, "log lhs", 3 * math.log(N) + 2 * lw - lw ** 3, "log rhs", -lw ** 2)
