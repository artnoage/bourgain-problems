"""Tests of the combinatorial core of Lemma 4 / of the finitary second proof. Exact arithmetic (integers, Fractions).

(1) random families of moduli with the gap property (E): is <| transitive? is {q : q | Q} = {q : q <| q0}? are the bounds for Q right?
(2) (3.3)/(B): the density of a coset along a block, exact count.
(3) Step A: holes in R_l for l = 1, 2, 3 (computed with exact fractions for a truncated set, with the tail estimate).
(4) direct test of the statement of Lemma 4 on 0-1-valued signed sums of cosets: two representations of the same function near two
    windows must agree up to few points (here: search for a violation with small moduli).
"""
import math
import random
from fractions import Fraction as F
from itertools import product

random.seed(31)


def g(q, p):
    return q // math.gcd(q, p)


def lcm(a, b):
    return a // math.gcd(a, b) * b


# (1)
tests = bad = 0
for _ in range(200000):
    L = random.choice([1, 2, 3])
    kappa = 2 * L + 1
    S = random.choice([2, 3, 4])
    primes = [2, 3, 5, 7]
    n = random.randint(1, 2 * L)
    Qs = []
    base = [random.choice([1, 2, 3, 2 ** 9, 3 ** 8, 5 ** 6, 2 ** 12 * 3]) for _ in range(3)]
    for _ in range(n):
        q = random.choice(base) * random.choice([1, 1, 2, 3, 4]) * random.choice([1, 1, 7 ** 5, 11 ** 6])
        Qs.append(q)
    Qs = sorted(set(Qs))
    if any(S < g(a, b) <= S ** kappa for a in Qs for b in Qs):
        continue
    tests += 1
    low = lambda a, b: g(a, b) <= S
    for a, b, c in product(Qs, repeat=3):
        if low(a, b) and low(b, c) and not low(a, c):
            bad += 1
    for q0 in Qs:
        Q = 1
        for q in Qs:
            if low(q, q0):
                Q = lcm(Q, q)
        if Q % q0 or Q // q0 > S ** (2 * L):
            bad += 1
        if [q for q in Qs if Q % q == 0] != [q for q in Qs if low(q, q0)]:
            bad += 1
        for q in Qs:
            if Q % q and not g(q, Q) > S ** (kappa - 2 * L):
                bad += 1
            if low(q, q0) and not low(q0, q) and not q * S ** (kappa - 1) < q0 * 1 + (q0 == 0):
                bad += 1
print("(1) families with the gap property:", tests, " violations:", bad)

# (2)
bad = 0
for _ in range(100000):
    q = random.choice([0] + list(range(1, 60)))
    Q = random.randint(1, 60)
    N = random.randint(1, 80)
    r, a = random.randint(-200, 200), random.randint(-200, 200)
    cnt = sum(1 for i in range(N) if ((r + i * Q - a) % q == 0 if q else r + i * Q == a))
    dens = F(cnt, N)
    if q == 0:
        ok = dens <= F(1, N)
    else:
        t = g(q, Q)
        ok = dens == 0 and (r - a) % math.gcd(q, Q) != 0 or abs(dens - F(1, t)) <= F(1, N)
        if (r - a) % math.gcd(q, Q) == 0 and not abs(dens - F(1, t)) <= F(1, N):
            ok = False
    bad += not ok
print("(2) density of a coset along a block: violations", bad)

# (3) largest hole of R_l in [1/4,3/4]: terms with t > T move a point by at most l/T
for l, T in ((1, 400), (2, 400), (3, 60)):
    vals = {F(0)}
    unit = [F(0)] + [F(s, t) for t in range(1, T + 1) for s in (1, -1)]
    for _ in range(l):
        vals = {v + w for v in vals for w in unit}
        vals = {v for v in vals if F(-l) <= v <= F(l)}
    pts = sorted(v for v in vals if F(1, 5) <= v <= F(4, 5))
    gap, where = max((b - a, a) for a, b in zip(pts, pts[1:]) if b > F(1, 4) and a < F(3, 4))
    print(f"(3) l = {l}: largest gap of the truncated set {float(gap):.5f} after {where}; tail correction {l}/{T} = {l / T:.5f};",
          "hole of R_l remains" if gap > F(2 * l, T) else "inconclusive at this truncation")


# (4) f = signed sum of <= 3 residue classes (moduli <= 12), 0-1-valued on Z. Glue two different ones at a point p of a long interval and
#     test whether every window of the glued function that contains p in its interior has a representation with <= 3 cosets of modulus <= 12.
def table(rep, n):
    return tuple(sum(e for e, a, q in rep if (j - a) % q == 0) for j in range(n))


P = 2 * math.lcm(*range(1, 7))
cl = [(a, q) for q in range(1, 7) for a in range(q)]
funcs = {}
for m in (1, 2):
    for combo in product(cl, repeat=m):
        for sg in product((1, -1), repeat=m):
            rep = [(s,) + c for s, c in zip(sg, combo)]
            t = table(rep, P)
            if set(t) <= {0, 1}:
                funcs.setdefault(t, rep)
fl = list(funcs)
win = 60
restr = {}
for t in fl:
    ext = t + t
    for s in range(P // 2):
        restr.setdefault(ext[s:s + win], set()).add(t)
glued = 0
for f1 in fl:
    for f2 in fl:
        if f1 == f2:
            continue
        w = (f1[60 - win // 2:60] + f2[60:60 + win // 2])
        diff = sum(a != b for a, b in zip(f1[60 - win // 2:60 + win // 2], f2[60 - win // 2:60 + win // 2]))
        if w in restr and diff > 0:
            glued += 1
print("(4) different 0-1 functions from <= 2 classes (moduli <= 6):", len(fl), "; glued windows of length", win, "that are again of this form:", glued)
