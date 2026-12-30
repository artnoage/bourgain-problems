"""Exact computation (integers / quotient rings) of the largest atom of W_m at exact parameters (E*, lambda*).
The claim is  max_g P(W_m = g) <= exp(-2 c0 m)  with an absolute c0, for every (E*, lambda*), lambda* != 0.
Here we look at the most degenerate parameters: z = 2 lambda* with small groups (finite, or virtually free).
Entries are kept in Q(alpha) = Q[t]/(p(t)), so all equalities are exact."""
from fractions import Fraction as Fr
from collections import Counter
from itertools import product

class Num:
    """element of Q[t]/(p), p monic with rational coefficients (low degree first, without the leading 1)."""
    __slots__ = ("c",)
    p = ()
    def __init__(self, c):
        self.c = tuple(c)
    @classmethod
    def const(cls, a):
        return cls([Fr(a)] + [Fr(0)] * (len(cls.p) - 1))
    def __add__(self, o): return Num(a + b for a, b in zip(self.c, o.c))
    def __sub__(self, o): return Num(a - b for a, b in zip(self.c, o.c))
    def __neg__(self): return Num(-a for a in self.c)
    def __mul__(self, o):
        d = len(Num.p)
        r = [Fr(0)] * (2 * d - 1)
        for i, a in enumerate(self.c):
            if a:
                for j, b in enumerate(o.c):
                    r[i + j] += a * b
        for k in range(2 * d - 2, d - 1, -1):
            if r[k]:
                for j in range(d):
                    r[k - d + j] -= r[k] * Num.p[j]
        return Num(r[:d])
    def __eq__(self, o): return self.c == o.c
    def __hash__(self): return hash(self.c)

def atoms(p, E, lam, mmax):
    """p: monic polynomial of alpha (low degree first, no leading coefficient); E, lam: coefficient lists."""
    Num.p = tuple(Fr(x) for x in p)
    d = len(p)
    pad = lambda v: Num([Fr(x) for x in v] + [Fr(0)] * (d - len(v)))
    E, lam = pad(E), pad(lam)
    one, zero = Num.const(1), Num.const(0)
    letters = [(E - lam, -one, one, zero), (E + lam, -one, one, zero)]
    cur = Counter({(one, zero, zero, one): 1})
    out = []
    for m in range(1, mmax + 1):
        new = Counter()
        for (a, b, c, dd), k in cur.items():
            for (e, f, g, h) in letters:
                new[(a * e + b * g, a * f + b * h, c * e + dd * g, c * f + dd * h)] += k
        cur = new
        out.append(max(cur.values()) / 2 ** m)
    return out

import math
tests = {
    "E=0, lam=1/2 (z=1, SL2(Z))": ([0], [0], [Fr(1, 2)]),
    "E=1/2, lam=1/2": ([0], [Fr(1, 2)], [Fr(1, 2)]),
    "E=0, lam=1": ([0], [0], [1]),
    "E=1, lam=1 (letters of finite order)": ([0], [1], [1]),
    "E=0, lam=1/4 (z=1/2)": ([0], [0], [Fr(1, 4)]),
    "E=0, lam=i/2 (z=i)": ([1, 0], [0], [0, Fr(1, 2)]),
    "E=0, lam=1/sqrt2 (z=sqrt2)": ([Fr(-1, 2), 0], [0], [0, 1]),
    "E=0, z=golden": ([-1, -1], [0], [0, Fr(1, 2)]),
    "E=0, z=i*golden^-1 : z^2 = -(3-sqrt5)/2": ([1, 0, 3, 0], [0], [0, Fr(1, 2)]),
    "E=0, z=sqrt(-1)*sqrt2": ([2, 0], [0], [0, Fr(1, 2)]),
    "E=0, z=sqrt(-3)": ([3, 0], [0], [0, Fr(1, 2)]),
}
for name, (p, E, lam) in tests.items():
    a = atoms(p, E, lam, 14)
    print(f"{name:45s} max atom at m=6,10,14: {a[5]:.4f} {a[9]:.4f} {a[13]:.4f}   rate(10->14) = {-(math.log(a[13]) - math.log(a[9])) / 4:.4f}")
print("claimed rate: 1/194400 per letter")
