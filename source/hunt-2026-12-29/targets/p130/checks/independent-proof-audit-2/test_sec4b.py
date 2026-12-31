#!/usr/bin/env python3
"""Tests (not a proof) of the deterministic steps of Section 4 (4.4, 4.5, 4.6(a),(b),(c)).

Random hierarchies are built from the inside to the outside, so that (T1), (T2) hold by construction; (T4) is
checked and used only where the text uses it.  Then lambda(alpha) is prescribed by hand (adversarially: as large as
(4.8) allows) and all inequalities which follow from the definitions are tested:
  * nested-or-disjoint
  * number of nu for a given sigma
  * crowded inequality for each A, nu, and the telescoping sum n_i(j)-n_{i+1}(j)
  * selection: weight kept >= 2/3, linear independence of the selected k_alpha (exact rank over a prime field and over Q
    through the triangular matrix)
  * pieces: k^f_alpha is determined by Y_l, the long edges and the set of pieces
"""
import random, math, sys
from collections import defaultdict

P = 2**61 - 1


def rank_mod(rows):
    """rank of a list of sparse integer vectors (dict site->int) modulo the prime P."""
    rows = [dict((j, c % P) for j, c in r.items() if c % P) for r in rows]
    rk = 0
    pivots = {}
    for r in rows:
        r = dict(r)
        while r:
            j = min(r)
            if j in pivots:
                piv = pivots[j]
                f = r[j]
                for a, c in piv.items():
                    v = (r.get(a, 0) - f * c) % P
                    if v:
                        r[a] = v
                    else:
                        r.pop(a, None)
            else:
                inv = pow(r[j], P - 2, P)
                pivots[j] = {a: c * inv % P for a, c in r.items()}
                rk += 1
                break
    return rk


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, a):
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[a] = b


def make_hierarchy(rng, n, numax, d, R, D, origin_shift, join_prob, mode):
    """Random forest with steps.  Returns x, k, edges (u,v,s), DD[nu] = list of frozensets."""
    x = [None] * n
    # constituents as lists of node sets; positions are assigned at the end by a walk over the tree
    comps = [[v] for v in range(n)]
    edges = []
    DD = defaultdict(list)
    for nu in range(numax + 1):
        # comps = nu-constituents.  Join some of them by edges of step nu.
        order = list(range(len(comps)))
        rng.shuffle(order)
        groups = []
        cur = []
        for c in order:
            if cur and rng.random() < join_prob(nu):
                cur.append(c)
            else:
                if cur:
                    groups.append(cur)
                cur = [c]
        if cur:
            groups.append(cur)
        newcomps = []
        for g in groups:
            # random tree on the group g; edges of step nu
            adj = defaultdict(list)
            for t in range(1, len(g)):
                par = g[rng.randrange(max(0, t - 3), t)] if mode == 'path' else g[rng.randrange(t)]
                u = rng.choice(comps[par])
                w = rng.choice(comps[g[t]])
                edges.append((u, w, nu))
                adj[par].append(g[t])
                adj[g[t]].append(par)
            # choose disjoint connected unions of constituents of total size in [2^nu, 2^(nu+1))
            used = set()
            cand = g[:]
            rng.shuffle(cand)
            for st in cand:
                if st in used:
                    continue
                sel = [st]
                size = len(comps[st])
                if size >= 2 ** (nu + 1):
                    continue
                front = [y for y in adj[st] if y not in used]
                selset = {st}
                while size < 2 ** nu and front:
                    y = front.pop(rng.randrange(len(front)))
                    if y in selset or y in used:
                        continue
                    if size + len(comps[y]) < 2 ** (nu + 1):
                        selset.add(y)
                        size += len(comps[y])
                        front += [z for z in adj[y] if z not in used and z not in selset]
                if 2 ** nu <= size < 2 ** (nu + 1) and rng.random() < 0.9:
                    used |= selset
                    DD[nu].append(frozenset(v for c in selset for v in comps[c]))
            newcomps.append([v for c in g for v in comps[c]])
        comps = newcomps
    # positions
    adj = defaultdict(list)
    for u, w, s in edges:
        adj[u].append(w)
        adj[w].append(u)
    disp = [()]
    import itertools
    rngR = range(-2 * R, 2 * R + 1)
    disp = [p for p in itertools.product(rngR, repeat=d) if sum(c * c for c in p) <= 4 * R * R]
    drift = rng.random()
    if drift < 0.5:
        disp_used = [p for p in disp if all(c >= 0 for c in p) and sum(p) >= 2] or disp
    elif drift < 0.75:
        disp_used = [p for p in disp if sum(abs(c) for c in p) >= 2] or disp
    else:
        disp_used = disp
    seen = [False] * n
    for v in range(n):
        if seen[v]:
            continue
        x[v] = tuple(origin_shift + rng.randrange(-3, 4) for _ in range(d))
        seen[v] = True
        st = [v]
        while st:
            a = st.pop()
            for b in adj[a]:
                if not seen[b]:
                    dd = rng.choice(disp_used)
                    x[b] = tuple(p + q for p, q in zip(x[a], dd))
                    seen[b] = True
                    st.append(b)
    ball = [p for p in itertools.product(range(-R, R + 1), repeat=d) if sum(c * c for c in p) <= R * R]
    k = []
    for v in range(n):
        kv = defaultdict(int)
        budget = rng.randint(1, D)
        for _ in range(budget):
            q = rng.choice(ball)
            kv[tuple(a + b for a, b in zip(x[v], q))] += rng.choice((-1, 1))
        k.append({j: c for j, c in kv.items() if c})
    return x, k, edges, DD, ball


