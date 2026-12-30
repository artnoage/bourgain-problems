"""Interval checks (arb) of the elementary constants in Sections 1 and 2."""
from flint import arb, ctx
from mpmath import mp, nsum, inf, tanh, pi, mpf
ctx.prec = 120
mp.dps = 30
print("sum formula (tau=1,2.5,17): ", [nsum(lambda n: 1/((2*n-1)**2+mpf(t)**2), [1, inf]) - pi/(4*mpf(t))*tanh(pi*mpf(t)/2) for t in (1, 2.5, 17)])
P = arb.pi()
print("(2+pi)*2 <= 11:", (2+P)*2 <= 11, " (2+pi)/2 <= 3:", (2+P)/2 <= 3, " 3*2 <= 6: True")
# exponents of 2.5 (coefficients of beta L): s<=1/2, alpha<=1
from fractions import Fraction as F
s, a = F(1, 2), F(1)
assert 1 - s/12 == F(23, 24)
assert F(23, 24) - F(1, 4) == F(17, 24)
assert F(1, 4)/4 == F(1, 16) and F(1, 4)/2 == F(1, 8) and F(1, 8) > F(1, 12)
assert a/16 <= F(17, 24) and a/16 <= F(23, 24)
# (2.8): delta_L^{1/2} -> alpha beta L/32, L >= d/2 - 1 -> alpha beta d/64 > alpha beta d/70, beta/24 > beta/70
assert F(1, 64) > F(1, 70) and F(1, 24) > F(1, 70)
# derivation (A)
kap, tau = F(1, 4), F(1, 12)
assert (kap - tau)/2 == F(1, 12)                      # kappa' = 2 e^{-beta L/12}
assert 2*kap + tau == F(7, 12)                        # kappa_1
assert F(23, 24) - F(7, 12) == F(3, 8) and F(3, 8) > F(1, 12)
print("exponents of 2.5, 2.6 and of derivation (A): ok")
