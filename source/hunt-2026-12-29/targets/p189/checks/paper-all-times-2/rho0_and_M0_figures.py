"""Exact check of the figures for M_0 and rho_0 (finding 1).

Rules used, all taken from the paper:
  Section 4.1:  M_0 = max(4 K_0/beta, 200 d), rho_0 = beta/(ell_* C_0), C_0 = (40/gamma_0)(3 n_* + 24 + 2d)
  Section 4.1/10.5: C' beta <= kappa/1000 for every C' which occurs; C' = 1 occurs in (R3)
  Lemmas 5, 6: every bracket maps ranges (ell, ell') to 10 (ell + ell')
  Lemma 7: T_2 contains ad_{F_B}^{K_1+1} P^<=  ;  Lemma 13: T'' contains ad_F^{K_2+1} P_*
  Section 10.5: ell_* is the maximum of all ell which occur
"""
from fractions import Fraction as Fr
from math import log10

kappa, nstar = Fr(1, 32), Fr(11, 8)

def ceil(x):
    return -((-x.numerator) // x.denominator)

for d, K0 in ((1, 4608), (2, 56 * 2 + 41), (3, 56 * 3 + 41)):
    K1 = ceil(10 * (3 * nstar + 23 + 2 * d))
    K2 = ceil(5 * (3 * nstar + 23 + 2 * d) / kappa) - 1
    assert Fr(K1, 10) >= 3 * nstar + 23 + 2 * d > Fr(K1 - 1, 10)
    assert Fr(K2 + 1, 5) * kappa >= 3 * nstar + 23 + 2 * d > Fr(K2, 5) * kappa
    beta = kappa / 1000                       # C' = 1 only: the most optimistic value
    M0 = max(4 * K0 / beta, Fr(200 * d))
    g0C0 = 40 * (3 * nstar + 24 + 2 * d)      # gamma_0 * C_0
    rho_simple = beta / g0C0                  # rho_0/gamma_0 with ell_* = 1
    # range after K_1+1 brackets with F_B in P_{4,1}, starting with P^<= in P_{4,1}
    ell = 1
    for _ in range(K1 + 1):
        ell = 10 * (ell + 1)
    ell0 = ell
    # range after K_2+1 brackets with F, starting with P_* (both ranges >= ell0 >= 1; lower bound: use 1)
    ell = 1
    for _ in range(K2 + 1):
        ell = 10 * (ell + 1)
    lstar = ell
    dig0, digs = len(str(ell0)) - 1 if ell0 < 10**4000 else None, None
    import sys
    sys.set_int_max_str_digits(20000)
    digs = len(str(lstar)) - 1
    print(f"d={d}: K_0={K0} K_1={K1} K_2={K2} gamma_0*C_0={g0C0}")
    print(f"   beta <= {beta},  M_0 >= {M0} = {float(M0):.3e};  printed figure 400 K_0 = {400*K0}")
    print(f"   rho_0/gamma_0 <= {float(rho_simple):.2e} (with ell_*=1); ell_0 >= 10^{dig0}; ell_* >= 10^{digs}; so rho_0/gamma_0 < 10^-{digs}")
    assert M0 >= 128000 * K0 and rho_simple < Fr(1, 10**7)
print("ALL OK")
