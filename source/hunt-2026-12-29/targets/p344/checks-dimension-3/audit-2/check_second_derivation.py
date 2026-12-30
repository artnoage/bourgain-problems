"""Exact check, for ALL p in (2,4), of the exponents in the referee's second derivation of the
end of Case II (Section 9.3).

Weights: min(X1,X2,X3) <= X1^{7/16} X3^{7/16} X2^{1/8}.
  X_i = alpha^{-p + c_cut(p-2) + 2 eps_B} K_i K E   (i = 1,3)      [(C3), valid in every class]
  X_2 = alpha^{-p} K_2^q K E                                         [(C2)]
  S_cl <= C alpha^{3c_0} (K1K2K3)^{-a'} * min(X1,X2,X3).
Bounds on the K_i:  K_i >= c alpha^{-2c_0};  at least one K_i > alpha^{c_3}.
Claim: exponent <= -p - 2 c_1 with a large margin.

(C3) in every class: if K_i >= alpha^{c_5}/2 then (C1) gives alpha^{-p+q c_3} <= alpha^{-p} * alpha^{c_5}, needs q c_3 < c_5.

Everything is a polynomial with rational coefficients in x = q-1 in (0,1) after dividing by c_nu = (1-x)/100;
positivity on (0,1) is certified by non-negative (not all zero) Bernstein coefficients.
"""
from fractions import Fraction as Fr
from math import comb
import sympy as sp

x = sp.symbols('x')
R = sp.Rational
a1 = R(1, 2) - R(1, 2**12)          # a'
# all exponents divided by c_nu
q = 1 + x
p = 2 * q
c_nu = sp.Integer(1)
c_b = R(1, 64)
c_6 = c_b / 8
eps_I = x / 4 * c_6
c_5 = x / 8 * eps_I
c_3 = c_5 / 8
c_4 = c_3 / 16
c_cut = c_4 / 16
eps_B = (4 - p) / 4 * c_cut
c_0 = x / 16 * eps_B
c_1 = c_0 / 3


def bernstein_positive(expr, name):
    """certificate that expr > 0 on (0,1); factors of x and (1-x) are removed first"""
    e = sp.factor(sp.expand(expr))
    P = sp.Poly(sp.expand(expr), x)
    k = 0
    while P.eval(0) == 0:
        P = sp.Poly(sp.cancel(P.as_expr() / x), x); k += 1
    m = 0
    while P.eval(1) == 0:
        P = sp.Poly(sp.cancel(P.as_expr() / (1 - x)), x); m += 1
    n = P.degree()
    for deg in range(n, n + 40):
        a = [sp.Integer(0)] * (deg + 1)
        for (j,), c in P.terms():
            a[j] = c
        b = [sum(R(comb(i, j), comb(deg, j)) * a[j] for j in range(i + 1)) for i in range(deg + 1)]
        if all(v >= 0 for v in b) and any(v > 0 for v in b) and b[0] > 0 or all(v > 0 for v in b):
            print(f"OK   {name}   (removed x^{k}(1-x)^{m}, Bernstein degree {deg}, min coeff {min(b)})")
            return True
    print("FAIL", name, e)
    return False


e1 = a1 - R(7, 16)       # exponent of (K1 K3)^{-1} left over
e2_minus = a1 - q / 8    # exponent of K2^{-1} left over
print("e1 =", e1, "  e2 at q=1,2:", a1 - R(1, 8), a1 - R(1, 4))
ok = True
ok &= bernstein_positive(c_5 - q * c_3, "(C3) in every class: q c_3 < c_5")
ok &= bernstein_positive(e2_minus, "e2 = a' - q/8 > 0")
ok &= bernstein_positive(e2_minus - e1, "e2 >= e1")
base = 3 * c_0 + R(7, 8) * (c_cut * (p - 2) + 2 * eps_B)
# Worst cases: exactly one K_j = alpha^{c_3}, the two others alpha^{-2c_0}
# j in {1,3}: exponent gain  e1 c_3 - 2c_0 e1 - 2c_0 e2
ok &= bernstein_positive(e1 * c_3 - 2 * c_0 * e1 - 2 * c_0 * e2_minus - base - 2 * c_1,
                         "j in {1,3} large: gain - losses - 2 c_1 > 0")
ok &= bernstein_positive(e2_minus * c_3 - 4 * c_0 * e1 - base - 2 * c_1,
                         "j = 2 large: gain - losses - 2 c_1 > 0")
for val in (R(1, 10), R(1, 2), R(9, 10)):
    g = (e1 * c_3 - 2 * c_0 * e1 - 2 * c_0 * e2_minus - base)
    print("x =", val, " net gain / c_3 =", sp.N((g / c_3).subs(x, val), 6), "   2c_1/c_3 =", sp.N((2 * c_1 / c_3).subs(x, val), 6))
print("ALL OK" if ok else "SOME FAIL")
