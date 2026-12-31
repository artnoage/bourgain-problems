"""Cheap exact checks of the parts which I only read once (Sections 4 to 6): (4.1), (4.2), (5.1), (5.2), Remarks 2, 3, 4."""
import itertools, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
rnd = random.Random(11)

def sumset(A, B): return {a + b for a in A for b in B}
def msets(A, s, t):
    S = {0}
    for _ in range(s): S = sumset(S, A)
    nA = {-a for a in A}
    for _ in range(t): S = sumset(S, nA)
    return S
def qi_mod(X, V):
    X = list(X)
    return all(sum(n * x for n, x in zip(ns, X)) not in V for ns in itertools.product((-1, 0, 1), repeat=len(X)) if any(ns))

# (4.1), (4.2): exact, Gamma = Z.   J^(chi) = |E cap (E+chi)|/|E|
cnt = 0
for _ in range(60):
    n = rnd.randint(1, 7)
    A = set(rnd.sample(range(0, 14), n)); E = sumset(A, A)
    r = Counter(x - y for x in E for y in E)
    J = {c: Fr(v, len(E)) for c, v in r.items()}
    V = msets(A, 2, 2)
    assert set(J) == V
    for a in A:
        for b in A: assert J[a - b] >= Fr(len(A), len(E))
    X = []
    while len(X) < 3:
        x = rnd.randint(1, 4000)
        if qi_mod(X + [x], V): X.append(x)
    # T_w^(0) = sum_n 2^{-|n|} w^{-n} J^(-sum n x): only n = 0
    for ns in itertools.product((-1, 0, 1), repeat=3):
        v = J.get(-sum(k * x for k, x in zip(ns, X)), 0)
        assert (v == 1) if not any(ns) else (v == 0)
    # influence of the letter x on b = x+h is J^(h)/2: coefficient of w^{-e_x}
    for i, x in enumerate(X):
        for h in {a - b for a in A for b in A}:
            assert Fr(1, 2) * J[h] >= Fr(len(A), 2 * len(E))
    cnt += 1
print("(4.1), (4.2): instances", cnt)

# (5.2): sA-sA subset (s-1 summands from T) + A - A, |T| <= |3A-2A|/|A|
cnt = 0
for _ in range(60):
    A = set(rnd.sample(range(0, 25), rnd.randint(2, 6)))
    D22 = msets(A, 2, 2); T = []; cov = set()
    for u in sorted(D22, key=lambda z: rnd.random()):
        if not any(u + a in cov for a in A):
            T.append(u); cov |= {u + a for a in A}
    assert len(T) * len(A) <= len(msets(A, 3, 2))
    AA = msets(A, 1, 1); cur = AA; ts = {0}
    for s in range(1, 5):
        assert msets(A, s, s) <= sumset(ts, AA) and len(ts) <= s ** len(T)
        ts = sumset(ts, T)
    cnt += 1
print("(5.2): instances", cnt)

# (5.1): a maximal quasi-independent subset covers.  (A first version of this test looked only for quasi-independent sets with at
# most 5 elements and failed when there was one with 6 elements: the set it used was then not maximal.  The set must be maximal.)
cnt = 0; sizes = Counter()
for _ in range(400):
    A = set(rnd.sample(range(0, 6), 3)); V = msets(A, 2, 2)
    Y = sorted({rnd.randint(1, 300) for _ in range(12)})
    order = Y[:]; rnd.shuffle(order); X = []
    for y in order:
        if qi_mod(X + [y], V): X.append(y)
    assert not any(qi_mod(X + [y], V) for y in Y if y not in X)
    span = {sum(n * x for n, x in zip(ns, X)) for ns in itertools.product((-1, 0, 1), repeat=len(X))}
    assert set(Y) <= sumset(span, V); cnt += 1; sizes[len(X)] += 1
print("(5.1): instances", cnt, " sizes of the maximal sets", dict(sizes))

# Remark 2
def q_of(S):
    S = list(S)
    for r in range(len(S), 0, -1):
        for c in itertools.combinations(S, r):
            if qi_mod(c, {0}): return r
    return 0
L0 = [16 ** j + 2 ** i for j in range(1, 6) for i in range(j)]
for _ in range(150):
    S = rnd.sample(L0, rnd.randint(1, 8)); assert len(S) <= q_of(S) ** 2
print("Remark 2: 150 random subsets, |A'| <= q(A')^2")

# Remark 3: the first three blocks, exact integers (6 elements: 3^6 relations)
a = 0; el = []
for j in range(1, 4):
    b = 10 * (a + j); el += [3 ** b + 3 ** (a + k) for k in range(1, j + 1)]; a = 10 * b
assert len(set(el)) == 6 and qi_mod(el, {0})
print("Remark 3: the first 3 blocks (6 integers, the largest with", max(el).bit_length(), "binary digits) are quasi-independent")

# Remark 4: influences of T_w = sum_sigma prod (1+sigma_x Re w_x)/2 T_sigma are a/2 (exact: average over 4th roots of unity)
rng = np.random.default_rng(0)
for k in (1, 2, 3):
    phi = {s: rng.normal() + 1j * rng.normal() for s in itertools.product((-1, 1), repeat=k)}
    for x in range(k):
        a = sum(s[x] * v for s, v in phi.items()) / 2 ** k
        tot = 0
        for w in itertools.product((1, 1j, -1, -1j), repeat=k):
            tot += w[x] * sum(np.prod([(1 + si * complex(wi).real) / 2 for si, wi in zip(s, w)]) * v for s, v in phi.items())
        assert abs(tot / 4 ** k - a / 2) < 1e-13
print("Remark 4: influences are halved")
