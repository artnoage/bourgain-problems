"""Lemma 27.1 for d >= 2 reduces to the case d = 1 (test of the structure used in the second proof in AUDIT-PART-5-C.md).
For all pairs of triples without common index with (27.1) in a box of Z^2, Z^3:
 (1) for random linear forms xi: the products over a row and over a column of a_{c,k}(xi) = xi(m_k) - xi(n_c) are all equal;
 (2) there is a partition of the nine pairs (c,k) into three permutations such that for every b and every xi the quotient
     D_{c,k}[b] / D_{c,k}[xi x xi] is constant on each of the three permutations;
 (3) the sums of 1/D_{c,k}[xi x xi] over each of these permutations vanish (this is the case d = 1), so also those of 1/D_{c,k}[b].
Exact rational arithmetic."""
import itertools, random
from fractions import Fraction as Fr
random.seed(11)
PERM = list(itertools.permutations(range(3)))
PART = [tuple(tuple((c, (s * c + r) % 3) for c in range(3)) for r in range(3)) for s in (1, 2)]   # the two Latin squares


def pairs(d, box):
    pts = list(itertools.product(range(-box, box + 1), repeat=d))
    by = {}
    for t in itertools.combinations_with_replacement(pts, 3):
        s = tuple(sum(x[i] for x in t) for i in range(d))
        q = tuple(sum(x[i] * x[j] for x in t) for i in range(d) for j in range(i, d))
        by.setdefault((s, q), []).append(t)
    for L in by.values():
        for a, b in itertools.combinations(L, 2):
            if not set(a) & set(b):
                yield a, b


def Dtab(b, n, m):
    d = len(b)
    f = lambda x, y: sum(b[i][j] * x[i] * y[j] for i in range(d) for j in range(d))
    D = {}
    for c in range(3):
        i, j = [r for r in range(3) if r != c]
        for k in range(3):
            D[c, k] = f([p - q for p, q in zip(n[i], m[k])], [p - q for p, q in zip(n[j], m[k])])
    return D


for d, box in ((2, 3), (3, 1), (3, 2)):
    tot = bad = 0
    L = list(pairs(d, box))
    if len(L) > 1500:
        L = random.sample(L, 1500)
    for n, m in L:
        while True:
            xi = [Fr(random.randint(-10**4, 10**4), random.randint(1, 99)) for _ in range(d)]
            a = [[sum(x * (q - p) for x, p, q in zip(xi, n[c], m[k])) for k in range(3)] for c in range(3)]
            if all(a[c][k] for c in range(3) for k in range(3)):
                break
        prods = {a[c][0] * a[c][1] * a[c][2] for c in range(3)} | {a[0][k] * a[1][k] * a[2][k] for k in range(3)}
        b1 = [[x * y for y in xi] for x in xi]
        while True:
            b = [[Fr(0)] * d for _ in range(d)]
            for i in range(d):
                for j in range(i, d):
                    b[i][j] = b[j][i] = Fr(random.randint(-10**4, 10**4), random.randint(1, 99))
            D, D1 = Dtab(b, n, m), Dtab(b1, n, m)
            if all(D.values()):
                break
        ok = len(prods) == 1
        good = [P for P in PART if all(len({D[x] / D1[x] for x in cl}) == 1 for cl in P)]
        ok &= len(good) >= 1 and all(sum(1 / D1[x] for x in cl) == 0 == sum(1 / D[x] for x in cl) for cl in good[0])
        tot += 1
        bad += not ok
    print('d =', d, 'box', box, ' pairs of triples tested:', tot, ' failures:', bad)
