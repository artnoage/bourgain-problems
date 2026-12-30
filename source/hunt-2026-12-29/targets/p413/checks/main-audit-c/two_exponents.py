"""Exponent bookkeeping (exact rationals) for the second proof of (P)_M, Case 2, without the division by z^d.
(Delta),(S) with exponent zeta1 = 0.3, (P) with zeta = 0.4; everything else as in (13.4)."""
from fractions import Fraction as Q
z1, z, zp, beta = Q(3, 10), Q(2, 5), Q(13, 20), Q(3, 5)
eta, s0 = Q(1, 1000), Q(4, 1000)
K = 2*s0                    # K = M^{2 sigma0}
d = 6*eta                   # d <= m^6
half = Q(1, 2)              # Mtilde = M^{1/2}
chk = {
 "A: Cartan loss for R(t,0): K+2d+zeta/2 < zeta1": K+2*d+z*half < z1,
 "A: good points, (T2) gives e^{-2 Mt^zeta}; 10m <= Mt^zeta": eta < z*half,
 "A: (T1) at Mt with zeta1 is not weaker than used: zeta1 <= zeta": z1 <= z,
 "A: total measure: m < K, sigma0 < K": eta < K and s0 < K,
 "A: e^{10md} below the Cartan range: eta+d < 2d+zeta/2": eta+d < 2*d+z*half,
 "A: C^{d^2} harmless: 2d < zeta1": 2*d < z1,
 "B: z <= e^{-3M^zeta1}: z/delta <= e^{-2.5 M^zeta1} < delta": 3-half > half,
 "B: error 2e^{-M^zeta'} small against z*delta >= e^{-M^beta}...: beta, zeta1 < zeta'": beta < zp and z1 < zp,
 "B: conclusion z e^{-M^zeta1/2}/2 >= o e^{-M^zeta}: zeta1 < zeta": z1 < z,
 "C: Cartan loss for Q: K+d+zeta1 < zeta": K+d+z1 < z,
 "C: Cartan loss for Q, second term: K+2d+zeta/2 < zeta": K+2*d+z*half < z,
 "C: e^{-M^zeta/3} >> e^{-M^zeta'}": z < zp,
 "one exponent only: C needs log(1/z) below M^x, x = zeta-K-d = 0.386 < zeta": z-K-d == Q(386, 1000) and z-K-d < z,
 "Case 1 unchanged: K+2d+beta/2 < zeta": K+2*d+beta*half < z,
}
for k, v in chk.items():
    print("ok  " if v else "FAIL", k)
print("largest exponents: A", float(K+2*d+z*half), " C", float(max(K+d+z1, K+2*d+z*half)))
