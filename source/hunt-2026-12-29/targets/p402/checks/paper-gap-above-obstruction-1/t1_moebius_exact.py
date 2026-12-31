#!/usr/bin/env python3
"""Exact rational tests of Section 2: (2.1)-(2.11), Lemmas 2.1, 2.2, 2.3.

All arithmetic is in Fractions.  Derivatives are taken with dual numbers a + b*eps,
eps^2 = 0, so that nothing is approximated.  O is a rational orthogonal matrix
(Cayley transform), in half of the cases multiplied by a reflection.
"""
import random
from fractions import Fraction as Fr
from itertools import combinations

random.seed(20261231)


def rf(lo=-9, hi=9, den=7):
    # the denominator is a random number > 1000, so that accidental coincidences
    # (a point equal to a pole) do not occur in practice
    if den < 5:
        return Fr(random.randint(lo * den, hi * den), random.randint(1, den))
    q = random.randint(1001, 1999)
    return Fr(random.randint(lo * q, hi * q), q)


class Dual:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Dual) else Dual(x)

    def __add__(self, o):
        o = Dual.lift(o)
        return Dual(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-Dual.lift(o))

    def __rsub__(self, o):
        return Dual.lift(o) - self

    def __mul__(self, o):
        o = Dual.lift(o)
        return Dual(self.a * o.a, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Dual.lift(o)
        return Dual(self.a / o.a, (self.b * o.a - self.a * o.b) / (o.a * o.a))

    def __rtruediv__(self, o):
        return Dual.lift(o) / self


def dot(u, v):
    s = 0
    for a, b in zip(u, v):
        s = s + a * b
    return s


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def add(u, v):
    return [a + b for a, b in zip(u, v)]


def scal(c, u):
    return [c * a for a in u]


def mv(M, v):
    return [dot(row, v) for row in M]


def mm(A, B):
    Bt = list(zip(*B))
    return [[dot(r, c) for c in Bt] for r in A]


def tr(A):
    return [list(r) for r in zip(*A)]


def eye(n):
    return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]


def inv(A):
    n = len(A)
    M = [list(map(Fr, A[i])) + eye(n)[i] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if M[i][c] != 0)
        M[c], M[p] = M[p], M[c]
        f = M[c][c]
        M[c] = [x / f for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] != 0:
                g = M[i][c]
                M[i] = [x - g * y for x, y in zip(M[i], M[c])]
    return [row[n:] for row in M]


def rand_orth(d, reflect):
    A = [[Fr(0)] * d for _ in range(d)]
    for i in range(d):
        for j in range(i):
            x = rf(-2, 2, 3)
            A[i][j], A[j][i] = x, -x
    I = eye(d)
    P = [[I[i][j] + A[i][j] for j in range(d)] for i in range(d)]
    Q = [[I[i][j] - A[i][j] for j in range(d)] for i in range(d)]
    O = mm(Q, inv(P))
    if reflect:
        O = [[(-x if i == 0 else x) for x in row] for i, row in enumerate(O)]
    assert mm(O, tr(O)) == I
    return O


def J(v):
    n = dot(v, v)
    return [x / n for x in v]


def Rm(v):
    n = dot(v, v)
    d = len(v)
    return [[Fr(int(i == j)) - 2 * v[i] * v[j] / n for j in range(d)] for i in range(d)]


class Moeb:
    def __init__(self, p, q, lam, O):
        self.p, self.q, self.lam, self.O = p, q, lam, O

    def __call__(self, x):
        return add(self.p, scal(self.lam, mv(self.O, J(sub(x, self.q)))))

    def cf(self, x):
        w = sub(x, self.q)
        return self.lam / dot(w, w)

    def orth(self, x):
        return mm(self.O, Rm(sub(x, self.q)))

    def inverse(self):
        return Moeb(self.q, self.p, self.lam, tr(self.O))


def rand_moeb(d):
    return Moeb([rf() for _ in range(d)], [rf() for _ in range(d)],
                abs(rf(1, 5)) + Fr(1, 11), rand_orth(d, random.random() < .5))


def BB(o, t, d):
    return o[d] * t[d + 1] + o[d + 1] * t[d] - 2 * dot(o[:d], t[:d])


def vv(x):
    return list(x) + [dot(x, x), 1]


def Dx(x, k):
    return list(k) + [2 * dot(x, k), 0]


