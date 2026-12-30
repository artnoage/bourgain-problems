"""Combinatorial claims: number of candidate blocks in a ball (Lemma 22), disjointness of the U+, Lemma 17 Step 2 (cost of a path),
coarse-grid counts (13*15 = 195, 7*8 = 56), and the observation lemma on a small box."""
import numpy as np
from collections import deque
rng = np.random.default_rng(5)

# --- Lemma 22: candidate blocks U in the l1-ball of radius mu around x (cyclic second coordinate, j = 0 left out)
worst = 9
for mu in (20, 21, 24, 27, 33, 40):
    for W in range(6 * mu + 9, 6 * mu + 9 + 6):
        for x1 in range(-6, 7):
            for x2 in range(W):
                if not (x2 < 12 or x2 > W - 13 or x2 % 7 == 0):
                    continue
                cnt = 0
                js = [j for j in range((x1 - mu) // 5 - 1, (x1 + mu) // 5 + 2) if j != 0]
                d1 = np.array([max(abs(5 * j - x1), abs(5 * j + 1 - x1)) for j in js])
                i = np.arange(W // 5)
                cyc = lambda a: np.minimum((a - x2) % W, (x2 - a) % W)
                d2 = np.maximum(cyc(5 * i), cyc(5 * i + 1))
                cnt = np.sum(d1[:, None] + d2[None, :] <= mu)
                worst = min(worst, cnt / (mu * mu / 100))
print(f'Lemma 22: min (#candidate blocks in the ball)/(mu^2/100) = {worst:.2f} (>= 1 required)')
bad = 0
for W in range(8, 60):
    seen = {}
    for j in range(-3, 4):
        for i in range(W // 5):
            U = [(5 * j + a, (5 * i + b) % W) for a in (0, 1) for b in (0, 1)]
            Up = set(U)
            for (a, b) in U:
                Up |= {(a + 1, b), (a - 1, b), (a, (b + 1) % W), (a, (b - 1) % W)}
            assert len(Up) == 12
            for p in Up:
                if p in seen:
                    bad += 1
                seen[p] = (j, i)
            assert (0 in {p[0] for p in Up}) == (j == 0)
print('Lemma 22 / Section 6.5: overlaps between different sets U+ for W = 8..59:', bad)

# --- Lemma 17: coarse grid
l = 20
lp = l - 1
mx = 0
mxs = 0
for W in list(range(6 * l + 9, 6 * l + 9 + 3 * lp)):
    nb = (W - 1) // lp + 1
    b = np.arange(nb) * lp
    cd = np.minimum((b[:, None] - b[None]) % W, (b[None] - b[:, None]) % W)
    meets = (cd <= 6 * l + 6).sum(1).max()                      # boxes of half width 3l+3 meet iff distance <= 6l+6
    ma = 2 * ((6 * l + 6) // lp) + 1
    mx = max(mx, meets * ma)
    x2 = np.arange(W)
    cs = np.minimum((x2[:, None] - b[None]) % W, (b[None] - x2[:, None]) % W)
    inb = (cs <= 3 * l).sum(1).max()
    ina = max(sum(abs(x1 - a * lp) <= 3 * l for a in range(-20, 21)) for x1 in range(lp))
    mxs = max(mxs, inb * ina)
print(f'Lemma 17: a box meets at most {mx} boxes (paper: 195);  Lemma 18: a site is in at most {mxs} boxes z+B_3l (paper: 56)')


# --- Lemma 17 Step 2: cost >= (number of good cells on the loop-erased cell path)/4, tested on cheapest paths
def run(W, N, dens, blockdens, big):
    nb = (W - 1) // lp + 1
    a_star = (N - 3 * l - 3) // lp
    good = {}
    D = np.zeros((2 * N + 1, W), bool)
    for a in range(-a_star, a_star + 1):
        for b in range(nb):
            g = rng.random() < dens
            good[(a, b)] = g
            if g:
                z1, z2 = a * lp + N, b * lp
                D[z1 - l:z1 + l + 1][:, np.arange(z2 - l, z2 + l + 1) % W] = True
    blk = -np.ones((2 * N + 1, W), int)
    k = 0
    for _ in range(int(blockdens * (2 * N + 1) * W)):
        j, i = rng.integers(0, 2 * N), rng.integers(0, W)
        s = [(j, i), (j + 1, i), (j, (i + 1) % W), (j + 1, (i + 1) % W)] if big else [(j, i)]
        if all(blk[p] < 0 for p in s):
            for p in s:
                blk[p] = k
            k += 1
    INF = 10 ** 9
    dist = np.full((2 * N + 1, W), INF)
    par = {}
    dq = deque()
    for i in range(W):
        dist[N, i] = 0
        dq.append((N, i))
    while dq:
        p = dq.popleft()
        j, i = p
        dp = dist[p]
        for q in ((j + 1, i), (j - 1, i), (j, (i + 1) % W), (j, (i - 1) % W)):
            if not 0 <= q[0] <= 2 * N:
                continue
            c = 1 if D[p] and D[q] and not (blk[p] >= 0 and blk[p] == blk[q]) else 0
            if dp + c < dist[q]:
                dist[q] = dp + c
                par[q] = p
                (dq.append if c else dq.appendleft)(q)
    res = []
    grad = 0
    for i in range(W):
        for end in ((2 * N, i), (0, i)):
            path = [end]
            while path[-1] in par and path[-1][0] != N or (path[-1] in par):
                path.append(par[path[-1]])
            path = path[::-1]
            sgn = 1 if end[0] == 2 * N else -1
            cells = [((p[0] - N) // lp, p[1] // lp) for p in path]
            # piece between last visit to a=0 before the first visit to a=+-a_star
            f = next(m for m, c in enumerate(cells) if c[0] == sgn * a_star)
            s = max(m for m in range(f) if cells[m][0] == 0)
            seq = []
            for c in cells[s:f + 1]:
                if c in seq:
                    seq = seq[:seq.index(c) + 1]
                else:
                    seq.append(c)
            ng = sum(good[c] for c in seq)
            assert len(seq) - 1 >= a_star
            res.append(dist[end] / max(ng, 1e-9) if ng else 9)
    return min(res), dist[0].min(), dist[2 * N].min(), (a_star + 1)


for dens, bd, big in ((1.0, 0.0, False), (1.0, 0.25, True), (0.9, 0.25, True), (0.6, 0.2, True), (0.8, 1.0, False), (0.97, 2.0, True)):
    r = min(run(int(rng.choice([129, 133, 150])), int(rng.integers(161, 400)), dens, bd, big)[0] for _ in range(3))
    print(f'Lemma 17 Step 2: density of good points {dens}, blocks {"2x2" if big else "single"} ({bd}): min cost/#good = {r:.2f} (>= 0.25 required)')


# --- observation lemma: generic tau, random O with (Net)
def obs(ell, seed):
    rg = np.random.default_rng(seed)
    mu = int(np.ceil(ell ** 0.25))
    R = 3 * ell
    n = 2 * R + 3
    ix = lambda a, b: (a + R + 1) * n + b + R + 1
    pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
    while True:
        O = {p for p in pts if rg.random() < 0.22}
        if all(any((x + dx, y + dy) in O for dx in range(-mu, mu + 1) for dy in range(-(mu - abs(dx)), mu - abs(dx) + 1)) for x in range(-2 * ell, 2 * ell + 1) for y in range(-2 * ell, 2 * ell + 1)):
            break
        # repair (Net) by adding points
        for x in range(-2 * ell, 2 * ell + 1):
            for y in range(-2 * ell, 2 * ell + 1):
                if not any((x + dx, y + dy) in O for dx in range(-mu, mu + 1) for dy in range(-(mu - abs(dx)), mu - abs(dx) + 1)):
                    O.add((x, y))
        break
    M = np.zeros((len(pts) + len(O), n * n))
    for k, (a, b) in enumerate(pts):
        for da, db in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            M[k, ix(a + da, b + db)] = 1
        M[k, ix(a, b)] = 0 if (a, b) in O else rg.normal() * 2
    for k, (a, b) in enumerate(sorted(O)):
        M[len(pts) + k, ix(a, b)] = 1
    U, s, Vt = np.linalg.svd(M)
    null = Vt[(s > 1e-10).sum():] if len(s) == n * n else Vt[np.sum(s > 1e-10):]
    inner = [ix(a, b) for a in range(-ell, ell + 1) for b in range(-ell, ell + 1)]
    return len(O) / len(pts), null.shape[0], np.linalg.norm(null[:, inner], 2) if len(null) else 0.0


for ell in (3, 4, 5):
    o = [obs(ell, s) for s in range(4)]
    print(f'Lemma 15, l={ell}: density of O {np.mean([x[0] for x in o]):.2f}; dim of the kernel {[x[1] for x in o]}; its largest value on B_l {max(x[2] for x in o):.1e} (0 required)')
