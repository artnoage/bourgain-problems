"""Constants in the second derivations of PAPER-4-AUDIT-1.md, exact arithmetic. Illustration, not a proof."""
from fractions import Fraction as F
import math, random

c1 = F(1, 160**4); c2 = c1 / 10**4; cstar = c1 * c2**2 / 10**9
assert cstar == c1**3 / 10**17

# I. Lemma 2.4(b): window T; I >= min(mu^2/(6000 C T), 0.0006 w T mu^4), 0 < T <= L1 = w^(-1/2)
assert F(6000) * F(6, 10**4) == F(36, 10)
for _ in range(200000):
    C = 10 ** random.uniform(0, 6); mu = 10 ** random.uniform(-6, math.log10(0.25)); w = 10 ** random.uniform(-30, -16)
    L1 = w ** -0.5; T = min(L1, L1 / (math.sqrt(3.6 * C) * mu))
    val = min(mu**2 / (6000 * C * T), 0.0006 * w * T * mu**4)
    assert val >= 0.0006 * C**-0.5 * w**0.5 * mu**4 * (1 - 1e-12)
assert F(6, 10**4) / 16 > c1                       # mu >= r/(2K); 3.75e-5 against 160^-4
for K in range(3, 2000):                           # pigeonhole: r(1-1/(2K))/(K-1) >= r/K
    assert (1 - F(1, 2 * K)) / (K - 1) >= F(1, K)

# II. Step 1 of 2.6 with a(xi) = |e|^2/r_e^2 + |y|^2: c = c1 Kc^-4/100, G = 25 K Lambda, s = 1e-4 c/(4 G), lambda < c s^2
for K in (3, 10, 10**3, 10**6):
    for CC in (1, 4, 10**3, 10**6):                # CC = C^(1/2)
        Kc = CC * K
        assert F(1, 160 * CC**2) >= c1 / (4 * F(Kc)**4)           # case t <= x of the barrier
        for La in (1, 7, 10**8):
            c = c1 / (100 * F(Kc)**4); G = 25 * K * La; s = F(1, 10**4) * c / (4 * G)
            assert s < F(1, 100) and s**2 <= F(1, 2 * 10**4)
            assert c * s**2 == c1**3 / (F(10)**18 * F(Kc)**12 * K**2 * La**2)
            for n in (1, 2, 5, 10**6):
                assert c * (F(1, 10**4) + (n - 1) * s**2) - 2 * G * s >= n * c * s**2
ratio = (c1**3 / 10**18 / F(21, 100)) / cstar
print("II: constant of my condition / c_* =", float(ratio), " (mine: Kc^-12 K^-3, paper: Kc^-15)")

# III. parameter count of Proposition 3.3, x = (A+1) beta log(1/rho): exponents of e^x
u, w, La = -3, -5, 10
assert -3 - u == 0 and 3 <= La + u and -5 - w == 0 and 5 == La + w
four_m = 2 * (2 * La - F(w, 2))
assert four_m == 45 and F(w - u, 4) == F(-1, 2)
print("III: 4^m = q l^40 eps^-1 exp(45 x) up to a constant; exponents of 1/rho:",
      {name: 45 * (A + 1) * b for name, A, b in (("KdV (times beta)", 1, 1), ("NLS", 3, 8), ("BO", 1, 8))})
print("ok")
