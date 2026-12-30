"""Tests of Section 1.2-1.4 and Section 2 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md on small examples (exact arithmetic)."""
import random, sys, itertools
from fractions import Fraction as Fr
from model import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 30
rng = random.Random(seed)
stat = dict(pairs=0, triggered=0, conflicts=0, served_nodes=0, owned=0, timeserved=0, max_ratio=0.0)


def check_tree(T, R, Np):
    m = T.m
    for b in T.nodes:
        if T.isstrand(b):
            continue
        b1, b2 = T.children[b]
        assert not (b1 & b2) and (b1 | b2) == b
        for c in b1:
            for d in b2:
                assert dist(c, d) == T.rk[b]                      # (1.1)
        assert max(R ** (-dist(c, d)) for c in b for d in b if c != d) == R ** (-T.rk[b])
        for be in (b1, b2):
            assert T.rk[be] in (T.rk[b], T.rk[b] + 1)
        # at most m-1 consecutive nodes of the same rank
        k, x = 1, b
        while x in T.parent and T.rk[T.parent[x]] == T.rk[b]:
            x = T.parent[x]; k += 1
        assert k <= m - 1


def check_14(T, R, Np):
    # (1.4) for one pair (c,c'): sum of r(beta) over beta^e containing exactly one of c,c'
    m = T.m
    C = 2 * (m - 1) * Fr(R, R - 1)
    for c, d in itertools.combinations(T.strands, 2):
        s = Fr(0)
        for b in T.nodes:
            if T.isstrand(b):
                continue
            for be in T.children[b]:
                if (c in be) != (d in be):
                    s += Fr(1, R ** T.rk[b])
        assert s <= C * Fr(1, R ** dist(c, d)), (s, C)


