"""Exact small model of Sections 1 and 2 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md.

Time is measured in units of h = R^(-N').  Space lengths r(beta) = R^(-rk beta) are measured in
the same unit: r(beta) = R^(N'-rk beta).
"""
import itertools, random
from fractions import Fraction as Fr


class Tree:
    """binary node tree of C_N = {0..m-1}^N with random binary splittings of the cells"""

    def __init__(self, m, N, rng):
        self.m, self.N = m, N
        self.strands = list(itertools.product(range(m), repeat=N))
        self.nodes = []          # list of frozensets
        self.children = {}       # node -> (b1,b2)
        self.parent = {}
        self.rk = {}
        root = frozenset(self.strands)
        self.root = root
        self._cell(root, (), rng)

    def _cell(self, cell, prefix, rng):
        i = len(prefix) + 1
        self.nodes.append(cell)
        if i == self.N + 1:
            self.rk[cell] = self.N + 1
            return
        self.rk[cell] = i
        subs = [frozenset(c for c in cell if c[i - 1] == a) for a in range(self.m)]
        rng.shuffle(subs)

        def split(node, parts):
            # node = union of parts (subcells), len(parts)>=2, rank i
            k = rng.randrange(1, len(parts))
            left, right = parts[:k], parts[k:]
            ch = []
            for side in (left, right):
                b = frozenset().union(*side)
                ch.append(b)
                self.parent[b] = node
                if len(side) >= 2:
                    self.nodes.append(b)
                    self.rk[b] = i
                    split(b, side)
                else:
                    self._cell(b, next(iter(b))[:i], rng)
            self.children[node] = tuple(ch)

        split(cell, subs)

    def isstrand(self, b):
        return len(b) == 1


def dist(c, d):
    for i, (x, y) in enumerate(zip(c, d)):
        if x != y:
            return i + 1
    return None


class Windows:
    """Lambda-windows of the (unshifted or shifted) grid.  A window is (n, a, beta):
    I = [shift + a R^(N'-n), shift + (a+1) R^(N'-n)] in units of h."""

    def __init__(self, tree, R, Np, lam, nstar, shift=0):
        self.T, self.R, self.Np, self.lam, self.nstar, self.shift = tree, R, Np, lam, nstar, shift
        assert Np > tree.N and nstar >= lam
        self.H = R ** Np        # [0,1] = [0,H] in units of h
        self.W = set()
        T = tree
        for b in T.nodes:
            if not T.isstrand(b):
                self._add(b, T.rk[b] - lam)
            else:
                for n in range(T.N + 1 - lam, Np + 1):
                    self._add(b, n)
        for n in range(-nstar, 1 - lam + 1):
            self._add(T.root, n)

    def length(self, n):
        return self.R ** (self.Np - n)

    def interval(self, w):
        n, a, b = w
        L = self.length(n)
        return self.shift + a * L, self.shift + (a + 1) * L

    def _add(self, b, n):
        L = self.length(n)
        lo = (0 - self.shift) // L - 1
        hi = (self.H - self.shift) // L + 1
        for a in range(lo, hi + 1):
            s, e = self.shift + a * L, self.shift + (a + 1) * L
            if s < self.H and e > 0:          # meets the open interval (0,1)
                self.W.add((n, a, b))

    def leq(self, w, v):
        s, e = self.interval(w)
        S, E = self.interval(v)
        return S <= s and e <= E and w[2] <= v[2]

    def brute_children(self, w):
        below = [v for v in self.W if v != w and self.leq(v, w)]
        return {v for v in below if not any(u != v and self.leq(v, u) for u in below)}

    def children_rule(self, w):
        """the children as described in the text"""
        n, a, b = w
        T = self.T
        out = set()
        R = self.R

        def sub(nn, bb):
            for aa in range(a * R, a * R + R):
                if (nn, aa, bb) in self.W:
                    out.add((nn, aa, bb))
        if T.isstrand(b):
            if n < self.Np:
                sub(n + 1, b)
        elif n < T.rk[b] - self.lam:           # root, long interval
            assert b == T.root
            sub(n + 1, b)
        else:
            for be in T.children[b]:
                if T.rk[be] == T.rk[b]:
                    out.add((n, a, be))
                else:
                    sub(n + 1, be)
        return out


def random_function(T, R, Np, rng, mode=None):
    """a random f in X with ||f||<=1; returns dict strand -> list of values (Fractions, unit h)"""
    H = R ** Np
    mode = mode or rng.choice(['nodes', 'nodes', 'walk', 'mix'])
    f = {c: [Fr(0)] * (H + 1) for c in T.strands}
    if mode in ('nodes', 'mix'):
        for b in T.nodes:
            if T.isstrand(b):
                continue
            r = R ** (Np - T.rk[b])
            if rng.random() < 0.5:
                continue
            # a time profile with slopes in {-1,0,1}, confined to |.|<=r
            x, prof = Fr(rng.randint(-r, r)), []
            p = rng.random()
            step = 0
            for t in range(H + 1):
                prof.append(x)
                if rng.random() < p:
                    step = rng.choice([-1, 0, 1])
                x = max(Fr(-r), min(Fr(r), x + step))
            if rng.random() < 0.4:            # active only in a part of the time
                s = rng.randint(0, H); e = min(H, s + rng.randint(0, H))
                prof = [prof[t] if s <= t <= e else Fr(0) for t in range(H + 1)]
            b1, b2 = T.children[b]
            for c in b1:
                for t in range(H + 1):
                    f[c][t] += prof[t]
    if mode in ('walk', 'mix'):
        x = Fr(0)
        for t in range(H + 1):
            for c in T.strands:
                f[c][t] += x
            x += rng.choice([-1, 0, 1])
    # base point and normalisation
    c0 = T.strands[0]
    v0 = f[c0][0]
    for c in f:
        f[c] = [v - v0 for v in f[c]]
    nrm = norm(T, R, Np, f)
    if nrm > 0:
        s = rng.choice([Fr(1), Fr(1), Fr(1, 2), Fr(1, 4)])
        for c in f:
            f[c] = [v / nrm * s for v in f[c]]
    return f


def norm(T, R, Np, f):
    H = R ** Np
    nrm = Fr(0)
    for c in T.strands:
        for t in range(H):
            nrm = max(nrm, abs(f[c][t + 1] - f[c][t]))
    for c, d in itertools.combinations(T.strands, 2):
        r = R ** (Np - dist(c, d))
        for t in range(H + 1):
            nrm = max(nrm, abs(f[c][t] - f[d][t]) / r)
    return nrm


def val(f, c, t, H):
    return f[c][max(0, min(H, t))]


def Of(WW, f, w):
    """O_f(W)"""
    n, a, b = w
    s, e = WW.interval(w)
    L = e - s
    best = Fr(0)
    H = WW.H
    lo, hi = max(0, min(H, s - L)), max(0, min(H, e + L))
    for c in b:
        vals = f[c][lo:hi + 1]
        best = max(best, max(vals) - min(vals))
    return best / L


def Df(T, R, Np, f, t, b, H):
    b1, b2 = T.children[b]
    r = R ** (Np - T.rk[b])
    t = max(0, min(H, t))
    v1 = [f[c][t] for c in b1]
    v2 = [f[c][t] for c in b2]
    return max(max(v1) - min(v2), max(v2) - min(v1)) / Fr(r)
