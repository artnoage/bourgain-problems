"""[M] 3.1: the chain of subgroups, by complete enumeration of the subgroups of small groups.
A is made to satisfy (1.1) (subset of largest ratio).  Checked: existence, (i)-(iv) with the inner induction, (3.1), (3.2), the layers.
All inequalities between logarithms are checked with exact integers where possible (else tolerance 1e-9).
[S] Lemma 2 is checked for the same sets: the construction of the proof is carried out, (2.2), (a), (b), (c).
"""
import math
import random
from abgroup import Group, SMALL, size, factor

random.seed(1)
TOL = 1e-9
stat = {"sets": 0, "layers": 0, "steps": 0, "maxJ": 0, "strict": 0, "S_layers": 0, "S_i": {}, "nontrivial_Wj": 0}


def dense_subset(G, A0):
    best = None
    for U in G.subgroups():
        if U == 1:
            continue
        c = size(A0 & U)
        r = c / math.log(size(U))
        if best is None or r > best[0] + 1e-12:
            best = (r, U)
    return A0 & best[1], best[1]


def between(G, lo, hi):
    return [U for U in G.subgroups() if U & lo == lo and U & hi == U]


def check_M(G, N, A, W, primes):
    d = math.log(size(W))
    K = size(A) / d
    Om = len(primes)
    chain = [W]
    j = 0
    while chain[-1] != 1 or j % Om:
        j += 1
        p = primes[(j - 1) % Om]
        prev = chain[-1]
        pW = G.times(p, prev)
        cands = between(G, pW, prev)
        val = {U: size(A & U) - 4 * Om * K * math.log(size(U) / size(pW)) for U in cands}
        m = max(val.values())
        Wj = random.choice([U for U in cands if val[U] > m - TOL])
        # (i)
        assert G.times(p, prev) & Wj == G.times(p, prev)
        # (ii)
        for U in between(G, Wj, prev):
            assert size(A & U & ~Wj) <= 4 * Om * K * math.log(size(U) / size(Wj)) + TOL
        # (iii)
        assert math.log(size(Wj) / size(pW)) <= math.log(size(Wj)) / (4 * Om) + TOL
        if Wj != pW:
            stat["nontrivial_Wj"] += 1
        chain.append(Wj)
        stat["steps"] += 1
        if j > 60:
            raise RuntimeError("chain does not end")
    # (iv) with the induction
    ext = chain + [1] * Om
    for j0 in range(len(chain)):
        q = 1
        for i in range(0, Om + 1):
            if i:
                q *= primes[(j0 + i - 1) % Om]
            qW = G.times(q, ext[j0])
            assert ext[j0 + i] & qW == qW
            assert math.log(size(ext[j0 + i]) / size(qW)) <= i / (4 * Om) * math.log(size(ext[j0])) + TOL
        assert q == N
        assert math.log(size(ext[j0 + Om])) <= math.log(size(ext[j0])) / 4 + TOL
    J = next(i for i, m in enumerate(chain) if m == 1)
    h = [math.log(size(chain[i])) for i in range(J)]
    assert sum(h) <= 4 / 3 * Om * d + TOL
    un = 0
    for i in range(J):
        Ai = A & chain[i] & ~chain[i + 1]
        assert size(Ai) <= K * h[i] + TOL
        assert un & Ai == 0
        un |= Ai
        if Ai:
            stat["layers"] += 1
    assert un == A
    stat["maxJ"] = max(stat["maxJ"], J)


def check_S(G, N, A, W, primes):
    e = len(primes)
    M = 2 ** (e + 1) * e * math.log2(N)
    d = math.log(size(W))
    K = size(A) / d
    Wi = W
    T = 1
    cur = W
    for i in range(1, e + 1):
        p = primes[i - 1]
        Wi = G.times(p, Wi)
        V = G.sumset(Wi, T)
        assert cur & V == V and V & G.times(p, cur) == G.times(p, cur)
        cands = between(G, V, cur)
        val = {U: size(A & U & ~V) - M * K * math.log(size(U) / size(V)) for U in cands}
        m = max(val.values())
        Vp = random.choice([U for U in cands if val[U] > m - TOL])
        assert math.log(size(Vp) / size(V)) <= d / M + TOL
        if 2 * size(A & cur & ~Vp) >= size(A & cur):
            assert Vp != cur
            for Y in between(G, Vp, cur):
                assert size(A & Y & ~Vp) <= M * K * math.log(size(Y) / size(Vp)) + TOL
            assert size(A & cur & ~Vp) >= 2.0 ** -e * K * d - TOL
            stat["S_layers"] += 1
            stat["S_i"][i] = stat["S_i"].get(i, 0) + 1
            return
        ys = []
        t = V
        for y in G.members(Vp):
            if not (t >> y & 1):
                ys.append(y)
                t = G.join1(t, y)
        T = G.gen(ys, T)
        cur2 = G.sumset(Wi, T)
        assert cur2 == Vp
        assert math.log(size(T)) <= i * math.log2(N) / M * d + TOL
        assert size(A & cur2) >= 2.0 ** -i * K * d - TOL
        cur = cur2
    raise AssertionError("no layer found")


for mods in SMALL:
    G = Group(mods)
    subs = G.subgroups()
    cnt = 0
    for trial in range(120 if G.n <= 36 else 40):
        q = random.random()
        kind = random.randrange(3)
        if kind == 0:
            A0 = sum(1 << a for a in range(1, G.n) if random.random() < q)
        elif kind == 1:       # planted: dense part in a random subgroup, sparse part outside
            U = random.choice(subs)
            A0 = sum(1 << a for a in range(1, G.n) if random.random() < (0.9 if U >> a & 1 else 0.2 * q))
        else:                 # union of cosets of a subgroup
            U = random.choice(subs)
            A0 = 0
            for a in random.sample(range(G.n), k=min(3, G.n)):
                for u in G.members(U):
                    A0 |= 1 << G.addt[a][u]
            A0 &= ~1
        if A0 == 0:
            continue
        A, W = dense_subset(G, A0)
        assert G.gen(G.members(A)) == W
        d = math.log(size(W))
        K = size(A) / d
        for U in subs:
            if U & W == U:
                assert size(A & U) <= K * math.log(size(U)) + TOL if U != 1 else size(A & U) == 0
        for N in {G.exp, 2 * G.exp}:
            pr = factor(N)
            random.shuffle(pr)
            check_M(G, N, A, W, pr)
            check_S(G, N, A, W, pr)
        cnt += 1
        stat["sets"] += 1
    print(mods, "subgroups", len(subs), "sets", cnt, "ok", flush=True)
print(stat)
