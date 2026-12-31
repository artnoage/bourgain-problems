"""Lemma 2.2: exact fourth moments (integers) and numerical integrals; (0.2) with Fractions."""
import itertools, math, random
from fractions import Fraction
from collections import defaultdict
import numpy as np
rng = np.random.default_rng(5)
random.seed(7)

def chars_Zq(q, d):
    """matrix of values h_i(g), g in Z_q^d, for the basis h_1..h_d"""
    g = np.array(list(itertools.product(range(q), repeat=d)))
    return np.exp(2j * np.pi * g / q)

print("Lemma 2.2 (a),(b), finite types: max over random unimodular coefficients (and all ones)")
for q, ds in [(2, (1, 2, 3, 5, 8, 12)), (3, (1, 2, 3, 5, 8, 10)), (4, (1, 2, 3, 5, 8)), (5, (1, 2, 3, 5, 7)), (6, (1, 2, 3, 5, 6)), (8, (1, 2, 3, 5))]:
    for d in ds:
        X = chars_Zq(q, d)
        worst = [0, 0, 9, 0]
        for rep in range(40):
            eps = np.ones(d) if rep == 0 else np.exp(2j * np.pi * rng.random(d))
            if rep == 1:
                eps = np.exp(2j * np.pi * rng.integers(0, 4, d) / 4)
            S = X @ eps / math.sqrt(d)
            a = np.abs(S)
            worst[0] = max(worst[0], np.mean(np.exp(a ** 2 / 8)))
            worst[1] = max(worst[1], np.mean(a ** 4))
            worst[2] = min(worst[2], np.mean(np.minimum(a, a ** 2)))
            worst[3] = max(worst[3], abs(np.mean(a ** 2) - 1))
        assert worst[0] <= 5 and worst[1] <= 3 + 1e-9 and worst[2] >= .25 - 1e-9 and worst[3] < 1e-9
        print(f"  q={q} d={d:2d}  exp-moment {worst[0]:.4f} (<=5)  4th {worst[1]:.4f} (<=3)  min-int {worst[2]:.4f} (>=1/4)")

print("infinite type / quasi-independent sets in Z (grid of 2^18 points)")
N = 1 << 18
th = 2 * np.pi * np.arange(N) / N
for name, H in [("powers of 2 (q.i., not 2-free)", [2 ** j for j in range(12)]), ("powers of 3 (2-free)", [3 ** j for j in range(9)]),
                ("powers of 4 (3-free)", [4 ** j for j in range(8)]), ("two elements 1,3", [1, 3]), ("one element", [5])]:
    d = len(H)
    w = [0, 0, 9]
    for rep in range(15):
        eps = np.ones(d) if rep == 0 else np.exp(2j * np.pi * rng.random(d))
        S = sum(e * np.exp(1j * h * th) for e, h in zip(eps, H)) / math.sqrt(d)
        a = np.abs(S)
        w[0] = max(w[0], np.mean(np.exp(a ** 2 / 8))); w[1] = max(w[1], np.mean(a ** 4)); w[2] = min(w[2], np.mean(np.minimum(a, a ** 2)))
    print(f"  {name:32s} d={d:2d} exp-moment {w[0]:.4f} 4th {w[1]:.4f} min-int {w[2]:.4f}")
    assert w[0] <= 5

print("exact number of quadruples h1+h2=h3+h4 for m-free sets against 3 d^2")
for q in (2, 3, 4, 5):
    for d in (1, 2, 3, 4, 5, 6):
        cnt = 0
        E = [tuple(int(i == j) for i in range(d)) for j in range(d)]
        for a, b, c, e in itertools.product(range(d), repeat=4):
            s = [0] * d
            s[a] += 1; s[b] += 1; s[c] -= 1; s[e] -= 1
            cnt += all(x % q == 0 for x in s)
        assert cnt <= 3 * d * d
        if d in (1, 6): print(f"  q={q} d={d}: {cnt} <= {3*d*d}")

print("(0.2): random groups, random subgroups, random q.i. sets")
def closure(gens, mods):
    z = tuple(0 for _ in mods)
    S = {z}; fr = [z]
    while fr:
        n = []
        for s in fr:
            for g in gens:
                t = tuple((x + y) % m for x, y, m in zip(s, g, mods))
                if t not in S:
                    S.add(t); n.append(t)
        fr = n
    return S
tests = 0; best = 0
for rep in range(400):
    mods = random.choice([(2,) * 6, (3,) * 4, (4, 4, 4), (6, 6, 2), (12, 12), (2, 2, 4, 4), (5, 5, 5), (64,), (81,), (9, 9)])
    gens = [tuple(random.randrange(m) for m in mods) for _ in range(random.randint(0, 2))]
    G1 = closure(gens, mods)
    # coset representative
    rep_of = {}
    def coset(x):
        return min(tuple((a + b) % m for a, b, m in zip(x, g, mods)) for g in G1)
    B = []
    for tr in range(12):
        x = tuple(random.randrange(m) for m in mods)
        C = B + [x]
        ok = True
        for n in itertools.product((-1, 0, 1), repeat=len(C)):
            if any(n):
                s = tuple(sum(a * c[i] for a, c in zip(n, C)) % m for i, m in enumerate(mods))
                if s in G1:
                    ok = False; break
        if ok:
            B = C
        if len(B) == 4: break
    sums = defaultdict(Fraction)
    for n in itertools.product((-1, 0, 1), repeat=len(B)):
        s = tuple(sum(a * c[i] for a, c in zip(n, B)) % m for i, m in enumerate(mods))
        sums[coset(s)] += Fraction(1, 2 ** sum(map(abs, n)))
    assert max(sums.values()) <= 1, (mods, B)
    if B:
        nz = [v for k, v in sums.items() if k != coset(tuple(0 for _ in mods))]
        if nz: best = max(best, max(nz))
    tests += 1
print("  tests:", tests, " largest value at a nontrivial coset:", best, " (bound 1)")
