#!/usr/bin/env python3
"""Exact test of 7.3, Steps 1 and 2 of NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md (audited version) (rational arithmetic only).

For a finite metric space (T, rho) with rational distances the graph G_T is built
exactly as in the text. The operator norms are computed exactly:

  ||alpha|| = max over edges of sup_{Lip f <= 1} |alpha(f)(u) - alpha(f)(v)|
            = max over pairs {x,x'} of Lambda*rho(x,x')/k(x,x')
              (the sup of |f(x)-f(x')| over the unit ball of Lip_0(T) is rho(x,x')),
  ||beta||  = max over pairs of d_G((x,x),(x',x')) / (Lambda*rho(x,x'))
              (the sup of |F(p)-F(q)| over the unit ball of Lip_0(V(G)) is d_G(p,q)).

Checked: G_T is simple and connected; degrees <= 3; deg (x,x) <= 2 for all x;
k >= 2t; ||alpha|| <= 1; 1 <= ||alpha|| ||beta||; ||beta|| <= 2; beta alpha = id;
alpha(f)(o) = 0; sup |alpha f| <= Lambda sup |f|; the estimate
Lambda*rho <= d_G((x,x),(x',x')) <= 2(t-1) + Lambda*rho + 1 <= 2*Lambda*rho;
the consistency of the interpolation when a path is read backwards;
the edge formula for ||alpha|| against random functions f.

Step 2: for lists of spaces the graph G (truncated: r_1..r_n) is built and
d_G = d_{G_n} on V(G_n), degrees <= 3 and the norms of the two operators between
(sum Lip_0(T_n))_infty and Lip_0(V(G)) are checked.
"""
import itertools
import random
import sys
from collections import deque
from fractions import Fraction as Fr
from math import ceil


def is_metric(rho, t):
    for i in range(t):
        if rho[i][i] != 0:
            return False
        for j in range(t):
            if rho[i][j] != rho[j][i] or (i != j and rho[i][j] <= 0):
                return False
    return all(rho[i][j] <= rho[i][l] + rho[l][j]
               for i in range(t) for j in range(t) for l in range(t))


def closure(w, t):
    d = [[Fr(0) if i == j else w[i][j] for j in range(t)] for i in range(t)]
    for l in range(t):
        for i in range(t):
            for j in range(t):
                if d[i][l] + d[l][j] < d[i][j]:
                    d[i][j] = d[i][l] + d[l][j]
    return d


def random_metric(t, rng):
    """Several kinds: closures of random weights, {1,2}-metrics, ultrametrics,
    points on a line, stars, equilateral spaces, two clusters of different size."""
    kind = rng.randrange(7)
    s = Fr(rng.randint(1, 30), rng.randint(1, 30))
    w = [[Fr(0)] * t for _ in range(t)]
    if kind == 0:
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = Fr(rng.randint(1, 40), rng.randint(1, 7))
    elif kind == 1:
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = Fr(rng.randint(1, 2))
    elif kind == 2:
        lev = [[rng.randrange(2) for _ in range(4)] for _ in range(t)]
        for i in range(t):
            for j in range(i):
                m = next((q for q in range(4) if lev[i][q] != lev[j][q]), 4)
                w[i][j] = w[j][i] = Fr(2) ** (4 - m)
    elif kind == 3:
        pts = rng.sample(range(1, 60), t)
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = Fr(abs(pts[i] - pts[j]))
    elif kind == 4:
        r = [Fr(rng.randint(1, 15), rng.randint(1, 3)) for _ in range(t)]
        r[0] = Fr(0)
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = r[i] + r[j]
    elif kind == 5:
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = Fr(1)
    else:
        cl = [rng.randrange(2) for _ in range(t)]
        for i in range(t):
            for j in range(i):
                w[i][j] = w[j][i] = Fr(1) if cl[i] == cl[j] else Fr(rng.randint(5, 60))
    d = closure(w, t)
    d = [[s * d[i][j] for j in range(t)] for i in range(t)]
    assert is_metric(d, t)
    return d, kind


