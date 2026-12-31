"""Exact (rational) check of Section 3: (3.1), statement (a), formula (3.3), (3.2),
the claim on 'big' components, and the size of the constant C for k = 1..6.

A character of T^r x (T^3)^n is a tuple (l, ((n0, n1, e), ...)); a trigonometric polynomial is a
dict character -> Fraction.  The mean over v^(2k+1)=1 with weight v^(-b) is done exactly as the
projection on the exponents c-d = b mod 2k+1."""
from fractions import Fraction as Fr
from itertools import product
import random, sys
random.seed(1)

def dist(l, M):
    l %= M
    return min(l, M - l)

def star(l, M):
    l %= M
    return l if 2 * l <= M else l - M      # representative of smallest modulus

def pos(x):
    return x if x > 0 else Fr(0)

def factor(lam, M, al, th0, th1):
    """right side of (3.1) as list of (coefficient, (n0, n1, e))"""
    g = M // 2
    out = []
    c = al * pos(1 - th0 * Fr(dist(lam, M), M));            out.append((c, (star(lam, M), 0, 0)))
    c = (1 - al) * pos(1 - th1 * Fr(dist(lam, M), M));      out.append((c, (0, star(lam, M), 0)))
    c = (1 - al) * Fr(1, 2) * pos(1 - th1 * Fr(dist(lam - g, M), M)); out.append((c, (0, star(lam - g, M), 1)))
    c = (1 - al) * Fr(1, 2) * pos(1 - th1 * Fr(dist(lam + g, M), M)); out.append((c, (0, star(lam + g, M), -1)))
    return [t for t in out if t[0] != 0]

def brute_factor(lam, M, al, th0, th1):
    """the same integral from the definition: coefficients of the density in x0,x1,y and zeta,
    then the mean over the M-th roots of unity"""
    g = M // 2
    res = {}
    def om(th):
        return {j: pos(1 - th * Fr(abs(j), M)) for j in range(-M, M + 1) if pos(1 - th * Fr(abs(j), M)) != 0}
    def add(key, c):
        res[key] = res.get(key, Fr(0)) + c
    for j, c in om(th0).items():            # omega(conj(x0) zeta): x0^-j zeta^j
        if (lam + j) % M == 0:
            add((-j, 0, 0), al * c)
    for j, c in om(th1).items():
        if (lam + j) % M == 0:
            add((0, -j, 0), (1 - al) * c)
        if (lam + j - g) % M == 0:          # y zeta^-g /2
            add((0, -j, 1), (1 - al) * c / 2)
        if (lam + j + g) % M == 0:
            add((0, -j, -1), (1 - al) * c / 2)
    return {k: v for k, v in res.items() if v != 0}

# ---------- (3.1), K_z probability, (a) for one factor
cnt = 0
for M in range(2, 41):
    g = M // 2
    assert 3 * g >= M
    for lam in range(M):
        for al in (Fr(0), Fr(1, 3), Fr(1)):
            for th0 in (Fr(2), Fr(5, 2), Fr(14, 5), Fr(3)):
                for th1 in (Fr(3), Fr(7, 2), Fr(4)):
                    f = factor(lam, M, al, th0, th1)
                    d = {}
                    for c, k in f:
                        d[k] = d.get(k, Fr(0)) + c
                    assert d == brute_factor(lam, M, al, th0, th1), (M, lam)
                    s = sum(c for c, _ in f)
                    assert all(c >= 0 for c, _ in f) and s <= 1
                    if lam == 0:
                        assert d == {(0, 0, 0): Fr(1)}
                    else:
                        assert all(k != (0, 0, 0) for _, k in f)
                    # each character restricted by h gives zeta^lam
                    for _, (n0, n1, e) in f:
                        assert (n0 + n1 + e * g - lam) % M == 0
                    cnt += 1
print("(3.1) from the definition, positivity, sum <= 1, no trivial character:", cnt, "cases, M = 2..40")

# ---------- big components
for M in range(2, 2000):
    g = M // 2
    for lam in range(1, M):
        if 3 * dist(lam, M) > M:
            assert 4 * dist(lam - g, M) <= M
print("|lam|_M > M/3 implies |lam - gamma_M|_M <= M/4: all M < 2000")

