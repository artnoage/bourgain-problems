"""Exact (rational) tests, by enumeration of all subsets.

(1) [M] (3.3), Lemma 3.1:  R(t), d/dt_a log R(t), P(a in <S>), for random rational t in [0,1/2]^A, all a.
(2) [M] Lemma 3.2 for a chain (theta-chain with random choices W_j between p_jW_{j-1} and W_{j-1}: the lemma does not need the maximality),
    F_A(s) in floating point, E_j exactly, all s with 2s/K <= 1.
(3) [M] Lemma 3.3 exactly:  E|I| = (K/n) sum_k P_k(abar not in span R, g > G), R a uniform k-subset of E minus a, n = |E|; claim <= K/G for all G,
    even <= K/(G+1) for integers G.  [S] (3.3): sum over k of E_k (D_a-1)^+ <= n.
(4) [S] Lemma 3 for a layer W/V (V arbitrary subgroup containing pW or not: the lemma holds for every V).
"""
import itertools
import math
import random
from fractions import Fraction as Fr
from abgroup import Group, SMALL, size, factor
from b1_chain_lib import dense_subset, between

random.seed(3)
st = {"lemma31": 0, "lemma32": 0, "lemma33": 0, "S33": 0, "S3": 0, "max31": 0.0, "max32": 0.0, "max33": 0.0, "maxS33": 0.0, "maxS3": 0.0, "pm": 0, "ord2": 0, "mult": 0}


def w_table(G, A, V=1):
    """w(S) = sum_{n in {-1,0,1}^S} 2^{-|n|} 1{sum n_b b in V}, for all S (bit mask over the list A)"""
    n = len(A)
    # distribution vector for each S, built recursively
    tab = [None] * (1 << n)
    base = [Fr(0)] * G.n
    base[0] = Fr(1)
    tab[0] = base
    Vm = G.members(V)
    w = [None] * (1 << n)
    w[0] = Fr(1)
    for S in range(1, 1 << n):
        l = S & -S
        b = A[l.bit_length() - 1]
        prev = tab[S ^ l]
        cur = list(prev)
        nb = G.neg[b]
        for x, v in enumerate(prev):
            if v:
                cur[G.addt[x][b]] += v / 2
                cur[G.addt[x][nb]] += v / 2
        tab[S] = cur
        w[S] = sum(cur[v] for v in Vm)
    return w


def spans(G, A, V=1):
    n = len(A)
    sp = [None] * (1 << n)
    sp[0] = V
    for S in range(1, 1 << n):
        l = S & -S
        sp[S] = G.join1(sp[S ^ l], A[l.bit_length() - 1])
    return sp


