"""Step 0 at degree 6 for f(y)=y (b=1), arbitrarily large modes: the symmetric coefficient of Delta_6 = {P - P_S/2, F_(1)}
is computed by the sum over the 20 splittings of the 6 leaves (the inner letter is determined).  Test: |tilde Delta_6| * V_2 bounded.
"""
from fractions import Fraction as Fr
from itertools import combinations
from collections import Counter
import random
from nf import simple_pairs, V, index, D, br


def tP(lam):  # symmetric coefficient of P_red, f(y)=y, degree 4
    if sum(s for _, s in lam) != 0 or sum(n * s for n, s in lam) != 0:
        return Fr(0)
    if index(lam):
        return Fr(1, 12)
    c = Counter(lam)
    if len(set(n for n, _ in lam)) == 1:
        return Fr(-1, 12)
    return Fr(0)  # two simple pairs: removed


def tD6(lam):
    r = 6
    idx = range(6)
    s = Fr(0)
    for S in combinations(idx, 3):
        first = [lam[a] for a in S]
        second = [lam[a] for a in idx if a not in S]
        ch = -sum(x[1] for x in first)
        mo = -sum(x[0] * x[1] for x in first)
        if abs(ch) != 1:
            continue
        cc = (ch * mo, ch)
        l1 = first + [cc]
        l2 = second + [(cc[0], -cc[1])]
        if not index(l2):
            continue
        g = tP(l1)
        if index(l1):
            g = g / 2
        f = tP(l2) / D(l2)
        s += cc[1] * g * f
    return -16 * s / 20


def test(name, gen, trials):
    worst = 0; arg = None; big = 0
    for _ in range(trials):
        lam = gen()
        if lam is None:
            continue
        assert sum(s for _, s in lam) == 0 and sum(n * s for n, s in lam) == 0
        c = abs(tD6(lam))
        q = c * V(lam, 2)
        big = max(big, V(lam, 2))
        if q > worst:
            worst = q; arg = (lam, c)
    print(f"{name}: max V_2 |tD6| = {float(worst):.4g}, at {arg[0] if arg else None}, |tD6| = {float(arg[1]) if arg else 0:.3g}; largest V_2 tested {float(big):.3g}")


random.seed(3)
def lu(a, b):
    import math
    return int(10 ** random.uniform(a, b)) * random.choice([-1, 1])

def g3():
    i, j, l = lu(0, 9), lu(0, 6), lu(0, 3)
    if random.random() < 0.3: j = -i + random.randint(-3, 3)
    if random.random() < 0.3: l = random.randint(-3, 3)
    if len({i, j, l}) < 3: return None
    return [(i, 1), (i, -1), (j, 1), (j, -1), (l, 1), (l, -1)]

def g2():  # I_i I_j^2
    i, j = lu(0, 9), lu(0, 6)
    if random.random() < 0.3: j = i + random.randint(-5, 5)
    if random.random() < 0.3: i, j = j, i
    if i == j: return None
    return [(i, 1), (i, -1), (j, 1), (j, 1), (j, -1), (j, -1)]

def g1():  # one simple pair i, 4 other letters of index != 0
    i = lu(0, 9); a = random.randint(-30, 30); b = random.randint(-30, 30); c = random.randint(-30, 30); d = a + b - c
    if random.random() < 0.3: i = random.randint(-40, 40)
    return [(i, 1), (i, -1), (a, 1), (b, 1), (c, -1), (d, -1)]

def gg():
    n = [lu(0, 5) if random.random() < 0.5 else random.randint(-5, 5) for _ in range(5)]
    f = n[0] + n[1] + n[2] - n[3] - n[4]
    return [(n[0], 1), (n[1], 1), (n[2], 1), (n[3], -1), (n[4], -1), (f, -1)]

test("three simple pairs", g3, 20000)
test("I_i I_j^2", g2, 20000)
test("one pair + 4 letters", g1, 20000)
test("general", gg, 20000)
# asymptotics of single coefficients
for lam in ([(10**6, 1), (10**6, -1), (10**3, 1), (10**3, -1), (1, 1), (1, -1)], [(10**6, 1), (10**6, -1), (2, 1), (2, 1), (2, -1), (2, -1)],
            [(10**6, 1), (10**6, -1), (0, 1), (3, 1), (1, -1), (2, -1)], [(10**6, 1), (10**6, -1), (0, 1), (4, 1), (1, -1), (3, -1)]):
    print(lam, "tD6 =", tD6(lam), "= %.3e" % float(tD6(lam)), " V1=%.3g V2=%.3g" % (float(V(lam, 1)), float(V(lam, 2))), "D =", D(lam))
