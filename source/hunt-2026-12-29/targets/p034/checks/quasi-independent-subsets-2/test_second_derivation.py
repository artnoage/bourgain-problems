"""Test of the second derivation of Lemma 3.1 (pigeonhole on lambda_j, chain U_i).

For every J in 1..6 and every j<J with lambda_j - lambda_{j+1} < D/(4 log N) (this is all that (ii) is used for)
the steps 2 and 3 of the derivation are carried out and all their claims are asserted.
M = 4 Omega f, f = 1 (the derivation) and f < 1 (then only the claims (alpha), (beta), (gamma) are asserted).
"""
import random
import sys
from math import log
from lattice import *
from test_lemma31b import densest, dedupe, concentrated, h, EPS


def closed_index_sets(G, A):
    def cl(S):
        H = G.span([A[i] for i in S])
        return frozenset(i for i, a in enumerate(A) if member(H, a))
    seen = {frozenset(): 0}
    layer = [frozenset()]
    # height = longest chain; process by longest-path relaxation
    order = []
    todo = [frozenset()]
    succ = {}
    while todo:
        F = todo.pop()
        if F in succ:
            continue
        succ[F] = set()
        for i in range(len(A)):
            if i not in F:
                F2 = cl(list(F) + [i])
                succ[F].add(F2)
                if F2 not in succ:
                    todo.append(F2)
    height = {F: 0 for F in succ}
    for F in sorted(succ, key=len):
        for F2 in succ[F]:
            height[F2] = max(height[F2], height[F] + 1)
    return height


def chain(G, A0, B, N, M, K, D, maxdim, stats):
    ps = factor(N)
    W = G.span([A0[i] for i in B])
    U = W
    q = 1
    out = []
    for i, p in enumerate(ps, 1):
        q *= p
        V = G.mult(U, p)
        ys = quotient_basis(G, U, V, p)
        d = len(ys)
        if d > maxdim:
            return None
        co = {b: coords(V, ys, p, A0[b]) for b in B if member(U, A0[b])}
        subs = subspaces(p, d)
        best = None
        for (k, vecs, bas) in subs:
            val = sum(1 for c in co.values() if c in vecs) - M * K * k * log(p)
            if best is None or val > best[0] + EPS:
                best = (val, k, vecs, bas)
        _, k, vecs, bas = best
        gens = []
        for b in bas:
            v = [0] * G.m
            for ci, y in zip(b, ys):
                for t in range(G.m):
                    v[t] += ci * y[t]
            gens.append(v)
        U2 = hnf(list(V) + gens, G.m)
        for (k2, vecs2, _) in subs:  # (alpha)
            if vecs <= vecs2:
                assert sum(1 for c in co.values() if c in vecs2 and c not in vecs) <= M * K * (k2 - k) * log(p) + EPS
        assert k * log(p) <= len(B) / (M * K) + EPS <= D / M + 2 * EPS  # (beta)
        qW = G.mult(W, q)
        assert subset(qW, U2) and log(index(U2, qW)) <= i * D / M + EPS  # (gamma)
        if k:
            stats["U_i != pU"] = stats.get("U_i != pU", 0) + 1
        miss = sum(1 for c in co.values() if c not in vecs)
        out.append((p, U2, U, miss))
        U = U2
    return W, U, out


def main(seed, count):
    rng = random.Random(seed)
    stats = {}
    for it in range(count):
        if rng.random() < 0.6:
            N = rng.choice([2, 2, 2, 4, 3, 6])
            p = rng.choice(factor(N))
            r = rng.randint(2, 5) if N in (2, 4) else rng.randint(2, 3)
            G = Group(r)
            A = dedupe(G, concentrated(rng, r, rng.randint(3, 8), p))
            res = densest(G, A, N, True)
        else:
            N = rng.choice([2, 4, 3, 6])
            m = rng.randint(2, 4)
            R = []
            for i in range(m):
                if rng.random() < 0.6:
                    v = [0] * m
                    v[i] = rng.choice([2, 4, 8, 16, 3, 9, 6, 12])
                    R.append(v)
            G = Group(m, R)
            A = dedupe(G, concentrated(rng, m, rng.randint(2, 6), rng.choice(factor(N))))
            res = densest(G, A, N, False)
        if res is None or res == "big":
            continue
        K, A0, D = res
        n = len(A0)
        ps = factor(N)
        Om = len(ps)
        ht = closed_index_sets(G, A0)
        for J in range(1, 7):
            lam = []
            arg = []
            for j in range(J + 1):
                c = min((v, sorted(F)) for F, v in ht.items() if len(F) >= (1 - j / (2 * J)) * n - EPS)
                lam.append(c[0])
                arg.append(c[1])
            ell = max(ht.values())
            assert lam[0] <= ell
            js = [j for j in range(J) if lam[j] - lam[j + 1] < D / (4 * log(N)) - EPS]
            if ell < J * D / (4 * log(N)) - EPS:
                assert js
                stats["(ii) holds"] = stats.get("(ii) holds", 0) + 1
            for j in js:
                B = arg[j]
                for f in (1, 0.3, 0.1):
                    r = chain(G, A0, B, N, 4 * Om * f, K, D, 6 if N in (2, 4) else 3, stats)
                    if r is None:
                        stats["skip"] = stats.get("skip", 0) + 1
                        continue
                    W, UO, out = r
                    if f == 1:
                        NW = G.mult(W, N)
                        assert log(index(UO, NW)) <= D / 4 + EPS
                        # step 2 for Y = U_Omega and for random Y = NW + <few elements of W>
                        Ys = [UO]
                        for _ in range(3):
                            Y = NW
                            for _ in range(rng.randint(0, 2)):
                                v = [0] * G.m
                                for row in W:
                                    cc = rng.randint(0, N - 1)
                                    for t in range(G.m):
                                        v[t] += cc * row[t]
                                Y2 = hnf(list(Y) + [v], G.m)
                                if log(index(Y2, NW)) <= D / 4 + EPS:
                                    Y = Y2
                            Ys.append(Y)
                        for Y in Ys:
                            out_n = sum(1 for b in B if not member(Y, A0[b]))
                            assert out_n > n / (2 * J) - EPS
                        good = [x for x in out if x[3] > n / (2 * J * Om) - EPS]
                        assert good
                        for (p, V, Wp, miss) in good:
                            assert V != Wp and subset(G.mult(Wp, p), V) and subset(Wp, G.span(A0))
                        stats["layer found"] = stats.get("layer found", 0) + 1
    print(seed, stats)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
