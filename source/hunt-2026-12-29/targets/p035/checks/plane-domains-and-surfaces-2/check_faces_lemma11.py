#!/usr/bin/env python3
"""Test of the graph G and of the counting of the faces in Lemma 11 (NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md (audited version), 5.3).

Random domains Omega = sphere minus gamma disjoint compact connected sets (slits,
stars of slits, filled triangles, and in some cases the closed outside of a square
with slits attached to it, which contains infinity).  Coordinates are rational; all
predicates (intersections, nearest points, order of directions) are exact.  Lengths
(floating point) are used only to choose short paths in a visibility graph and in the
extra test for gamma = 1.

For random points x_i near the complement (both sides of slits, tips, corners) the
construction of the proof is carried out literally: p_i = nearest point of the
complement, sigma_i = [x_i,p_i), polygonal paths pi_ij in Omega for all pairs,
H_0, y_i = last point of sigma_i in H_0, H = H_0 + segments [x_i,y_i], G = arrangement.

Checked: H lies in Omega; Euler's formula V-E+F = 2 (faces by traversal, G connected);
the face f(i) which contains (y_i,p_i) near y_i is the same for all i with p_i in the
same component of the complement; so the y_i lie on at most gamma faces.
Extra (gamma = 1): d_G on the y_i, in the cyclic order along the common face, satisfies
d(a,c)+d(b,d) >= max(d(a,b)+d(c,d), d(b,c)+d(a,d)).
Control: with y_i := x_i (no push towards p_i) the count exceeds gamma in some cases.
"""
import heapq
import itertools
import math
import random
import sys
from fractions import Fraction as Fr
from functools import cmp_to_key


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def inter(a, b, c, d):
    """intersection of the closed segments [a,b], [c,d]: list of 0, 1 or 2 points
    (2 points: end points of the overlap)."""
    r, s, q = sub(b, a), sub(d, c), sub(c, a)
    den = cross(r, s)
    if a == b:
        return [a] if onseg(a, c, d) else []
    if c == d:
        return [c] if onseg(c, a, b) else []
    if den != 0:
        t, u = cross(q, s) / den, cross(q, r) / den
        if 0 <= t <= 1 and 0 <= u <= 1:
            return [(a[0] + t * r[0], a[1] + t * r[1])]
        return []
    if cross(q, r) != 0:
        return []
    rr = dot(r, r)
    t0, t1 = dot(q, r) / rr, dot(sub(d, a), r) / rr
    lo, hi = max(Fr(0), min(t0, t1)), min(Fr(1), max(t0, t1))
    if lo > hi:
        return []
    p, q2 = (a[0] + lo * r[0], a[1] + lo * r[1]), (a[0] + hi * r[0], a[1] + hi * r[1])
    return [p] if lo == hi else [p, q2]


def onseg(p, a, b):
    if a == b:
        return p == a
    r, q = sub(b, a), sub(p, a)
    return cross(r, q) == 0 and 0 <= dot(r, q) <= dot(r, r)


def nearest(p, a, b):
    r = sub(b, a)
    rr = dot(r, r)
    t = Fr(0) if rr == 0 else max(Fr(0), min(Fr(1), dot(sub(p, a), r) / rr))
    q = (a[0] + t * r[0], a[1] + t * r[1])
    return dot(sub(p, q), sub(p, q)), q


class Comp:
    """a component of the complement: segments (its boundary) + filled triangle / outside of a square"""
    def __init__(self, segs, tri=None, square=None):
        self.segs, self.tri, self.square = segs, tri, square

    def contains(self, p):
        if any(onseg(p, a, b) for a, b in self.segs):
            return True
        if self.tri:
            a, b, c = self.tri
            s = [cross(sub(b, a), sub(p, a)), cross(sub(c, b), sub(p, b)), cross(sub(a, c), sub(p, c))]
            return all(x >= 0 for x in s) or all(x <= 0 for x in s)
        if self.square:
            return max(abs(p[0]), abs(p[1])) >= self.square
        return False

    def meets(self, a, b):
        return self.contains(a) or self.contains(b) or any(inter(a, b, c, d) for c, d in self.segs)


def rnd(rng, R, q=12):
    return Fr(rng.randint(-R * q, R * q), q)


