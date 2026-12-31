"""Exact (integer) brute force tests of Lemma 20.6 (S = 0) and Lemma 20.9 ((A1),(A2), G = [[1,sqrt2],[sqrt2,3]]).
Lemma 20.6: |q2| >= x/5, |q3| >= sqrt(x)/16.      Lemma 20.9: |q3| >= 1, |q3| >= c9 x^{1/(d+1)}.
We enumerate triples in a box, group by the resonance invariants and report extremal ratios.
For larger x a second search is used: opposite signs of q1,q2, small q3..q6, solve for q1."""
import itertools, sys, math
from collections import defaultdict

def groups(R, d, inv):
    pts = list(itertools.product(range(-R, R + 1), repeat=d))
    vals = [inv(p) for p in pts]
    cls = defaultdict(list)
    N = len(pts)
    for i in range(N):
        for j in range(i, N):
            s2 = tuple(a + b for a, b in zip(vals[i], vals[j]))
            for k in range(j, N):
                cls[tuple(a + b for a, b in zip(s2, vals[k]))].append((i, j, k))
    return pts, cls

def test(R, d, inv, name, expo):
    pts, cls = groups(R, d, inv)
    count = 0; best3 = (1e9, None); best2 = (1e9, None)
    for L in cls.values():
        if len(L) < 2: continue
        for A, B in itertools.combinations(L, 2):
            if set(A) & set(B): continue
            count += 1
            nr = sorted((sum(c * c for c in pts[i]) for i in A + B), reverse=True)
            assert nr[0] >= 1 and 25 * nr[1] >= nr[0]
            assert nr[2] >= 1
            r3 = math.sqrt(nr[2]) / math.sqrt(nr[0]) ** expo
            r2 = math.sqrt(nr[1] / nr[0])
            if r3 < best3[0]: best3 = (r3, [pts[i] for i in A], [pts[i] for i in B])
            if r2 < best2[0]: best2 = (r2, [pts[i] for i in A], [pts[i] for i in B])
    print(f"{name}: box R={R}, d={d}: non-trivial resonant pairs {count}; min |q3|/x^{expo:.3f} = {best3[0]:.4f} at {best3[1:]}; min |q2|/x = {best2[0]:.4f} at {best2[1:]}")

full2 = lambda p: (p[0], p[1], p[0] * p[0], p[0] * p[1], p[1] * p[1])
# G = [[1,s],[s,3]], s = sqrt 2:  omega = n1^2 + 3 n2^2 + 2 s n1 n2  -> two integer invariants
sq2 = lambda p: (p[0], p[1], p[0] * p[0] + 3 * p[1] * p[1], p[0] * p[1])
test(4, 2, full2, "Lemma 20.6, S=0", 0.5)
test(4, 2, sq2, "Lemma 20.9, sqrt2 example", 1 / 3)

# directed search for large x: signs of q1,q2 opposite: q1 - q2 = alpha = -(s3 q3+...+s6 q6), signs one + one - removed: two +, two -
def directed(B, eqs, name, expo):
    """eqs(alpha, T) returns the list of integer solutions q1; T = matrix sum of the four small ones (with sign)"""
    small = [p for p in itertools.product(range(-B, B + 1), repeat=2)]
    best = (1e9, None); cnt = 0; xmax = 0
    pairs = defaultdict(list)
    for a, b in itertools.combinations_with_replacement(small, 2):
        pairs[(a[0] + b[0], a[1] + b[1], a[0] ** 2 + b[0] ** 2, a[0] * a[1] + b[0] * b[1], a[1] ** 2 + b[1] ** 2)].append((a, b))
    keys = list(pairs)
    for k1 in keys:
        for k2 in keys:
            # q1 + (k1) = q2 + (k2):  alpha = q1-q2 = k2-k1, q1xq1 - q2xq2 = K2-K1
            al = (k2[0] - k1[0], k2[1] - k1[1])
            if al == (0, 0): continue
            T = (k2[2] - k1[2], k2[3] - k1[3], k2[4] - k1[4])
            q1 = eqs(al, T)
            if q1 is None: continue
            q2 = (q1[0] - al[0], q1[1] - al[1])
            for (a, b) in pairs[k1]:
                if q2 in (a, b): continue
                for (c, dd) in pairs[k2]:
                    if q1 in (c, dd) or set((a, b)) & set((c, dd)): continue
                    nr = sorted((v[0] ** 2 + v[1] ** 2 for v in (q1, q2, a, b, c, dd)), reverse=True)
                    cnt += 1
                    assert nr[2] >= 1 and 25 * nr[1] >= nr[0]
                    r = math.sqrt(nr[2]) / math.sqrt(nr[0]) ** expo
                    xmax = max(xmax, nr[0])
                    if r < best[0]: best = (r, (q1, a, b), (q2, c, dd))
    print(f"{name}: directed search, small indices in box {B}: {cnt} pairs, largest x = {math.sqrt(xmax):.2f}, min |q3|/x^{expo:.3f} = {best[0]:.4f} at {best[1:]}")

def eq_full(al, T):
    # q1 (x) al + al (x) q1 = T + al (x) al
    a, b = al; t11, t12, t22 = T[0] + a * a, T[1] + a * b, T[2] + b * b
    # 2 a x = t11 ; b x + a y = t12 ; 2 b y = t22
    if a != 0:
        if t11 % (2 * a): return None
        x = t11 // (2 * a)
        num = t12 - b * x
        if num % a: return None
        y = num // a
        if 2 * b * y != t22: return None
        return (x, y)
    if t11 != 0 or t22 % (2 * b) or t12 % b: return None
    return (t12 // b, t22 // (2 * b))

def eq_sq2(al, T):
    # n1^2+3 n2^2 and n1 n2 invariant: 2(a x + 3 b y) = T11+3T22 + a^2+3b^2 ; b x + a y = T12 + a b
    a, b = al
    r1 = T[0] + 3 * T[2] + a * a + 3 * b * b; r2 = T[1] + a * b
    if r1 % 2: return None
    r1 //= 2
    det = a * a - 3 * b * b   # [[a,3b],[b,a]]
    assert det != 0
    xn = r1 * a - 3 * b * r2; yn = a * r2 - b * r1
    if xn % det or yn % det: return None
    return (xn // det, yn // det)

for B in (2, 3, 4):
    directed(B, eq_full, "Lemma 20.6, S=0", 0.5)
    directed(B, eq_sq2, "Lemma 20.9, sqrt2 example", 1 / 3)
