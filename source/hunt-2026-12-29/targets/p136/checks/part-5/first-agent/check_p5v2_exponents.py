#!/usr/bin/env python3
"""First agent, Part 5: exact check of the exponents in 30.4 (Step 1, Remark 1), 30.8 (i), (ii) and of the numbers in 30.4, 30.7.
Linear functions of s, tau, d are compared at random rational points."""
from fractions import Fraction as F
import random
random.seed(11)
ok = True
for _ in range(2000):
    s, tau, d = F(random.randint(1, 10**6), random.randint(1, 99)), F(random.randint(1, 900), 7), random.randint(1, 9)
    # 30.4, Step 1: M = s/4, S_0 = L^{-(s-8tau-d/2)/2}, P = L^{-2(s-1)}
    M = s/4
    ok &= M+F(d, 2)-(s-8*tau-F(d, 2))/2 == -s/4+4*tau+F(3*d, 4)
    ok &= M+F(d, 2)+8*tau+d-(s-1)/2 == -s/4+8*tau+F(3*d, 2)+F(1, 2)
    # Remark 1: the condition from the second term is M < s/2-8tau-(3d+1)/2 and it is the strongest one
    m2 = s/2-8*tau-F(3*d+1, 2)
    ok &= m2 < s/2-4*tau-F(3*d, 4) and m2 < (s-8*tau-F(d, 2))/2 and m2/d == (s-16*tau-3*d-1)/(2*d)
    # 30.8 (i): 4 tau instead of 8 tau
    ok &= M+F(d, 2)-(s-4*tau-F(d, 2))/2 == -s/4+2*tau+F(3*d, 4)
    ok &= M+F(d, 2)+4*tau+d-(s-1)/2 == -s/4+4*tau+F(3*d, 2)+F(1, 2)
    # 30.8 (ii)
    M = s/(2*(d+1)); s1 = 2*(d+1)*tau
    ok &= M+F(d, 2)-(s-s1-F(d, 2))/(d+1) == -s/(2*(d+1))+F(d, 2)+2*tau+F(d, 2*(d+1))
    ok &= M+F(d, 2)+s1+d-(s-1)/2 == -s*d/(2*(d+1))+F(3*d, 2)+s1+F(1, 2)
    ok &= s-(d+1)*M-s1 == s/2-s1 and M/d == s/(2*d*(d+1))
    # Theta_h = N^{1/50}, N = eps^{-20/s}, eta = eps^2:  Theta_h^s = eps^{-2/5} = eta^{-1/5};  N^{-rho/100} = eps^{rho/(5s)}
    ok &= F(20)/s*s/50 == F(2, 5) and F(20)/s/100 == F(1, 5)/s
print("all exponents:", ok)
# (30.7): eta^{4-1/5} B^5 with B^15 <= eta^{-1/50}; 30.8: eta^{3-1/5} B^4 with B^10 <= eta^{-1/50}
print("(30.7): exponent of eta >=", float(4-F(1, 5)-F(1, 150)), "> 3.7;  30.8:", float(3-F(1, 5)-F(4, 500)), "> 2.7;  T*error:", 3.7-3.1, 2.7-2.1)
print("804*176 =", 804*176, "< 142000;  weights: 804(1+s) < 805(1+s)")
