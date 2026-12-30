"""Brute-force test of Section 6.3-6.4 and Lemma 13 (own code).

Abstract model: levels J={2,...,n-3}; x-triples are intervals [u,v], y-triples intervals [v',u'].
Constraint coming from geometry (6.2): omega_1=0 -> u=2, omega_2=0 -> u'=n-3.
Everything else (which pair is chosen for a window, omega) is adversarial/random.
Constants scaled: q small, w/5000 -> w/c1, m_I = floor(w/c1).
Checks: (6.3), (6.4), the Claim I^* subset L u S u G for each bad window, and the covering inequality.
"""
import random, sys, itertools

def run(n, q, c1, xs, ys, rng, adversarial=True, naive=False):
    J = list(range(2, n-2))          # 2..n-3
    last = n-3
    # windows
    ints = {}
    for a in xs:
        for b in ys:
            lo, hi = max(a[0], b[0]), min(a[1], b[1])
            if lo <= hi: ints.setdefault((lo, hi), []).append((a, b))
    keys = list(ints)
    W = [I for I in keys if not any((K[0] <= I[0] and I[1] <= K[1] and K != I) for K in keys)]
    # (6.3)
    assert len({I[0] for I in W}) == len(W) and len({I[1] for I in W}) == len(W)
    lost = set()
    for j in J:
        okx = any(a[0] <= j-q and j <= a[1] for a in xs)
        oky = any(b[0] <= j and j+q <= b[1] for b in ys)
        if not (okx and oky): lost.add(j)
    cover = set()
    for I in W: cover.update(range(I[0], I[1]+1))
    assert all((j in lost) or (j in cover) for j in J)
    short = set()
    for I in W:
        if I[1]-I[0]+1 < q: short.update(range(I[0], I[1]+1))
    assert len(lost | short) <= (2*q+1)*len(lost), ('6.4', len(lost | short), len(lost))
    good, bad = set(), []
    ngood = 0
    for I in W:
        w = I[1]-I[0]+1
        if w < q: continue
        a, b = rng.choice(ints[I])
        u, up = a[0], b[1]
        dm, dp = I[0]-u, up-I[1]
        opts = []
        for o0 in (0, 1):
            for o1 in (0, 1):
                for o2 in (0, 1):
                    if o1 == 0 and u != 2: continue
                    if o2 == 0 and up != last: continue
                    opts.append((o0, o1, o2))
        def isgood(o):
            if o[0] == 1: return True
            if o[1] == 1 and dm < w/c1: return True
            if o[2] == 1 and dp < w/c1: return True
            if o == (0, 0, 0) and dp < w/c1: return True
            return False
        if adversarial:
            bo = [o for o in opts if not isgood(o)]
            o = rng.choice(bo) if bo else rng.choice(opts)
        else:
            o = rng.choice(opts)
        if isgood(o):
            good.update(range(I[0], I[1]+1)); ngood += 1
        else:
            m = int(w//c1)
            if o[1] == 1:
                assert dm >= w/c1
                Is = range(I[0]-m, I[0])
            else:
                assert dp >= w/c1
                Is = range(I[1]+1, I[1]+1+m)
            assert all(j in range(2, n-2) for j in Is)
            bad.append((I, set(Is), o))
    tot = lost | short | good
    for I, Is, o in bad:
        if not Is <= tot:
            return ('CLAIM FAILS', n, xs, ys, I, Is, o)
    return (len(lost | short), len(good), len(bad), len(J), ngood)

def random_intervals(rng, n, k, side):
    """side='x': [u,v], prob. of u=2 boosted; side='y': [v',u'], prob. of u'=n-3 boosted"""
    out = set()
    for _ in range(k):
        a = rng.randint(2, n-3); b = rng.randint(2, n-3)
        lo, hi = min(a, b), max(a, b)
        r = rng.random()
        if side == 'x' and r < 0.3: lo = 2
        if side == 'y' and r < 0.3: hi = n-3
        if rng.random() < 0.2: lo = 2
        if rng.random() < 0.2: hi = n-3
        out.add((lo, hi))
    return list(out)

if __name__ == '__main__':
    rng = random.Random(7)
    stats = dict(trials=0, bad=0, nobad=0, minfrac=1.0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    nontriv = 0
    for t in range(N):
        n = rng.randint(12, 60)
        q = rng.randint(2, 5)
        c1 = rng.choice([1.5, 2, 3, 4])
        if q/c1 < 1: c1 = q
        xs = random_intervals(rng, n, rng.randint(1, 7), 'x')
        ys = random_intervals(rng, n, rng.randint(1, 7), 'y')
        r = run(n, q, c1, xs, ys, rng, adversarial=rng.random() < 0.8)
        if r[0] == 'CLAIM FAILS':
            print(r); sys.exit(1)
        stats['trials'] += 1; stats['bad'] += r[2]
        if r[2]: nontriv += 1
        # covering bound with m_I >= w/(2 c1): n-4 <= (1+3(2c1+1)) (#(L u S) + #G)
        assert r[3] <= (1+3*(2*c1+1))*(r[0]+r[1]) + 1e-9
    print(stats, 'trials with bad windows:', nontriv)
