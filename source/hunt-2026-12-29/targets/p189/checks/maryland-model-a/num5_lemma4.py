"""Audit A of NOTE-MARYLAND-MODEL.md: random test of Lemma 4(c) by 0-1 breadth first search (exact integers)."""
import random
from collections import deque
random.seed(1)

def dist(good, Rbox, D, z):
    d = {z: 0}; dq = deque([z])
    steps = [(a,) for a in (-1, 1)] if D == 1 else [(a, b) for a in (-1,0,1) for b in (-1,0,1) if (a, b) != (0, 0)]
    while dq:
        x = dq.popleft()
        for s in steps:
            y = tuple(a + b for a, b in zip(x, s))
            if max(map(abs, y)) > Rbox: continue
            nd = d[x] + (1 if y in good else 0)
            if y not in d or nd < d[y]:
                d[y] = nd
                (dq.append if y in good else dq.appendleft)(y)
    return d

worst = {}
for D, Q, Rbox in ((1, 2, 60), (1, 3, 120), (2, 2, 40), (2, 3, 45)):
    ell = Q * Q
    for mode in ("random", "line"):
        for trial in range(6):
            bad = set()
            pts = [(i,) for i in range(-Rbox, Rbox + 1)] if D == 1 else [(i, j) for i in range(-Rbox, Rbox + 1) for j in range(-Rbox, Rbox + 1)]
            order = pts[:]; random.shuffle(order)
            if mode == "line" and D == 2: order = [(i, 0) for i in range(-Rbox, Rbox + 1)] + order
            if mode == "line" and D == 1: order = pts[:]
            cnt = {}
            # every box of radius ell contains at most Q bad points (box centres range over all lattice points)
            for x in order[:6000]:
                boxes = [tuple(a + b for a, b in zip(x, s)) for s in ([(i,) for i in range(-ell, ell + 1)] if D == 1 else [(i, j) for i in range(-ell, ell + 1) for j in range(-ell, ell + 1)])]
                if all(cnt.get(b, 0) < Q for b in boxes):
                    bad.add(x)
                    for b in boxes: cnt[b] = cnt.get(b, 0) + 1
            good = set(pts) - bad
            z = random.choice(list(bad)) if trial % 2 else tuple([0] * D)
            d = dist(good, Rbox, D, z)
            for y, dy in d.items():
                r = max(abs(a - b) for a, b in zip(y, z))
                assert dy <= r
                slack = dy - ((1 - 1 / Q) * r - ell - 2)
                worst[(D, Q)] = min(worst.get((D, Q), 1e9), slack)
print("minimum of d_z(y) - [(1-1/Q)|y-z| - ell - 2]:", worst)
