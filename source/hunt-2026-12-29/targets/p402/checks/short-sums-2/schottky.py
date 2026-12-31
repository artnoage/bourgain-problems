"""Schottky groups with rational data (matrices in GL2+(Q), Moebius action). Exact arithmetic with Fractions."""
from fractions import Fraction as F


def mul(A, B):
    return (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3])


def inv(A):
    d = A[0]*A[3]-A[1]*A[2]
    return (A[3]/d, -A[1]/d, -A[2]/d, A[0]/d)


def det(A):
    return A[0]*A[3]-A[1]*A[2]


def act(A, x):
    return (A[0]*x+A[1])/(A[2]*x+A[3])


def der(A, x):
    return det(A)/(A[2]*x+A[3])**2


def pole(A):
    return -A[3]/A[2]


def lam(A):
    return det(A)/A[2]**2


def act_c(A, z):
    """action on z=(x,y) in the upper half-plane, exact"""
    x, y = z
    den = (A[2]*x+A[3])**2+(A[2]*y)**2
    re = ((A[0]*x+A[1])*(A[2]*x+A[3])+A[0]*A[2]*y*y)/den
    return (re, det(A)*y/den)


class Schottky:
    """discs: list of (centre, radius) for a=0..2r-1; bar(a)=a+r mod 2r; twist[a]=(c,s), c^2-s^2=1 (hyperbolic twist)"""

    def __init__(self, discs, twists):
        self.n = len(discs)
        self.r = self.n//2
        self.discs = [(F(c), F(R)) for c, R in discs]
        for i in range(self.n):
            for j in range(i):
                (c1, r1), (c2, r2) = self.discs[i], self.discs[j]
                assert abs(c1-c2) > r1+r2
        self.g = [None]*self.n
        for a in range(self.r):
            b = a+self.r
            (ca, ra), (cb, rb) = self.discs[a], self.discs[b]
            Aa = (ra, ca, F(0), F(1))
            Abinv = inv((rb, cb, F(0), F(1)))
            Jm = (F(0), F(-1), F(1), F(0))
            c, s = map(F, twists[a])
            assert c*c-s*s == 1
            N = (c, s, s, c)
            self.g[a] = mul(mul(Aa, Jm), mul(N, Abinv))
            self.g[b] = inv(self.g[a])
        self.I = [(c-R, c+R) for c, R in self.discs]
        # check gamma_a(exterior of D_bar a)=D_a on boundary points and at infinity
        for a in range(self.n):
            ab = self.bar(a)
            lo, hi = self.I[ab]
            im = sorted([act(self.g[a], lo), act(self.g[a], hi)])
            assert tuple(im) == self.I[a]
            inf = self.g[a][0]/self.g[a][2]
            assert self.I[a][0] < inf < self.I[a][1]

    def bar(self, a):
        return (a+self.r) % self.n

    def rev(self, w):
        return tuple(self.bar(a) for a in reversed(w))

    def mat(self, w):
        M = (F(1), F(0), F(0), F(1))
        for a in w:
            M = mul(M, self.g[a])
        return M

    def interval(self, w):
        M = self.mat(w[:-1])
        lo, hi = self.I[w[-1]]
        x, y = act(M, lo), act(M, hi)
        assert x < y
        return x, y

    def words(self, n):
        out = [(a,) for a in range(self.n)]
        yield from out
        for _ in range(n-1):
            out = [w+(b,) for w in out for b in range(self.n) if b != self.bar(w[-1])]
            yield from out


def example(which=0):
    if which == 0:
        return Schottky([(-6, 1), (-2, 1), (2, 1), (7, 1)], [(F(5, 4), F(3, 4)), (F(13, 12), F(-5, 12))])
    if which == 1:
        return Schottky([(0, 1), (F(5, 2), 1), (5, F(3, 4)), (-3, F(3, 2))], [(1, 0), (F(5, 3), F(4, 3))])
    if which == 2:
        return Schottky([(0, F(1, 2)), (3, F(5, 4)), (F(-3, 2), F(3, 4)), (F(3, 2), F(1, 8)), (-4, 1), (6, F(1, 2))],
                        [(F(5, 4), F(-3, 4)), (1, 0), (F(17, 8), F(15, 8))])