def lift(g, d):
    """matrix of (2.9)"""
    cols = []
    for i in range(d + 2):
        om = [Fr(int(i == j)) for j in range(d + 2)]
        a = scal(BB(om, vv(g.q), d) / g.lam, vv(g.p))
        b = Dx(g.p, mv(g.O, sub(om[:d], scal(om[d + 1], g.q))))
        c = [Fr(0)] * d + [g.lam * om[d + 1], Fr(0)]
        cols.append(add(add(a, b), c))
    return tr(cols)


def wedge(a, b):
    n = len(a)
    return [a[i] * b[j] - a[j] * b[i] for i, j in combinations(range(n), 2)]


def ext2(M):
    n = len(M)
    idx = list(combinations(range(n), 2))
    return [[M[i][k] * M[j][l] - M[i][l] * M[j][k] for (k, l) in idx] for (i, j) in idx]


def kappa_mat(d):
    n = d + 2
    I = eye(n)
    G = [[BB(I[i], I[j], d) for j in range(n)] for i in range(n)]
    return ext2(G), G


def endo(X, G, n):
    """(a^b) om = B(b,om) a - B(a,om) b for X given in coordinates"""
    M = [[Fr(0)] * n for _ in range(n)]
    for c, (i, j) in zip(X, combinations(range(n), 2)):
        if c != 0:
            for k in range(n):
                M[i][k] += c * G[j][k]
                M[j][k] -= c * G[i][k]
    return M


count = {}


def ok(name, cond):
    if not cond:
        raise AssertionError(name)
    count[name] = count.get(name, 0) + 1


def nz(d):
    while True:
        v = [rf() for _ in range(d)]
        if any(v):
            return v


