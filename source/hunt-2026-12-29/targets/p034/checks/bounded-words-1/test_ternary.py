#!/usr/bin/env python3
# Exact integer tests for NOTE-BOUNDED-WORDS-AND-SMALL-DOUBLING.md (first audit report).
# Not proofs. Facts behind Corollaries 1 and 3, Remark 1, and the counterexamples of the report.
from fractions import Fraction
from itertools import product, combinations
from math import isqrt, log
import random

random.seed(20261231)


def digits(x):
    """balanced ternary digits of an integer, lowest place first"""
    out = []
    while x:
        d = x % 3
        if d == 2:
            d = -1
        out.append(d)
        x = (x - d) // 3
    return out


def value(d):
    return sum(c * 3 ** j for j, c in enumerate(d))


def ceil_sqrt(t):
    s = isqrt(t)
    return s if s * s == t else s + 1


# --- 1. facts in the proof of Corollary 1
for m in range(1, 7):
    N = (3 ** m - 1) // 2
    A = range(0, N + 1)
    AA = {a + b for a in A for b in A}
    assert len(AA) == 2 * N + 1 == 3 ** m <= 2 * len(A)
    D1 = {a - b for a in A for b in A}
    assert D1 == set(range(-N, N + 1)) == {value(d) for d in product((-1, 0, 1), repeat=m)}
    if m <= 4:
        D2 = {a - b for a in AA for b in AA}
        assert D2 == set(range(-2 * N, 2 * N + 1)) and 2 * N == 3 ** m - 1
    for t in range(m + 1, m + 8):
        for n in product((-1, 0, 1), repeat=t - m):
            if any(n):
                s = sum(c * 3 ** (m + i) for i, c in enumerate(n))
                assert abs(s) > 2 * N
    assert log(len(A)) <= m * log(3)
print("1. Corollary 1: doubling, A-A, 2A-2A, quasi-independence of {3^j: m<=j<t}: ok")

# --- 2. rounding in Corollary 3 and in the sheet
for t in range(1, 200001):
    m = ceil_sqrt(t)
    assert 1 <= m <= t and t + m * m <= 5 * t
    assert (m - 1) ** 2 < t <= m * m          # j >= sqrt t  <=>  j >= m
print("2. m = ceil(sqrt t): 1 <= m <= t, t + m^2 <= 5t: ok for t <= 200000")


# --- 3. Remark 1: the example 3^(m+i) + 3^((i-1)k+j-1)
def quasi_independent(S):
    sums = {0}
    for s in S:                       # all sums with coefficients -1,0,1 distinct from 0 for n != 0
        new = set()
        for c in (-1, 1):
            for x in sums:
                new.add(x + c * s)
        if 0 in new:
            return False
        sums |= new
    return True


