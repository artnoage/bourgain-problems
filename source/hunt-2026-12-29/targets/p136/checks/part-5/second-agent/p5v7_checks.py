"""Two checks.  Exact arithmetic, standard library.
(1) for d=1, G=1 the sum in (31.1) for every resonant octet without common index in a box, and for (0,4,7,11),(1,2,9,10).
(2) the combination of the parallelogram identities which gives the additivity."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
from collections import defaultdict, Counter


def S(n, m):
    """sum over unordered pairs of disjoint triples (with both kinds) of 1/(D D')"""
    fac = [(x, 1) for x in n] + [(x, -1) for x in m]
    tot = F(0)
    for E in combinations(range(8), 3):
        rest = [i for i in range(8) if i not in E]
        if len({fac[i][1] for i in E}) < 2: continue
        for E2 in combinations(rest, 3):
            if E2 < E or len({fac[i][1] for i in E2}) < 2: continue
            d = []
            for T in (E, E2):
                s = sum(fac[i][1] for i in T); two = 1 if s == 1 else -1
                x = [fac[i][0] for i in T if fac[i][1] == two]; y = [fac[i][0] for i in T if fac[i][1] == -two][0]
                d.append((x[0] - y) * (x[1] - y))
            tot += F(1, d[0] * d[1])
    return tot


n, m = (0, 4, 7, 11), (1, 2, 9, 10)
print('power sums k=1..4 of n and m:', [(sum(x**k for x in n), sum(x**k for x in m)) for k in range(1, 5)])
print('sum in (31.1) for this octet:', S(n, m))
groups = defaultdict(list)
for t in cwr(range(0, 15), 4): groups[(sum(t), sum(x * x for x in t))].append(t)
cnt = bad = 0; nu = Counter()
for L in groups.values():
    for a, b in combinations(L, 2):
        if set(a) & set(b) or min(a + b) > 0: continue
        cnt += 1; bad += S(a, b) != 0
print('d=1: resonant octets without common index, modes 0..14, smallest mode 0:', cnt, ' sum different from 0:', bad)


# 22: formal check.  A term f(ax+by+cz) is a key (a,b,c); f is not assumed to be even.
def P(b, q):
    c = Counter(); c[tuple(i + j for i, j in zip(b, q))] += 1; c[tuple(i - j for i, j in zip(b, q))] += 1; c[b] -= 2; c[q] -= 2
    return c


def lin(*terms):
    r = Counter()
    for k, c in terms:
        for key, v in c.items(): r[key] += k * v
    return {k: v for k, v in r.items() if v}


x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
add = lambda a, b: tuple(i + j for i, j in zip(a, b)); sub = lambda a, b: tuple(i - j for i, j in zip(a, b))
A = lin((1, P(add(x, y), z)), (1, P(add(x, z), y)), (1, P(add(y, z), x)))
B = lin((1, P(x, sub(y, z))), (1, P(y, sub(x, z))), (1, P(z, sub(x, y))))
C = lin((1, P(x, y)), (1, P(x, z)), (1, P(y, z)))
R = lin((F(1, 3), A), (F(-1, 6), B), (F(-1, 3), C))
print('22: (1/3)A - (1/6)B - (1/3)C =', R)
