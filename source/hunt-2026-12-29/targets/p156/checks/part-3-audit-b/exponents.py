"""Exact (rational) check of every inequality between exponents that is used in
Sections 5-10 of RESULT-3.md.  Each inequality is affine in eps' (or a polynomial with an
obvious sign), so checking the end points 0+ and 1/120 of the interval (0,1/120] is a proof
for affine ones; a grid is used as a cross-check."""
from fractions import Fraction as F
from math import ceil

def par(e):
    beta = 1 - 6*e
    sigma = 1 - 9*e
    kappa = e/8
    d1 = ceil(F(48)/kappa)
    d2 = ceil(F(100)/kappa)
    return beta, sigma, kappa, d1, d2, d2, 2*d2**3

checks = {}
def rec(name, ok, e):
    checks.setdefault(name, []).append((ok, e))

grid = [F(1, 120)] + [F(1, 120*k) for k in (2, 3, 7, 50, 1000, 10**6)] + [F(k, 120*97) for k in range(1, 97, 5)]
for e in grid:
    beta, sigma, kappa, d1, d2, d3, d = par(e)
    eps = 12*e                                   # the largest eps with this eps'
    rec("beta >= 19/20", beta >= F(19, 20), e)
    rec("sigma >= 37/40", sigma >= F(37, 40), e)
    rec("sigma > 1-eps (eps=12 eps')", sigma > 1 - eps, e)
    rec("8eps' <= 1/15 < sigma", 8*e <= F(1, 15) < sigma, e)
    rec("AZ: sigma < beta - eps'/2", sigma < beta - e/2, e)
    rec("BZ: beta - 2eps' == sigma + eps'", beta - 2*e == sigma + e, e)
    # Lemma 10Z(c)/11Z(b): theta = N^beta/g_N, g_N = N^{1-4eps'}
    rec("theta exponent beta-(1-4eps') == -2eps'", beta - (1 - 4*e) == -2*e, e)
    # S <= C N^{eps'} g_N : exponent eps' + 1-4eps' = 1-3eps'
    rec("S exponent eps'+1-4eps' == 1-3eps'", e + 1 - 4*e == 1 - 3*e, e)
    rec("beta < 1-3eps' (4N^beta absorbed)", beta < 1 - 3*e, e)
    # CZ: b = q^6
    rec("CZ1: 6*8eps' <= 2/5", 48*e <= F(2, 5), e)
    rec("CZ1: 2/5 < 1", F(2, 5) < 1, e)
    rec("CZ2: 6 eps' <= 1/20 < 1/4", 6*e <= F(1, 20) < F(1, 4), e)
    rec("CZ3: 6 beta >= 5.7", 6*beta >= F(57, 10), e)
    rec("CZ3: 5.7-1/4 > 4", F(57, 10) - F(1, 4) > 4, e)
    rec("CZ5: 2-1/4 > 3/2", 2 - F(1, 4) > F(3, 2), e)
    rec("CZ (7.1): 1/(3 sigma) < 1", 1/(3*sigma) < 1, e)
    rec("(7.1): 1/sigma <= 40/37", 1/sigma <= F(40, 37), e)
    # DZ
    rec("DZ: 6*eps'/2 <= 1/40 < 1/4", 3*e <= F(1, 40) < F(1, 4), e)
    # EZ
    rec("EZ: 6 sigma >= 5.55 > 5.5 > 3", 6*sigma >= F(555, 100) > F(11, 2) > 3, e)
    rec("EZ: 8*6+1 = 49 <= 60", 8*6 + 1 <= 60, e)
    rec("EZ: 6*8eps' <= 2/5 < 1", 48*e <= F(2, 5) < 1, e)
    # d's
    rec("kappa d1 >= 48, kappa d2 >= 100", kappa*d1 >= 48 and kappa*d2 >= 100, e)
bad = 0
for k, v in checks.items():
    ok = all(o for o, _ in v)
    bad += (not ok)
    print(("ok  " if ok else "FAIL"), k)
print("failures:", bad)

# (8.1): c0 = 1/(20 M r1)
ok = True
for M in range(1, 60):
    for r in range(1, 60):
        c0 = F(1, 20*M*r)
        ok &= c0 <= F(1, 16*M) and 5*M*c0 <= F(1, 4) and 8*M*c0 <= F(1, 2*r) and 5*M*c0 + c0 < 1
        # |I_0| = (1/2) lam^{-5Mc0-c0} >= lam^{-7Mc0}, /b^2 >= lam^{-8Mc0}: exponents
        ok &= 5*M*c0 + c0 < 7*M*c0 < 8*M*c0
        # strict gap used in the final contradiction of Section 8
        ok &= 8*M*c0 < F(1, r)
print("(8.1) and Step 5 of Section 8:", ok)

# Lemma 5 book-keeping, exact, in units of log lambda.
def lemma5(a, t, logK):
    """number of discs, exponent of the radius (radius = rho*lam^{-x})"""
    return 4*a/logK, (t - 2*a)*logK/(4*a)
for q in (50, 100, 1000, 10**6):
    q = F(q)
    n, x = lemma5(q*q/20, q**3/2, F(1))
    assert n == q*q/5 and x == F(5, 2)*q - F(1, 2), (n, x)
    # Section 8: a=q, K=lam^{c0}
    c0 = F(1, 20*7*11)
    n, x = lemma5(q, q**3/2, c0)
    assert n == 4*q/c0 and x == (q*q/8 - F(1, 2))*c0
print("Lemma 5 book-keeping in Sections 7 and 8: ok")
# AZ: a=2 u, t = N^beta/2, logK=c0/2 with u=N^{eps'/2}
u, T, c0 = F(37), F(10**9), F(1, 160)
n, x = lemma5(2*u, T/2, c0/2)
assert n == 16*u/c0 and x == c0/32*T/u - c0/4
print("Lemma 5 book-keeping in AZ: ok (x = c0/32 N^{beta-eps'/2} - c0/4 >= c0/64 N^{beta-eps'/2})")
# BZ
H, T = F(41), F(10**9)
n, x = lemma5(H, T/2, F(1))
assert n == 4*H and x == (T/2 - 2*H)/(4*H)
print("Lemma 5 book-keeping in BZ: ok")