cnt = 0
for m in range(1, 11):
    N = (3 ** m - 1) // 2
    for k in range(1, m + 1):
        for l in range(1, m // k + 1):
            pts = [[3 ** (m + i) + 3 ** ((i - 1) * k + j - 1) for j in range(1, k + 1)] for i in range(1, l + 1)]
            flat = [x for row in pts for x in row]
            assert len(set(flat)) == k * l
            for i, row in enumerate(pts, 1):
                assert all(abs(x - 3 ** (m + i)) <= N for x in row)
                assert sum(1 for x in flat if abs(x - 3 ** (m + i)) <= N) == k
            assert quasi_independent(flat)
            cnt += 1
        l = m // k
        assert l * 2 * k >= m
print("3. Remark 1: quasi-independent, exactly k points in each of l translates:", cnt, "triples (m,k,l) ok")


# --- 4. sets which violate the conclusions
def count_cor3(S, m, t, r):
    c = 0
    for x in S:
        d = digits(x)
        if len(d) <= t and sum(1 for y in d[m:] if y) <= r:
            c += 1
    return c


def count_cor1(S, m, t, r, I):
    c = 0
    for x in S:
        d = digits(x)
        if len(d) <= t:
            up = [j for j in range(m, len(d)) if d[j]]
            if 1 <= len(up) <= r and not all(j in I for j in up):
                c += 1
    return c


print("4a. {3^i+3^j}: Corollary 3 with t = m^2, number / (t+m^2)")
for m in (5, 10, 20):
    t = m * m
    S = [3 ** i + 3 ** j for i in range(t) for j in range(i)]
    row = [count_cor3(S, m, t, r) for r in (1, 2, 3)]
    assert row[0] == m * (t - m) + m * (m - 1) // 2
    print("   m=%d t=%d: r=1,2,3:" % (m, t), [round(x / (t + m * m), 2) for x in row])

print("4b. {3^i+3^j}: Corollary 1 with r=1, t=4m; best set I of at most m places, number / (t-m)")
for m in (5, 10, 20, 40):
    t = 4 * m
    S = [3 ** i + 3 ** j for i in range(t) for j in range(i)]
    # each place i in [m,t) carries exactly m elements with one upper digit: every I with |I|=m is optimal
    per = {i: 0 for i in range(m, t)}
    for x in S:
        up = [j for j, y in enumerate(digits(x)) if y and j >= m]
        if len(up) == 1:
            per[up[0]] += 1
    assert set(per.values()) == {m}
    I = set(range(m, 2 * m))
    c = count_cor1(S, m, t, 1, I)
    assert c == m * (t - 2 * m)
    print("   m=%d: %.2f" % (m, c / (t - m)))

print("4c. squares: Corollary 1 with r=1, letters 3^i, m<=i<3m/2, eps=1/4")
for m in (8, 16, 24, 32, 40):
    N = (3 ** m - 1) // 2
    t = (3 * m) // 2
    num = {}
    for i in range(m, t):
        lo, hi = 3 ** i - N, 3 ** i + N
        num[i] = isqrt(hi) - ceil_sqrt(lo) + 1
        assert (num[i] + 1) ** 4 * 81 >= 3 ** m // 1  # num+1 >= 3^(m/4-1)
    drop = m // 4
    rest = sorted(num.values())[: len(num) - drop]
    print("   m=%d: squares outside the best %d letters / (t-m) = %.1f" % (m, drop, sum(rest) / (t - m)))

print("4d. squares in [-N,N], N=(3^m-1)/2, against t+m^2 = 2m^2")
for m in (5, 10, 15, 20):
    N = (3 ** m - 1) // 2
    print("   m=%d: %.2f" % (m, (isqrt(N) + 1) / (2 * m * m)))

print("4e. random set with s^3 elements in [3^(s-1),3^s): elements with |x|<=N against 2m^2; and letters with >= 5 elements")
Smax = 40
R = set()
for s in range(1, Smax + 1):
    lo, hi = 3 ** (s - 1), 3 ** s
    if hi - lo <= s ** 3:
        R |= set(range(lo, hi))
    else:
        T = set()
        while len(T) < s ** 3:
            T.add(random.randrange(lo, hi))
        R |= T
for m in (10, 20, 30):
    N = (3 ** m - 1) // 2
    inside = sum(1 for x in R if x <= N)
    rich = [i for i in range(m, Smax) if sum(1 for x in R if abs(x - 3 ** i) <= N) >= 5]
    print("   m=%d: inside/(2m^2) = %.2f; letters 3^i with >= 5 elements: %s" % (m, inside / (2 * m * m), rich))


# --- 5. y_i + y_j with y_i = 1...1 on consecutive blocks of i places:
#        conclusions of Corollaries 1 and 3 hold for all r, special case (a) of Theorem 1 fails
def y(i):
    return sum(3 ** k for k in range(i * (i - 1) // 2, i * (i + 1) // 2))


nmax = 26
Y = [y(i) for i in range(1, nmax + 1)]
S2 = [(Y[i] + Y[j]) for i in range(nmax) for j in range(i)]
assert quasi_independent(Y[:12])
bad = 0
for r in (1, 2, 3, 5):
    for m in range(1, 120, 7):
        for t in (m, m + 1, m + 10, 2 * m, m * m if m * m < 300 else 300):
            if t < m:
                continue
            c = count_cor3(S2, m, t, r)
            # upper block partly above m: i(i+1)/2 <= m+r; entirely above m: i <= r
            if c > m + r + r * (r - 1) // 2:
                bad += 1
            I = set(range(m, min(m + r, t)))
            if t > m > r * (r - 1) // 2 and count_cor1(S2, m, t, r, I) != 0:
                bad += 1
assert bad == 0
print("5. {y_i+y_j}: at most m+r+r(r-1)/2 elements in Corollary 3, no element outside I=[m,m+r) in Corollary 1 for m > r(r-1)/2: ok;",
      "words of length 2: %d elements for %d letters" % (len(S2), nmax))


# --- 6. graph sets with bandwidth phi: r=1 conclusions hold, r=2 fails (ternary letters)
def phi(j):
    k = 1
    while 2 ** k <= j + 1:
        k += 1
    return k          # about log2


t = 900
m = ceil_sqrt(t)
L = {}
for j in range(1, t):
    s = ceil_sqrt(j)
    for i in range(j + 1, min(j + phi(j), t - 1) + 1):
        h = random.randint(-(3 ** (s - 1)) // 2, 3 ** (s - 1) // 2)
        L[(i, j)] = 3 ** i + 3 ** j + h
c1 = count_cor3(L.values(), m, t, 1)
c2 = count_cor3(L.values(), m, t, 2)
print("6. 3^i+3^j+h_ij, j<i<=j+phi(j), t=900: r=1: %d (phi(m)^2+m phi(m)=%d); r=2: %d = %.1f t" %
      (c1, phi(m) ** 2 + m * phi(m), c2, c2 / t))
assert c1 <= phi(m) ** 2 + m * phi(m)
print("all assertions passed")
