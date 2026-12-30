"""
Exact algebra of the monomials e_mu = z^(l) y^m of Section 4.1 (the note, version 9), used for the tests.

A series is a dict {(l, m): coeff}, l, m tuples of length N, coeff Fraction (or complex pair of Fractions).
Complex rationals are represented by the class Q (Gaussian rationals).
"""
from fractions import Fraction as Fr
from math import comb
import itertools, random, math


class Q:
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.a * o.a - self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def inv(self):
        d = self.a * self.a + self.b * self.b
        return Q(self.a / d, -self.b / d)

    def conj(self):
        return Q(self.a, -self.b)

    def iszero(self):
        return self.a == 0 and self.b == 0

    def __eq__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return self.a == o.a and self.b == o.b

    def absf(self):
        return math.hypot(float(self.a), float(self.b))

    def __repr__(self):
        return f"({self.a}+{self.b}i)"


I = Q(0, 1)


def add(A, B, f=1):
    C = dict(A)
    for k, v in B.items():
        w = C.get(k)
        nv = v * f if w is None else w + v * f
        if nv.iszero():
            C.pop(k, None)
        else:
            C[k] = nv
    return C


def scal(A, f):
    return {k: v * f for k, v in A.items() if not (v * f).iszero()}


def mul(A, B, vs):
    """product with formula (4.2), vs = varsigma (Fraction)"""
    C = {}
    for (l, m), a in A.items():
        for (l2, m2), b in B.items():
            ab = a * b
            n = len(l)
            L = tuple(l[j] + l2[j] for j in range(n))
            c = [(abs(l[j]) + abs(l2[j]) - abs(l[j] + l2[j])) // 2 for j in range(n)]
            M = [m[j] + m2[j] for j in range(n)]
            for qs in itertools.product(*[range(cj + 1) for cj in c]):
                f = Fr(1)
                for j in range(n):
                    f *= comb(c[j], qs[j]) * vs ** qs[j]
                key = (L, tuple(M[j] + qs[j] for j in range(n)))
                old = C.get(key)
                C[key] = ab * f if old is None else old + ab * f
    return {k: v for k, v in C.items() if not v.iszero()}


def unit(N):
    z = (0,) * N
    return {(z, z): Q(1)}


def zk(N, k):
    l = [0] * N
    l[k] = 1
    return {(tuple(l), (0,) * N): Q(1)}


def zbk(N, k):
    l = [0] * N
    l[k] = -1
    return {(tuple(l), (0,) * N): Q(1)}


def yk(N, k):
    m = [0] * N
    m[k] = 1
    return {((0,) * N, tuple(m)): Q(1)}


def br_y(k, F, Ik):
    """{y_k, F} by (4.3)"""
    out = {}
    for (l, m), a in F.items():
        if l[k] != 0:
            out[(l, m)] = a * Q(0, -Fr(l[k]) / Ik)
    return out


def br_z(k, F, Ik, vs):
    """{z_k, F} by (4.3)"""
    out = {}
    N = len(next(iter(F))[0]) if F else 0
    for (l, m), a in F.items():
        if m[k] > 0:
            mm = list(m)
            mm[k] -= 1
            t = mul(zk(N, k), {(l, tuple(mm)): a * Q(0, Fr(m[k]) / Ik)}, vs)
            out = add(out, t)
        if l[k] < 0:
            ll = list(l)
            ll[k] += 1
            out = add(out, {(tuple(ll), m): a * Q(0, vs * (-l[k]) / Ik)})
    return out


def br_zb(k, F, Ik, vs):
    out = {}
    N = len(next(iter(F))[0]) if F else 0
    for (l, m), a in F.items():
        if m[k] > 0:
            mm = list(m)
            mm[k] -= 1
            t = mul(zbk(N, k), {(l, tuple(mm)): a * Q(0, -Fr(m[k]) / Ik)}, vs)
            out = add(out, t)
        if l[k] > 0:
            ll = list(l)
            ll[k] -= 1
            out = add(out, {(tuple(ll), m): a * Q(0, -vs * (l[k]) / Ik)})
    return out


def XF(F, Is, vs):
    """vector field as dict x -> series, x = ('z',k), ('zb',k), ('y',k)"""
    N = len(Is)
    X = {}
    for k in range(N):
        X[("z", k)] = br_z(k, F, Is[k], vs)
        X[("zb", k)] = br_zb(k, F, Is[k], vs)
        X[("y", k)] = br_y(k, F, Is[k])
    return X


def pb(F, G, Is, vs):
    """{F,G}: derivation in the first argument: sum over factors"""
    N = len(Is)
    X = XF(G, Is, vs)
    return trir(F, X, vs)


def factors(l, m):
    fs = []
    for k in range(len(l)):
        if l[k] > 0:
            fs += [("z", k)] * l[k]
        if l[k] < 0:
            fs += [("zb", k)] * (-l[k])
        fs += [("y", k)] * m[k]
    return fs


def remove(l, m, xs):
    l = list(l)
    m = list(m)
    for (t, k) in xs:
        if t == "z":
            l[k] -= 1
        elif t == "zb":
            l[k] += 1
        else:
            m[k] -= 1
    return (tuple(l), tuple(m))


def trir(F, X, vs):
    """sum_mu F_mu sum_{x'} (e_mu/x') X_{x'}"""
    out = {}
    for (l, m), a in F.items():
        for x in set(factors(l, m)):
            mult = factors(l, m).count(x)
            rest = {remove(l, m, [x]): a * mult}
            if X.get(x):
                out = add(out, mul(rest, X[x], vs))
    return out


def subst(F, u, vs):
    """F o (id+u), as polynomial"""
    out = {}
    N = None
    for (l, m), a in F.items():
        N = len(l)
        P = {((0,) * N, (0,) * N): a}
        for x in factors(l, m):
            t, k = x
            base = zk(N, k) if t == "z" else zbk(N, k) if t == "zb" else yk(N, k)
            P = mul(P, add(base, u.get(x, {})), vs)
        out = add(out, P)
    return out


# --- comparison with polynomials in z, zbar -------------------------------------------------

def topoly(F, vs):
    """convert to a polynomial in z, zbar: dict {(a,b): coeff}, a,b exponent tuples"""
    out = {}
    for (l, m), c in F.items():
        N = len(l)
        P = {(tuple(max(x, 0) for x in l), tuple(max(-x, 0) for x in l)): c}
        for k in range(N):
            for _ in range(m[k]):
                R = {}
                for (a, b), v in P.items():
                    a1 = list(a)
                    b1 = list(b)
                    a1[k] += 1
                    b1[k] += 1
                    key = (tuple(a1), tuple(b1))
                    R[key] = R.get(key, Q(0)) + v * (1 / vs)
                    R[(a, b)] = R.get((a, b), Q(0)) + v * (-1 / vs)
                P = R
        for k2, v in P.items():
            out[k2] = out.get(k2, Q(0)) + v
    return {k: v for k, v in out.items() if not v.iszero()}


def pbpoly(F, G, Is, vs):
    out = {}
    N = len(Is)
    for (a, b), f in F.items():
        for (c, d), g in G.items():
            for k in range(N):
                w = a[k] * d[k] - b[k] * c[k]
                if w == 0:
                    continue
                aa = [a[j] + c[j] for j in range(N)]
                bb = [b[j] + d[j] for j in range(N)]
                aa[k] -= 1
                bb[k] -= 1
                key = (tuple(aa), tuple(bb))
                out[key] = out.get(key, Q(0)) + f * g * Q(0, vs * w / Is[k])
    return {k: v for k, v in out.items() if not v.iszero()}


def randmono(N, rng, maxl=3, maxm=2, dens=0.7):
    l = tuple(rng.randint(-maxl, maxl) if rng.random() < dens else 0 for _ in range(N))
    m = tuple(rng.randint(0, maxm) if rng.random() < dens else 0 for _ in range(N))
    return (l, m)


def randseries(N, rng, nterms, maxl=3, maxm=2, size=1, real=False):
    F = {}
    for _ in range(nterms):
        mu = randmono(N, rng, maxl, maxm)
        c = Q(Fr(rng.randint(-9, 9), rng.randint(1, 9)) * size, Fr(rng.randint(-9, 9), rng.randint(1, 9)) * size)
        if c.iszero():
            continue
        F[mu] = c
        if real:
            mub = (tuple(-x for x in mu[0]), mu[1])
            if mub == mu:
                F[mu] = Q(c.a, 0)
                if c.a == 0:
                    F.pop(mu)
            else:
                F[mub] = c.conj()
    return F