def norm1(j):
    return max(1.0, math.sqrt(sum(c * c for c in j)))


def run(seed, verbose=False):
    rng = random.Random(seed)
    d = rng.choice([1, 2, 3, 3])
    R = 1
    D = 4
    n = rng.choice([200, 400, 900])
    numax = int(math.log2(n)) + 1
    shift = rng.choice([0, 5, 40, 1000])
    pj = rng.uniform(0.3, 0.85)
    mode = rng.choice(['path', 'random'])
    x, k, edges, DD, ball = make_hierarchy(rng, n, numax, d, R, D, shift, lambda nu: pj, mode)

    def S(nodes):
        return {tuple(a + b for a, b in zip(x[v], q)) for v in nodes for q in ball}

    def kvec(nodes):
        r = defaultdict(int)
        for v in nodes:
            for j, c in k[v].items():
                r[j] += c
        return {j: c for j, c in r.items() if c}

    for nu in list(DD):
        DD[nu] = [a for a in DD[nu] if kvec(a)]
    # nested or disjoint
    allsets = [(nu, a) for nu in DD for a in DD[nu]]
    for i1 in range(len(allsets)):
        nu1, a1 = allsets[i1]
        for i2 in range(i1 + 1, len(allsets)):
            nu2, a2 = allsets[i2]
            if a1 & a2:
                lo, hi = (a1, a2) if nu1 < nu2 else (a2, a1)
                assert nu1 != nu2 and lo <= hi, "nested or disjoint fails"
    # blocks
    stats = defaultdict(int)
    for (Ni, Nip1) in [(1, 4), (2, 5), (2, 7), (3, 7), (0, numax + 1), (4, 9)]:
        rho = rng.choice([1.5, 3.0, 6.0, 20.0, 0.5])
        farnode = [norm1(x[v]) > rho for v in range(n)]

        def farsite(j):
            return norm1(j) > 3 * rho

        if not rho > R:  # (ii) of 4.2 needs rho_i > R
            # then i-far sites may be fed by near nodes; the text excludes this by nu_* large
            if any(farsite(j) and not farnode[v] for v in range(n) for j in k[v]):
                stats['skipped small rho'] += 1
                continue

        def constituents(N):
            u = DSU(n)
            for a, b, s in edges:
                if s < N:
                    u.union(a, b)
            c = defaultdict(set)
            for v in range(n):
                c[u.find(v)].add(v)
            return [frozenset(s) for s in c.values()]

        cons_i = constituents(Ni)
        cons_ip = constituents(Nip1)
        Sx = {xi: S(xi) for xi in cons_i}
        ni = defaultdict(int)
        nip = defaultdict(int)
        for xi in cons_i:
            for j in Sx[xi]:
                ni[j] += 1
        for xi in cons_ip:
            for j in S(xi):
                nip[j] += 1
        # "serious": a set with c1*m <= w, m>0; lambda is prescribed in (2 theta m, 2 C7 m]
        C7 = 1.0
        theta = rng.choice([0.05, 0.2])
        c1 = rng.choice([0.1, 0.3])
        c0 = rng.choice([0.05, 0.2, 0.4])
        serious = []
        info = {}
        for nu in range(Ni, Nip1):
            for a in DD.get(nu, []):
                m = sum(farnode[v] for v in a)
                kv = kvec(a)
                kf = {j: c for j, c in kv.items() if farsite(j)}
                w = len(kf)
                assert w <= len(ball) * m
                if m >= 2 ** ((1 - c0) * nu) and w >= c1 * m and w > 0 and rng.random() < 0.9:
                    lam = m * (2 * theta + (2 * C7 - 2 * theta) * rng.choice([1e-9, 0.02, 0.5, 1.0, rng.random()]))
                    serious.append((nu, a))
                    info[a] = (nu, m, w, lam, kf, kv)
        maxi = [(nu, a) for nu, a in serious if not any(a < b for _, b in serious)]
        # every serious set in exactly one maximal one
        for nu, a in serious:
            assert sum(a <= b for _, b in maxi) == 1
        # telescoping
        tot = defaultdict(int)
        for nuA, A in maxi:
            consA = [xi for xi in cons_i if xi <= A]
            assert sum(len(q) for q in consA) == len(A), "A is not a union of N_i-constituents"
            nA = defaultdict(int)
            for xi in consA:
                for j in Sx[xi]:
                    nA[j] += 1
            for j, c in nA.items():
                tot[j] += c - 1
            shared = {j for j, c in nA.items() if c >= 2 and farsite(j)}
            nfar = sum(farnode[v] for v in A)
            fam = defaultdict(list)
            for nu, a in serious:
                if a <= A:
                    fam[nu].append(a)
            free = []
            for nu, L in fam.items():
                cr = []
                for a in L:
                    kf = info[a][4]
                    if 2 * sum(j in shared for j in kf) >= len(kf):
                        cr.append(a)
                    else:
                        free.append(a)
                lhs = sum(info[a][3] for a in cr)
                rhs = 8 * C7 / c1 * sum(nA[j] - 1 for j in shared)
                assert lhs <= rhs + 1e-9, "crowded inequality"
                stats['crowded'] += len(cr)
            stats['free'] += len(free)
            if not free:
                continue
            # selection as in 4.6(a)
            h = math.ceil(math.log2(8 * C7 / theta))
            sig = defaultdict(list)
            for a in free:
                sig[int(math.floor(math.log2(info[a][1])))].append(a)
            for s, L in sig.items():
                nus = {info[a][0] for a in L}
                assert len(nus) <= (s + 1) / (1 - c0) - (s - 1) + 1
                assert all(s - 1 < q < (s + 1) / (1 - c0) for q in nus)
            Ap = {}
            for s, L in sig.items():
                bynu = defaultdict(list)
                for a in L:
                    bynu[info[a][0]].append(a)
                Ap[s] = max(bynu.values(), key=lambda q: sum(info[a][3] for a in q))
            for hh in (h, 1):  # hh=1: independence must hold also without separation of scales
                for s0 in range(hh):
                    lev = sorted([s for s in Ap if s % hh == s0], reverse=True)
                    if not lev:
                        continue
                    deleted = set()
                    I = []
                    js = {}
                    for s in lev:
                        for a in Ap[s]:
                            if a in deleted:
                                continue
                            kf = info[a][4]
                            cand = [j for j in kf if j not in shared]
                            assert cand
                            j = rng.choice(cand)
                            assert nA[j] == 1
                            js[a] = j
                            I.append(a)
                            for s2 in lev:
                                if s2 < s:
                                    hit = [b for b in Ap[s2] if any(tuple(p + q for p, q in zip(x[v], z)) == j for v in b for z in ball)]
                                    assert len(hit) <= 1
                                    deleted |= set(hit)
                    W = sum(info[a][3] for s in lev for a in Ap[s])
                    WI = sum(info[a][3] for a in I)
                    if hh == h:
                        assert W <= 1.5 * WI + 1e-9, ("weight", W, WI)
                    assert rank_mod([info[a][5] for a in I]) == len(I), "independence"
                    stats['selected'] += len(I)
                    stats['deleted'] += len(deleted)
                    stats['maxI'] = max(stats['maxI'], len(I))
            # alternative selection (second derivation in the report): by scales nu, separation H
            H = h + math.ceil(c0 * (Nip1 - 1))
            bynu = defaultdict(list)
            for a in free:
                bynu[info[a][0]].append(a)
            for r0 in range(H):
                lev = sorted([q for q in bynu if q % H == r0], reverse=True)
                deleted = set()
                I = []
                for q in lev:
                    for a in bynu[q]:
                        if a in deleted:
                            continue
                        cand = [j for j in info[a][4] if j not in shared]
                        j = rng.choice(cand)
                        I.append(a)
                        for q2 in lev:
                            if q2 < q:
                                hit = [b for b in bynu[q2] if any(tuple(p + z0 for p, z0 in zip(x[v], z)) == j for v in b for z in ball)]
                                assert len(hit) <= 1
                                deleted |= set(hit)
                if I:
                    W = sum(info[a][3] for q in lev for a in bynu[q])
                    WI = sum(info[a][3] for a in I)
                    assert W <= 1.5 * WI + 1e-9
                    assert rank_mod([info[a][5] for a in I]) == len(I)
                    stats['selected2'] += len(I)
            # pieces: k^f_alpha determined by the far part, the long edges and the set of pieces
            Aset = set(A)
            u = DSU(n)
            v_far = {v for v in A if farnode[v]}
            for a, b, s in edges:
                if a in v_far and b in v_far:
                    u.union(a, b)
            comp = defaultdict(set)
            for v in v_far:
                comp[u.find(v)].add(v)
            Y = [c for c in comp.values() if any(norm1(x[v]) > 2 * rho for v in c)]
            UY = set().union(*Y) if Y else set()
            u2 = DSU(n)
            nlong = 0
            for a, b, s in edges:
                if a in UY and b in UY:
                    if s < Ni:
                        u2.union(a, b)
                    else:
                        nlong += 1
            pcs = defaultdict(set)
            for v in UY:
                pcs[u2.find(v)].add(v)
            assert len(pcs) == len(Y) + nlong
            for a in free:
                inside = [p for p in pcs.values() if p <= a]
                cut = [p for p in pcs.values() if (p & a) and not (p <= a)]
                assert not cut
                r = defaultdict(int)
                for p in inside:
                    for v in p:
                        for j, c in k[v].items():
                            if farsite(j):
                                r[j] += c
                r = {j: c for j, c in r.items() if c}
                if rho > R:
                    assert r == info[a][4], "k^f not determined by pieces"
            stats['A'] += 1
        for j, c in tot.items():
            # sum over A of (n_A(j)-1)^+ <= n_i(j)-n_{i+1}(j)
            assert c <= ni[j] - nip[j], "telescoping"
    return stats


if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    s0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    total = defaultdict(int)
    for s in range(s0, s0 + N):
        st = run(s)
        for a, b in st.items():
            if a == 'maxI':
                total[a] = max(total[a], b)
            else:
                total[a] += b
    print('seeds', s0, s0 + N, dict(total))
