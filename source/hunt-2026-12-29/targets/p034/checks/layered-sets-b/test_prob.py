"""Exact / high precision checks of the elementary estimates of 5.2, 5.3 and of Lemma 2.2 (constants)."""
from fractions import Fraction as Fr
from math import comb, ceil, exp, log, sqrt
import mpmath as mp
mp.mp.dps = 40

# (A) hypergeometric tail in 5.3: P(|H'' cap R| >= j) with |R| = d (worst case), H'' uniform d-subset of a d_1-set, j = ceil(theta d), d_1 = ceil(8d/theta)
def tail(d1, d, R, j):
    return Fr(sum(comb(R, i) * comb(d1 - R, d - i) for i in range(j, min(R, d) + 1)), comb(d1, d))
bad = 0; cnt = 0; worst = 0
for th in (Fr(1, 2), Fr(1, 3), Fr(1, 5), Fr(1, 10), Fr(9, 10), Fr(99, 100), Fr(1, 25)):
    for d in (1, 2, 3, 5, 8, 13, 21, 34, 60, 100):
        d1 = -((-8 * d * th.denominator) // th.numerator)
        assert d1 == ceil(Fr(8 * d) / th) and d1 <= Fr(9 * d) / th
        j = ceil(th * d)
        p = tail(d1, d, d, j)
        b = mp.e ** (-mp.mpf(th.numerator) / th.denominator * d)
        cnt += 1
        r = mp.mpf(p.numerator) / p.denominator / b
        worst = max(worst, r)
        if r > 1: bad += 1
print('hypergeometric tails: cases', cnt, 'violations of <= exp(-theta d):', bad, 'largest ratio', mp.nstr(worst, 6))

# (B) 5.2: proportion of N_1-subsets contained in Q_i, exactly, for |Q| >= max(theta_1 d_1, 2 N_1)
bad = cnt = 0
for th in (Fr(1, 2), Fr(1, 3), Fr(9, 10)):
    th1 = th * th / 9
    for N1 in (1, 2, 3, 5, 8):
        for mult in (1, 2, 5):
            d = ceil(2 * N1 / th) * mult
            d1 = ceil(8 * d / th)
            q = ceil(th * d)
            assert q >= th1 * d1 and q >= 2 * N1
            prop = Fr(comb(q, N1), comb(d1, N1))
            cnt += 1
            if prop < (th1 / 2) ** N1: bad += 1
print('proportion estimate: cases', cnt, 'violations', bad)

# (C) constants of 5.3/5.4
for L in (1, 2, 10, 1000):
    A = 4 * mp.sqrt(L + 4)
    c = 1 / (32 * A)
    print('L', L, 'A^2/16-(L+4)=', mp.nstr(A * A / 16 - (L + 4), 5), ' c_* 4/3 A =', mp.nstr(c * A * 4 / 3, 10), '(1/24 =', mp.nstr(mp.mpf(1) / 24, 10), ')', ' 5 e^-4 =', mp.nstr(5 * mp.e ** -4, 6),
          ' c_* - 1/(128 sqrt(L+4)) =', mp.nstr(c - 1 / (128 * mp.sqrt(L + 4)), 5))
# (D) integrals: E exp(|S|^2/4) bound, E exp(|S|^2/8) bound
print('1+int_0^oo (s/2) e^{s^2/4} 4 e^{-s^2/2} ds =', mp.nstr(1 + mp.quad(lambda s: s / 2 * mp.e ** (s * s / 4) * 4 * mp.e ** (-s * s / 2), [0, 5, 40]), 12))
print('1+int_0^oo s e^{-s^2/8} ds =', mp.nstr(1 + mp.quad(lambda s: s * mp.e ** (-s * s / 8), [0, 5, 60]), 12))
# (E) (0.3): exact tails for sums of n uniform points of T via the known density: check by E exp(lambda Re) = I_0(lambda) <= exp(lambda^2/4)
print('max I_0(l) exp(-l^2/4) on grid:', mp.nstr(max(mp.besseli(0, mp.mpf(k) / 10) * mp.e ** (-(mp.mpf(k) / 10) ** 2 / 4) for k in range(0, 300)), 12))
# (F) (0.4)
print('min of min(s,s^2)-s^2+s^4/4 on grid:', min(min(s, s * s) - s * s + s ** 4 / 4 for s in [k / 1000 for k in range(0, 5001)]))
