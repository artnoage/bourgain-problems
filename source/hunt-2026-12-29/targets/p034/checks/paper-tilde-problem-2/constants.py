"""All numerical inequalities of Sections 4-8 and Appendices A-C, with interval arithmetic (mpmath.iv, 60 digits)."""
from fractions import Fraction as Q

from mpmath import iv

iv.dps = 60
e, pi, log, exp, sqrt = iv.e, iv.pi, iv.log, iv.exp, iv.sqrt
one = iv.mpf(1)
cs = exp(-2) / (3 * sqrt(2))


def ok(name, cond, val=None):
    assert cond is True, name
    print("ok  %-78s %s" % (name, "" if val is None else iv.nstr(val, 8)))


ok("Section 5: 3 sqrt2 c_* = e^-2 < 1/2", bool(3 * sqrt(2) * cs < one / 2), 3 * sqrt(2) * cs)
ok("(5.6): 6 beta eta / c_* = 12 sqrt2/18 = 2 sqrt2/3 < 1", bool(12 * sqrt(2) / 18 < 1), 12 * sqrt(2) / 18)
ok("Step 3: 4 - log 4 > 2", bool(4 - log(4) > 2), 4 - log(4))
ok("Lemma 4.1 (b): (1/16)/2 = 1/32 and (1/32)/(1/2) = 1/16", Q(1, 16) / 2 == Q(1, 32) and Q(1, 32) * 2 == Q(1, 16))
ok("Lemma 4.1 (d): lambda delta - 2 lambda^2 = delta^2/8 for lambda = delta/4", Q(1, 4) - 2 * Q(1, 16) == Q(1, 8))
ok("(6.1): log 2 <= 1", bool(log(2) < 1))
ok("Lemma 6.1: theta/2 - theta^2 = 1/16 for theta = 1/4", Q(1, 8) - Q(1, 16) == Q(1, 16))
ok("(6.2): (1/2)/(2*32^2) = 1/4096", Q(1, 2) / (2 * 32 ** 2) == Q(1, 4096))
ok("Prop 8.1: n/64 deviation: (1/64)^2/2 = 2^-13, 2^16/2^13 = 8", Q(1, 64) ** 2 / 2 == Q(1, 2 ** 13) and 2 ** 16 // 2 ** 13 == 8)
ok("Prop 8.1: 2 e^-8 < 1 (union over 2^m cosets)", bool(2 * exp(-8) < 1), 2 * exp(-8))
ok("Prop 8.1: c_*^2 = e^-4/18 < 1/900 < 1/576", bool(cs ** 2 < one / 900) and Q(1, 900) < Q(1, 576), cs ** 2)
ok("Prop 8.1: (1/2 - 1/4)/(1 - 1/4) = 1/3, 1/(9*64) = 1/576", (Q(1, 2) - Q(1, 4)) / Q(3, 4) == Q(1, 3) and 9 * 64 == 576)
ok("Prop 8.1: N^2/32 <= N + N^2/64 iff N <= 64", all((Q(N * N, 32) <= N + Q(N * N, 64)) == (N <= 64) for N in range(1, 500)))
ok("Prop 8.1: 2 log 2 > 1/2 (constant C_delta/2 for large m)", bool(2 * log(2) > one / 2), 2 * log(2))
ok("Lemma A.1: 2N/s0 = 32, s0^2/(4N) = N/1024 for s0 = N/16", Q(2) / Q(1, 16) == 32 and Q(1, 256) / 4 == Q(1, 1024))
ok("Lemma A.1: N/4 - N/16 - 32 >= N/8 iff N >= 512", all((Q(3 * N, 16) - 32 >= Q(N, 8)) == (N >= 512) for N in range(1, 3000)))
ok("App. A: 2 pi/700 <= 1/100", bool(2 * pi / 700 < one / 100), 2 * pi / 700)
ok("App. A: log 700 <= 7 and log 2 <= 1", bool(log(700) < 7), log(700))
r = 5000
val = Q(7, r - 1) + Q(r, (r - 1) ** 2)
ok("App. A: 7/(r-1) + r/(r-1)^2 <= 1/512", val <= Q(1, 512), iv.mpf(val.numerator) / val.denominator)
ok("App. A: 1/8 - 2/100 >= 1/10", Q(1, 8) - Q(2, 100) >= Q(1, 10))
ok("App. B: rho^4/2 - rho^4/4 = rho^4/4", Q(1, 2) - Q(1, 4) == Q(1, 4))
R = 1000
s2 = 2 * log(4 * e) / (R - 1) + 4 * R * log(R) / iv.mpf(R - 1) ** 2
ok("Lemma C.1: 2 sigma < 0.033", bool(s2 < iv.mpf(33) / 1000), s2)
ok("Lemma C.1: 0.033 < log(2)/20", bool(iv.mpf(33) / 1000 < log(2) / 20), log(2) / 20)
ok("Lemma C.1: x log(4e/x^2) increasing on (0,1]: log 4 - 1 > 0", bool(log(4) - 1 > 0), log(4) - 1)
ok("Lemma C.1: 2 * 2^-15 < 1/4, 75/300 = 1/4", Q(2, 2 ** 15) < Q(1, 4) and Q(75, 300) == Q(1, 4))
ok("(C.2): 600*2 + 1001*20 = 21220", 600 * 2 + 1001 * 20 == 21220)
ok("App. C: alpha^2/8 - alpha^2/16 = alpha^2/16", Q(1, 8) - Q(1, 16) == Q(1, 16))
print("C_5 = 2048 + 10(1 + r) =", 2048 + 10 * (1 + r))