GR = [m for m in SMALL if math.prod(m) <= 36]
for mods in GR:
    G = Group(mods)
    subs = G.subgroups()
    for trial in range(14):
        nA = random.randrange(1, min(8, G.n - 1) + 1)
        A = random.sample(range(1, G.n), nA)
        if trial % 3 == 0:                      # force pairs a, -a
            B = set()
            for a in A:
                B |= {a, G.neg[a]}
            A = sorted(B)[:8]
        nA = len(A)
        st["pm"] += any(G.neg[a] in A and G.neg[a] != a for a in A)
        st["ord2"] += any(G.neg[a] == a for a in A)
        w = w_table(G, A)
        sp = spans(G, A)
        full = (1 << nA) - 1
        # (3.3)
        for S in range(1 << nA):
            for i in range(nA):
                if not S >> i & 1:
                    diff = w[S | 1 << i] - w[S]
                    assert 0 <= diff <= w[S]
                    if not sp[S] >> A[i] & 1:
                        assert diff == 0
        t = [Fr(random.randrange(0, 13), 24) for _ in A]
        if trial % 4 == 1:
            t = [Fr(1, 2)] * nA
        for i in range(nA):
            rest = [k for k in range(nA) if k != i]
            R0 = Fr(0)
            R1 = Fr(0)
            P = Fr(0)
            for S in range(1 << nA):
                if S >> i & 1:
                    continue
                pi = Fr(1)
                pr = Fr(1)
                for k in rest:
                    if S >> k & 1:
                        pi *= t[k]
                        pr *= 2 * t[k]
                    else:
                        pi *= 1 - t[k]
                        pr *= 1 - 2 * t[k]
                R0 += pi * w[S]
                R1 += pi * (w[S | 1 << i] - w[S])
                if sp[S] >> A[i] & 1:
                    P += pr
            lhs = R1 / (R0 + t[i] * R1)
            assert lhs <= P, (mods, A, t, i, lhs, P)
            if P:
                st["max31"] = max(st["max31"], float(lhs / P))
            st["lemma31"] += 1

    # ---- Lemma 3.2
    for trial in range(8):
        A0 = sum(1 << a for a in random.sample(range(1, G.n), random.randrange(1, min(10, G.n - 1) + 1)))
        A = G.members(A0)
        W = G.gen(A)
        d = math.log(size(W))
        K = len(A) / d
        pr = factor(G.exp)
        random.shuffle(pr)
        chain = [W]
        j = 0
        while chain[-1] != 1:
            p = pr[j % len(pr)]
            j += 1
            pW = G.times(p, chain[-1])
            c = between(G, pW, chain[-1])
            Wj = random.choice(c)
            if j % len(pr) == 0 and random.random() < 0.7:
                Wj = pW
            chain.append(Wj)
            if j > 40:
                break
        if chain[-1] != 1:
            continue
        for frac in (0.02, 0.1, 0.25, 0.5):
            s = frac * K                       # s/K = frac <= 1/2
            q = Fr(2) * Fr(frac).limit_denominator(100)
            q = float(q)
            # F_A(s) directly on the dual group (= G), normalised Haar measure of the dual of the whole group: same distribution
            tot = 0.0
            for x in range(G.n):
                X = sum(math.cos(2 * math.pi * G.char(a, x)) for a in A) / K
                tot += math.exp(s * X)
            F = math.log(tot / G.n)
            SE = 0.0
            for i in range(len(chain) - 1):
                Aj = [a for a in A if chain[i] >> a & 1 and not chain[i + 1] >> a & 1]
                if not Aj:
                    continue
                spj = spans(G, Aj, chain[i + 1])
                nj = len(Aj)
                if len({spj[1 << k] for k in range(nj)}) < nj:
                    st["mult"] += 1
                for k in range(nj):
                    for S in range(1 << nj):
                        if S >> k & 1:
                            continue
                        if spj[S] >> Aj[k] & 1:
                            c = bin(S).count("1")
                            SE += q ** c * (1 - q) ** (nj - 1 - c)
            bound = s * s * d / (2 * K) + s / K * SE
            assert F <= bound + 1e-9, (mods, A, s, F, bound)
            st["max32"] = max(st["max32"], F / bound)
            st["lemma32"] += 1

    # ---- Lemma 3.3 and [S] (3.3), [S] Lemma 3
    for trial in range(10):
        p = random.choice(factor(G.exp))
        W = random.choice([U for U in subs if G.times(p, U) != U])
        pW = G.times(p, W)
        V = random.choice([U for U in between(G, pW, W) if U != W])
        pool = [a for a in G.members(W) if not V >> a & 1]
        E = random.sample(pool, random.randrange(1, min(10, len(pool)) + 1))
        n = len(E)
        sp = spans(G, E, V)
        for i in range(n):
            count = {}
            sumD = Fr(0)
            for S in range(1 << n):
                if S >> i & 1:
                    continue
                R = sp[S]
                if R >> E[i] & 1:
                    continue
                Ra = G.join1(R, E[i])
                g = sum(1 for b in E if Ra >> b & 1 and not R >> b & 1)
                k = bin(S).count("1")
                wgt = Fr(1, math.comb(n - 1, k)) / n     # = int_0^1 v^k (1-v)^{n-1-k} dv
                count[g] = count.get(g, Fr(0)) + wgt
                sumD += wgt * (g - 1)
            assert sumD <= 1
            st["maxS33"] = max(st["maxS33"], float(sumD))
            st["S33"] += 1
            for g0 in range(0, n + 1):
                P = sum(v for g, v in count.items() if g > g0)
                assert P * (g0 + 1) <= 1
                st["max33"] = max(st["max33"], float(P * (g0 + 1)))
                st["lemma33"] += 1
        # [S] Lemma 3: any V, any K>0 with s <= K/2
        V2 = random.choice([U for U in subs if U & W == U and U != W])
        pool = [a for a in G.members(W) if not V2 >> a & 1]
        E = random.sample(pool, random.randrange(1, min(10, len(pool)) + 1))
        n = len(E)
        sp = spans(G, E, V2)
        ann = [x for x in range(G.n) if all(abs(G.char(v, x) - round(G.char(v, x))) < 1e-9 for v in G.members(V2))]
        for tau in (0.03, 0.1, 0.3, 0.5):
            lhs = math.log(sum(math.exp(tau * sum(math.cos(2 * math.pi * G.char(a, x)) for a in E)) for x in ann) / len(ann))
            q = 2 * tau
            EC = 0.0
            for S in range(1 << n):
                c = bin(S).count("1")
                EC += q ** c * (1 - q) ** (n - c) * sum(1 for a in E if sp[S] >> a & 1)
            rhs = tau * tau * n / 2 + tau * EC
            assert lhs <= rhs + 1e-9
            st["maxS3"] = max(st["maxS3"], lhs / rhs)
            st["S3"] += 1
    print(mods, "ok", flush=True)
print(st)