def run():
    m = rng.choice([2, 2, 3])
    R = rng.choice([2, 2, 3])
    N = rng.choice([1, 2, 3]) if m == 2 else rng.choice([1, 2])
    Np = N + rng.choice([1, 2])
    if R ** Np > 32 and R == 3:
        Np = N + 1
    if R ** Np > 81:
        return
    T = Tree(m, N, rng)
    check_tree(T, R, Np)
    check_14(T, R, Np)
    q = rng.choice([2, 3, 4])
    lams = sorted(rng.choice([1, 1, 2, 3]) for _ in range(q))
    nstar = max(lams) + rng.choice([0, 1, 3])
    WW = {}
    for lam in set(lams):
        w = Windows(T, R, Np, lam, nstar)
        WW[lam] = w
        if len(w.W) <= 700:
            par = {}
            for x in w.W:
                ch = w.brute_children(x)
                assert ch == w.children_rule(x), (x, ch, w.children_rule(x))
                for y in ch:
                    assert y not in par
                    par[y] = x
                    assert y[0] - x[0] in (0, 1)
                if not ch:
                    assert T.isstrand(x[2]) and x[0] == Np       # final windows
        else:
            par = {}
            for x in w.W:
                for y in w.children_rule(x):
                    assert y not in par
                    par[y] = x
        roots = [x for x in w.W if x not in par]
        assert all(x[2] == T.root and x[0] == -nstar for x in roots)
        for x in w.W:                                            # (1.5)
            if not T.isstrand(x[2]):
                assert R ** (Np - T.rk[x[2]]) * R ** lam <= w.length(x[0])
        w.par = par
    H = R ** Np
    # labels
    kap = [Fr(1, rng.choice([2, 3, 4, 8])) for _ in range(q)]
    mu = [Fr(1, rng.choice([2, 3, 4, 8])) for _ in range(q)]
    fs = [random_function(T, R, Np, rng) for _ in range(q)]
    use_random_status = rng.random() < 0.35     # arbitrary busy sets (Lemma 2.1 does not need more)
    busy, active, start = [], [], []
    for k in range(q):
        w = WW[lams[k]]
        O = {x: Of(w, fs[k], x) for x in w.W}
        for y, x in w.par.items():
            assert O[y] <= R * O[x]
            if y[0] == x[0]:
                assert O[y] <= O[x]
        roots = [x for x in w.W if x not in w.par]
        for x in roots:
            assert O[x] <= 4 * Fr(1, R ** nstar)                 # (1.6)
        if use_random_status:
            p = rng.random()
            B = {x: (x in w.par) and rng.random() < p for x in w.W}
            # keep the only structural property: a child with the same interval of a quiet window is quiet
            for x in sorted(w.W, key=lambda x: (x[0], -len(x[2]))):
                if x in w.par and w.par[x][0] == x[0] and not B[w.par[x]]:
                    B[x] = False
        else:
            B = {x: (O[x] >= kap[k]) and (x in w.par) for x in w.W}
            if any(O[x] >= kap[k] for x in roots):
                # n_* too small for this kappa: quiet roots are enforced by hand
                pass
            for x in sorted(w.W, key=lambda x: (x[0], -len(x[2]))):
                if x in w.par and w.par[x][0] == x[0] and not B[w.par[x]]:
                    B[x] = False
        busy.append(B)
        A = {}
        for x in w.W:
            n, a, b = x
            if T.isstrand(b) or n != T.rk[b] - lams[k]:
                continue
            s, e = w.interval(x)
            act = B[x] or any(Df(T, R, Np, fs[k], t, b, H) > mu[k] for t in range(s, e + 1))
            A[x] = act
        active.append(A)

        def W1(x, B=B, w=w):
            while B[w.par[x]]:
                x = w.par[x]
            return x
        S = {x: W1(x) for x in w.W if B[x]}
        for x, y in S.items():
            assert w.par[y][0] == y[0] - 1     # the parent of a start window has a longer interval
        start.append(S)

    def d(n, a, n1, a1):
        """interval (n,a), interval (n1,a1) with n1>=n is moved up to the grid n"""
        return abs(a - a1 // (R ** (n1 - n)))

    # conflicts
    def conflict(k, W):
        s, a, b = W
        for j in range(q):
            if j == k:
                continue
            for V, bus in busy[j].items():
                if not bus:
                    continue
                n, aa, bb = V
                if n > s or not (bb & b):
                    continue
                In = a // (R ** (s - n))
                if abs(aa - In) > 5:
                    continue
                if j < k and n == s - 1:
                    return True
                if j > k and s - (lams[j] - lams[k]) <= n <= s:
                    return True
        return False
    conf = [{W: conflict(k, W) for W in set(start[k].values())} for k in range(q)]
    stat['conflicts'] += sum(sum(c.values()) for c in conf)

    # Lemma 2.1
    for j in range(q):
        for k in range(j + 1, q):
            for V in start[k]:
                n, a, b = V
                if T.isstrand(b):
                    if n != Np:
                        continue
                elif n != T.rk[b] - lams[k]:
                    continue
                for V2 in start[j]:
                    n2, a2, b2 = V2
                    if b2 != b:
                        continue
                    if T.isstrand(b):
                        if n2 != Np:
                            continue
                    elif n2 != T.rk[b] - lams[j]:
                        continue
                    assert n <= n2
                    if d(n, a, n2, a2) <= 5:
                        stat['triggered'] += 1
                        assert conf[k][start[k][V]] or conf[j][start[j][V2]], 'Lemma 2.1 fails'

    # Sigma, N, C
    Sig = [set() for _ in range(q)]
    NJ = [set() for _ in range(q)]
    CJ = [set() for _ in range(q)]
    U = [dict() for _ in range(q)]
    for k in range(q):
        w = WW[lams[k]]
        for V, W in start[k].items():
            n, a, b = V
            if conf[k][W]:
                continue
            if T.isstrand(b) and n == Np:
                Sig[k].add((a, b))
            if (not T.isstrand(b)) and n == T.rk[b] - lams[k]:
                L = w.length(n)
                for at in range(max(0, (a - 2) * L), min(H, (a + 3) * L)):
                    NJ[k].add((at, b))
        # units
        for b in T.nodes:
            if T.isstrand(b):
                continue
            L = w.length(T.rk[b] - lams[k])
            ivs = sorted(((x[1] - 2) * L, (x[1] + 3) * L) for x, act in active[k].items() if act and x[2] == b)
            comp = []
            for s, e in ivs:
                if comp and s <= comp[-1][1]:
                    comp[-1][1] = max(comp[-1][1], e)
                else:
                    comp.append([s, e])
            U[k][b] = comp
    for k in range(q):
        for b, comp in U[k].items():
            for s, e in comp:
                owned = True
                for j in range(q):
                    if j != k and any(s2 <= s <= e2 for s2, e2 in U[j][b]):
                        owned = False
                if owned:
                    stat['owned'] += 1
                    for at in range(max(0, s), min(H, e)):
                        CJ[k].add((at, b))
    for A_ in (Sig, NJ, CJ):
        for j in range(q):
            for k in range(j + 1, q):
                assert not (A_[j] & A_[k]), 'not disjoint'
    stat['timeserved'] += sum(map(len, Sig))
    stat['served_nodes'] += sum(map(len, NJ))

    # Lemma 2.2: number of windows that can cause a conflict / kill ownership
    for k in range(q):
        for W in set(start[k].values()):
            s, a, b = W
            for j in range(q):
                if j == k:
                    continue
                cnt = 0
                nodes_e = set()
                for V in busy[j]:
                    n, aa, bb = V
                    if n > s or not (bb & b) or abs(aa - a // (R ** (s - n))) > 5:
                        continue
                    if (j < k and n == s - 1) or (j > k and s - (lams[j] - lams[k]) <= n <= s):
                        cnt += 1
                        nodes_e.add((n, bb))
                bound = 22 * (lams[j] + 1) * m ** (lams[j] + 2)
                assert cnt <= bound
                stat['max_ratio'] = max(stat['max_ratio'], cnt / bound)
                if j < k:
                    assert len(nodes_e) <= m and all(b <= bb for _, bb in nodes_e)
                else:
                    byn = {}
                    for n, bb in nodes_e:
                        byn.setdefault(n, set()).add(bb)
                    assert all(len(v) <= m ** (lams[j] + 2) for v in byn.values())
                    assert len(byn) <= lams[j] + 1


for r in range(runs):
    run()
print('seed', seed, 'ok', stat)
