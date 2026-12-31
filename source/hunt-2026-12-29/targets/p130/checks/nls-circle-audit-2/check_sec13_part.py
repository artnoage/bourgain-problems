#!/usr/bin/env python3
"""Section 13.3 (Gaussian data): the modified exponents of Section 5, exact rational arithmetic.  All quantities are 2^(exponent),
exponents are linear in m_n (coefficient) plus constants; 'coefficient' inequalities must be strict, constants are absorbed by m_0 large."""
from fractions import Fraction as F
q, M = F(10**8), F(10**15); eps, g, mu, s = F(1, 10**5), F(1, 10**4), F(1, 1000), F(1, 10)
Y = 3/q; bad = 0
def ck(name, lhs, rhs, strict=True):
    global bad
    ok = lhs < rhs if strict else lhs <= rhs
    bad += (not ok); print("%-86s %.9f %s %.9f  margin %.2e %s" % (name, lhs, '<' if strict else '<=', rhs, rhs-lhs, 'ok' if ok else 'FAIL'))
Ae = eps*F(99, 100)                                              # A^{-eps} <= 2^{Ae m_0 + 3 eps}
ck("(13.6) active modes: exponent of 1/a_j", F(99, 100)+Ae+F(11, 10)/M, F(99002, 100000))
ck("(13.6) not active, <j> <= Y_{n+1}: exponent of a_j", -F(99, 100)+Ae+F(1, 10)*Y*(1+mu), -F(98999, 100000))
ck("(13.6) all modes: exponent of a_j <= A^{1-eps}", -(1-eps)*F(99, 100), -F(98999, 100000))
ck("(5.3) <j>^{M-q-0.1} <= 2^{1.21 m_n}, so log2<j>/m_n", F(121, 100)/(M-q-F(1, 10)), F(13, 10)/M)
ck("(5.5) exponent of <i>: 0.3q - M + 0.1 + q/2 against -M/2", F(3, 10)*q-M+F(1, 10)+q/2, -M/2)
ck("(5.6) active modes: 0.99002 < 1", F(99002, 100000), F(1))
ck("Lemma 5.3: s_j'/s_j <= A^{-2eps} <j'>^0.1 <j>^1.1 <= A^{-2eps} Y^2", F(12, 10), F(2))
ck("Lemma 5.3: C_L: A^{-2eps} Y^2 2^{2g m} <= 2^{(2g+3eps) m}", 2*Ae+2*Y+2*g, 2*g+3*eps)
ck("Lemma 5.3, far/close: 2^{-g m} w'^{-q}/50 >= 2^{-2g m} (w'^q <= 2^{2e-7 m})", g+F(2, 10**7), 2*g)
al = F(98999, 200000)
ck("Lemma 5.5: alpha exponent 0.494995", -al, -F(494995, 10**6), False)
ck("Lemma 5.5(a),(b): four letters", -4*al, -F(197998, 100000), False)
ck("Lemma 5.5(a): six letters + 1.20021", -6*al+F(120021, 100000), -F(176976, 100000), False)
ck("Lemma 5.5(b): six letters, x^- >= 0.999x-1", -6*al*F(999, 1000)+F(120021, 100000), -F(17667, 10000))
ck("Lemma 5.5(a): s-level with the reserve 1e-5", s*(-6*al+F(120021, 100000))+F(1, 10**5), -F(1769, 10000))
ck("Lemma 5.5(b): s-level with the reserve 1e-5", s*(-6*al*F(999, 1000)+F(120021, 100000))+F(1, 10**5), -F(1765, 10000))
ck("Lemma 5.5(b): four letters, s-level", s*(-4*al*F(999, 1000))+F(1, 10**5), -F(1765, 10000))
ck("Section 6.5: -0.0724 + s(2g+3eps) + reserve", -F(724, 10000)+s*(2*g+3*eps)+F(1, 10**5), -F(723, 10000))
ck("(5.11) close modes: (1-eps)/2 > 1/4", F(1, 4), (1-eps)/2)
ck("(5.12): a_j <= A^{1-eps} against A^{1/2}", F(1, 2), 1-eps)
print("failed:", bad)
