#!/usr/bin/env python3
"""Next term of the expansion: Section 4.1 of AUDIT-NLS-INTERVAL-DIRICHLET-4.md gives, to second order in the actions,
   nu_n = n^2 + const - (b^2/8) sum_l I_l^2 G_l(n^2),  G_l(t) = 2/t + 6 l^2/t^2 + ...
so c2 = -(b^2/4) sum I_l^2, c4 = -(3 b^2/4) sum l^2 I_l^2 and
   (kappa.nu)/(c2 kappa.z) - 1 = (c4/c2) (sum kappa_j j^-4)/(kappa.z) + O(a^-4) + O(A).
Exact prediction of a^2*(quotient-1), to be compared with check_two_modes.out, check_two_modes2.out."""
from fractions import Fraction as F
def predict(l1, l2, ratio, a):
    a, b, c, d = a, 3*a+5, a+3, 3*a+4
    assert a*a+b*b == c*c+d*d
    k2 = F(1, a**2)+F(1, b**2)-F(1, c**2)-F(1, d**2)
    k4 = F(1, a**4)+F(1, b**4)-F(1, c**4)-F(1, d**4)
    return float(3*(l1**2+l2**2*ratio**2)/(1+ratio**2)*k4/k2*a*a)
for (l1, l2, r, comp) in [(1, 2, F(6, 10), "10.8842 (f2=0, |q_1|^2=0.001), check_two_modes.out"),
                          (1, 3, F(35, 100), "11.362 (f2=0, |q_1|^2=0.001), check_two_modes2.out")]:
    print(f"low modes ({l1},{l2}), |q_l2|^2/|q_l1|^2 = {float(r)}: predicted a^2(quotient-1) at a=10^6: {predict(l1, l2, r, 10**6):.4f}; computed {comp}")
