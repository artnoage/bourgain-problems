"""Exact test of (B.3) and (B.2) with integers and fractions, written independently (the author's program t11 was not in the folder).
(B.3): the numbers of pairs (k,l) in N x N with |x0+k|^2+|y0+l|^2 = D are compared, for every D <= DMAX, with the numbers of pairs
(p,r) with p in x0+y0+N, r in x0-y0+N, (p-r)/2 - y0 in N and (|p|^2+|r|^2)/2 = D.
(B.2): lower bound of the left side against upper bound of the right side, in fractions; pairs with equality (for example chi'=0) are listed apart."""
import itertools, random
from fractions import Fraction as Fr
from collections import Counter
random.seed(2026)
def red(v, mod): return tuple(a % m if m else a for a, m in zip(v, mod))
def image(x, Y, mod): return red(tuple(sum(xi*y[j] for xi, y in zip(x, Y)) for j in range(len(mod))), mod)
DMAX = 18
def test_identity(Y, mod):
    m = len(Y); R = int((2*DMAX)**.5)+1
    pts = {}
    for x in itertools.product(range(-R, R+1), repeat=m):
        n = sum(a*a for a in x)
        if n <= 2*DMAX: pts.setdefault(image(x, Y, mod), []).append((x, n))
    x0 = tuple(random.randint(-2, 2) for _ in Y); y0 = tuple(random.randint(-2, 2) for _ in Y)
    A = pts.get(image(x0, Y, mod), []); B = pts.get(image(y0, Y, mod), [])
    left = Counter(n+k for _, n in A for _, k in B if n+k <= DMAX)
    P = pts.get(image(tuple(a+b for a, b in zip(x0, y0)), Y, mod), []); Q = pts.get(image(tuple(a-b for a, b in zip(x0, y0)), Y, mod), [])
    c1 = image(y0, Y, mod); right = Counter()
    for p, n in P:
        for r, k in Q:
            if (n+k) % 2 == 0 and (n+k)//2 <= DMAX and all((a-b) % 2 == 0 for a, b in zip(p, r)) and image(tuple((a-b)//2 for a, b in zip(p, r)), Y, mod) == c1:
                right[(n+k)//2] += 1
    return left == right, sum(left.values())
n = tot = 0
for it in range(60):
    mod = random.choice([(0,), (0, 0), (2,), (4,), (6,), (2, 2), (2, 4), (0, 2), (3,), (5,)]); m = random.choice([1, 2, 2, 3])
    Y = [tuple(random.randint(-3, 3) if q == 0 else random.randrange(q) for q in mod) for _ in range(m)]
    ok, c = test_identity(Y, mod); n += ok; tot += c
    if not ok: print("VIOLATION of (B.3)", Y, mod)
print("(B.3): identity of all coefficients up to degree", DMAX, "in", n, "of 60 cases;", tot, "pairs counted")
RR = 9
one = [Fr(1, 2**(k*k)) for k in range(RR+1)]
thl = 1+2*sum(one[1:]); thu = thl+Fr(4, 2**((RR+1)**2))
def coeffs(Y, mod):
    f = {tuple([0]*len(mod)): Fr(1)}
    for y in Y:
        g = {}
        for c, v in f.items():
            for k in range(-RR, RR+1):
                d = red(tuple(a+k*b for a, b in zip(c, y)), mod); g[d] = g.get(d, 0)+v*one[abs(k)]
        f = g
    return f, thu**len(Y)-thl**len(Y)          # lower bounds, and a bound for the missing mass
pairs = strict = near = bad = 0
for it in range(80):
    mod = random.choice([(2,), (4,), (6,), (12,), (2, 2), (2, 4), (3,), (3, 3), (8,), (0,)]); m = random.choice([1, 2, 3])
    Y = [tuple(random.randint(-4, 4) if q == 0 else random.randrange(q) for q in mod) for _ in range(m)]
    f, tail = coeffs(Y, mod); z = tuple([0]*len(mod)); S = [c for c in f if f[c] > Fr(1, 2**25)]
    if len(S) > 14: S = random.sample(S, 14)
    for c in S:
        for d in S:
            p = red(tuple(a+b for a, b in zip(c, d)), mod); r = red(tuple(a-b for a, b in zip(c, d)), mod)
            lo = f.get(p, 0)*f.get(r, 0)*f[z]**2; hi = (f.get(p, 0)+tail)*(f.get(r, 0)+tail)*(f[z]+tail)**2
            Rlo = f[c]**2*f[d]**2; Rhi = (f[c]+tail)**2*(f[d]+tail)**2; pairs += 1
            if lo >= Rhi: strict += 1
            elif hi >= Rlo: near += 1
            else: bad += 1; print("VIOLATION of (B.2)", Y, mod, c, d)
print("(B.2):", pairs, "pairs;", strict, "proved by the bounds;", near, "undecided (equality up to the tail, relative size below 1e-20);", bad, "violations")
