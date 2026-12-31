#!/usr/bin/env python3
"""Bookkeeping of the losses C'(beta) and of the ranges l in Sections 5-8 (d = 1), to see that they are finite and do not depend on beta.

Every loss is a polynomial in beta with non-negative coefficients, built with the rules
   (R1) index change of a_j^x:                 C' -> C'(1+beta)+|x|          (a_j^{x-C'b} <= C a_k^{(x-C'b)-|x-C'b| b})
   (R3) counting (any power of 1+l rho_k):     C' -> C'+1
   product/sum of terms:                       C' -> sum/max,
so C'(beta) is nondecreasing in beta, and C'(beta) <= C'(1/100) on (0,1/100].  l is an integer which never sees beta.
Only log10 of the numbers is printed for the second normal form.
"""
from fractions import Fraction as Fr
import math
def run(beta, K1=292, K2=4659, second=True):
    b = beta
    # F_B: P has 4 factors a^{-b}; divisor a_j^{-b}(1+rho_k)^{K_0}
    P = 4*(1+b)
    F = P+(1+b)+1
    lF = 1
    # ad^n P, n = 1..K1+1 (Lemma 5): count +1, index change of both coefficients
    c, l = P, 1
    cmax = c
    for n in range(1, K1+2):
        c = (1+b)*(c+F)+1
        l = 10*(l+lF)
        cmax = max(cmax, c)
    l0 = l
    cT = cmax
    # Lemma 9: monomials of degree n<=2K_1+4 in u,h: values a_i^{n/2}, |u_i|<=a_i^{1/2-2b}
    deg = 2*K1+4
    c9 = (1+b)*(cT+2*deg)+Fr(deg, 2)+1+(1+b)      # + 1/|G_j|
    l1 = 10*l0
    # Lemma 11(a), 12
    c11 = (1+b)*(cT+2*deg)+Fr(deg, 2)+2
    c12 = (1+b)*c11+3+1
    l2 = 10*max(10*l0+deg, l1)
    out = dict(C_T=float(cT), C_9=float(c9), C_12=float(c12), log10_l0=len(str(l0))-1, log10_l1=len(str(l1))-1, log10_l2=len(str(l2))-1)
    if second:
        # recursion of Lemma 13: size of Y^(q) after at most q brackets; crude: c_q = (1+b)(c_{q-1}+c_F1+const)+const
        cq = float(c12)
        cF1 = (1+float(b))*cq+float(c9)+3
        lq = math.log10(l2)
        for q in range(2, K2+2):
            cq = (1+float(b))*(cq+cF1)+15
            lq += math.log10(20)
        out.update(log10_C_13=math.log10(cq), log10_L=lq)
    return out
for beta in (Fr(1, 100), Fr(1, 1000), Fr(1, 10**6), Fr(1, 10**12)):
    r = run(beta)
    print("beta =", beta, {k: round(v, 3) for k, v in r.items()})
print("L, l_0, l_1, l_2 do not depend on beta; C'(beta) decreases with beta and is bounded by its value at 1/100.")