def random_domain(gamma, rng):
    R = 10
    comps = []
    outer = rng.random() < 0.5
    if outer:
        c = [(Fr(-R), Fr(-R)), (Fr(R), Fr(-R)), (Fr(R), Fr(R)), (Fr(-R), Fr(R))]
        segs = [(c[i], c[(i + 1) % 4]) for i in range(4)]
        for _ in range(rng.randint(0, 5)):
            s = rnd(rng, R - 1)
            t = Fr(rng.randint(1, 14))
            p, q = rng.choice([((s, Fr(-R)), (s + rnd(rng, 2), -R + t)), ((s, Fr(R)), (s + rnd(rng, 2), R - t)),
                               ((Fr(-R), s), (-R + t, s + rnd(rng, 2))), ((Fr(R), s), (R - t, s + rnd(rng, 2)))])
            if max(abs(q[0]), abs(q[1])) < R:
                segs.append((p, q))
        comps.append(Comp(segs, square=R))
    tries = 0
    while len(comps) < gamma:
        tries += 1
        if tries > 3000:
            return None
        o = (rnd(rng, R - 2), rnd(rng, R - 2))
        kind = rng.randrange(3)
        if kind == 0:
            segs, tri = [(o, (o[0] + rnd(rng, 7), o[1] + rnd(rng, 7)))], None
        elif kind == 1:
            segs, tri = [(o, (o[0] + rnd(rng, 5), o[1] + rnd(rng, 5))) for _ in range(rng.randint(2, 5))], None
        else:
            b, c = (o[0] + rnd(rng, 4), o[1] + rnd(rng, 4)), (o[0] + rnd(rng, 4), o[1] + rnd(rng, 4))
            if cross(sub(b, o), sub(c, o)) == 0:
                continue
            segs, tri = [(o, b), (b, c), (c, o)], (o, b, c)
        if any(a == b or max(abs(b[0]), abs(b[1])) >= R for a, b in segs):
            continue
        new = Comp(segs, tri=tri)
        ok = True
        for k in comps:
            if any(k.meets(a, b) for a, b in new.segs) or any(new.contains(a) for a, _ in k.segs):
                ok = False
                break
        if ok:
            comps.append(new)
    return comps


def free(a, b, comps):
    return not any(k.meets(a, b) for k in comps)


def flen(a, b):
    return math.hypot(float(a[0] - b[0]), float(a[1] - b[1]))