for d in (1, 2, 3, 5):
    n = d + 2
    K2, G = kappa_mat(d)
    # signature of B: in the basis e_{d+1}+e_{d+2}, e_{d+1}-e_{d+2}, e_1..e_d
    f = [[Fr(0)] * d + [Fr(1), Fr(1)], [Fr(0)] * d + [Fr(1), Fr(-1)]] + eye(n)[:d]
    gr = [[BB(a, b, d) for b in f] for a in f]
    ok("signature (1,d+1)", all(gr[i][j] == 0 for i in range(n) for j in range(n) if i != j)
       and gr[0][0] > 0 and all(gr[i][i] < 0 for i in range(1, n)))
    for trial in range(12 if d < 5 else 6):
        v, w = nz(d), nz(d)
        # (2.1)
        z = sub(J(v), J(w))
        ok("(2.1)", dot(z, z) * dot(v, v) * dot(w, w) == dot(sub(v, w), sub(v, w)))
        g1, g2 = rand_moeb(d), rand_moeb(d)
        x, y, xb = nz(d), nz(d), nz(d)
        k, k1 = nz(d), nz(d)
        # (2.2) derivative by dual numbers
        gd = g1([Dual(a, b) for a, b in zip(x, k)])
        ok("(2.2) derivative", [t.b for t in gd] == scal(g1.cf(x), mv(g1.orth(x), k)))
        gi = g1.inverse()
        ok("data of the inverse", gi(g1(x)) == x and g1(gi(x)) == x)
        # (2.3)
        t = sub(g1(x), g1(y))
        ok("(2.3) first", dot(t, t) == g1.cf(x) * g1.cf(y) * dot(sub(x, y), sub(x, y)))
        t = sub(g1(x), g1.p)
        ok("(2.3) second", dot(t, t) == g1.lam ** 2 / dot(sub(x, g1.q), sub(x, g1.q)))
        # Lemma 2.1
        e = sub(g2.p, g1.q)
        lam = g1.lam * g2.lam / dot(e, e)
        O12 = mm(mm(g1.O, Rm(e)), g2.O)
        p12, q12 = g1(g2.p), g2.inverse()(g1.q)
        g12 = Moeb(p12, q12, lam, O12)
        for pt in (x, y, xb, k):
            ok("Lemma 2.1 product", g12(pt) == g1(g2(pt)))
        t = sub(p12, g1.p)
        ok("(2.5) p", dot(t, t) == g1.lam ** 2 / dot(e, e))
        t = sub(q12, g2.q)
        ok("(2.5) q", dot(t, t) == g2.lam ** 2 / dot(e, e))
        # (2.6), (2.7)
        ok("(2.6)a", BB(vv(x), vv(y), d) == dot(sub(x, y), sub(x, y)))
        ok("(2.6)b", BB(vv(y), Dx(x, k), d) == -2 * dot(sub(y, x), k))
        ok("(2.6)c", BB(Dx(x, k), Dx(x, k1), d) == -2 * dot(k, k1))
        o = [Fr(0)] * d + [Fr(1), Fr(0)]
        ok("(2.7)", vv(add(x, k)) == add(add(vv(x), Dx(x, k)), scal(dot(k, k), o)) and BB(vv(x), o, d) == 1)
        # Lemma 2.2
        L1, L2, L12 = lift(g1, d), lift(g2, d), lift(g12, d)
        ok("(2.8)=(2.9)", mv(L1, vv(x)) == scal(1 / g1.cf(x), vv(g1(x))))
        ok("lift preserves B", mm(mm(tr(L1), G), L1) == G)
        ok("lift multiplicative", mm(L1, L2) == L12)
        ok("lift of the inverse", mm(L1, lift(gi, d)) == eye(n))
        # exterior square, bracket, kappa
        a, b, c, ee = ([rf() for _ in range(n)] for _ in range(4))
        X, Y = wedge(a, b), wedge(c, ee)
        kap = dot(X, mv(K2, Y))
        ok("kappa", kap == BB(a, c, d) * BB(b, ee, d) - BB(a, ee, d) * BB(b, c, d))
        MX, MY = endo(X, G, n), endo(Y, G, n)
        br = [[p - q for p, q in zip(r1, r2)] for r1, r2 in zip(mm(MX, MY), mm(MY, MX))]
        ok("bracket", br == endo(add(wedge(mv(MX, c), ee), wedge(c, mv(MX, ee))), G, n))
        A1 = ext2(L1)
        ok("Ad preserves kappa", mm(mm(tr(A1), K2), A1) == K2)
        ok("Ad = conjugation", endo(mv(A1, X), G, n) == mm(mm(L1, MX), inv(L1)))
        # Lemma 2.3: lam^2 Ad(gamma) is a polynomial in lam of degree <= 4;
        # exact interpolation at five values of lam; the coefficients of lam^0 and lam^4 vanish
        nodes = [Fr(1), Fr(2), Fr(3), Fr(5), Fr(7)]
        vals = [ext2(lift(Moeb(g1.p, g1.q, t, g1.O), d)) for t in nodes]
        Vinv = inv([[t ** j for j in range(5)] for t in nodes])
        N = len(A1)
        zero0 = all(sum(Vinv[0][m] * nodes[m] ** 2 * vals[m][i][j] for m in range(5)) == 0
                    for i in range(N) for j in range(N))
        zero4 = all(sum(Vinv[4][m] * nodes[m] ** 2 * vals[m][i][j] for m in range(5)) == 0
                    for i in range(N) for j in range(N))
        non1 = any(sum(Vinv[1][m] * nodes[m] ** 2 * vals[m][i][j] for m in range(5)) != 0
                   for i in range(N) for j in range(N))
        # a sixth value of lam confirms the degree
        t6 = Fr(11)
        v6 = ext2(lift(Moeb(g1.p, g1.q, t6, g1.O), d))
        deg = all(sum(t6 ** jj * sum(Vinv[jj][m] * nodes[m] ** 2 * vals[m][i][j] for m in range(5))
                      for jj in range(5)) == t6 ** 2 * v6[i][j] for i in range(N) for j in range(N))
        ok("Lemma 2.3: no term lam^-2 (and none with lam^2)", zero0 and zero4 and non1 and deg)
        # (2.10)
        def Lx(x, X):
            return [dot(X, mv(K2, wedge(vv(x), Dx(x, eye(d)[i])))) for i in range(d)]
        yb = nz(d)
        lhs = Lx(x, wedge(vv(y), vv(yb)))
        u1, u2 = sub(y, x), sub(yb, x)
        ok("(2.10)", lhs == scal(2 * dot(u1, u1) * dot(u2, u2), sub(J(u1), J(u2))))
        # (2.11)
        gen = [rf() for _ in range(len(X))]
        ok("(2.11)", Lx(g1(x), mv(A1, gen)) == scal(g1.cf(x), mv(g1.orth(x), Lx(x, gen))))
    print("d =", d, "done", flush=True)

for kname, c in count.items():
    print(f"{kname:55s} exact, {c} cases")
print("ALL EXACT TESTS PASSED")
