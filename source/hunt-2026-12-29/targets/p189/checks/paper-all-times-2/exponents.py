#!/usr/bin/env python3
"""Exact table of all exponents (powers of a_j) in Sections 4-8 of the paper, with margins.

All numbers are fractions.Fraction.  Convention: a quantity of size a^x is the smaller the larger x is.
`need(name, lhs, rhs)`: the text needs  a^lhs <= a^rhs (up to factors a^{-C'beta}), i.e. lhs >= rhs;
the margin is lhs - rhs and must be > kappa/500 if a loss 'prec' has to be absorbed (strict=True).
"""
from fractions import Fraction as F

k = F(1, 32)          # kappa
n = F(11, 8)          # n_*
s = F(1, 10)
nu, tau, I, Ih = n - 3*k, n - 2*k, n - k, 1 + k
wbox = 1 + k          # edge of the boxes of potentials
xi_low = 1 + k        # lower bound of the actions
t_j = 1 + 2*k         # length used in the exclusion (3)
loss = k/500          # (4.5): all losses  C' beta <= kappa/1000
beta = F(1, 100)      # worst value of beta

print("nu, tau, I, hat I =", nu, tau, I, Ih, "=", [x*32 for x in (nu, tau, I, Ih)], "/32")
rows = []


def need(name, lhs, rhs, strict=True, where=""):
    m = lhs - rhs
    ok = (m > loss) if strict else (m >= 0)
    rows.append((m, ok, name, where, strict))


# ---------- (4.1), (4.2)
assert 2*I == nu + I + 2*k and 2*n == nu + I + 4*k and 2*n == F(11, 4)
need("tau_j <= 2^{-m0} ~ A^{kappa/10}", tau, k/10, where="(4.1)")
need("size of T_1: a^3 <= a^{2n_*}", F(3), 2*n, where="after (4.2), Lemma 12")
# ---------- numbers of 4.1
M0_over_d = 200
need("sum a^x converges for x >= 1/128: M0 x > d", F(M0_over_d, 128), F(1), where="4.1", strict=False)
# rho_0 <= 1e-5 gamma_0 :  beta/(l_* C_0) with C_0 = 40/gamma_0 (3n+24+2d), d>=1, l_*>=1
rho_over_gamma = F(1, 100)/(40*(3*n + 24 + 2))
need("rho_0 <= 1e-5 gamma_0", F(1, 10**5), rho_over_gamma, where="4.1", strict=False)
need("(4.4): 100 rho_0 < gamma_0/100", F(1, 100), 100*rho_over_gamma, where="(4.4)", strict=False)
# ---------- 6.1-6.3
need("xi stays >= a^{1+kappa}/2 in the box B: tau/|G| << a^{1+kappa}", tau, xi_low, where="(6.5)")
need("  the same with the explicit a^{-beta}, beta = 1/100", tau - beta, xi_low, where="(6.5)")
need("X_i coefficient: tau/(G xi) <= 2 a^{1/4}", tau - beta - xi_low, F(1, 4), where="Lemma 9(b), 11(a)", strict=False)
# ---------- Lemma 9
need("|xi'-J| ~ a^2", F(4, 2), F(2), strict=False, where="Lemma 9")
need("dr/dv: a^{n/2-1-kappa} for n>=4 -> a^{1-kappa}, must be small", F(4, 2) - 1 - k, F(0), where="Lemma 9(a), Lemma 10(3)")
need("r - r(0) <= tau a^{1-kappa} << tau", tau + 1 - k, tau, where="Lemma 9(b)")
# ---------- Lemma 10
need("(1): sum_j a_j^kappa -> A^{kappa/2}", k, k/2, where="Lemma 10(1)")
need("(1): sum needs exponent >= 1/128", k - loss, F(1, 128), strict=False, where="Lemma 10(1)")
need("(2): |q~-q| <= a^{1/2}", tau - (1 + k)/2, F(1, 2), where="Lemma 10(2)")
need("(2): change of |q|^2 <= eps_x = tau a^{-kappa}", tau - k/2, tau - k, where="Lemma 10(2)")
need("(2): change of h <= eps_x = tau a^{-kappa}", tau, tau - k, where="Lemma 10(2)")
need("(2): probability a^{1/4}", tau - k - wbox, F(1, 4), strict=False, where="Lemma 10(2)")
need("(3): xi~ >= a^{1+kappa}/2: t_j << a^{1+kappa}", t_j, xi_low, where="Lemma 10(3)")
need("(3): h stays in U^+: t_j <= a^{1+3kappa/2}", t_j, 1 + 3*k/2, where="Lemma 10(3)")
need("(3): |q|^2 stays in U^+: a^{1+3k/2} <= a^{1+kappa}", F(1, 2) + (t_j - (1 + k)/2), 1 + k, where="Lemma 10(3)")
need("(3): volume of U^+: sum a^{kappa/2}, exponent >= 1/128", k/2, F(1, 128), strict=False, where="Lemma 10(3)")
need("(3): probability nu/t_j = a^{7/32} -> used a^{1/8}", nu - t_j, F(1, 8), where="Lemma 10(3)")
assert nu - t_j == F(7, 32)
# ---------- Section 7
need("hat I e^2/xi <= 2^{-15}e^2 (same exponent, constant only)", Ih, xi_low, strict=False, where="Lemma 11(a)")
need("2.1 n_*(1+beta) <= 3 n_* (weight W)", 3*n, F(21, 10)*n*(1 + beta), strict=False, where="(7.4), Lemma 11(b)")
need("F_B: a^2/hat I small", F(2) - Ih, F(0), where="(7.6)")
need("Psi: (xi'-xi)/hat I", F(2) - Ih, F(5, 16), where="(7.10)")
need("Psi: I/hat I = a^{5/16}", I - Ih, F(5, 16), strict=False, where="(7.10)")
assert I - Ih == n - 1 - 2*k == F(5, 16)
need("P_*, quadratic part: I^2 <= nu I a^{2kappa}", 2*I, nu + I + 2*k, strict=False, where="Lemma 12")
need("P_*, T_1 part: a^3 <= nu I a^{2 kappa}", F(3), nu + I + 2*k, where="Lemma 12")
# K_1 for d=1,2,3
import math
for d in (1, 2, 3, 4):
    K1 = math.ceil(10*(3*n + 23 + 2*d))
    K2 = math.ceil(5*(3*n + 23 + 2*d)/k) - 1
    assert F(K1, 10) >= 3*n + 23 + 2*d > F(K1 - 1, 10)
    assert F(1, 5)*(K2 + 1)*k >= 3*n + 23 + 2*d > F(1, 5)*K2*k
    need(f"T_2 (d={d}): s(K_1+2)-3n_* >= 23+2d", s*(K1 + 2) - 3*n, F(23 + 2*d), where="Lemma 11(b)")
    need(f"y^1 (d={d}): K_1+2-I >= 3", F(K1 + 2) - I, F(3), where="(7.11)")
    need(f"T',T'' (d={d}): s(nu+I)+2s(K_2+1)kappa-3n_* >= 23+2d", s*(nu + I) + 2*s*(K2 + 1)*k - 3*n, F(23 + 2*d), where="(8.5)")
    need(f"P^> (d={d}): gamma_0 C_0/40 - 3n_* - 4 s beta >= 23+2d", (3*n + 24 + 2*d) - 3*n - 4*s*beta, F(23 + 2*d), strict=False, where="Lemma 11(b)")
    print(f"d={d}: K_1={K1}, K_2={K2}, 2K_1+2={2*K1+2}, gamma_0*C_0={40*(3*n+24+2*d)}")
