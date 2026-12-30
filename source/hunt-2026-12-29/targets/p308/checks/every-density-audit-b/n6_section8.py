"""Own checks of Section 8.
(A) geometry and combinatorics of 8.2, 8.3 (candidate roots, 56 boxes, 255 neighbours, wrap-around distance, cost of a path >= number of good coarse points, (8.2)),
(B) observation lemma: generic rank, with a control (non-random potential) where it fails,
(C) closing of soft ports with the law (1.7) for a set F with gaps: exact quadrature of one closing against Q + 2|mu| M_a, mu from (1.8); random order bookkeeping."""
import numpy as np, itertools
from collections import deque
rng = np.random.default_rng(2026)

# ---------------------------------------------------------------- (A)
def cyc(d, W): d = np.abs(d) % W; return np.minimum(d, W - d)
bad = 0; tested = 0; maxbox = 0; minratio = 9; maxexcl = 0
for trial in range(400):
    l = int(rng.integers(3, 12)); W = int(rng.integers(9 * l, 26 * l)); nb = (W - 1) // l + 1
    bs = np.arange(nb) * l
    # wrap-around: cyclic index distance >= 9 => boxes z+B_3l at distance >= 2l  (distance of centres >= 8l)
    i, j = np.meshgrid(np.arange(nb), np.arange(nb)); ci = cyc(i - j, nb); cd = cyc(bs[i] - bs[j], W)
    if np.any(cd[ci >= 9] < 8 * l): bad += 1
    # number of the second coordinates bl with |x2 - bl| <= 3l (cyclic)
    x = np.arange(W); cnt = (cyc(x[:, None] - bs[None, :], W) <= 3 * l).sum(1).max(); maxbox = max(maxbox, cnt)
    maxexcl = max(maxexcl, (ci <= 8).sum(1).max())
    # cells: bonds between cells (cyclic) only between neighbours, c(z) with neighbours in z + B_l
    cell = x // l; nxt = (x + 1) % W
    dd = cyc(cell[nxt] - cell, nb); assert dd.max() <= 1
    for y in ((x + 1) % W, (x - 1) % W, x): assert np.all(cyc(y - bs[cell], W) <= l)
    tested += 1
