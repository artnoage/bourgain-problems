"""Lemma 4: brute force test with random and adversarial bad sets (D=1,2).  The hypothesis 'every box of radius ell
contains at most Q bad points' with ell=Q^2 is enforced; then (a),(b),(c) are tested with a 0-1 shortest path."""
import random, itertools
from collections import deque

def dist(z, good, box, D):
    # 0-1 BFS: cost 1 for entering a good point
    INF = 10**9
    d = {z: 0}; dq = deque([z])
    steps = [s for s in itertools.product((-1, 0, 1), repeat=D) if any(s)]
    while dq:
        x = dq.popleft()
        for s in steps:
            y = tuple(a+b for a, b in zip(x, s))
            if max(abs(c) for c in y) > box: continue
            c = 1 if y not in bad else 0
            nd = d[x]+c
            if nd < d.get(y, INF):
                d[y] = nd
                (dq.append if c else dq.appendleft)(y)
    return d

rng = random.Random(5)
worst = None; tests = 0
for D, box, Q in ((1, 300, 2), (1, 300, 3), (1, 400, 5), (2, 40, 2), (2, 45, 3)):
    ell = Q*Q
    for trial in range(60 if D == 1 else 25):
        pts = list(itertools.product(range(-box, box+1), repeat=D))
        bad = set()
        order = pts[:]
        mode = trial % 3
        if mode == 0: rng.shuffle(order)
        elif mode == 1: order.sort(key=lambda p: (max(abs(c) for c in p), rng.random()))   # near the start first
        else:                                                                             # clusters
            order.sort(key=lambda p: (sum((c // (Q+1)) for c in p) % 3, rng.random()))
        cnt = {}
        # greedy: add a bad point if every box of radius ell still has at most Q bad points
        def boxes_ok(p):
            # number of bad points in every box containing p must stay <= Q
            near = [b for b in bad if max(abs(a-c) for a, c in zip(b, p)) <= 2*ell] + [p]
            # check boxes: enough to check centers in p + [-ell,ell]^D determined by coordinates
            cand = []
            for i in range(D):
                cs = sorted(set([p[i]-ell, p[i]+ell] + [b[i]-ell for b in near] + [b[i]+ell for b in near]))
                cand.append([c for c in cs if abs(c-p[i]) <= ell])
            for ctr in itertools.product(*cand):
                if sum(1 for b in near if max(abs(a-c) for a, c in zip(b, ctr)) <= ell) > Q: return False
            return True
        for p in order[: (len(order) if D == 1 else 1500)]:
            if boxes_ok(p): bad.add(p)
        z = tuple(0 for _ in range(D))
        d = dist(z, bad, box, D)
        for y, v in d.items():
            r = max(abs(c) for c in y)
            assert v <= r
            low = (1-1/Q)*r-ell-2
            assert v >= low-1e-9, (D, Q, y, v, low)
            m = v-(1-1/Q)*r
            if worst is None or m < worst[0]: worst = (m, D, Q, ell, y, v)
            for s in itertools.product((-1, 0, 1), repeat=D):
                yy = tuple(a+b for a, b in zip(y, s))
                if yy in d and any(s):
                    assert abs(d[yy]-v) <= 1
                    if v < d[yy]: assert yy not in bad
            tests += 1
print("Lemma 4 (a),(b),(c): no violation;", tests, "points tested; smallest d-(1-1/Q)|y| =", worst)
