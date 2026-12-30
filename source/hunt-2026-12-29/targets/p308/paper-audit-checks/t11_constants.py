"""Exact check (rational arithmetic) of the numerical inequalities in the second proof of Lemma 21 (AUDIT.md, Section 3)."""
from fractions import Fraction as F


def ok(name, cond):
    print(('ok   ' if cond else 'FAIL ') + name)
    assert cond


d = F(1, 300)                                   # upper bound for delta
ok('delta <= 1/300 for lambda >= 1e5:  300^2 <= 1e5 - 1', 300 ** 2 <= 10 ** 5 - 1)
ok('trivial range: (1e5)^(1/2) <= 317', 317 ** 2 >= 10 ** 5)
# (star): |E+i|^2 + 1 + 1 <= 4 for |E| <= 1
ok('(star)', 1 + 1 + 1 + 1 <= 4)
# Step A
ok('A1: 1/(1-delta) <= 1.01', 1 / (1 - d) <= F(101, 100))
ok('A2: 1/(1+delta) >= 0.99', 1 / (1 + d) >= F(99, 100))
ok('A3: 5(1+delta) <= 5.1', 5 * (1 + d) <= F(51, 10))
ok('A4: length of J: 2*1.01*delta*D <= 2.03 delta D <= D/4', 2 * F(101, 100) <= F(203, 100) and F(203, 100) * d <= F(1, 4))
ok('A5: min(D/4,1) >= D/6 for D <= 5.1', F(51, 10) / 6 <= 1)
ok('A6: 0.99-0.25 >= 0.74, 1.01+0.25 <= 1.26', F(99, 100) - F(1, 4) >= F(74, 100) and F(101, 100) + F(1, 4) <= F(126, 100))
ok('A7: 2.03/0.99^2 * 4*6 * 1.26^2 <= 80', F(203, 100) / F(99, 100) ** 2 * 24 * F(126, 100) ** 2 <= 80)
# affine functions: (|a|+|b|)^2 <= (2|a|^2 + (2/3)|b|^2)(1/2+3/2), so sup <= 4 * mean on [-1,1]
ok('A8: 1/2 + 3/2 = 2 and 2 = 4/2', F(1, 2) + F(3, 2) == 2)
# Step B
ok('B1: 1 - 2 delta >= 0.99, half of it >= 0.49, 0.49^2 >= 0.24 >= 1/5', 1 - 2 * d >= F(99, 100) and F(99, 200) >= F(49, 100) and F(49, 100) ** 2 >= F(24, 100) >= F(1, 5))
ok('B2: delta^2 + delta <= 2 delta', d <= 1)
ok('B3: 0.24/(2 delta) >= 36 and 0.12 >= 1/9', F(24, 100) / (2 * d) >= 36 and F(12, 100) >= F(1, 9))
ok('B4: y >= 36 -> y - 2 sqrt(y) >= y/2 (sqrt(y) >= 4)', 36 >= 16)
ok('B5: s^2 + 2s >= 18 -> s^2 >= 8:  8 + 2 sqrt 8 < 18', (18 - 8) ** 2 > 4 * 8)
ok('B6: 2 sqrt(delta) <= 0.12', 4 * d <= F(12, 100) ** 2)
ok('B7: (1-0.12)^2-type bound: 1 - 0.24 - 0.0144 >= 0.74', 1 - F(24, 100) - F(144, 10000) >= F(74, 100))
ok('B8: 2/0.74 <= 4', F(2) / F(74, 100) <= 4)
ok('B9: 4 delta < 1', 4 * d < 1)
# Step C
ok('C1: 0.88^2 >= 1/2', F(88, 100) ** 2 >= F(1, 2))
ok('C2: 2*9*delta = 18 delta <= 0.06', 18 * d <= F(6, 100))
ok('C3: |B12|^2 <= 4 + 0.06 <= 9', 4 + F(6, 100) <= 9)
ok('C4: |det B| <= 16 + 4.06 <= 25', 16 + 4 + F(6, 100) <= 25)
ok('C5: |c|^2 <= (3/4)*625*4 = 1875', F(3, 4) * 625 * 4 == 1875)
ok('C6: |a|^2 <= (9/4)*625 <= 1407', F(9, 4) * 625 <= 1407)
ok('C7: 1 + 12^2 <= 13^2', 1 + 144 <= 169)
ok('C8: 2*2*4^2 = 64', 2 * 2 * 16 == 64)
ok('End: 1/(lambda-1) <= 4/lambda for lambda >= 4/3', F(3, 1) <= 4 * F(3, 4))
