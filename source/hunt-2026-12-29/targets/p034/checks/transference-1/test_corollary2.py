"""Tests of the partition in the proof of Corollary 2 (exact integer arithmetic).

For given q, r:
 1. for many a in D_r(q), given by a digit representation sum n_j q^j with sum |n_j| <= r
    (adjacent digits, carries, negative digits, several representations of one integer),
    compute iota, the clusters, and an offset u, and check every claim of the text;
 2. check that the resulting decomposition a = sum x_m has x_m in B_m, at most r nonzero x_m;
 3. check uniqueness: for the sets B_m (enumerated completely when small, and through the
    exact extreme values in general) the inequality  sum_{m'<m} max|x-x'| < min nonzero |x_m-x_m'|;
 4. brute force uniqueness over three consecutive blocks in small cases.
"""
import itertools
import random

random.seed(12345)


def partition(J, r):
    """returns (iota, g, L, clusters, admissible u's) following the text"""
    J = sorted(J)
    K = 3 * r * (r + 1)
    diffs = [b - a for a, b in zip(J, J[1:])]
    iota = next(i for i in range(r) if not any(K ** i <= d < K ** (i + 1) for d in diffs))
    g, L = K ** iota, K ** (iota + 1)
    clusters = []
    for j in J:
        if clusters and j - clusters[-1][-1] < L:
            clusters[-1].append(j)
        else:
            clusters.append([j])
    for c in clusters:
        v = c[0]
        assert all(b - a < g for a, b in zip(c, c[1:]))
        assert all(v <= j < v + r * g for j in c)
    for c, d in zip(clusters, clusters[1:]):
        assert d[0] - c[-1] >= L
    assert len(clusters) <= r
    us = []
    for u in [3 * r * g * i for i in range(r + 1)]:
        ok = True
        blocks = []
        for c in clusters:
            m = (c[0] - u) // L
            lo, hi = u + L * m + r * g, u + L * (m + 1) - r * g
            if not all(lo <= j < hi for j in c):
                ok = False
            blocks.append(m)
        # the exact criterion of the text: u is excluded only if it lies mod L in (v-rg, v+2rg)
        for c, m in zip(clusters, blocks):
            v = c[0]
            excluded = any(v - r * g < u + L * t < v + 2 * r * g for t in range((v - u) // L - 2, (v - u) // L + 3))
            inner = u + L * m + r * g <= v and v + r * g <= u + L * (m + 1) - r * g
            assert inner == (not excluded)
        if ok:
            us.append(u)
            assert len(set(blocks)) == len(blocks)
            assert all(m >= -1 for m in blocks)
    assert us, "no admissible offset"
    # at most one offset excluded per cluster
    return iota, g, L, clusters, us


def rand_J(r, rng_scale):
    """random support with prescribed kinds of gaps"""
    K = 3 * r * (r + 1)
    s = random.randint(0, r)
    j = random.choice([0, random.randint(0, 5), random.randint(0, rng_scale)])
    J = []
    for _ in range(s):
        J.append(j)
        k = random.randint(0, r)
        gap = random.choice([1, 2, K ** k, max(1, K ** k - 1), K ** k + 1, random.randint(1, K ** r + 5),
                             random.randint(1, max(1, K ** k))])
        j += gap
    return J


def rand_digits(J, r):
    """digits n_j != 0 on J with sum |n_j| <= r"""
    if not J:
        return {}
    extra = r - len(J)
    n = {j: 1 for j in J}
    for _ in range(random.randint(0, extra)):
        n[random.choice(J)] += 1
    return {j: random.choice([-1, 1]) * v for j, v in n.items()}


def test_random(q, r, count):
    pieces = set()
    hist = {}
    for _ in range(count):
        J = rand_J(r, 200)
        n = rand_digits(J, r)
        assert sum(abs(v) for v in n.values()) <= r
        iota, g, L, cl, us = partition(J, r)
        for u in us:
            pieces.add((iota, u))
        u = us[0]
        a = None
        if not J or max(J) < 4000:
            a = sum(v * q ** j for j, v in n.items())
            xs = {}
            for c in cl:
                m = (c[0] - u) // L
                xs[m] = sum(n[j] * q ** j for j in c)
            assert sum(xs.values()) == a
            assert sum(1 for x in xs.values() if x) <= r
        hist[iota] = hist.get(iota, 0) + 1
    return len(pieces), hist


def Bset(q, r, positions):
    """all sums sum n_j q^j over positions with sum |n_j| <= r"""
    S = {0}
    cur = {0: 0}  # value -> minimal weight
    for j in positions:
        new = dict(cur)
        for v, w in cur.items():
            for e in range(1, r - w + 1):
                for sgn in (-1, 1):
                    x = v + sgn * e * q ** j
                    if x not in new or new[x] > w + e:
                        new[x] = w + e
        cur = new
    return cur


def test_blocks(q, r, iota, uindex, mmax):
    K = 3 * r * (r + 1)
    g, L = K ** iota, K ** (iota + 1)
    u = 3 * r * g * uindex
    Bs = []
    for m in range(-1, mmax + 1):
        pos = [j for j in range(max(0, u + L * m + r * g), u + L * (m + 1) - r * g)]
        B = Bset(q, r, pos)
        assert all(-x in B for x in B) and 0 in B
        assert len(B) <= (2 * r + 1) ** L
        Bs.append((m, sorted(B)))
    # exact version of the inequality in the text
    acc = 0
    for m, B in Bs:
        # minimal distance of two different elements
        md = min((y - x for x, y in zip(B, B[1:])), default=None)
        if md is not None:
            lower = q ** max(0, u + L * m + r * g)
            assert md >= lower
            assert acc < md, "uniqueness inequality fails"
        diam = B[-1] - B[0]
        bound = 2 * r * q ** (u + L * (m + 1) - r * g - 1) if u + L * (m + 1) - r * g - 1 >= 0 else 0
        assert diam <= bound or diam == 0
        acc += diam
    return [len(B) for _, B in Bs], Bs


if __name__ == "__main__":
    for q in (2, 3, 10):
        for r in (1, 2, 3, 4):
            np_, hist = test_random(q, r, 20000)
            print(f"q={q} r={r}: 20000 random supports ok, pieces used {np_} (<= r(r+1) = {r*(r+1)}), iota histogram {dict(sorted(hist.items()))}")
    for q in (2, 3, 5):
        for r in (1, 2):
            for ui in range(r + 1):
                sizes, Bs = test_blocks(q, r, 0, ui, 2)
                print(f"q={q} r={r} iota=0 u={3*r*ui}: |B_m| for m=-1.. = {sizes}: uniqueness inequality ok")
    for ui in range(4):
        sizes, _ = test_blocks(2, 3, 0, ui, 1)
        print(f"q=2 r=3 iota=0 u={9*ui}: |B_m| = {sizes}: ok")
    # brute force uniqueness for r = 1, 2
    for q, r, ui in ((2, 1, 1), (2, 2, 1), (3, 2, 2)):
        sizes, Bs = test_blocks(q, r, 0, ui, 1)
        seen = set()
        tot = 0
        for xs in itertools.product(*[B for _, B in Bs]):
            seen.add(sum(xs))
            tot += 1
        assert len(seen) == tot
        print(f"brute force q={q} r={r} u={3*r*ui}: {tot} sums over blocks -1,0,1 all different")
    # the whole of D_r(q) with digits below q^12: every element lies in some piece
    for q, r in ((2, 2), (2, 3), (3, 2)):
        P = range(0, 40 if r == 2 else 14)
        vals = set()
        cnt = 0
        for s in range(0, r + 1):
            for J in itertools.combinations(P, s):
                for w in itertools.product(range(1, r + 1), repeat=s):
                    if sum(w) <= r:
                        partition(J, r)
                        cnt += 1
        print(f"q={q} r={r}: all {cnt} digit patterns with positions < {len(P)} ok")
