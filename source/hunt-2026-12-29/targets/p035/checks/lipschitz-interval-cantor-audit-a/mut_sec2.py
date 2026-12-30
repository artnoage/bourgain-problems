"""Section 2 of NOTE-LIPSCHITZ-INTERVAL-CANTOR.md on larger instances: many intervals per scale, so that the distances d(K,K')<=5
matter.  Busy sets are arbitrary (percolation on the window forest), active sets are arbitrary supersets.
Checks Lemma 2.1, (2.2), (2.3), (2.4), the window counts in Lemma 2.2 and sharpness information."""
import random, sys
from collections import defaultdict
from model import Tree, Windows

seed = int(sys.argv[1]); runs = int(sys.argv[2]); mut = sys.argv[3]
rng = random.Random(seed)
dmax = {'d4': 4, 'd3': 3, 'd2': 2}.get(mut, 5)
st = defaultdict(int)


def run():
    m, R, N = rng.choice([(2, 2, 4), (2, 2, 4), (2, 2, 5), (3, 2, 3), (2, 3, 3), (2, 2, 3)])
    Np = N + rng.choice([1, 1, 2])
    if R ** Np > 81:
        Np = N + 1
    T = Tree(m, N, rng)
    H = R ** Np
    q = rng.choice([2, 2, 3])
    lams = sorted(rng.choice([1, 1, 1, 2, 2, 3]) for _ in range(q))
    nstar = max(lams)
    WW, PAR, ORD = {}, {}, {}
    for lam in set(lams):
        w = Windows(T, R, Np, lam, nstar)
        par = {}
        for x in w.W:
            for y in w.children_rule(x):
                par[y] = x
        WW[lam] = w
        PAR[lam] = par
        ORD[lam] = sorted(w.W, key=lambda x: (x[0], -len(x[2])))
    busy, start, active = [], [], []
    for k in range(q):
        w, par, order = WW[lams[k]], PAR[lams[k]], ORD[lams[k]]
        p0 = rng.choice([0.02, 0.05, 0.1, 0.3]); p1 = rng.choice([0.3, 0.6, 0.8, 0.95])
        B, S = {}, {}
        for x in order:
            if x not in par:
                B[x] = False
                continue
            y = par[x]
            if y[0] == x[0]:
                B[x] = B[y] and rng.random() < p1          # same interval: O_f does not increase
            else:
                B[x] = rng.random() < (p1 if B[y] else p0)
            if B[x]:
                S[x] = S[y] if B[y] else x
        busy.append(B); start.append(S)
        A = set()
        pa = rng.choice([0.0, 0.05, 0.2])
        for x in order:
            n, a, b = x
            if len(b) > 1 and n == T.rk[b] - lams[k] and (B[x] or rng.random() < pa):
                A.add(x)
        active.append(A)
    # index of busy windows by (n, b)
    BI = []
    for k in range(q):
        D = defaultdict(list)
        for x, v in busy[k].items():
            if v:
                D[x[0]].append((x[1], x[2]))
        BI.append(D)

    def conflict(k, W):
        s, a, b = W
        res = []
        for j in range(q):
            if j == k:
                continue
            rngn = [s - 1] if j < k else list(range(s - (lams[j] - lams[k]), s + 1))
            if mut == 'no_e' and j < k: rngn = []
            if mut == 'l_short' and j > k: rngn = rngn[1:]          # lowest index removed
            if mut == 'l_nos' and j > k: rngn = rngn[:-1]           # index n = s removed
            if mut == 'e_same' and j < k: rngn = [s]                # index s instead of s-1
            cnt = 0
            for n in rngn:
                for aa, bb in BI[j].get(n, ()):
                    if (bb & b) and abs(aa - a // R ** (s - n)) <= dmax:
                        cnt += 1
            if cnt:
                res.append(j)
            assert cnt <= 11 * (lams[j] + 1) * m ** (lams[j] + 2)
        return res
    conf = [{W: conflict(k, W) for W in set(start[k].values())} for k in range(q)]
    st['starts'] += sum(map(len, conf)); st['conf'] += sum(1 for c in conf for v in c.values() if v)
    # Lemma 2.1
    for j in range(q):
        SJ = defaultdict(list)
        for V2 in start[j]:
            b = V2[2]
            if (len(b) == 1 and V2[0] == Np) or (len(b) > 1 and V2[0] == T.rk[b] - lams[j]):
                SJ[b].append(V2)
        for k in range(j + 1, q):
            for V in start[k]:
                n, a, b = V
                if not ((len(b) == 1 and n == Np) or (len(b) > 1 and n == T.rk[b] - lams[k])):
                    continue
                for V2 in SJ[b]:
                    dd = abs(a - V2[1] // R ** (V2[0] - n))
                    if dd <= 5:
                        st['trig'] += 1
                        if dd >= 3:
                            st['trig_far'] += 1
                        W, W2 = start[k][V], start[j][V2]
                        if not ((j in conf[k][W]) or (k in conf[j][W2])):
                            st['LEMMA 2.1 FAILS'] += 1
                            if dd <= 4: st['fails with d<=4'] += 1
                        # which case
                        s, s2 = W[0], W2[0]
                        st['case%d' % (1 if s2 < s else (2 if s2 <= n else 3))] += 1
    # served sets
    Sig = [set() for _ in range(q)]; NJ = [set() for _ in range(q)]; CJ = [set() for _ in range(q)]
    U = []
    for k in range(q):
        w = WW[lams[k]]
        for V, W in start[k].items():
            if conf[k][W]:
                continue
            n, a, b = V
            if len(b) == 1 and n == Np:
                Sig[k].add((a, b))
            if len(b) > 1 and n == T.rk[b] - lams[k]:
                L = w.length(n)
                for at in range(max(0, (a - 2) * L), min(H, (a + 3) * L)):
                    NJ[k].add((at, b))
        comps = defaultdict(list)
        for x in active[k]:
            L = w.length(x[0])
            comps[x[2]].append(((x[1] - 2) * L, (x[1] + 3) * L))
        UU = {}
        for b, iv in comps.items():
            iv.sort(); c = []
            for s, e in iv:
                if c and s <= c[-1][1]:
                    c[-1][1] = max(c[-1][1], e)
                else:
                    c.append([s, e])
            UU[b] = c
        U.append(UU)
    for k in range(q):
        for b, comp in U[k].items():
            for s, e in comp:
                if not any(s2 <= s <= e2 for j in range(q) if j != k for s2, e2 in U[j].get(b, ())):
                    st['owned'] += 1
                    for at in range(max(0, s), min(H, e)):
                        CJ[k].add((at, b))
                else:
                    st['notowned'] += 1
    for A_ in (Sig, NJ, CJ):
        for j in range(q):
            for k in range(j + 1, q):
                st['not disjoint'] += bool(A_[j] & A_[k])
    st['sig'] += sum(map(len, Sig)); st['nj'] += sum(map(len, NJ)); st['cj'] += sum(map(len, CJ))


for _ in range(runs):
    run()
print(mut, seed, {k: st[k] for k in ('trig','LEMMA 2.1 FAILS','fails with d<=4','not disjoint')})
