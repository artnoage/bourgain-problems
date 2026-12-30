# Independent exact check of Lemma 6 and of the exponents of Section 3.
# Exponents are re-derived from the raw parameters (theta, ell, K, n_*, A_1, L_1), not copied from the table.
from fractions import Fraction as Q
from sympy import symbols, Rational, together, numer, denom, Poly, cancel, diff, simplify, count_roots, factor
p = symbols('p', positive=True)
R = Rational
de = R(1, 1000)

# raw exponents of Lambda
th = -R(3, 4)      # theta
el = -R(1, 3)      # ell
K = R(7, 10)       # K
nu = R(3, 5)       # n_*
v1 = 1 - R(2, 1000)
a1 = v1 / (p - 1)  # A_1
g = 2 * (p - 1) / (p + 3)

def l1(delta):
    return R(1, 2) + K * (R(3, 2) + delta)

target = th + v1  # exponent of theta*V_1

# bounds of the five sums, from M <= ell^{(p-1)/(p+1)} Y^{2/(p+1)}, E <= Y, |F| <= Lambda^g K^{-1} Y^{1/2}
def S(q):  # exponent of sum over n_* cells of Y^q with sum Y <= Lambda : q>=1 -> q ; q<=1 -> nu(1-q)+q
    return q, nu * (1 - q) + q

m_l = (p - 1) / (p + 1)
m_y = 2 / (p + 1)
gain = (9 - p) / 2 * a1

raw = {}
q = R(3, 2) * m_y + R(1, 2)
raw['i'] = R(3, 2) * m_l * el + nu * (1 - q) + q          # q<=1 iff p>=5 ; endpoints, no theta
q = m_y + 1
raw['ii'] = th - el + m_l * el + q
q = 2 * m_y
raw['iii'] = th - 3 * el + 2 * m_l * el + nu * (1 - q) + q
q = m_y + 1
raw['iv'] = th + g - K + m_l * el + q
q = 2 * m_y
raw['v'] = th + g - K - 2 * el + 2 * m_l * el + nu * (1 - q) + q
E = {}
E['E1'] = a1 - R(1, 2) + K * (R(1, 2) - de)
E['E2'] = nu - (th + 1 + l1(de) - (p + 5) / 2 * a1)
E['E3'] = l1(0) - a1 + th
E['E4'] = v1 / 2 + el
for k in raw:
    E['E5' + k] = target - (raw[k] - gain)

table = {  # as printed in the text
 'E5i': (R(1,4)-R(2,1000)+(9-p)/2*a1) - (-(p-1)/(2*(p+1)) + R(3,5)*(p-5)/(2*(p+1)) + (p+7)/(2*(p+1))),
 'E5ii': (R(1,4)-R(2,1000)+(9-p)/2*a1) - (-R(3,4)+R(2,3)/(p+1)+(p+3)/(p+1)),
 'E5iii': (R(1,4)-R(2,1000)+(9-p)/2*a1) - (-R(3,4)+(p+5)/(3*(p+1))+R(3,5)*(p-3)/(p+1)+4/(p+1)),
 'E5iv': (R(1,4)-R(2,1000)+(9-p)/2*a1) - (-R(3,4)+g-R(7,10)-(p-1)/(3*(p+1))+(p+3)/(p+1)),
 'E5v': (R(1,4)-R(2,1000)+(9-p)/2*a1) - (-R(3,4)+g-R(7,10)+R(4,3)/(p+1)+R(3,5)*(p-3)/(p+1)+4/(p+1)),
}
for k in table:
    assert simplify(table[k] - E[k]) == 0, k
print('table formulas agree with exponents re-derived from raw parameters')

lo, hi = R(5), R(21, 4)
for k, e in E.items():
    c = cancel(together(e))
    n, d = Poly(numer(c), p), Poly(denom(c), p)
    nr = n.count_roots(lo, hi) if n.degree() > 0 else 0
    dr = d.count_roots(lo, hi) if d.degree() > 0 else 0
    de_ = cancel(together(diff(e, p)))
    dn = Poly(numer(de_), p) if de_ != 0 else None
    mono = dn.count_roots(lo, hi) if dn is not None and dn.degree() > 0 else 0
    v5, v21 = c.subs(p, lo), c.subs(p, hi)
    print(f"{k:6s} at 5: {v5} = {float(v5):.6f}   at 21/4: {v21} = {float(v21):.6f}  zeros in [5,21/4]: {nr}, poles {dr}, zeros of derivative {mono}")
    assert nr == 0 and dr == 0 and v5 > 0 and v21 > 0

# E3 : in the text l1 contains delta; the infimum over delta is delta->0
# Largest p for which all are positive with these parameters
import mpmath as mp
from sympy import lambdify, nsolve
print('--- where does each quantity vanish for p>5 (same parameters)')
for k, e in E.items():
    f = lambdify(p, e, 'mpmath')
    x = 5.0; last = None
    while x < 9:
        if f(x) <= 0:
            last = x; break
        x += 0.0005
    print(k, last)

# brackets printed in the proof of Lemma 6
br = {
 'i': R(3,10)+R(11,5)/(p+1), 'ii': R(1,4)+R(8,3)/(p+1), 'iii': R(11,60)+R(44,15)/(p+1),
 'iv': -R(47,60)+g+R(8,3)/(p+1), 'v': -R(17,20)+g+R(44,15)/(p+1)}
for k in br:
    print('bracket', k, 'agrees:', simplify(br[k] - raw[k]) == 0)
print('derivative of (9-p)/2 a1:', simplify(diff(gain, p)), float(diff(gain,p).subs(p,5)), float(diff(gain,p).subs(p,hi)))
print('max |derivative| of brackets decreasing part 44/(15 (p+1)^2) at 5:', float(R(44,15)/36))
