"""Tests of python-flint 0.9.0: containment of the operations used by the two ball programs, nan, constructor arb(m,r)."""
import random, sys
from fractions import Fraction as Fr
from flint import arb, fmpq, ctx
import flint
print("python-flint", flint.__version__, "FLINT", flint.__FLINT_VERSION__)
random.seed(5)
def ends(x):
    """exact lower and upper end points of a finite ball as fractions, computed from mid and rad (dyadic)"""
    m, r = x.mid(), x.rad()
    f = lambda y: (lambda man, ex: Fr(int(man))*Fr(2)**int(ex))(*y.man_exp())
    return f(m)-f(r), f(m)+f(r)
def q(x): return fmpq(x.numerator, x.denominator)
bad = n = 0
for prec in (30, 53, 100, 300, 400):
    ctx.prec = prec
    for _ in range(6000):
        a = Fr(random.randint(-10**12, 10**12), random.choice([1, 3, 7**5, 10**9, 2**40, 10**15]))
        b = Fr(random.randint(-10**12, 10**12), random.choice([1, 3, 7**5, 10**9, 2**40, 10**15]))
        ra, rb = Fr(random.randint(0, 10**6), 10**random.randint(5, 30)), Fr(random.randint(0, 10**6), 10**random.randint(5, 30))
        x, y = arb(q(a), arb(q(ra)).upper()), arb(q(b), arb(q(rb)).upper())
        for (v, w) in ((a+ra, b-rb), (a-ra, b+rb), (a, b), (a+ra*Fr(random.randint(-99, 99), 99), b+rb*Fr(random.randint(-99, 99), 99))):
            def ins(t, z):
                lo, hi = ends(z)
                return lo <= t <= hi
            tests = [ins(v, x), ins(w, y), ins(v+w, x+y), ins(v-w, x-y), ins(v*w, x*y), ins(-v, -x), ins(v**3, x**3), ins(v**2, x**2), ins(3*v, 3*x), ins(v-2, x-2), ins(2-v, 2-x),
                     ins(v/7, x/7), ins(v*Fr(7, 20), x*fmpq(7, 20)), ins(v, x.union(y)), ins(w, x.union(y))]
            if not y.contains(0):
                tests += [ins(v/w, x/y), ins(1/w, 1/y)]
            u, l = ends(x.upper()), ends(x.lower())
            tests += [u[0] == u[1] and u[0] >= a+ra, l[0] == l[1] and l[0] <= a-ra]
            au, al = ends(x.abs_upper()), ends(x.abs_lower())
            tests += [au[0] == au[1] >= abs(v), al[0] == al[1] <= abs(v)]
            tests += [not (x < y) or v < w, not (x <= y) or v <= w, not (x > y) or v > w, not (x >= y) or v >= w]
            tests += [not (x < q(w)) or v < w, not (x > q(w)) or v > w, not (x <= q(w)) or v <= w, not (q(w) < x) or w < v]
            if v == 0 or (a-ra <= 0 <= a+ra):
                tests.append(x.contains(0))
            n += len(tests)
            bad += len(tests)-sum(map(bool, tests))
print("containment tests:", n, "failures:", bad)
# arb(0, r): the ball [-r, r] for exact r, and for a ball r
ctx.prec = 53
r = arb(fmpq(1, 3)).upper()
lo, hi = ends(arb(0, r)); er = ends(r)[1]
print("arb(0,r) contains [-r,r]:", lo <= -er and hi >= er)
# nan
ctx.prec = 100
nan = arb(1)/arb(0, 1)
inf = arb(1)/arb(0)
for z, name in ((nan, "1/[-1,1]"), (inf, "1/0")):
    print(name, "=", z.str(5), "| comparisons:", [z < 0, z <= 0, z > 0, z >= 0, z < 1, z > 1, z < z, z <= z, z >= z, 0 < z, fmpq(1, 2) >= z, z <= fmpq(1, 2)], "| contains(0):", z.contains(0),
          "| abs_upper:", z.abs_upper().str(3), z.abs_upper() < 1, "| upper:", z.upper().str(3), z.upper() < 1, "| (z*z < 1):", z*z < 1, "| arb(0,upper):", arb(0, z.upper()).str(3), arb(0, z.abs_upper()) < 1)
# comparison and hash of fmpq
print("fmpq:", fmpq(24) in (1, 24), hash(fmpq(2, 4)) == hash(fmpq(1, 2)), fmpq(7331, 128).p//fmpq(7331, 128).q, abs(fmpq(-3, 7)), min(fmpq(1, 16), fmpq(1, 8)))
# exp
import mpmath as mp
mp.mp.prec = 1200
bad = 0
for _ in range(3000):
    ctx.prec = random.choice((100, 300, 400))
    a = Fr(random.randint(-10**12, 10**12), 10**random.randint(11, 14)); ra = Fr(random.randint(0, 100), 10**random.randint(5, 80))
    z = arb(q(a), arb(q(ra)).upper()).exp(); lo, hi = ends(z)
    f = lambda t: mp.exp(mp.mpf(t.numerator)/t.denominator)
    bad += not (mp.mpf(lo.numerator)/lo.denominator <= f(a-ra) and f(a+ra) <= mp.mpf(hi.numerator)/hi.denominator)
print("exp failures:", bad)
