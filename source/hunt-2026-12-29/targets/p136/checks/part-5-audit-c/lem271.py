"""Lemma 27.1, independent checks (exact arithmetic).

(1) Computer algebra: every configuration with (27.1) and sum 0 is, up to a renumbering of the n_c,
        n_c = a m_c + b (m_{c+1} - m_{c-1}),   a^2 + 3 b^2 = 1      (a = cos phi, b = sin phi / sqrt 3).
    With the Gram numbers g11,g12,g22 of m_1,m_2 as symbols the numerator of sum 1/D is reduced modulo a^2+3b^2-1.
(2) Lattice test without any parametrization: ALL pairs of disjoint triples in a box of Z^d (d=1,2,3) with equal sums and
    equal second moments; sum 1/D for random rational symmetric (also indefinite) forms b.
(3) The structure used in my second proof: rows and columns of a_{c,k}=m_k-n_c have the same product of linear forms,
    a_{c,k} = t_{c,k} l_e, e = Latin square, 1/D_{c,k} = t_{c,k}/b(l_e',l_e''), and the partial sums over each class vanish.
"""
import itertools, random, sys
from fractions import Fraction as Fr
from collections import defaultdict
import sympy as sp

random.seed(20261231)


def part1():
    a, b, g11, g12, g22 = sp.symbols('a b g11 g12 g22')
    # vectors as coordinates with respect to m_1, m_2 ; m_3 = -m_1-m_2
    m = {1: sp.Matrix([1, 0]), 2: sp.Matrix([0, 1]), 3: sp.Matrix([-1, -1])}
    idx = lambda j: (j - 1) % 3 + 1
    n = {c: a * m[c] + b * (m[idx(c + 1)] - m[idx(c - 1)]) for c in (1, 2, 3)}
    G = sp.Matrix([[g11, g12], [g12, g22]])
    # second moments
    S = sum((n[c] * n[c].T for c in n), sp.zeros(2)) - sum((m[k] * m[k].T for k in m), sp.zeros(2))
    S = S.applyfunc(lambda e: sp.rem(sp.expand(e), a**2 + 3 * b**2 - 1, a))
    print('second moments difference mod (a^2+3b^2-1):', S.tolist())
    D = {}
    for c in n:
        i, j = [t for t in (1, 2, 3) if t != c]
        for k in m:
            D[c, k] = sp.expand(((n[i] - m[k]).T * G * (n[j] - m[k]))[0])
    keys = list(D)
    ok = True
    for cls in range(3):
        ks = [x for x in keys if (x[0] + x[1]) % 3 == cls]
        num = sum(sp.prod([D[y] for y in ks if y != x]) for x in ks)
        r = sp.rem(sp.expand(num), a**2 + 3 * b**2 - 1, a)
        r = sp.expand(r)
        ok &= (r == 0)
        print('class c+k =', cls, 'mod 3: numerator of the partial sum of 1/D reduces to', r)
    print('part 1:', 'proved by computer algebra' if ok else 'FAILED')


def triples_by_moments(box, d):
    pts = list(itertools.product(range(-box, box + 1), repeat=d))
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(pts, 3):
        s = tuple(sum(p[i] for p in t) for i in range(d))
        q = tuple(sum(p[i] * p[j] for p in t) for i in range(d) for j in range(i, d))
        buckets[s, q].append(t)
    return buckets


def bil(b, x, y):
    d = len(x)
    return sum(b[i][j] * x[i] * y[j] for i in range(d) for j in range(d))


def randform(d):
    b = [[None] * d for _ in range(d)]
    for i in range(d):
        for j in range(i, d):
            b[i][j] = b[j][i] = Fr(random.randint(-10**6, 10**6), random.randint(1, 10**6))
    return b


def sub(x, y):
    return tuple(p - q for p, q in zip(x, y))


