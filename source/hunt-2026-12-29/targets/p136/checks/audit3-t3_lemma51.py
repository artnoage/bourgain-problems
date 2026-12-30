"""Exact-arithmetic test of Lemma 5.1 (greedy choice; Gram determinant; loss (K+4r)^{#A}).
Everything squared, rational numbers only.  Also adversarial data: geometric sequences, near-resonant data."""
import itertools, random
from fractions import Fraction as Fr
random.seed(7)

def ints(d, s):
    """all integer vectors in Z^d with |k|_1 <= s, nonzero"""
    out = []
    def rec(i, rem, cur):
        if i == d:
            if any(cur): out.append(tuple(cur))
            return
        for x in range(-rem, rem + 1):
            rec(i + 1, rem - abs(x), cur + [x])
    rec(0, s, [])
    return out

def dot(a, b): return sum((x * y for x, y in zip(a, b)), Fr(0))

def run(J0, Aset, r, K, d02):
    """J0 list of Fractions, Aset set of positions, d02 = delta_0^2 >= |P_{W0}J0|^2"""
    d = len(J0)
    ks = ints(d, 2 * r)
    basis = [tuple(Fr(int(i == j)) for j in range(d)) for i in range(d) if i not in Aset]  # orthogonal basis of W
    kap = []
    del2 = d02
    assert sum(J0[i] ** 2 for i in range(d) if i not in Aset) <= d02
    prod = Fr(1); s = 0
    def comp(k):
        kp = [Fr(x) for x in k]
        for b in basis:
            c = dot(kp, b) / dot(b, b)
            kp = [x - c * y for x, y in zip(kp, b)]
        return kp
    while True:
        # choose the admissible k (adversarial: smallest |k'|)
        cand = []
        for k in ks:
            if dot(k, J0) ** 2 < K * K * del2:
                kp = comp(k)
                n2 = dot(kp, kp)
                if n2 != 0: cand.append((n2, k, kp))
        if not cand: break
        n2, k, kp = min(cand) if random.random() < .5 else random.choice(cand)
        s += 1
        del2 = del2 * (K + 4 * r) ** 2 / n2
        prod *= n2
        basis.append(tuple(kp)); kap.append([k[i] if i in Aset else 0 for i in range(d)])
        PW2 = sum(dot(J0, b) ** 2 / dot(b, b) for b in basis)
        assert PW2 <= del2, "(i) fails in step"
        assert del2 >= d02
    # Gram determinant
    if s:
        G = [[Fr(sum(a * b for a, b in zip(x, y))) for y in kap] for x in kap]
        det = Fr(1); M = [row[:] for row in G]
        for c in range(s):
            p = next(i for i in range(c, s) if M[i][c] != 0)
            if p != c: M[c], M[p] = M[p], M[c]; det = -det
            det *= M[c][c]
            for i in range(c + 1, s):
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
        assert det == prod and det.denominator == 1 and det >= 1, ("Gram", det, prod)
    assert s <= len(Aset)
    assert del2 <= Fr(K + 4 * r) ** (2 * len(Aset)) * d02
    # (ii)
    for k in ks:
        kp = comp(k)
        if dot(kp, kp) != 0:
            assert dot(k, J0) ** 2 >= K * K * del2
    return s, prod

cnt = 0; hist = {}
for trial in range(120):
    d = random.choice([3, 4, 5]); r = random.choice([1, 2]); K = random.choice([1, 2, 5])
    A = set(random.sample(range(d), random.randint(0, d)))
    mode = random.randint(0, 3)
    if mode == 0: J0 = [Fr(random.randint(0, 100), 100) for _ in range(d)]
    elif mode == 1: J0 = [Fr(1, random.choice([2, 3]) ** i) for i in range(d)]
    elif mode == 2:  # near-resonant
        J0 = [Fr(random.randint(1, 3)) + Fr(random.randint(-3, 3), 10 ** random.randint(3, 8)) for _ in range(d)]
    else: J0 = [Fr(random.randint(0, 5)) for _ in range(d)]
    e = Fr(1, 10 ** random.randint(2, 12))
    J0 = [x if i in A else x * e for i, x in enumerate(J0)]
    d02 = sum(J0[i] ** 2 for i in range(d) if i not in A) + e ** 2
    s, prod = run(J0, A, r, K, d02)
    hist[s] = hist.get(s, 0) + 1; cnt += 1
print("Lemma 5.1: all", cnt, "examples satisfy (i), (ii), the Gram identity and the bound; histogram of steps:", hist)