def fceil(q):
    return -((-q.numerator) // q.denominator)


class GT:
    def __init__(self, rho, t, z, order, lam_extra=Fr(0)):
        self.rho, self.t, self.z = rho, t, z
        m = min(rho[i][j] for i in range(t) for j in range(i))
        self.lam = max(Fr(1), Fr(2 * t) / m) + lam_extra
        lam = self.lam
        self.adj = {}
        self.k = {}
        for x in range(t):
            verts = [('p', x, y) for y in order[x]]
            for v in verts:
                self.adj[v] = set()
            for a, b in zip(verts, verts[1:]):
                self.join(a, b)
        for x in range(t):
            for y in range(x + 1, t):
                k = fceil(lam * rho[x][y])
                assert k >= 2 * t and k - 1 < lam * rho[x][y] <= k
                self.k[(x, y)] = k
                prev = ('p', x, y)
                for i in range(1, k):
                    v = ('q', x, y, i)
                    self.adj[v] = set()
                    self.join(prev, v)
                    prev = v
                self.join(prev, ('p', y, x))
        self.o = ('p', z, z)

    def join(self, a, b):
        assert a != b and b not in self.adj[a]
        self.adj[a].add(b)
        self.adj[b].add(a)

    def bfs(self, s):
        dist = {s: 0}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in self.adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        return dist

    def alpha(self, f):
        out = {}
        for v in self.adj:
            if v[0] == 'p':
                out[v] = self.lam * f[v[1]]
            else:
                _, x, y, i = v
                k = self.k[(x, y)]
                val = self.lam * (f[x] + Fr(i, k) * (f[y] - f[x]))
                back = self.lam * (f[y] + Fr(k - i, k) * (f[x] - f[y]))
                assert val == back
                out[v] = val
        return out

    def beta(self, F):
        return [F[('p', x, x)] / self.lam for x in range(self.t)]


def lip_T(f, rho, t):
    return max(abs(f[i] - f[j]) / rho[i][j] for i in range(t) for j in range(i))


def test_space(rho, t, rng, stats):
    z = rng.randrange(t)
    order = []
    for x in range(t):
        o = list(range(t))
        rng.shuffle(o)
        order.append(o)
    extra = Fr(rng.randint(0, 3), rng.randint(1, 5))
    g = GT(rho, t, z, order, extra)
    lam = g.lam
    assert all(len(nb) <= 3 for nb in g.adj.values())
    assert all(len(g.adj[('p', x, x)]) <= 2 for x in range(t))
    dists = {x: g.bfs(('p', x, x)) for x in range(t)}
    assert all(len(d) == len(g.adj) for d in dists.values())
    na = max(lam * rho[x][y] / g.k[(x, y)] for (x, y) in g.k)
    nb = Fr(0)
    for x in range(t):
        for y in range(x):
            d = dists[x][('p', y, y)]
            assert lam * rho[x][y] <= d <= 2 * (t - 1) + lam * rho[x][y] + 1 <= 2 * lam * rho[x][y]
            nb = max(nb, d / (lam * rho[x][y]))
    assert na <= 1 and 1 <= nb <= 2 and na * nb >= 1
    for trial in range(3):
        if trial == 0:
            x0 = rng.randrange(t)
            f = [rho[x0][i] - rho[x0][z] for i in range(t)]
        else:
            f = [Fr(rng.randint(-50, 50), rng.randint(1, 9)) for _ in range(t)]
            f = [a - f[z] for a in f]
        F = g.alpha(f)
        assert F[g.o] == 0
        assert g.beta(F) == f
        assert max(abs(v) for v in F.values()) <= lam * max(abs(a) for a in f)
        L = max(abs(F[u] - F[v]) for u in g.adj for v in g.adj[u])
        assert L <= na * lip_T(f, rho, t)
        assert L == max(lam * abs(f[x] - f[y]) / g.k[(x, y)] for (x, y) in g.k)
    stats['n'] += 1
    stats['maxbeta'] = max(stats['maxbeta'], nb)
    stats['minalpha'] = min(stats['minalpha'], na)
    stats['maxV'] = max(stats['maxV'], len(g.adj))
    return g


def test_chain(gs):
    """Step 2 with finitely many spaces: G = union of G_n, path r_1..r_n, edges r_n o_n."""
    adj = {}
    for n, g in enumerate(gs):
        for v, nb in g.adj.items():
            adj[(n, v)] = {(n, w) for w in nb}
        adj[('r', n)] = set()
    for n, g in enumerate(gs):
        adj[('r', n)].add((n, g.o))
        adj[(n, g.o)].add(('r', n))
        if n:
            adj[('r', n)].add(('r', n - 1))
            adj[('r', n - 1)].add(('r', n))
    assert all(len(nb) <= 3 for nb in adj.values())

    def bfs(s):
        dist = {s: 0}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        return dist
    assert len(bfs(('r', 0))) == len(adj)
    nb = Fr(0)
    for n, g in enumerate(gs):
        for x in range(g.t):
            v = ('p', x, x)
            a, b = bfs((n, v)), g.bfs(v)
            assert all(a[(n, w)] == b[w] for w in g.adj)
            for y in range(x):
                nb = max(nb, Fr(a[(n, ('p', y, y))]) / (g.lam * g.rho[x][y]))
    assert nb <= 2
    return nb


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    rng = random.Random(seed)
    stats = dict(n=0, maxbeta=Fr(0), minalpha=Fr(1), maxV=0)
    kinds = {}
    pool = []
    for it in range(N):
        t = rng.choice([2, 2, 3, 3, 4, 4, 5, 6])
        rho, kind = random_metric(t, rng)
        kinds[kind] = kinds.get(kind, 0) + 1
        g = test_space(rho, t, rng, stats)
        if len(g.adj) < 700:
            pool.append(g)
    # all {1,2}-valued metrics on t points, t <= 5 (every {1,2}-matrix is a metric)
    ex = 0
    for t in (2, 3, 4, 5):
        pairs = [(i, j) for i in range(t) for j in range(i)]
        for vals in itertools.product((1, 2), repeat=len(pairs)):
            rho = [[Fr(0)] * t for _ in range(t)]
            for (i, j), v in zip(pairs, vals):
                rho[i][j] = rho[j][i] = Fr(v)
            test_space(rho, t, rng, stats)
            ex += 1
    chains = 0
    worst = Fr(0)
    for _ in range(25):
        gs = [rng.choice(pool) for _ in range(rng.randint(2, 6))]
        worst = max(worst, test_chain(gs))
        chains += 1
    print('spaces tested:', stats['n'], '(random kinds:', dict(sorted(kinds.items())),
          '; all {1,2}-metrics with 2..5 points:', ex, ')')
    print('largest graph:', stats['maxV'], 'vertices')
    print('min ||alpha|| =', stats['minalpha'], '~', float(stats['minalpha']))
    print('max ||beta||  =', stats['maxbeta'], '~', float(stats['maxbeta']), '(claimed <= 2)')
    print('chains tested (Step 2):', chains, ', worst ||beta|| there ~', float(worst))
    print('ALL ASSERTIONS HELD')


if __name__ == '__main__':
    main()
