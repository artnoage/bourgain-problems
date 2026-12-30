"""Lemma 6.3, step (o), (iii), (iv): combinatorial part with integer arithmetic."""
import random

random.seed(7)


def dist_pts(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def dist_sq(S, T):
    (z, r), (w, t) = S, T
    return max(0, abs(z[0] - w[0]) - r - t, abs(z[1] - w[1]) - r - t)


def merge(S, T):
    """smallest lattice-centred square containing both"""
    (z, r), (w, t) = S, T
    lo = [min(z[i] - r, w[i] - t) for i in range(2)]
    hi = [max(z[i] + r, w[i] + t) for i in range(2)]
    side = max(hi[0] - lo[0], hi[1] - lo[1])
    R = (side + 1) // 2
    # centre such that [c-R,c+R] contains [lo,hi]
    c = tuple((lo[i] + hi[i]) // 2 if (lo[i] + hi[i]) % 2 == 0 or 2 * R > hi[i] - lo[i] else (lo[i] + hi[i]) // 2 for i in range(2))
    for i in range(2):
        assert c[i] - R <= lo[i] and c[i] + R >= hi[i], (S, T, c, R, lo, hi)
    return (c, R)


worst = 0
for trial in range(20000):
    l = random.randint(2, 8)
    big = random.randint(20 * l, 400 * l)
    y = (0, 0)
    # non regular points: random clusters
    m = random.randint(0, 14)
    bad = []
    for _ in range(m):
        if bad and random.random() < 0.6:
            q = random.choice(bad)
            z = (q[0] + random.randint(-25 * l, 25 * l), q[1] + random.randint(-25 * l, 25 * l))
        else:
            z = (random.randint(-big + l, big - l), random.randint(-big + l, big - l))
        if max(abs(z[0]), abs(z[1])) <= big - l:
            bad.append(z)
    # maximal set with mutual distances > 10 l
    zs = []
    for z in bad:
        if all(dist_pts(z, w) > 10 * l for w in zs):
            zs.append(z)
    p = len(zs)
    coll = [(z, 10 * l) for z in zs]
    changed = True
    while changed:
        changed = False
        for i in range(len(coll)):
            for j in range(i + 1, len(coll)):
                if dist_sq(coll[i], coll[j]) <= 10 * l:
                    r_new = merge(coll[i], coll[j])
                    assert r_new[1] <= coll[i][1] + coll[j][1] + 5 * l + 1
                    coll = [c for k, c in enumerate(coll) if k not in (i, j)] + [r_new]
                    changed = True
                    break
            if changed:
                break
    assert len(coll) <= p
    assert sum(r for _, r in coll) <= 16 * p * l
    for i in range(len(coll)):
        assert coll[i][1] >= 10 * l
        for j in range(i + 1, len(coll)):
            assert dist_sq(coll[i], coll[j]) > 10 * l
    for z in bad:
        assert any(dist_pts(z, c) <= r for c, r in coll)

    def good(r):
        for c, rr in coll:
            d = max(abs(c[0]), abs(c[1]))
            meets = d - rr <= r
            inside = d + rr + 4 * l <= r
            if meets and not inside:
                return False
        return True

    R = big - l
    notgood = sum(1 for r in range(R + 1) if not good(r))
    assert notgood <= 37 * p * l
    # chain
    k = 0
    r = 0
    while True:
        while r <= R and not good(r):
            r += 1
        if r > R:
            break
        k += 1
        r += l + 1
    assert k * (l + 1) >= big - l - 37 * p * l
    if p:
        worst = max(worst, notgood / (37 * p * l))
print("all assertions hold; max (#not good)/(37 p l) =", worst)