need("sum over R in P^>: gamma_0/40 > 7 rho_0", F(1, 40), 7*rho_over_gamma, strict=False, where="Lemma 11(b)")
# ---------- Section 8
need("oscillation of omega^B in the box: tau << nu", tau, nu, where="(8.3)")
need("flow of F: a^{2 kappa}", I + 2*k - I, F(0), where="(8.4)")
# ---------- hypotheses of Theorem 3 (Section 9.2) as far as they concern the sizes from Sections 4-8
need("(H1): r_j part a^{1-kappa}", 1 - k, F(0), where="(H1)")
need("(H1): Z part nu a^{2k}/tau = a^kappa", nu + 2*k - tau, F(0), where="(H1)")
need("(H3): exponent of A: s(kappa/10 + kappa/2) > 0.4 kappa/10", s*(k/10 + k/2), F(4, 10)*k/10, strict=True, where="(H3)")
need("(H4): a^{2 kappa}", 2*k, F(0), where="(H4)")
need("(H2): A^{20} <= 2^{-m0/2}", F(20), k/20, where="(H2)")

print()
print(f"{'margin':>12} {'x32':>9}  ok  statement   [place]")
for m, ok, name, where, strict in sorted(rows, key=lambda r: r[0]):
    print(f"{str(m):>12} {float(m*32):9.4f}  {'ok ' if ok else 'BAD'} {name}   [{where}]{'' if strict else '  (no loss to absorb)'}")
assert all(r[1] for r in rows)
print("\nloss that has to be absorbed: kappa/500 =", loss, "=", float(loss*32), "/32")