# ---------- formula (3.3)
def solve(A, y):
    n = len(A)
    A = [row[:] + [y[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                m = A[r][c]
                A[r] = [x - m * z for x, z in zip(A[r], A[c])]
    return [A[i][n] for i in range(n)]

def lagrange0(pts):
    out = []
    for i, p in enumerate(pts):
        v = Fr(1)
        for j, q in enumerate(pts):
            if j != i:
                v *= (0 - q) / (p - q)
        out.append(v)
    return out

def params(k, g, a, b):
    s = [Fr(1, 3) + Fr(i, k + 1) * (Fr(2, 5) - Fr(1, 3)) for i in range(k + 2)]
    lo, hi = 1 / s[g + 1], 1 / s[g]
    th0 = [lo + Fr(i, k) * (hi - lo) for i in range(k + 1)]
    th1 = [3 + Fr(i, k) for i in range(k + 1)]
    n = a + b
    als = [Fr(i, n) for i in range(n + 1)] if n > 0 else [Fr(1, 2)]
    A = [[al ** ap * (1 - al) ** (n - ap) for al in als] for ap in range(n + 1)]
    be = solve(A, [Fr(int(ap == a)) for ap in range(n + 1)])
    return s, th0, lagrange0(th0), th1, lagrange0(th1), als, be

def classify(chi, Ms, k):
    s = [Fr(1, 3) + Fr(i, k + 1) * (Fr(2, 5) - Fr(1, 3)) for i in range(k + 2)]
    t = [Fr(dist(l, M), M) for l, M in zip(chi, Ms) if l % M]
    for g in range(k + 1):
        if not any(s[g] <= x < s[g + 1] for x in t):
            return g, sum(x < s[g] for x in t), sum(x >= s[g + 1] for x in t)
    raise AssertionError

def check33(chi, Ms, k):
    g, a, b = classify(chi, Ms, k)
    s, th0, l0, th1, l1, als, be = params(k, g, a, b)
    total = {}
    for t0, w0 in zip(th0, l0):
        for t1, w1 in zip(th1, l1):
            for al, bu in zip(als, be):
                poly = {(): Fr(1)}
                for lam, M in zip(chi, Ms):
                    f = factor(lam, M, al, t0, t1)
                    new = {}
                    for key, c in poly.items():
                        for c2, k2 in f:
                            kk = key + (k2,)
                            new[kk] = new.get(kk, Fr(0)) + c * c2
                    poly = new
                assert sum(poly.values()) <= 1
                for key, c in poly.items():
                    e = sum(x[2] for x in key)
                    if (e - b) % (2 * k + 1) == 0:
                        total[key] = total.get(key, Fr(0)) + w0 * w1 * bu * c * 2 ** b
    total = {key: c for key, c in total.items() if c != 0}
    want = []
    for lam, M in zip(chi, Ms):
        if lam % M == 0:
            want.append((0, 0, 0))
        elif Fr(dist(lam, M), M) < s[g]:
            want.append((star(lam, M), 0, 0))
        else:
            want.append((0, star(lam - M // 2, M), 1))
    assert total == {tuple(want): Fr(1)}, (chi, Ms, k, total)

n1 = 0
for M in range(2, 61):
    for lam in range(1, M):
        check33((lam,), (M,), 1); n1 += 1
print("(3.3) exact, k = 1, n = 1, all lam mod M, M = 2..60:", n1)
n2 = 0
for M in range(2, 13):
    for M2 in range(M, 13):
        for lam in range(M):
            for lam2 in range(M2):
                if lam or lam2:
                    check33((lam, lam2), (M, M2), 2); n2 += 1
print("(3.3) exact, k = 2, n = 2, all elements, 2 <= M1 <= M2 <= 12:", n2)
n3 = 0
for _ in range(400):
    k = random.choice([2, 3, 4])
    n = k + random.choice([0, 1])
    Ms = tuple(random.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 30, 31, 100, 101]) for _ in range(n))
    chi = [0] * n
    for i in random.sample(range(n), random.randint(1, k)):
        M = Ms[i]
        # prefer values close to 1/3..2/5..1/2
        u = random.choice([random.randint(1, M - 1), max(1, M // 3), min(M - 1, (2 * M) // 5 + 1), M // 2, (M + 1) // 2])
        chi[i] = u % M
    if not any(chi):
        continue
    check33(tuple(chi), Ms, k); n3 += 1
print("(3.3) exact, k = 2,3,4, n = k or k+1, random elements:", n3)

for k in range(1, 7):
    best = 0
    for g in range(k + 1):
        for a in range(k + 1):
            for b in range(k + 1 - a):
                s, th0, l0, th1, l1, als, be = params(k, g, a, b)
                best = max(best, 2 ** b * sum(map(abs, l0)) * sum(map(abs, l1)) * sum(map(abs, be)))
    print("k =", k, " C (for equidistant points) = %.3e" % float(best))
