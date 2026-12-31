"""Numbers in Sections 4.10, 5, 6 checked as a reader (exact rationals where possible)."""
from fractions import Fraction as F
import math
from check_cells import pte
NY0 = sum(n*n for n in range(129, 256, 2)); NY1 = sum(n*n for n in range(387, 514, 2)); Q = 129**2*64
assert (NY0, NY1, NY0+NY1, Q) == (2446656, 13047360, 15494016, 1065024) and NY0+NY1 >= F(29,2)*Q
assert F(3,22)*F(29,2) - F(9,44)*F(164,27) >= F(2,3)
assert abs(sum(4.0**-j*(2*j+1)**2 for j in range(60)) - 164/27) < 1e-12
print("4.10: 160 pi^2 * 2/3 =", 160*math.pi**2*2/3, "; NLS: 1440*(3/sqrt(11/6)-2/sqrt(4/3)) =", 1440*(3/math.sqrt(11/6)-2/math.sqrt(4/3)))
# (nlssmall) exponents: rho=l^-(2p+3), kappa=l^-(4p+11), K<=l
for p in range(2, 60):
    assert -(2*p+3)+(2*p+1) <= -2 and -(4*p+11)+F(5,2) <= -(2*p+3)-9 and -(4*p+11)+(2*p+3)+5 <= -7 and 3*(2*p+3) >= 4*p+11
# Lemma 6.2: S_n(q), sum S_n(gamma) S_n(q)
def S(v, n): return sum(x for k, x in v.items() if k >= n)
def q(t): return {**{t+a: 1 for a in (0,4,7,11)}, **{t+b: -1 for b in (1,2,9,10)}}
for t in (1, 13, 25, 37):
    s = {n: S(q(t), n) for n in range(1, t+20)}
    assert {n for n, x in s.items() if x == -1} == {t+1,t+8,t+9} and {n for n, x in s.items() if x == 1} == {t+3,t+4,t+11} and all(abs(x) <= 1 for x in s.values())
    for k in range(1, t+20):          # gamma = unit vector at k
        lhs = sum(s[n] for n in range(1, k+1)); rhs = (k in (t+4,t+5,t+6,t+7)) - (k in (t+1,t+2,t+9,t+10)); assert lhs == rhs
# E_4 table and sums
vs = {1:-1,3:1,4:1,8:-1,9:-1,11:1}; wa = {1:9,3:7,4:7,8:3,9:3,11:1}
om = {a: (12 if a in (4,7) else 6) for a in (0,1,2,4,7,9,10,11)}
for a in vs: assert sum(o for b, o in om.items() if b >= a) == 6*wa[a], a
P = lambda f: sum(f(a) for a in vs)
assert [P(lambda a: vs[a]), P(lambda a: a*vs[a]), P(lambda a: vs[a]*wa[a]), P(lambda a: a*vs[a]*wa[a]), P(lambda a: vs[a]*wa[a]**2)] == [0]*5
assert (P(lambda a: vs[a]**2), P(lambda a: a*vs[a]**2), P(lambda a: vs[a]**2*wa[a])) == (6, 36, 30)
assert P(lambda a: vs[a]**3) == 0
assert sum(F(1,4**j)*(3456*j+468) for j in range(200)) - 2160 < F(1,10**100)
assert F(4,3)*468 + F(4,9)*3456 == 2160 and F(1,4)*(1332+4788) == 1530 and F(8,7)*15120 == 17280 and F(1,4)*(10800+5400) == 4050
assert 72*1+396 == 468 and 72*48 == 3456 and 72*13+396 == 1332 and 72*61+396 == 4788
assert 2160+72*180 == 15120 and 2160+72*120 == 10800 and F(2160,2)+72*60 == 5400
assert F(6,11)*3690 - F(3,4)*2160 == F(4320,11) and F(6,11)*21330 - F(3,4)*17280 == -F(14580,11)
print("6: -4320/11 =", -4320/11, " sqrt(6/11) =", math.sqrt(6/11))
# sum J0 of one half cell: 4*6+4*6+2*6 = 60
assert sum(om.values()) == 60
print("all reader's numbers hold")
