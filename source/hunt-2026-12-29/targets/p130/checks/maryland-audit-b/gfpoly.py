"""
Polynomials with coefficients in Q(i), represented modulo a 62-bit prime P = 1 mod 4 in both
embeddings i -> r and i -> -r.  All identities tested below are polynomial identities with rational
coefficients; an identity which is false over Q(i) survives modulo a random large prime with negligible
probability.  (Exact algebra, no rounding.)
"""
import random
from flint import nmod_mpoly_ctx, Ordering


def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


P = 2 ** 61 + 1
while not (P % 4 == 1 and is_prime(P)):
    P += 2
_g = 2
while pow(_g, (P - 1) // 2, P) != P - 1:
    _g += 1
RI = pow(_g, (P - 1) // 4, P)          # r with r^2 = -1
assert RI * RI % P == P - 1


def inv(a):
    return pow(a % P, P - 2, P)


class Q:
    """element of Q(i) mod P in both embeddings"""
    __slots__ = ("a", "b")

    def __init__(self, a, b=None):
        self.a = a % P
        self.b = (a if b is None else b) % P

    @staticmethod
    def make(re_num, re_den=1, im_num=0, im_den=1):
        x = re_num * inv(re_den) % P
        y = im_num * inv(im_den) % P
        return Q(x + RI * y, x - RI * y)

    def __mul__(self, o):
        return Q(self.a * o.a, self.b * o.b)

    def __add__(self, o):
        return Q(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return Q(self.a - o.a, self.b - o.b)

    def __neg__(self):
        return Q(-self.a, -self.b)

    def inv(self):
        return Q(inv(self.a), inv(self.b))

    def conj(self):
        return Q(self.b, self.a)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def iszero(self):
        return self.a == 0 and self.b == 0


ONE = Q(1)
ZERO = Q(0)
IM = Q(RI, -RI)


class Ring:
    def __init__(self, names):
        self.names = names
        self.ctx = nmod_mpoly_ctx.get(names, P, Ordering.degrevlex)
        self.nv = len(names)
        self.gens = [Pol(self, x, x) for x in self.ctx.gens()]
        self.zero = Pol(self, self.ctx.constant(0), self.ctx.constant(0))
        self.one = Pol(self, self.ctx.constant(1), self.ctx.constant(1))

    def const(self, q):
        return Pol(self, self.ctx.constant(q.a), self.ctx.constant(q.b))

    def from_dict(self, d):
        return Pol(self, self.ctx.from_dict({m: c.a for m, c in d.items() if c.a}),
                   self.ctx.from_dict({m: c.b for m, c in d.items() if c.b}))


class Pol:
    __slots__ = ("R", "f", "g")

    def __init__(self, R, f, g):
        self.R, self.f, self.g = R, f, g

    def __add__(self, o):
        return Pol(self.R, self.f + o.f, self.g + o.g)

    def __sub__(self, o):
        return Pol(self.R, self.f - o.f, self.g - o.g)

    def __neg__(self):
        return Pol(self.R, -self.f, -self.g)

    def __mul__(self, o):
        if isinstance(o, Q):
            return Pol(self.R, self.f * o.a, self.g * o.b)
        return Pol(self.R, self.f * o.f, self.g * o.g)

    def __pow__(self, k):
        return Pol(self.R, self.f ** k, self.g ** k)

    def diff(self, i):
        return Pol(self.R, self.f.derivative(i), self.g.derivative(i))

    def __eq__(self, o):
        return self.f == o.f and self.g == o.g

    def iszero(self):
        return self == self.R.zero

    def terms(self):
        a = {tuple(int(t) for t in m): int(c) for m, c in self.f.terms()}
        b = {tuple(int(t) for t in m): int(c) for m, c in self.g.terms()}
        for m in set(a) | set(b):
            yield m, Q(a.get(m, 0), b.get(m, 0))

    def filter(self, pred):
        return self.R.from_dict({m: c for m, c in self.terms() if pred(m)})

    def nterms(self):
        return len(self.f)

    def degs(self):
        return sorted({sum(int(t) for t in m) for m in self.f.monoms()})


def rat(q):
    """random small rational as Q"""
    return Q.make(random.randint(-9, 9), random.randint(1, 7))


def ratc():
    return Q.make(random.randint(-9, 9), random.randint(1, 7), random.randint(-9, 9), random.randint(1, 7))
