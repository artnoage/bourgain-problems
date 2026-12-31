"""Exact tests (integers / rationals) of Lemma 8, Lemma 7(a), (5.2), (5.3) of the note (audited version)."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, factorial
import random, cmath, math

random.seed(1)

# ---------- Lemma 8: recursion versus alternating sum, exact, polynomials as dicts {freq: poly in c (dict power->int)} ----------
def add(p, q, s=1):
    r = {k: dict(v) for k, v in p.items()}
    for k, v in q.items():
        t = r.setdefault(k, {})
        for e, x in v.items():
            t[e] = t.get(e, 0) + s * x
            if t[e] == 0:
                del t[e]
        if not t:
            del r[k]
    return r

def shift(p, a, sgn, coef):            # multiply by coef * c * chi_{sgn*a}
    return {tuple(x + sgn * y for x, y in zip(k, a)): {e + 1: coef * x for e, x in v.items()} for k, v in p.items()}

def rec(seq, D):
    f, g = {}, {tuple([0] * D): {0: 1}}
    for a in seq:
        f, g = add(f, shift(g, a, +1, 1)), add(g, shift(f, a, -1, -1))
    return f, g

def explicit(seq, D):
    out = {}
    m = len(seq)
    for s in range(1, m + 1, 2):
        for J in combinations(range(m), s):
            fr = tuple(sum((-1) ** r * seq[j][i] for r, j in enumerate(J)) for i in range(D))
            out = add(out, {fr: {s: (-1) ** ((s - 1) // 2)}})
    return out

def monotone_seq(m, D, hi):
    cols = []
    for i in range(D):
        c = sorted(random.randint(0, hi) for _ in range(m))
        if random.random() < .5:
            c.reverse()
        cols.append(c)
    return [tuple(cols[i][j] for i in range(D)) for j in range(m)]

cnt = 0
for trial in range(400):
    D = random.choice([1, 2, 3])
    m = random.choice([3, 4, 5, 6, 7])
    hi = random.choice([1, 2, 5, 40])          # small hi: many repeated elements
    seq = monotone_seq(m, D, hi)
    f, g = rec(seq, D)
    assert f == explicit(seq, D), (seq,)
    # (4.2) and the stronger interval property
    for s in range(1, m + 1, 2):
        for J in combinations(range(m), s):
            for i in range(D):
                v = sum((-1) ** r * seq[j][i] for r, j in enumerate(J))
                lo_, hi_ = sorted((seq[J[0]][i], seq[J[-1]][i]))
                assert v >= 0 and lo_ <= v <= hi_
    # sup norm at random points
    c = 1 / math.sqrt(m)
    for _ in range(30):
        th = [random.uniform(0, 2 * math.pi) for _ in range(D)]
        ev = lambda P: sum(sum(x * c ** e for e, x in v.items()) * cmath.exp(1j * sum(k[i] * th[i] for i in range(D))) for k, v in P.items())
        F, G = ev(f), ev(g)
        assert abs(abs(F) ** 2 + abs(G) ** 2 - (1 + c * c) ** m) < 1e-9
    cnt += 1
print("Lemma 8: recursion = alternating sum, (4.2), interval property, |f|^2+|g|^2=(1+c^2)^m : ok in", cnt, "random cases (repetitions included)")

# a non monotone sequence: (4.2) must be able to fail (so the hypothesis is used)
seq = [(1,), (5,), (2,)]
print("non-monotone 1-5+2 =", 1 - 5 + 2, "(negative, as expected)")

# ---------- Lemma 7(a): kernel coefficients, exact ----------
def comps(k, m):
    if m == 1:
        yield (k,)
        return
    for x in range(k + 1):
        for r in comps(k - x, m - 1):
            yield (x,) + r

ok = 0
for m in range(1, 5):
    for k in range(0, 9):
        w = comb(k + m - 1, m - 1)
        assert w == sum(1 for _ in comps(k, m))
        for a in comps(k, m):
            fa = 1
            for x in a:
                fa *= factorial(x)
            norm2 = Fr(factorial(m - 1) * fa, factorial(m - 1 + k))      # int |z^a|^2 d sigma_m
            assert Fr(1) / norm2 == w * Fr(factorial(k), fa)             # coefficient of z^a conj(zeta^a) in w <z,zeta>^k
            ok += 1
print("Lemma 7(a): K_k = w(k) <z,zeta>^k coefficientwise, exact:", ok, "monomials, m=1..4, k<=8 (the product formula follows blockwise)")

# ---------- (5.2), (5.3) exact ----------
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def polypow(a, e):
    r = [1]
    for _ in range(e):
        r = polymul(r, a)
    return r

worst = {}
for m in range(1, 6):
    cm = Fr(factorial(m - 1), factorial(2 * m - 1))
    Cm = (4 * m) ** m
    for A in list(range(0, 9)) + [13, 20, 33]:
        base = [1] * (2 * A + 1)
        co = polypow(base, 2 * m)
        psi = [Fr(x, (A + 1) ** m * comb(k + m - 1, m - 1)) for k, x in enumerate(co)]
        assert len(co) == 4 * A * m + 1
        for k, x in enumerate(co):
            assert x <= comb(k + 2 * m - 1, 2 * m - 1)
            if k <= 2 * A:
                assert x == comb(k + 2 * m - 1, 2 * m - 1)
        assert min(psi[A:2 * A + 1]) >= cm
        assert max(psi) <= Cm
        d = polypow(base, m)
        L1 = sum(Fr(x * x, comb(k + m - 1, m - 1)) for k, x in enumerate(d)) / (A + 1) ** m
        assert L1 <= (2 * m) ** m <= Cm
        w = worst.setdefault(m, [Fr(10 ** 9), 0, 0])
        w[0] = min(w[0], min(psi[A:2 * A + 1])); w[1] = max(w[1], max(psi)); w[2] = max(w[2], L1)
for m, w in worst.items():
    print(f"(5.2),(5.3) exact ok, m={m}: min psi on [A,2A] = {float(w[0]):.4g} (c_m={factorial(m-1)/factorial(2*m-1):.4g}), max psi = {float(w[1]):.4g}, max L1 = {float(w[2]):.4g} (C_m={(4*m)**m})")
