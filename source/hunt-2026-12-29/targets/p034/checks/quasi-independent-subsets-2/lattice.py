"""Exact arithmetic with subgroups of a finitely generated abelian group Z^m / R.

A subgroup U of Z^m/R is represented by its preimage in Z^m, a lattice containing R,
stored as a row Hermite normal form (tuple of tuples of Python ints).
"""
from itertools import product


def hnf(rows, m):
    rows = [list(r) for r in rows if any(r)]
    out = []
    col = 0
    while rows and col < m:
        while True:
            nz = [r for r in rows if r[col] != 0]
            if not nz:
                break
            piv = min(nz, key=lambda r: abs(r[col]))
            done = True
            for r in rows:
                if r is not piv and r[col] != 0:
                    q = r[col] // piv[col]
                    for j in range(col, m):
                        r[j] -= q * piv[j]
                    if r[col] != 0:
                        done = False
            if done:
                if piv[col] < 0:
                    for j in range(m):
                        piv[j] = -piv[j]
                out.append((col, piv))
                rows = [r for r in rows if r is not piv]
                break
        rows = [r for r in rows if any(r)]
        col += 1
    # reduce above pivots
    k = len(out)
    for i in range(k):
        c, p = out[i]
        for i2 in range(i):
            r = out[i2][1]
            q = r[c] // p[c]
            if q:
                for j in range(m):
                    r[j] -= q * p[j]
    return tuple(tuple(r) for _, r in out)


def pivots(H):
    res = []
    for r in H:
        for j, x in enumerate(r):
            if x:
                res.append((j, x))
                break
    return res


def member(H, v):
    v = list(v)
    m = len(v)
    for r in H:
        c = next(j for j, x in enumerate(r) if x)
        if v[c] % r[c]:
            return False
        q = v[c] // r[c]
        if q:
            for j in range(c, m):
                v[j] -= q * r[j]
    return not any(v)


def subset(H1, H2):
    return all(member(H2, r) for r in H1)


def index(H1, H2):
    """|H1/H2| for H2 subset H1 of finite index."""
    p1, p2 = pivots(H1), pivots(H2)
    assert [c for c, _ in p1] == [c for c, _ in p2], "infinite index"
    a = b = 1
    for _, x in p1:
        a *= x
    for _, x in p2:
        b *= x
    assert b % a == 0
    return b // a


def add(H1, H2, m):
    return hnf(list(H1) + list(H2), m)


def scale(H, k):
    return [[k * x for x in r] for r in H]


class Group:
    """Z^m / R"""

    def __init__(self, m, R=()):
        self.m = m
        self.R = hnf(R, m)

    def span(self, vecs):
        return hnf(list(vecs) + list(self.R), self.m)

    def mult(self, H, k):
        """k*U for the subgroup U with preimage H"""
        return hnf(scale(H, k) + list(self.R), self.m)

    def zero(self):
        return self.R

    def is_zero(self, v):
        return member(self.R, v)


def factor(n):
    res = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            res.append(d)
            n //= d
        d += 1
    if n > 1:
        res.append(n)
    return res


def quotient_basis(G, W, V, p):
    """elements y_1..y_d of W whose images are a basis of the F_p-space W/V"""
    ys = []
    cur = V
    for r in W:
        if not member(cur, r):
            ys.append(tuple(r))
            cur = hnf(list(cur) + [r], G.m)
    assert index(W, V) == p ** len(ys)
    return ys


def coords(V, ys, p, v):
    """coordinates of v in W modulo V with respect to the basis ys"""
    for c in product(range(p), repeat=len(ys)):
        w = list(v)
        for ci, y in zip(c, ys):
            if ci:
                for j in range(len(w)):
                    w[j] -= ci * y[j]
        if member(V, w):
            return c
    raise AssertionError("not in W")


_cache = {}


def subspaces(p, d):
    """all subspaces of F_p^d as (dim, frozenset of vectors, basis)"""
    key = (p, d)
    if key in _cache:
        return _cache[key]
    from itertools import combinations
    res = []
    for k in range(d + 1):
        for piv in combinations(range(d), k):
            free = []
            for i, c in enumerate(piv):
                for j in range(c + 1, d):
                    if j not in piv:
                        free.append((i, j))
            for vals in product(range(p), repeat=len(free)):
                M = [[0] * d for _ in range(k)]
                for i, c in enumerate(piv):
                    M[i][c] = 1
                for (i, j), x in zip(free, vals):
                    M[i][j] = x
                vecs = set()
                for co in product(range(p), repeat=k):
                    vecs.add(tuple(sum(co[i] * M[i][j] for i in range(k)) % p for j in range(d)))
                res.append((k, frozenset(vecs), tuple(tuple(r) for r in M)))
    _cache[key] = res
    return res
