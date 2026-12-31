"""Lemma 31.1, octets for which chains with a TRIVIAL middle quadruple occur:
n=(a,a+p+q,b+p,b+q), m=(a+p,a+q,b,b+p+q).  Exact arithmetic.  For d=1 the coefficient must be 0 (integrability).
Also counted: number of pairs {E,E'} of disjoint triples with trivial M."""
import random, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from brackets import *

random.seed(77)


def trivial_pairs(n, m):
    fac = [(x, 0) for x in n] + [(x, 1) for x in m]
    def ok(E):
        k = [fac[e][1] for e in E]
        return len(set(k)) == 2
    cnt = 0
    for E, F in itertools.combinations([E for E in itertools.combinations(range(8), 3) if ok(E)], 2):
        if set(E) & set(F):
            continue
        rest = [e for e in range(8) if e not in E and e not in F]
        MV = [fac[e][0] for e in rest if fac[e][1] == 0]
        MB = [fac[e][0] for e in rest if fac[e][1] == 1]
        for X in (E, F):
            v = [fac[e][0] for e in X if fac[e][1] == 0]
            b = [fac[e][0] for e in X if fac[e][1] == 1]
            if len(v) == 2:          # fourth factor of the end is bar v_l, M contains v_l
                MV.append(sub(add(v[0], v[1]), b[0]))
            else:
                MB.append(sub(add(b[0], b[1]), v[0]))
        assert len(MV) == 2 and len(MB) == 2
        cnt += (sorted(MV) == sorted(MB))
    return cnt


def rg(d):
    G = [[None] * d for _ in range(d)]
    for i in range(d):
        for j in range(i, d):
            G[i][j] = G[j][i] = Fr(random.randint(1, 9999), random.randint(1000, 9999)) + (3 if i == j else 0)
    return G


lam = Fr(3, 5)
for d, want, R in ((1, 60, 6), (2, 30, 3), (3, 15, 2)):
    st = defaultdict(int)
    tot = Counter()
    while st['tested'] < want:
        r = lambda: tuple(random.randint(-R, R) for _ in range(d))
        a, b, p, q = r(), r(), r(), r()
        n = (a, add(a, add(p, q)), add(b, p), add(b, q))
        m = (add(a, p), add(a, q), b, add(b, add(p, q)))
        if set(n) & set(m):
            continue
        T = Torus([[Fr(1)]] if d == 1 else rg(d))
        try:
            c, nb = coefficient_order8(T, lam, n, m)
        except ZeroDivisionError:
            continue
        f, nu, cnt = formula_311(T, lam, n, m)
        st['tested'] += 1
        st['different'] += (c != f)
        st['coefficient 0'] += (c == 0)
        tot[trivial_pairs(n, m)] += 1
    print('d=%d' % d, dict(st), 'number of pairs with trivial M -> number of octets:', dict(tot))
