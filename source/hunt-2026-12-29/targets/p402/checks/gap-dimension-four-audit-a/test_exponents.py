"""All inequalities between exponents used in Sections 1 and 2, in exact rational arithmetic (auditor's own list)."""
from fractions import Fraction as F
from math import ceil

ok = lambda name, c: print(("ok   " if c else "FAIL ")+name)

# Section 1, everything in multiples of beta
b = F(1); o1 = F(1, 10**6)*b
ok("L1.3(a): beta/4 > 2 om1", b/4 > 2*o1)
ok("L1.3(b): 1001 om1 < beta/900", 1001*o1 < b/900)
ok("L1.3(b): (2/3-2/5)beta - 1001 om1 > beta/10", (F(2, 3)-F(2, 5))*b-1001*o1 > b/10)
ok("L1.3(b): 3/4 > 2/3 > 2/5 (L0 near L)", F(3, 4) > F(2, 3) > F(2, 5))
ok("L1.3(c): 3/4-1/100 > 7/10 > 2/3", F(3, 4)-F(1, 100) > F(7, 10) > F(2, 3))
ok("L1.4(a): 10-5 > 1", 10-5 > 1)
ok("L1.4(b): 7/2-2 > 1", F(7, 2)-2 > 1)
ok("L1.4(a): 2*10^4 > 4000;  (b): 10^4 > 4000", 2*10**4 > 4000 and 10**4 > 4000)
ok("L1.5(a): 8*(1-1/2) > 1", 8*(1-F(1, 2)) > 1)
ok("L1.5(b): 2/5-1/4 = 3/20, 8*3/20 > 1", F(2, 5)-F(1, 4) == F(3, 20) and 8*F(3, 20) > 1)
ok("L1.5(b): 10^4/2 > 200", 10**4/2 > 200)
ok("L1.6: beta(1-9/10) > 2 om1; 9/10 > 4/5", b/10 > 2*o1 and F(9, 10) > F(4, 5))
ok("L1.6: -5/4+2 = 3/4", 2-F(5, 4) == F(3, 4))

# Lemma 2.4 for many d, kappa, eps'
bad = 0
for d in range(1, 41):
    for kap in (F(1, 10**6), F(1, 100), F(1, 2), F(99, 100)):
        for ep in (F(1, 10**4), F(1, 100), F(1, 4), F(99, 100)):
            e3 = ep/(40*(d+1)); l = ceil((2*d+2)/e3); e = e3**2; A = 2+ceil((d+2)/e)
            # e_0 := A^l e ; the text requires 4 A^l e <= kap e3
            Ale = kap*e3/4; a0 = 2*Ale; e5 = kap*e3
            c = []
            m = (d+1)/e+1                       # maximal number of steps
            c.append(m+1 < A)                   # (1/4 r^a)^m (1/2) r^a >= r^{A a}
            c.append(A >= 3)                    # 1/4 r^{2a} >= r^{A a}
            c.append(l*e3 >= 2*d+2)             # stable step: l e3 > d
            c.append(d*e <= e3/40)
            c.append(e < 3*e3 and d*e+e3 < 3*e3)# (2.10) with L = r^{-3 e3}
            c.append(a0/A+e5 <= 2*kap*e3)       # a_{i+1}+e5 <= 2 kap e3
            c.append(3*kap*e3-e5-a0/A >= kap*e3)
            c.append(3*e3 < 1)                  # rho_1 >= rho
            loss = 3*e3*(2*(d+1)+2)+3*e3*d      # (L^2)^{d+1} rho1^{-d} L^2
            c.append(loss == (9*d+12)*e3 and loss < (10*d+13)*e3)
            ei = 2*(Ale)+2*l*e                  # very generous bound of e_i: e <= A^l e
            c.append(ei <= (4*d+8)*e3)
            c.append((10*d+13)*e3+(4*d+8)*e3 == (14*d+21)*e3 and (14*d+21)*e3 < ep)
            c.append(2*a0 <= ep)
            bad += not all(c)
print("Lemma 2.4, 640 parameter choices: failures =", bad)

# 2.4 (proof of Theorem 2.1)
bad = 0
for om in (F(1, 1000), F(1, 10), F(9, 10)):
    for ep in (F(1, 1000), F(1, 10), F(9, 10)):
        ep1 = min(om, ep)/4
        for e in (ep1/100, F(1, 10**9)):    # number e of Lemma 2.4
            e2 = e/10
            c = [-e2+F(7, 2)*e2 == F(5, 2)*e2 and F(5, 2)*e2 > 2*e2, 7*e2 < e, 2*e2 < e, 3*om/4 < om, ep1 <= om/4, 1-ep1 > 1-ep]
            bad += not all(c)
print("2.4: failures =", bad)