def check_config(n, m, b):
    """returns (sum of the nine inverses, structure ok)"""
    d = len(n[0])
    D = {}
    for c in range(3):
        i, j = [t for t in range(3) if t != c]
        for k in range(3):
            D[c, k] = bil(b, sub(n[i], m[k]), sub(n[j], m[k]))
    if any(v == 0 for v in D.values()):
        return None
    total = sum(1 / v for v in D.values())
    # Latin square of directions
    A = {(c, k): sub(m[k], n[c]) for c in range(3) for k in range(3)}

    def parallel(u, v):
        return all(u[i] * v[j] == u[j] * v[i] for i in range(d) for j in range(d))
    # find a decomposition into three permutations, each with parallel vectors
    perms = list(itertools.permutations(range(3)))
    even = [p for p in perms if p in ((0, 1, 2), (1, 2, 0), (2, 0, 1))]
    odd = [p for p in perms if p not in even]
    good = False
    for fam in (even, odd):
        if all(parallel(A[0, p[0]], A[1, p[1]]) and parallel(A[1, p[1]], A[2, p[2]]) and
               parallel(A[0, p[0]], A[2, p[2]]) for p in fam):
            good = True
            for p in fam:
                if sum(1 / D[c, p[c]] for c in range(3)) != 0:
                    good = False
    return total, good


def part2():
    for d, box in ((1, 14), (2, 4), (3, 1), (3, 2)):
        if (d, box) == (3, 2):
            # too many points for all triples; random sample of points
            pts = random.sample(list(itertools.product(range(-2, 3), repeat=3)), 75)
            buckets = defaultdict(list)
            for t in itertools.combinations(pts, 3):
                s = tuple(sum(p[i] for p in t) for i in range(d))
                q = tuple(sum(p[i] * p[j] for p in t) for i in range(d) for j in range(i, d))
                buckets[s, q].append(t)
        else:
            buckets = triples_by_moments(box, d)
        cnt = bad = badstruct = zero = 0
        for key, L in buckets.items():
            for t1, t2 in itertools.combinations(L, 2):
                if set(t1) & set(t2):
                    continue
                b = randform(d)
                r = check_config(t1, t2, b)
                if r is None:
                    zero += 1
                    continue
                cnt += 1
                bad += (r[0] != 0)
                badstruct += (not r[1])
        print(f'd={d} box={box}: configurations {cnt}, sum != 0: {bad}, Latin square structure violated: {badstruct}, '
              f'skipped because some D=0: {zero}')
        sys.stdout.flush()


def part3():
    """converse test: only sum n = sum m and sum omega equal, second moments different: the sum is in general not 0"""
    b = [[Fr(1), Fr(0)], [Fr(0), Fr(0)]]
    cnt = nz = 0
    pts = list(itertools.product(range(-2, 3), repeat=2))
    G = [[Fr(7, 3), Fr(5, 11)], [Fr(5, 11), Fr(13, 7)]]
    while cnt < 2000:
        n = [random.choice(pts) for _ in range(3)]
        m = [random.choice(pts) for _ in range(2)]
        m3 = tuple(sum(p[i] for p in n) - sum(p[i] for p in m) for i in range(2))
        m = m + [m3]
        if set(n) & set(m):
            continue
        S = [[sum(p[i] * p[j] for p in n) - sum(p[i] * p[j] for p in m) for j in range(2)] for i in range(2)]
        if all(S[i][j] == 0 for i in range(2) for j in range(2)):
            continue
        # choose a form with tr(b S)=0
        g11, g12 = Fr(random.randint(1, 99), 7), Fr(random.randint(1, 99), 11)
        if S[1][1] == 0:
            continue
        g22 = -(g11 * S[0][0] + 2 * g12 * S[0][1]) / S[1][1]
        b = [[g11, g12], [g12, g22]]
        r = check_config(n, m, b)
        if r is None:
            continue
        cnt += 1
        nz += (r[0] != 0)
    print(f'only tr(bS)=0, S != 0: {cnt} random configurations, sum of the inverses != 0 in {nz} of them')


part1()
part2()
part3()
