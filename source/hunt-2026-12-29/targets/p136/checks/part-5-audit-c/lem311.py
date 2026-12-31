"""Lemma 31.1 against the iterated brackets, exact arithmetic.
Octets: d=1 (G=1): all / random resonant octets without common index; d=2,3: octets with equal second moments, generic rational G,
and octets with S != 0 and a rational G with tr(GS)=0 (all quadruples which occur must have Omega != 0)."""
import random, sys, itertools
from fractions import Fraction as Fr
from collections import defaultdict
from brackets import *

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 5)


def rg(d):
    while True:
        G = [[None] * d for _ in range(d)]
        for i in range(d):
            for j in range(i, d):
                G[i][j] = G[j][i] = Fr(random.randint(1, 9999), random.randint(1000, 9999)) + (3 if i == j else 0)
        return G


def octets_equal_moments(d, box, want, tries=10**7):
    """random octets with equal sum and equal second moments and no common index: hash 4-subsets (with repetition)"""
    pts = list(itertools.product(range(-box, box + 1), repeat=d))
    buckets = defaultdict(set)
    res = []
    for _ in range(tries):
        t = tuple(sorted(random.choice(pts) for _ in range(4)))
        s = tuple(sum(p[i] for p in t) for i in range(d))
        q = tuple(sum(p[i] * p[j] for p in t) for i in range(d) for j in range(i, d))
        for u in buckets[s, q]:
            if not (set(u) & set(t)):
                res.append((t, u))
                break
        buckets[s, q].add(t)
        if len(res) >= want:
            break
    return res


def test(name, T, n, m, stat):
    try:
        a, nb = coefficient_order8(T, lam, n, m)
    except ZeroDivisionError:
        stat['zero divisor, skipped'] += 1
        return
    b, nu, cnt = formula_311(T, lam, n, m)
    assert cnt == 216
    stat['tested'] += 1
    stat['nu=%d' % nu] += 1
    if a != b:
        stat['DIFFERENT'] += 1
        print('DIFF', name, n, m, a, b)
    if a == 0:
        stat['coefficient 0'] += 1


lam = Fr(3, 5)
which = sys.argv[2]
if which == '1':
    stat = defaultdict(int)
    T = Torus([[Fr(1)]])
    for n, m in octets_equal_moments(1, 7, 60):
        test('d1', T, n, m, stat)
    print('d=1, G=1:', dict(stat))
    sys.exit()
CASES = {'2a': (2, 2, 30), '2b': (2, 3, 20), '3a': (3, 1, 20), '3b': (3, 2, 12)}
for d, box, want in ([CASES[which]] if which in CASES else []):
    stat = defaultdict(int)
    for n, m in octets_equal_moments(d, box, want):
        test('d%d' % d, Torus(rg(d)), n, m, stat)
    print(f'd={d}, box {box}, equal second moments, generic G:', dict(stat))
    sys.stdout.flush()
if which != '2S':
    sys.exit()
# d = 2, different second moments, tr(GS)=0
stat = defaultdict(int)
pts = list(itertools.product(range(-2, 3), repeat=2))
while stat['tested'] < 20:
    n = [random.choice(pts) for _ in range(4)]
    m = [random.choice(pts) for _ in range(3)]
    m.append(tuple(sum(p[i] for p in n) - sum(p[i] for p in m) for i in range(2)))
    if set(n) & set(m):
        continue
    S = [[sum(p[i] * p[j] for p in n) - sum(p[i] * p[j] for p in m) for j in range(2)] for i in range(2)]
    if S[1][1] == 0:
        continue
    g11, g12 = Fr(random.randint(1, 9999), 997) + 3, Fr(random.randint(-9999, 9999), 1009)
    g22 = -(g11 * S[0][0] + 2 * g12 * S[0][1]) / S[1][1]
    if g11 * g22 - g12 ** 2 <= 0:
        continue
    test('d2 S', Torus([[g11, g12], [g12, g22]]), n, m, stat)
print('d=2, S != 0, tr(GS)=0:', dict(stat))
