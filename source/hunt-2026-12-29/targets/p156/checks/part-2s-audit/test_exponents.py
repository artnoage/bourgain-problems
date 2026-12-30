"""Exact arithmetic for all inequalities between exponents in S.2 (Case A and Case B) and in Lemma 9S.
Constants are free parameters: M,r1,C1,d,mbar>=1, rG,r2,rF>=1, m in 1..mbar.  We test on many random integer values and
at the extreme values; each inequality is linear/monotone, so the random test is only a control of the algebra done by hand."""
from fractions import Fraction as F
import random
random.seed(1)
bad = 0


def chk(name, cond):
    global bad
    if not cond:
        bad += 1
        print('FAIL', name)


def one(M, r1, C1, d, mb, rG, r2, rF, m, A, kappa_free=None):
    c0A = F(1, 20*M*r1)
    c5 = 5*M*c0A/C1
    chk('c5', c5 == F(1, 4*r1*C1) and c5 <= F(1, 4))
    # (8.1)
    chk('8.1a', c0A <= F(1, 16*M)); chk('8.1b', 5*M*c0A <= F(1, 4)); chk('8.1c', 8*M*c0A <= F(1, 2*r1))
    # Case A : lambda^{-8Mc0} <= C lambda^{C1 c5 - 1/r1} must be violated : -8 M c0 > C1 c5 - 1/r1
    chk('A', C1*c5 == 5*M*c0A and -8*M*c0A > C1*c5 - F(1, r1))
    c6 = c5/2; c7 = c5/(4*mb); c2 = c7/(20*d*mb)
    c0 = min(c0A, c6/(10*M*rG), c2/(10*M*r2), c7/(50*M*rF))
    chk('order', 0 < c2 < c7 < c6 < c5)
    # S.5 / S.6
    chk('S6: 3/lambda <= lambda^-c5', c5 < 1)
    # B1: b C lambda^{-c6/rG} <= |I0|/4, |I0| >= lambda^{-7Mc0}
    chk('B1a', c6/rG >= 10*M*c0); chk('B1b', c2/r2 >= 10*M*c0); chk('B1c', c6 <= 1)
    # B2: (2 lambda^{-c5/2})^{1/mbar} <= lambda^{-c7}
    chk('B2', c5/2/mb > c7)
    # S.10
    chk('S10', c2 < c7 and c2 < c5)
    # error terms: max(-2-c7+3c2, -4+3c2) = -2-c7+3c2
    chk('B3a', -4 + 3*c2 <= -2 - c7 + 3*c2)
    # 1/(v-e) - 1/h : 2 lambda^{2c2}(C lambda^{-c7}+lambda^{-c5}) <= lambda^{-c7+3c2}
    chk('B3b', 2*c2 - c7 < -c7 + 3*c2 and 2*c2 - c5 < -c7 + 3*c2)
    # S.11
    chk('S11', -c7 + 4*c2 < -c7/2)
    chk('S11b |L| <= lambda^{3c2}', 2*c2/m < 3*c2)
    # B4: kappa_Q >= c rho0^{d/m} >= c lambda^{-2d}; |Q'| <= lambda^{-2d-2} -> |Qhat| <= C lambda^{-2} <= lambda^{-1}
    chk('B4a', F(2*d, m) <= 2*d)
    # |P0(Y,L'^m)| <= lambda^{-1} (C(1+|L'|)^d)^{m-1}
    chk('B4b', -1 + 3*c2*d*(m-1) < -F(1, 2)); chk('B4b2', 3*c2*d*m <= F(3, 80))
    # difference: (1+|L'|^m+|f|)^d lambda^{-c7/2}, |L'|^m <= 4 lambda^{2c2}
    chk('B4c', 2*c2 < 3*c2 and 3*c2*d - c7/2 < -c7/4)
    chk('B4d', -F(1, 2) <= -c7/4 and -c7/4 < -c7/5)
    # final
    chk('final', 8*M*c0 < c7/(5*rF))
    chk('I3', 8*M*c0 > 7*M*c0)
    chk('8.1 for c0', c0 <= F(1, 16*M) and 5*M*c0 <= F(1, 4))
    # Lemma 9S
    C3 = random.randint(1, 50); C8 = random.randint(1, 50)
    C9 = 3*A + 2
    chk('9S.1 skew', 1 - C9 < -3*A)      # 4N * N^{-C9} < c N^{-3A}
    chk('9S.1 rot', -C9 < -A)
    C7 = C8 + mb*C9 + 1
    chk('9S.3', C8 - C7 < -mb*C9)
    A2 = r1*(A + 2*C1*C7 + 1)
    Cs = max(C7, M*(C3 + A2 + 1))
    chk('9S.4 delta', F(Cs, M) > C3 + A2)
    chk('9S.4 delta0<=delta1', Cs >= A2)
    chk('9S.4 contradiction', C1*C7 - F(A2, r1) < -A - C1*C7)


for _ in range(200000):
    mb = random.randint(1, 12)
    one(random.randint(1, 40), random.randint(1, 60), random.randint(1, 60), random.randint(1, 400), mb,
        random.randint(1, 80), random.randint(1, 40), random.randint(1, 200), random.randint(1, mb), random.randint(1, 30))
one(1, 1, 1, 1, 1, 1, 1, 1, 1, 1)
print('violations:', bad)
