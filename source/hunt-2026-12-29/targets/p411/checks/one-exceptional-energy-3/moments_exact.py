"""Exact check of M_4 (and of further moments) by enumeration of closed paths.
w is a real trigonometric polynomial with rational (Gaussian) coefficients: dict k -> (re, im).
M_k(w;omega) is a Laurent polynomial in q = exp(2 pi i omega): dict j -> (re, im). Exact rational arithmetic."""
from fractions import Fraction as F
from itertools import product
import random

def cadd(a, b): return (a[0]+b[0], a[1]+b[1])
def cmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def integral(w, shifts):
    """int prod_j w(x+s_j omega) dx as Laurent polynomial in q"""
    cur = {(0, 0): (F(1), F(0))}           # (frequency in x, exponent of q)
    for s in shifts:
        new = {}
        for (k, j), c in cur.items():
            for m, d in w.items():
                key = (k+m, j+m*s)
                new[key] = cadd(new.get(key, (F(0), F(0))), cmul(c, d))
        cur = new
    out = {}
    for (k, j), c in cur.items():
        if k == 0:
            out[j] = cadd(out.get(j, (F(0), F(0))), c)
    return {j: c for j, c in out.items() if c != (0, 0)}

def padd(p, q, mult=1):
    r = dict(p)
    for j, c in q.items():
        r[j] = cadd(r.get(j, (F(0), F(0))), (mult*c[0], mult*c[1]))
    return {j: c for j, c in r.items() if c != (0, 0)}

def moment(w, k):
    tot = {}
    for path in product((-1, 0, 1), repeat=k):
        if sum(path) != 0:
            continue
        pos, sh = 0, []
        for st in path:
            if st == 0:
                sh.append(pos)
            pos += st
        tot = padd(tot, integral(w, sh))
    return tot

def rnd(deg, rng):
    w = {0: (F(rng.randint(-5, 5), 3), F(0))}
    for k in range(1, deg+1):
        c = (F(rng.randint(-6, 6), rng.randint(1, 5)), F(rng.randint(-6, 6), rng.randint(1, 5)))
        w[k] = c
        w[-k] = (c[0], -c[1])
    return w

rng = random.Random(5)
bad = 0
for t in range(40):
    w = rnd(rng.randint(1, 4), rng)
    lhs = moment(w, 4)
    rhs = integral(w, [0, 0, 0, 0])
    rhs = padd(rhs, integral(w, [0, 0]), 8)
    rhs = padd(rhs, integral(w, [0, 1]), 4)
    rhs = padd(rhs, {0: (F(1), F(0))}, 6)
    # int w(x)w(x+omega) has the exponents +m and -m with conjugate coefficients: symmetrise
    if lhs != rhs:
        # w(x)w(x-omega) and w(x)w(x+omega) have the same integral; compare as functions of q
        bad += 1
print("M_4 formula: 40 random trigonometric polynomials, mismatches:", bad)

# M_3: int w^3 + 6 int w ; M_2: int w^2 + 2 ; M_1 = int w
for t in range(10):
    w = rnd(3, rng)
    assert moment(w, 1) == integral(w, [0])
    assert moment(w, 2) == padd(integral(w, [0, 0]), {0: (F(1), F(0))}, 2)
    assert moment(w, 3) == padd(integral(w, [0, 0, 0]), integral(w, [0]), 6)
print("M_1, M_2, M_3 checked")

# M_k(-w) = (-1)^k M_k(w); reflection and translation invariance, k <= 6
for t in range(4):
    w = rnd(2, rng)
    mw = {k: (-c[0], -c[1]) for k, c in w.items()}
    rw = {-k: c for k, c in w.items()}
    for k in range(7):
        a, b, c = moment(w, k), moment(mw, k), moment(rw, k)
        assert b == {j: ((-1)**k*x[0], (-1)**k*x[1]) for j, x in a.items()}
        # reflection: M_k(w(-.);omega) = M_k(w;-omega) = M_k(w;omega)
        assert c == a
print("sign and reflection rules checked for k <= 6")

# Can two different functions have the same M_k for all k <= K without being related by symmetry?  Same distribution and |Fourier| but different: test pair
