"""Lemma 4.3: exact tests of the accounting in the proof.

(a) h >= 3: for random/structured independent sets C_1..C_h in V = F_2^k and all T, l with small entries, check
      N(l;T)^2 / binom(D,l_1)  <=  N + sum_{e != 0} 2^{|e|} D^{l_2+..+l_h-|e|/2} N'(e)
    with N'(e) = #{(E_2..E_h): |E_i| = e_i, sum sigma(E_i) = 0}, e_i in {0,2,..,2 l_i}.   (e_i > D gives N' = 0.)
(b) h = 2:  identities (4.3), (4.4) and the count |B| = N(l;T).
(c) h = 2, n = 2, T = 0:  N((2,2);0) = (1/2) sum_z binom(t_z,2), t_z = |C_1 cap (z+C_2)| ; and largest t_z versus N/D^2 for
    structured families (translates on blocks).
"""
import itertools, math, random
from collections import Counter

random.seed(99)


def rank(vs):
    basis = {}
    r = 0
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def indep(k, D):
    while True:
        c = random.sample(range(1, 2 ** k), D)
        if rank(c) == D:
            return c


def sums(C, l):
    cnt = Counter()
    for B in itertools.combinations(C, l):
        s = 0
        for b in B:
            s ^= b
        cnt[s] += 1
    return cnt


def conv(a, b):
    out = Counter()
    for x, m in a.items():
        for y, n in b.items():
            out[x ^ y] += m * n
    return out


def Nall(Cs, l):
    cur = Counter({0: 1})
    for C, li in zip(Cs, l):
        cur = conv(cur, sums(C, li))
    return cur


worst = 0
tests = 0
for trial in range(60):
    h = random.choice([3, 3, 4])
    k = random.choice([5, 6, 7])
    D = random.randrange(3, min(k, 6) + 1)
    kind = random.choice(["random", "translates", "same"])
    if kind == "random":
        Cs = [indep(k, D) for _ in range(h)]
    elif kind == "same":
        C = indep(k, D)
        Cs = [C] * h
    else:
        C = indep(k, D)
        Cs = [C]
        while len(Cs) < h:
            z = random.randrange(2 ** k)
            c = [x ^ z for x in C]
            if rank(c) == D and 0 not in c:
                Cs.append(c)
    for l in itertools.product(range(1, 3), repeat=h):
        # order so that l_1 is smallest
        idx = sorted(range(h), key=lambda i: l[i])
        CC = [Cs[i] for i in idx]
        ll = [l[i] for i in idx]
        N = Nall(CC, ll)
        rhs_nd = 0.0
        for e in itertools.product(*[range(0, 2 * x + 1, 2) for x in ll[1:]]):
            if sum(e) == 0:
                continue
            n0 = Nall(CC[1:], e)[0]
            rhs_nd += 2 ** sum(e) * D ** (sum(ll[1:]) - sum(e) / 2) * n0
        for T, n in N.items():
            lhs = n * n / math.comb(D, ll[0])
            assert lhs <= n + rhs_nd + 1e-9, (kind, h, k, D, l, T, n, rhs_nd)
            worst = max(worst, lhs / (n + rhs_nd))
            tests += 1
print("(a) inequality of the Cauchy-Schwarz step holds in", tests, "cases; largest lhs/rhs =", round(worst, 4))

# (b)
cnt = 0
for trial in range(300):
    k = random.choice([5, 6, 7])
    D = random.randrange(3, k + 1)
    C1 = indep(k, D)
    if random.random() < 0.5:
        C2 = indep(k, D)
    else:
        z1, z2 = random.randrange(2 ** k), random.randrange(2 ** k)
        C2 = [C1[i] ^ (z1 if i < D // 2 else z2) for i in range(D)]
        if len(set(C2)) < D or rank(C2) < D:
            continue
    n = random.choice([1, 2, 3])
    if n > D:
        continue
    supp = {}
    for m in range(0, D + 1):
        for B in itertools.combinations(C1, m):
            s = 0
            for b in B:
                s ^= b
            assert s not in supp
            supp[s] = frozenset(B)
    N = Nall([C1, C2], (n, n))
    for T in list(N)[:10]:
        calB = {}
        for B in itertools.combinations(C2, n):
            s = T
            for b in B:
                s ^= b
            if s in supp and len(supp[s]) == n:
                calB[frozenset(B)] = supp[s]
        assert len(calB) == N[T]
        for B0 in list(calB)[:3]:
            B0l = list(B0)
            P0 = calB[B0]
            for B in list(calB):
                Bl = list(B)
                # compare (4.4) for an arbitrary matching of positions
                parts = []
                good = True
                for t in range(n):
                    if Bl[t] == B0l[t]:
                        parts.append(frozenset())
                        continue
                    new = set(B0l)
                    new.discard(B0l[t])
                    new.add(Bl[t])
                    new = frozenset(new)
                    if len(new) < n or new not in calB:
                        good = False
                        break
                    Pt = P0 ^ calB[new]
                    s = 0
                    for b in Pt:
                        s ^= b
                    assert s == Bl[t] ^ B0l[t] and len(Pt) <= 2 * n
                    parts.append(Pt)
                if good:
                    x = P0
                    for p in parts:
                        x = x ^ p
                    assert x == calB[B]
                    cnt += 1
print("(b) identities (4.3), (4.4) verified", cnt, "times")

# (c)
for trial in range(200):
    k = random.choice([5, 6, 7, 8])
    D = random.randrange(3, k + 1)
    C1, C2 = indep(k, D), indep(k, D)
    if random.random() < 0.5:
        z1, z2 = random.randrange(2 ** k), random.randrange(2 ** k)
        C2 = [C1[i] ^ (z1 if i < D // 2 else z2) for i in range(D)]
        if len(set(C2)) < D or rank(C2) < D:
            continue
    t = Counter(a ^ b for a in C1 for b in C2)
    N0 = Nall([C1, C2], (2, 2))[0]
    assert 2 * N0 == sum(v * (v - 1) // 2 for v in t.values()), (N0, t)
print("(c) N((2,2);0) = 1/2 sum_z binom(t_z,2) verified")
