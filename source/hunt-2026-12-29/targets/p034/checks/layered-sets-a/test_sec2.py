"""Tests for Section 0 (0.2) and Section 2 (Lemma 2.1, Lemma 2.2). Exact integer arithmetic for all group statements.
Groups are Z^r x prod Z_{n_i}: an element is a tuple, mods[i] = 0 means a copy of Z."""
import itertools, random, math, sys
from collections import defaultdict
import numpy as np

random.seed(20261231)

def red(v, mods):
    return tuple((x % n) if n else x for x, n in zip(v, mods))
def add(a, b, mods):
    return red(tuple(x + y for x, y in zip(a, b)), mods)
def sub(a, b, mods):
    return red(tuple(x - y for x, y in zip(a, b)), mods)
def mul(c, a, mods):
    return red(tuple(c * x for x in a), mods)
def zero(mods):
    return tuple(0 for _ in mods)

INF = None
def divides(q, c):
    """q | c, with 'infinity | c' meaning c = 0"""
    return c == 0 if q is INF else c % q == 0

def is_m_free(H, m, mods):
    """returns (True, q) or (False, relation).  Brute force over all coefficient vectors |c|<=m (F1), (F2)."""
    H = list(H)
    d = len(H)
    z = zero(mods)
    # possible types q such that all relations are divisible by q and (F2) holds
    cand = [q for q in range(2, m + 1) if all(mul(q, h, mods) == z for h in H)] + [INF]
    rels = []
    # meet in the middle
    half = d // 2
    left = defaultdict(list)
    for c in itertools.product(range(-m, m + 1), repeat=half):
        s = z
        for ci, h in zip(c, H[:half]):
            s = add(s, mul(ci, h, mods), mods)
        left[s].append(c)
    good = set(range(len(cand)))
    for c2 in itertools.product(range(-m, m + 1), repeat=d - half):
        s = z
        for ci, h in zip(c2, H[half:]):
            s = add(s, mul(-ci, h, mods), mods)
        for c1 in left.get(s, ()):
            c = c1 + c2
            if any(c):
                for t in list(good):
                    if not all(divides(cand[t], x) for x in c):
                        good.discard(t)
                if not good:
                    return False, c
    return True, cand[min(good)]

def lemma21(H, m, d, mods, rng):
    """the construction of Lemma 2.1; returns info; asserts every claim made in the proof"""
    H = list(H)
    H0 = set(H)
    v = rng.choice(H)
    q = INF
    steps = 0
    hist = [(len(H), q)]
    while True:
        found = False
        cs = [c for c in range(1, m + 1) if not divides(q, c)]
        rng.shuffle(cs)
        for c in cs:
            fib = defaultdict(list)
            for h in H:
                fib[mul(c, sub(h, v, mods), mods)].append(h)
            big = [f for f in fib.values() if len(f) ** 2 > len(H)]
            if big:
                Hn = rng.choice(big)
                vn = rng.choice(Hn)
                qn = c if q is INF else math.gcd(c, q)
                if q is not INF:
                    assert qn < q and q % qn == 0
                for h in Hn:
                    assert mul(qn, sub(h, vn, mods), mods) == zero(mods)
                assert len(Hn) ** 2 > len(H)
                H, v, q = Hn, vn, qn
                steps += 1
                hist.append((len(H), q))
                found = True
                break
        if not found:
            break
    t = 2 + int(math.floor(math.log2(m)))
    assert steps <= t - 1, (steps, t)          # the true bound is 1+floor(log2 m)
    # (2.1)
    for c in range(1, m + 1):
        if not divides(q, c):
            fib = defaultdict(int)
            for h in H:
                fib[mul(c, sub(h, v, mods), mods)] += 1
            assert max(fib.values()) ** 2 <= len(H)
    if q == 1:
        assert len(H) == 1
        return None, v, q, hist, steps
    # greedy choice
    G = []
    pool = H[:]
    rng.shuffle(pool)
    forb = {zero(mods)}      # all sums sum c_j g_j, |c_j|<=m
    chosen = []
    for h in pool:
        g = sub(h, v, mods)
        if all(mul(c, g, mods) not in forb for c in range(1, m + 1) if not divides(q, c)):
            G.append(g); chosen.append(h)
            forb = {add(s, mul(c, g, mods), mods) for s in forb for c in range(-m, m + 1)}
            if len(G) == d:
                break
    if len(G) < d:
        return None, v, q, hist, steps
    ok, typ = is_m_free(G, m, mods)
    assert ok, ("NOT m-free", G, m, q, typ, mods)
    # the type which the proof gives is the true one
    assert typ == q or (q is INF and typ is INF), (typ, q, G, mods)
    assert v in H0 and all(h in H0 for h in chosen) and len(set(chosen)) == d
    return G, v, q, hist, steps

rng = random.Random(1)
stat = defaultdict(int)
maxsteps = defaultdict(int)
groups = [
    (0,), (0, 0), (2,) * 8, (3,) * 6, (4,) * 5, (2,) * 4 + (4,) * 3, (0, 2, 2, 2, 2), (0, 4, 4, 2, 2, 3), (6,) * 4, (12, 12, 12),
    (8, 8, 8), (0, 6, 6, 4), (5, 5, 5, 5), (0, 0, 2, 2, 2, 3, 3), (2, 2, 2, 2, 2, 2, 9, 9), (16, 16, 2, 2, 2), (4, 6, 9, 10), (30, 30, 2, 3),
]
def rand_elem(mods, spread):
    return tuple(rng.randrange(n) if n else rng.randint(-spread, spread) for n in mods)
def structured(mods, size, spread):
    """unions of cosets of 'torsion' pieces: forces descents through several orders"""
    out = set()
    base = [rand_elem(mods, spread) for _ in range(rng.randint(1, 4))]
    while len(out) < size:
        b = rng.choice(base)
        # element of small order
        e = []
        k = rng.choice([1, 2, 3, 4, 6])
        for n in mods:
            if n and rng.random() < .8:
                g = math.gcd(n, k)
                e.append((n // g) * rng.randrange(g))
            else:
                e.append(0)
        out.add(add(b, tuple(e), mods))
        if rng.random() < .02:
            out.add(rand_elem(mods, spread))
        if rng.random() < .001:
            break
    return out
trials = 0
for mods in groups:
    for m in (2, 3, 4, 5, 6):
        for rep in range(14):
            size = rng.choice([30, 80, 200])
            if rep % 2:
                S = structured(mods, size, 10 ** rng.randint(1, 5))
            else:
                S = {rand_elem(mods, 10 ** rng.randint(1, 5)) for _ in range(size)}
            if len(S) < 5:
                continue
            for d in (2, 3):
                if (2 * m + 1) ** d > 3000:
                    continue
                trials += 1
                G, v, q, hist, steps = lemma21(S, m, d, mods, rng)
                stat[('found' if G else 'too small', q)] += 1
                maxsteps[m] = max(maxsteps[m], steps)
print("Lemma 2.1: trials", trials)
for k in sorted(stat, key=str):
    print("   ", k, stat[k])
print("    max number of steps by m:", dict(maxsteps), " bound 1+floor(log2 m)")