print('(A) wrap-around violations %d of %d; max number of b-indices per site %d (text: 8); max number of b with cyclic distance <= 8: %d (text: 17)' % (bad, tested, maxbox, maxexcl))
# candidate roots in an l^1 ball
worst = 9
for trial in range(300):
    lT = int(rng.integers(3, 9)); m = int(rng.integers(4 * lT, 8 * lT)); W = int(rng.integers(2 * m + 2, 6 * m)); nk = W // lT
    x1, x2 = int(rng.integers(0, lT)), int(rng.integers(0, W))
    I = np.arange(-m // lT - 2, m // lT + 3) * lT; Kk = np.arange(nk) * lT + (lT - 1) // 2
    d = np.abs(I - x1)[:, None] + cyc(Kk - x2, W)[None, :]
    worst = min(worst, (d <= m).sum() / (m * m / (8 * lT * lT)))
print('(A) candidate roots within l^1-distance m, divided by m^2/(8 l_T^2): minimum %.2f (text: >= 1)' % worst)

def path_test(l, W, N, q):
    nb = (W - 1) // l + 1; ast = (N - 3 * l - 1) // l
    good = {(a, b): rng.random() < q for a in range(4, ast + 1) for b in range(nb)}
    Dg = np.zeros((N + 1, W), bool)
    for (a, b), g in good.items():
        if g: Dg[np.ix_(np.arange(a * l - l, a * l + l + 1), (b * l + np.arange(-l, l + 1)) % W)] = True
    h = np.full((N + 1, W), 10 ** 9); dq = deque()
    for y in range(W): h[0, y] = 0; dq.append((0, y))
    while dq:
        x, y = dq.popleft()
        for X, Y in ((x + 1, y), (x - 1, y), (x, (y + 1) % W), (x, (y - 1) % W)):
            if 0 <= X <= N:
                c = 1 if Dg[x, y] and Dg[X, Y] else 0
                if h[x, y] + c < h[X, Y]:
                    h[X, Y] = h[x, y] + c
                    (dq.append if c else dq.appendleft)((X, Y))
    # cheapest coarse path (number of good points) from column 4 to column a_*, inside admissible columns
    INF = 10 ** 9; val = {z: INF for z in good}; dq = deque()
    for b in range(nb): val[(4, b)] = int(good[(4, b)]); 
    import heapq
    hp = [(val[(4, b)], (4, b)) for b in range(nb)]; heapq.heapify(hp)
    while hp:
        v, (a, b) = heapq.heappop(hp)
        if v > val[(a, b)]: continue
        for z in ((a + 1, b), (a - 1, b), (a, (b + 1) % nb), (a, (b - 1) % nb)):
            if z in val and v + good[z] < val[z]: val[z] = v + int(good[z]); heapq.heappush(hp, (val[z], z))
    cmin = min(val[(ast, b)] for b in range(nb))
    phi = np.minimum(1, 4 * l * h / N)
    # (8.2)
    ok = True
    for ax in (0, 1):
        P2 = np.roll(phi, -1, ax); D2 = np.roll(Dg, -1, ax); df = np.abs(phi - P2); lim = 4 * l / N * (Dg & D2)
        if ax == 0: df, lim = df[:-1], lim[:-1]
        ok &= bool(np.all(df <= lim + 1e-12))
    return h[N].min(), cmin, ok, ast
res = [path_test(l, int(9 * l + rng.integers(0, l)), int(16 * l + rng.integers(0, 3 * l)), q) for l in (3, 4, 5) for q in (0.2, 0.5, 0.8, 0.95, 1.0) for _ in range(6)]
print('(A) cost to slice N >= number of good points of the cheapest coarse path: violations %d of %d; (8.2) violated: %d; min a_* = %d' % (sum(r[0] < r[1] for r in res), len(res), sum(not r[2] for r in res), min(r[3] for r in res)))

# ---------------------------------------------------------------- (B)
def kap(l, m, kind, dens):
    R = 3 * l + 1; pts = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1)]; ix = {p: k for k, p in enumerate(pts)}
    inner = [p for p in pts if max(abs(p[0]), abs(p[1])) <= 3 * l]
    v = rng.uniform(-1, 1, len(pts)) if kind == 'random' else np.zeros(len(pts))
    if kind == 'checker': O = {p for p in inner if (p[0] + p[1]) % 2 == 0}
    else:
        while True:
            O = {p for p in inner if rng.random() < dens}
            if all(any((x + a, y + b) in O for a in range(-m, m + 1) for b in range(-m + abs(a), m - abs(a) + 1)) for x in range(-2 * l, 2 * l + 1) for y in range(-2 * l, 2 * l + 1)): break
            dens = min(1, dens * 1.1)
    T = np.zeros((len(inner) + len(O), len(pts)))
    for k, p in enumerate(inner):
        T[k, ix[p]] = v[ix[p]]
        for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)): T[k, ix[q]] = 1
    for k, p in enumerate(O): T[len(inner) + k, ix[p]] = 1
    U, s, Vt = np.linalg.svd(T); r = int((s > 1e-10).sum()); ker = Vt[r:]
    loc = [ix[p] for p in pts if max(abs(p[0]), abs(p[1])) <= l]
    kern = np.linalg.norm(ker[:, loc], 2) if len(ker) else 0.0
    Rm = np.zeros((len(loc), len(pts))); Rm[np.arange(len(loc)), loc] = 1
    K = np.linalg.norm(Rm @ Vt[:r].T / s[:r][None, :], 2)
    return len(O) / len(inner), len(ker), kern, K
for l, m, kind, dens in ((3, 1, 'random', .3), (4, 2, 'random', .12), (5, 2, 'random', .12), (6, 2, 'random', .12), (6, 3, 'random', .06), (4, 1, 'checker', 0)):
    o = kap(l, m, kind, dens)
    print('(B) l=%d m=%d %-8s density of O %.2f: dim ker %d, norm of the kernel on B_l %.1e, kap(z) ~ %.3g' % (l, m, kind, *o))

# ---------------------------------------------------------------- (C)
def fgap(level=5):
    ints = [(-1.0, 1.0)]
    for n in range(level):
        ints = [t for (x, y) in ints for t in ((x, (x + y) / 2 - (y - x) * .2 * 2. ** (-n)), ((x + y) / 2 + (y - x) * .2 * 2. ** (-n), y))]
    return ints
ints = fgap()
def h(z): 
    s = sum(np.log((b - z) / (a - z)) for a, b in ints) / 2; w = np.exp(s); return np.pi * (w - 1) / (w + 1)
def Phi(x):
    R = sum(np.log(np.abs((b - x) / (a - x))) for a, b in ints) / 2; return 1 / np.cosh(R)
