"""Combinatorial test of Lemma 9.8, of the Claim in Lemma 9.11 and of the covering estimate, on random and adversarial patterns.
x-intervals [u,v] (birth u, left end), y-intervals [vp,up] (birth up, right end), all inside J = [2,N-3]."""
import random, sys, itertools
random.seed(5)

def analyse(N, PX, PY, w0, pick):
    J = range(2, N-2)
    # lost stages
    L = set()
    for j in J:
        okx = any(u <= j-w0 and j <= v for u, v in PX)
        oky = any(vp <= j and j+w0 <= up for vp, up in PY)
        if not (okx and oky): L.add(j)
    # windows
    I = {}
    for c in PX:
        for cp in PY:
            lo, hi = max(c[0], cp[0]), min(c[1], cp[1])
            if lo <= hi: I.setdefault((lo, hi), []).append((c, cp))
    keys = list(I)
    win = [k for k in keys if not any(q != k and q[0] <= k[0] and k[1] <= q[1] for q in keys)]
    pair = {k: pick(k, I[k]) for k in win}
    # stages that are not lost lie in a window
    cover = set(s for lo, hi in win for s in range(lo, hi+1))
    assert all(j in cover for j in J if j not in L), "uncovered"
    assert len({k[0] for k in win}) == len(win) == len({k[1] for k in win})
    Lp = set(s for lo, hi in win if hi-lo+1 < w0 for s in range(lo, hi+1))
    assert len(L | Lp) <= (2*w0+1)*len(L), ("Lemma 9.8", len(L | Lp), len(L))
    Lplus, bad, Y3 = set(), [], False
    for (lo, hi) in win:
        w = hi-lo+1
        if w < w0: continue
        (u, v), (vp, up) = pair[(lo, hi)]
        dm, dp = lo-u, up-hi
        assert dm >= 0 and dp >= 0
        y1 = u > 2 and 10*dm < w; y2 = up < N-3 and 10*dp < w
        y3 = u == 2 and up == N-3 and 10*dm < w and 10*dp < w
        if y3: Y3 = True
        if y1 or y2: Lplus |= set(range(lo, hi+1))
        elif not y3: bad.append((lo, hi, dm, dp))
    U = L | Lp | Lplus
    badset = set()
    for lo, hi, dm, dp in bad:
        w = hi-lo+1; ws = w//10
        assert 10*dp >= w or 10*dm >= w
        Is = range(hi+1, hi+1+ws) if 10*dp >= w else range(lo-ws, lo)
        for i in Is:
            assert 2 <= i <= N-3, "I* leaves J"
            assert i in U, ("Claim", lo, hi, dm, dp, i)
        badset |= set(range(lo, hi+1))
    if w0 >= 20 or True:
        # covering estimate needs w>=w0 with floor(w/10) >= w/15: only for w0 >= 20
        if w0 >= 20: assert len(badset) <= 48*len(U), "covering"
    if not Y3 and w0 >= 20:
        assert N-4 <= 49*(len(L | Lp)+len(Lplus))
    return len(L), len(L | Lp), len(Lplus), len(badset), Y3

def rand_intervals(N, k, mode):
    out = set()
    if mode == 0:
        for _ in range(k):
            a, b = sorted((random.randint(2, N-3), random.randint(2, N-3))); out.add((a, b))
    elif mode == 1:   # chain with overlaps
        a = 2
        while a <= N-3:
            l = int(random.expovariate(1/random.choice((5, 20, 60, 150))))+1
            out.add((a, min(N-3, a+l))); a += max(1, l-random.randint(0, min(l, 30)))
    else:             # chain without large overlaps plus noise
        a = 2
        while a <= N-3:
            l = random.randint(1, max(2, N//random.choice((2, 4, 8))))
            out.add((a, min(N-3, a+l))); a += l+random.randint(-3, 1)
            if a < 2: a = 2
        for _ in range(random.randint(0, 5)):
            x, y = sorted((random.randint(2, N-3), random.randint(2, N-3))); out.add((x, y))
    return list(out)

picks = [lambda k, l: random.choice(l), lambda k, l: min(l, key=lambda p: (p[0][0]-p[1][1])), lambda k, l: max(l, key=lambda p: (p[0][0]-p[1][1])), lambda k, l: l[0]]
cnt = 0; best = {}; y3c = 0
trials = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
for t in range(trials):
    N = random.choice((30, 60, 120, 250, 400)); w0 = random.choice((2, 3, 5, 10, 20, 20))
    PX = rand_intervals(N, random.randint(1, 12), random.randint(0, 2)); PY = rand_intervals(N, random.randint(1, 12), random.randint(0, 2))
    r = analyse(N, PX, PY, w0, random.choice(picks)); cnt += 1; y3c += r[4]
    if not r[4]:
        q = (r[1]+r[2])/(N-4)
        if q < best.get((N, w0), (9,))[0]: best[(N, w0)] = (q, r)
print("trials", cnt, "with a (Y3) window:", y3c, "-- no assertion failed")
for k in sorted(best): print(k, "smallest (#(L u L')+#L+)/#J without (Y3): %.3f" % best[k][0], best[k][1])