def dijkstra(adj, s):
    dist, prev = {s: 0.0}, {}
    pq = [(0.0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v in adj[u]:
            nd = d + flen(u, v)
            if nd < dist.get(v, math.inf):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, prev


def angle_cmp(u, v):
    hu = 0 if (u[1] > 0 or (u[1] == 0 and u[0] > 0)) else 1
    hv = 0 if (v[1] > 0 or (v[1] == 0 and v[0] > 0)) else 1
    if hu != hv:
        return hu - hv
    c = cross(u, v)
    return -1 if c > 0 else (1 if c < 0 else 0)


class PlaneGraph:
    def __init__(self, segs):
        segs = [s for s in {tuple(sorted(s)) for s in segs} if s[0] != s[1]]
        pts = [set(s) for s in segs]
        for i in range(len(segs)):
            for j in range(i):
                for p in inter(*segs[i], *segs[j]):
                    pts[i].add(p)
                    pts[j].add(p)
        self.adj = {}
        for (a, b), P in zip(segs, pts):
            L = sorted(P)
            for p, q in zip(L, L[1:]):
                self.adj.setdefault(p, set()).add(q)
                self.adj.setdefault(q, set()).add(p)
        self.rot = {v: sorted(nb, key=cmp_to_key(lambda x, y, v=v: angle_cmp(sub(x, v), sub(y, v))))
                    for v, nb in self.adj.items()}
        self.face = {}
        self.walks = []
        for u in self.adj:
            for v in self.adj[u]:
                if (u, v) in self.face:
                    continue
                f = len(self.walks)
                walk, h = [], (u, v)
                while h not in self.face:
                    self.face[h] = f
                    walk.append(h)
                    a, b = h
                    r = self.rot[b]
                    h = (b, r[(r.index(a) - 1) % len(r)])
                self.walks.append(walk)
        V, E, F = len(self.adj), len(self.face) // 2, len(self.walks)
        seen, st = set(), [next(iter(self.adj))]
        while st:
            u = st.pop()
            if u not in seen:
                seen.add(u)
                st.extend(self.adj[u])
        assert len(seen) == V, 'G not connected'
        assert V - E + F == 2, 'Euler'

    def corner_face(self, v, e):
        """face which contains the points v + s e for small s > 0"""
        r = self.rot[v]
        dirs = [sub(w, v) for w in r]
        assert all(not (cross(d, e) == 0 and dot(d, e) > 0) for d in dirs)
        j = -1
        for i, d in enumerate(dirs):
            if angle_cmp(d, e) < 0:
                j = i
        return self.face[(v, r[j])]


def one(gamma, n, rng):
    comps = random_domain(gamma, rng)
    if comps is None:
        return None
    # way points of the visibility graph: random points and points near the vertices
    way = []
    for _ in range(25):
        way.append((rnd(rng, 11, 7), rnd(rng, 11, 7)))
    for k in comps:
        for a, b in k.segs:
            for p in (a, b):
                for _ in range(3):
                    way.append((p[0] + Fr(rng.randint(-9, 9), 31), p[1] + Fr(rng.randint(-9, 9), 31)))
    xs, ps, ks = [], [], []
    tries = 0
    while len(xs) < n and tries < 400:
        tries += 1
        k = comps[rng.randrange(gamma)]
        a, b = rng.choice(k.segs)
        t = Fr(rng.randint(0, 16), 16)
        q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        x = (q[0] + Fr(rng.randint(-20, 20), 97), q[1] + Fr(rng.randint(-20, 20), 97))
        if any(c.contains(x) for c in comps):
            continue
        d, p, kk = min(((*nearest(x, a2, b2), i) for i, c in enumerate(comps) for a2, b2 in c.segs), key=lambda z: z[0])
        assert free(x, (x[0] + Fr(999, 1000) * (p[0] - x[0]), x[1] + Fr(999, 1000) * (p[1] - x[1])), comps)
        # the sigma_i have to be disjoint (guaranteed by 4 eps < delta_0 in the text)
        if any(inter(x, p, x2, p2) and not (p == p2 and inter(x, p, x2, p2) == [p]) for x2, p2 in zip(xs, ps)):
            continue
        xs.append(x), ps.append(p), ks.append(kk)
    if len(xs) < 2:
        return None
    n = len(xs)
    nodes = list({w for w in way if not any(c.contains(w) for c in comps)} | set(xs))
    adj = {u: set() for u in nodes}
    for u, v in itertools.combinations(nodes, 2):
        if free(u, v, comps):
            adj[u].add(v)
            adj[v].add(u)
    H0 = []
    for i in range(n):
        dist, prev = dijkstra(adj, xs[i])
        for j in range(i + 1, n):
            if xs[j] not in dist:
                return None
            v = xs[j]
            while v != xs[i]:
                H0.append((prev[v], v))
                v = prev[v]
    H0 = list({tuple(sorted(s)) for s in H0})
    res = {}
    for mode in ('text', 'control'):
        ys = []
        for x, p in zip(xs, ps):
            best = Fr(0)
            if mode == 'text':
                pd = sub(p, x)
                for a, b in H0:
                    for z in inter(x, p, a, b):
                        best = max(best, dot(sub(z, x), pd) / dot(pd, pd))
                assert best < 1
            ys.append((x[0] + best * (p[0] - x[0]), x[1] + best * (p[1] - x[1])))
        H = H0 + [(x, y) for x, y in zip(xs, ys) if x != y]
        assert all(free(a, b, comps) for a, b in H)
        G = PlaneGraph(H)
        if mode == 'text':
            f = [G.corner_face(y, sub(p, y)) for y, p in zip(ys, ps)]
            byk = {}
            for i in range(n):
                byk.setdefault(ks[i], set()).add(f[i])
            assert all(len(s) == 1 for s in byk.values()), 'two faces for one component'
            assert len(set(f)) <= gamma
            for i in range(n):      # y_i on the boundary walk of f(i)
                assert any(h[0] == ys[i] for h in G.walks[f[i]])
        inc = [{G.face[(y, w)] for w in G.adj[y]} for y in ys]
        allf = sorted(set().union(*inc))
        need = next(r for r in range(1, n + 1)
                    if any(all(s & set(c) for s in inc) for c in itertools.combinations(allf, r)))
        res[mode] = need
        if mode == 'text':
            assert need <= gamma
            res['size'] = (len(G.adj), len(G.face) // 2, len(G.walks))
            if len(set(f)) == 1 and n >= 4:
                order = []
                for h in G.walks[f[0]]:
                    if h[0] in ys and h[0] not in order:
                        order.append(h[0])
                D = {y: dijkstra(G.adj, y)[0] for y in order}
                for a, b, c, d in itertools.combinations(order, 4):
                    s = D[a][c] + D[b][d]
                    assert s >= max(D[a][b] + D[c][d], D[b][c] + D[a][d]) - 1e-9, 'crossing inequality'
                res['circ'] = math.comb(len(order), 4)
    res['twosided'] = len(set(ps)) < n
    return res


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    rng = random.Random(seed)
    done = {}
    circ = 0
    big = (0, 0, 0)
    bad_control = 0
    same_p = 0
    while sum(d[0] for d in done.values()) < N:
        gamma = rng.randint(1, 4)
        r = one(gamma, rng.randint(3, 8), rng)
        if r is None:
            continue
        d = done.setdefault(gamma, [0, {}])
        d[0] += 1
        d[1][r['text']] = d[1].get(r['text'], 0) + 1
        circ += r.get('circ', 0)
        big = max(big, r['size'])
        bad_control += r['control'] > gamma
        same_p += r['twosided']
    for g in sorted(done):
        print(f'gamma = {g}: {done[g][0]} domains; minimal number of faces covering the y_i -> how often:',
              dict(sorted(done[g][1].items())))
    print('largest graph (V, E, F):', big)
    print('cases with p_i = p_j for some i != j:', same_p)
    print('quadruples tested for the crossing inequality (one face):', circ)
    print('control y_i := x_i: count exceeds gamma in', bad_control, 'cases')
    print('ALL ASSERTIONS HELD')


if __name__ == '__main__':
    main()