gx, gw = np.polynomial.legendre.leggauss(60)
nodes = []; wts = []
for a, b in ints:                              # y = mid + half*sin(th); refined around the pole by splitting
    th = np.linspace(-np.pi / 2, np.pi / 2, 9)
    for t0, t1 in zip(th[:-1], th[1:]):
        t = (t0 + t1) / 2 + (t1 - t0) / 2 * gx; nodes.append((a + b) / 2 + (b - a) / 2 * np.sin(t)); wts.append(gw * (t1 - t0) / 2 * (b - a) / 2 * np.cos(t))
nodes = np.concatenate(nodes); wts = np.concatenate(wts); PH = Phi(nodes)
def S_of(A, v, sites, st, E):
    n = len(v); Y = np.zeros((n, len(sites))); Y[sites, np.arange(len(sites))] = np.sqrt(st)
    G = np.linalg.inv(A + np.diag(v - E) - 1j * Y @ Y.T); return np.eye(len(sites)) + 2j * Y.T @ G @ Y, G
Q = lambda S, f: 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)
W, N = 3, 5; n = W * (N + 1); A = np.zeros((n, n)); idx = lambda i, j: i * W + j % W
for i in range(N + 1):
    for j in range(W):
        A[idx(i, j), idx(i, j + 1)] = A[idx(i, j + 1), idx(i, j)] = 1
        if i < N: A[idx(i, j), idx(i + 1, j)] = A[idx(i + 1, j), idx(i, j)] = 1
worst = -9; ident = 0; tight = 0; sig = 0.05
for trial in range(300):
    E = rng.uniform(-1, 1); v = rng.uniform(-1.5, 1.5, n) + 0.0
    soft = [idx(1, 0), idx(3, 1), idx(4, 2)]; k = int(rng.integers(1, 4)); act = list(rng.permutation(soft)[:k]); hard = [idx(0, j) for j in range(W)] + [idx(N, j) for j in range(W)]
    c = {o: rng.choice([-.52, .07, .33, .6]) for o in soft}
    for o in act: v[o] = c[o]
    sites = np.array(act + hard); st = np.array([sig] * k + [1.0] * (2 * W)); f = np.concatenate([rng.uniform(0, 1, k), np.zeros(W), np.ones(W)])
    S, G = S_of(A, v, sites, st, E); Q0 = Q(S, f); M = [np.sum(np.abs(S[:, a]) ** 2 * (f - f[a]) ** 2) for a in range(len(sites))]
    ident = max(ident, abs(sum(M) - 2 * Q0))
    o = act[0]; X = -1 / (sig * G[o, o]) - 1j; cc = v[o]
    Nn = h(np.array([cc + 1j * sig]))[0].imag / np.pi
    q = PH * sig / (np.pi * Nn * ((nodes - cc) ** 2 + sig ** 2))
    mu = (X + 1j) / (X - 1j) * (h(np.array([cc + sig * X]))[0] - h(np.array([cc + 1j * sig]))[0]) / (2j * np.pi * Nn)
    # exact Q(S(t)) by the rank one formula
    t = (nodes - cc) / sig; w = (X + 1j) * (t + 1j) / (2j * (t - X)); P = np.arange(1, len(sites))
    Sp = S[np.ix_(P, P)]; B = np.outer(S[P, 0], S[0, P]); D = (f[P][:, None] - f[P][None, :]) ** 2
    c0 = np.sum(np.abs(Sp) ** 2 * D) / 2; c1 = np.sum(np.conj(Sp) * B * D); c2 = np.sum(np.abs(B) ** 2 * D) / 2
    Qt = c0 + (w * c1).real + np.abs(w) ** 2 * c2
    if X.imag < 0.02: continue                # quadrature not resolved
    norm = np.sum(wts * q); EQ = np.sum(wts * q * Qt)
    worst = max(worst, EQ - Q0 - 2 * abs(mu) * M[0]); tight = max(tight, (EQ - Q0) / (2 * abs(mu) * M[0]) if M[0] > 1e-9 else -9)
    if abs(norm - 1) > 1e-6: print('   norm', norm)
print('(C) sum of M_a = 2Q: error %.1e;  max of E Q(S(t)) - Q - 2|mu|M_a = %.2e (must be <= 0), largest quotient (E Q(S(t))-Q)/(2|mu|M_a) = %.3f' % (ident, worst, tight))
