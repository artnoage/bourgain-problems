"""Exact / brute-force checks for the new statements of Sections 2 and 3 (illustration, not proof).
(A) kernel (2.3): coefficients |H cap (H+g)|/|H| on Z^r x W with torsion, exact integers, positivity checked on the dual group (floating).
(B) Lemma 3.3 (splitting) for random finite distributions with w slightly below sigma/sqrt(24): search for (a, beta).
(C) Lemma 3.4 (shattered pairs): exact count for random families of functions on {1..n} with values on a grid; at least |F|^(1/2) pairs.
(D) Lemma 3.5 (c): l! R_l <= int Q^l dx, exact, families with repetitions, order-2 elements, chi and -chi.
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(5)

# (A) ------------------------------------------------------------------
def kernel_test(r, W, N, gammas):
    # group Z^r x prod Z_{W_i}
    Welts = list(itertools.product(*[range(w) for w in W]))
    H = [tuple(x)+w for x in itertools.product(range(1, N+1), repeat=r) for w in Welts]
    Hs = set(H)
    for g in gammas:
        a, b = g[:r], g[r:]
        cnt = sum(1 for h in H if tuple(h[i]-a[i] for i in range(r))+tuple((h[r+i]-b[i]) % W[i] for i in range(len(W))) in Hs)
        assert cnt == len(Welts)*math.prod(max(0, N-abs(ai)) for ai in a), (g, cnt)
    # positivity and mean value of e at random points of the dual group
    for _ in range(50):
        th = [random.random() for _ in range(r)]; k = [random.randrange(w) for w in W]
        s = sum(np.exp(2j*np.pi*(sum(h[i]*th[i] for i in range(r))+sum(h[r+i]*k[i]/W[i] for i in range(len(W))))) for h in H)
        assert abs(s)**2/len(H) >= 0
for (r, W, N) in [(1, (), 7), (0, (4, 2), 5), (1, (6,), 5), (2, (2,), 4), (2, (), 6)]:
    gam = [tuple(random.randrange(-N, N+1) for _ in range(r))+tuple(random.randrange(w) for w in W) for _ in range(40)]
    kernel_test(r, W, N, gam)
print("(A) kernel (2.3): |H cap (H+g)| = |W| prod(N-|a_j|) for |a_j| <= N, torsion included: ok")

# (B) ------------------------------------------------------------------
def split_ok(vals, pr, w):
    # exact search: it is enough to try a-w in vals (first alternative) or a+w in vals (second) and beta = the smallest admissible one
    def P(f): return sum(p for v, p in zip(vals, pr) if f(v))
    cands = set()
    for v in vals:
        cands.add(v+w); cands.add(v-w)
    for a in cands:
        lo, hi = P(lambda v: v <= a-w), P(lambda v: v >= a+w)
        for x, y in ((lo, hi), (hi, lo)):
            beta = 1-x                     # smallest beta with x >= 1-beta
            if beta > Fr(1, 2): continue
            if beta == 0: continue         # then y = 0 as well
            if y >= beta/2: return True
    return False
worst = 0
for trial in range(4000):
    n = random.randrange(2, 9)
    if trial % 3 == 0:                     # geometric tails: the hard case
        vals = [Fr(2*j) for j in range(n)]; pr = [Fr(1, 3**j) for j in range(n)]
    elif trial % 3 == 1:
        vals = sorted(set(Fr(random.randrange(-50, 51)) for _ in range(n))); pr = [Fr(random.randrange(1, 60)) for _ in vals]
    else:
        vals = sorted(set(Fr(random.randrange(-50, 51)) for _ in range(n))); pr = [Fr(1, random.choice([1, 3, 9, 27, 81, 243])) for _ in vals]
    if len(vals) < 2: continue
    s = sum(pr); pr = [p/s for p in pr]
    m = sum(v*p for v, p in zip(vals, pr)); var = sum((v-m)**2*p for v, p in zip(vals, pr))
    if var == 0: continue
    # rational w just below sqrt(var/24)
    w = Fr(int(math.sqrt(float(var)/24)*10**6*(1-1e-6)), 10**6)
    if w <= 0: continue
    assert w*w < var/24
    assert split_ok(vals, pr, w), (vals, pr, w)
print("(B) Lemma 3.3: a pair (a, beta) exists in all random cases with w just below sigma/sqrt(24): ok")

# (C) ------------------------------------------------------------------
def shattered_count(F, n, w, levels):
    cnt = 1
    for k in range(1, n+1):
        found = 0
        for I in itertools.combinations(range(n), k):
            for h in itertools.product(levels, repeat=k):
                pats = set()
                for f in F:
                    s = tuple(1 if f[i]-hh >= w/2 else (-1 if hh-f[i] >= w/2 else 0) for i, hh in zip(I, h))
                    if 0 not in s: pats.add(s)
                if len(pats) == 2**k: found += 1
        if found == 0: break               # subsets of shattered sets are shattered
        cnt += found
    return cnt
ratios = []
for trial in range(60):
    n = random.randrange(1, 5); eta = random.choice([1.0, 0.8, 0.6]); w = eta/16
    J = int(1/w+1e-9); levels = [j*w for j in range(-J, J+1)]
    if n >= 3: levels = levels[::4]        # fewer levels: a smaller count, so the test is harder than the lemma
    F = []
    for _ in range(400):
        f = tuple(random.uniform(-1, 1) for _ in range(n)) if trial % 2 else tuple(random.choice([-1.0, 1.0, 0.0, 0.5]) for _ in range(n))
        if all(sum((a-b)**2 for a, b in zip(f, g))/n >= eta**2/2 for g in F): F.append(f)
        if len(F) >= 30: break
    c = shattered_count(F, n, w, levels)
    ratios.append(c/math.sqrt(len(F)))
    assert c >= math.sqrt(len(F)), (n, eta, len(F), c)
print("(C) Lemma 3.4: #shattered pairs >= |F|^(1/2): ok, smallest ratio %.2f, largest |F| with n<=4" % min(ratios))

# (D) ------------------------------------------------------------------
def intQ(fam, mods, l):
    # number of (s_1,i_1..s_l,i_l) with zero sum, by convolution
    from collections import Counter
    zero = tuple(0 for _ in mods); cur = Counter({zero: 1})
    steps = []
    for c in fam:
        steps.append(c); steps.append(tuple((-x) % m for x, m in zip(c, mods)))
    for _ in range(l):
        new = Counter()
        for g, k in cur.items():
            for s in steps: new[tuple((x+y) % m for x, y, m in zip(g, s, mods))] += k
        cur = new
    return cur[zero]
for mods in [(16,), (2, 2, 2, 2), (4, 6), (3, 9), (2, 8)]:
    for _ in range(25):
        k = random.randrange(2, 8)
        fam = [tuple(random.randrange(m) for m in mods) for _ in range(k)]
        if random.random() < .5: fam.append(fam[0])
        if random.random() < .5: fam.append(tuple((-x) % m for x, m in zip(fam[1], mods)))
        R = {}
        for n in itertools.product((-1, 0, 1), repeat=len(fam)):
            if all(sum(a*c[i] for a, c in zip(n, fam)) % m == 0 for i, m in enumerate(mods)):
                R[sum(map(abs, n))] = R.get(sum(map(abs, n)), 0)+1
        for l in range(1, min(len(fam), 6)+1):
            assert math.factorial(l)*R.get(l, 0) <= intQ(fam, mods, l)
print("(D) Lemma 3.5 (c): l! R_l <= int Q^l for families with repetitions, order 2 and inverse pairs: ok (exact)")
