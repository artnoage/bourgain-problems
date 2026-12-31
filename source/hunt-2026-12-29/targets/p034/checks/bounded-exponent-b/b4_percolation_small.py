"""Exhaustive exact test of [M] 3.4 (and [S] Lemma 4 (i)-(v)) for small families in F_p-spaces, with multiplicities.
All S subset E, all u on a grid, all thresholds G (= HK), all Y subset L'.
"""
import itertools
import random
from fractions import Fraction as Fr

random.seed(4)


class Sp:
    """vectors of F_p^n as tuples; row reduced bases"""

    def __init__(self, p):
        self.p = p

    def reduce(self, basis, v):
        p = self.p
        v = list(v)
        for piv, row in basis:
            c = v[piv]
            if c:
                for i in range(len(v)):
                    v[i] = (v[i] - c * row[i]) % p
        return v

    def extend(self, basis, v):
        p = self.p
        v = self.reduce(basis, v)
        for i, c in enumerate(v):
            if c:
                inv = pow(c, -1, p)
                v = [(inv * x) % p for x in v]
                new = []
                for piv, row in basis:
                    d = row[i]
                    if d:
                        row = [(x - d * y) % p for x, y in zip(row, v)]
                    new.append((piv, row))
                new.append((i, v))
                return new
        return basis

    def span(self, vecs, basis=()):
        basis = list(basis)
        for v in vecs:
            basis = self.extend(basis, v)
        return basis

    def contains(self, basis, v):
        return not any(self.reduce(basis, v))


stats = dict(cases=0, sets=0, Ychecks=0, heavy=0, multi=0, maxn2=0.0, maxLH=0.0, words=0)


def run(p, vecs):
    sp = Sp(p)
    n = len(vecs)
    dimE = len(sp.span(vecs))
    # best constant in (3.5):  lam0 = max #{b : b in U}/dim U over all subspaces spanned by subsets of E
    lam0 = Fr(0)
    spans = {}
    for S in range(1 << n):
        idx = [i for i in range(n) if S >> i & 1]
        b = sp.span([vecs[i] for i in idx])
        spans[S] = b
        if b:
            lam0 = max(lam0, Fr(sum(1 for v in vecs if sp.contains(b, v)), len(b)))
    data = []
    for S in range(1 << n):
        idx = [i for i in range(n) if S >> i & 1]
        bs = spans[S]
        inS = [b for b in range(n) if sp.contains(bs, vecs[b])]
        L = [l for l in idx if not sp.contains(spans[S & ~(1 << l)], vecs[l])]
        B = [l for l in idx if l not in L]
        spB = sp.span([vecs[i] for i in B])
        # independence modulo span B, dimension of the direct sum
        assert len(bs) == len(spB) + len(L)
        # coefficients c_l(b): the unique c with vec(b) - c vec(l) in V(l) = span(S - l)
        coef = {}
        for b in inS:
            for l in L:
                Vl = spans[S & ~(1 << l)]
                sol = [c for c in range(p) if sp.contains(Vl, [(x - c * y) % p for x, y in zip(vecs[b], vecs[l])])]
                assert len(sol) == 1
                coef[b, l] = sol[0]
            rest = list(vecs[b])
            for l in L:
                rest = [(x - coef[b, l] * y) % p for x, y in zip(rest, vecs[l])]
            assert sp.contains(spB, rest)              # b = v_b + sum c_l(b) l with v_b in span B
        Lb = {b: frozenset(l for l in L if coef[b, l]) for b in inS}
        g = {}
        for l in L:
            Vl = spans[S & ~(1 << l)]
            g[l] = sum(1 for b in range(n) if sp.contains(bs, vecs[b]) and not sp.contains(Vl, vecs[b]))
            assert g[l] == sum(1 for b in inS if l in Lb[b])
        data.append((len(idx), idx, L, B, spB, inS, Lb, g, coef))
        stats["words"] += len(inS)
    for G in range(0, n + 1):
        # integral over v = u/K in [0,1] of E|L^H| / v = sum_a P(...)
        for (v1, v2) in ((Fr(1, 10), Fr(1, 5)), (Fr(1, 4), Fr(1, 2)), (Fr(1, 2), Fr(1))):
            pass
        for v in (Fr(1, 20), Fr(1, 7), Fr(1, 3), Fr(1, 2), Fr(4, 5)):
            EB = En1 = En2 = ELH = psi = Fr(0)
            for S, (k, idx, L, B, spB, inS, Lb, g, coef) in enumerate(data):
                w = v ** k * (1 - v) ** (n - k)
                LH = {l for l in L if g[l] > G}
                n1 = len(inS)
                n2 = sum(1 for b in inS if Lb[b] <= LH)
                assert n2 <= lam0 * (len(B) + len(LH))
                EB += w * len(B)
                En1 += w * n1
                En2 += w * n2
                ELH += w * len(LH)
                psi += w * sum(1 for a in range(n) if sp.contains(spans[S & ~(1 << a)], vecs[a]))
            assert EB == v * psi
            assert psi <= En1
            assert En2 <= lam0 * (EB + ELH)
        # exact integral of E|L^H| over v in [0,1] with weight 1/v:   sum_a int P(a-bar not in V(a), g > G) dv <= n/(G+1)
        tot = Fr(0)
        import math
        for S, (k, idx, L, B, spB, inS, Lb, g, coef) in enumerate(data):
            for l in L:
                if g[l] > G:
                    # P(S_v = S, l in S)/v = v^{k-1}(1-v)^{n-k}
                    tot += Fr(math.factorial(k - 1) * math.factorial(n - k), math.factorial(n))
        assert tot <= Fr(n, G + 1)
        stats["maxLH"] = max(stats["maxLH"], float(tot * (G + 1) / n))
        # restriction
        for S, (k, idx, L, B, spB, inS, Lb, g, coef) in enumerate(data):
            LH = {l for l in L if g[l] > G}
            stats["heavy"] += bool(LH)
            L1 = [l for l in L if l not in LH]
            A1 = [b for b in inS if Lb[b] & set(L1)]
            assert sum(len(Lb[b] & set(L1)) for b in A1) == sum(g[l] for l in L1)
            stats["multi"] += any(len(Lb[b] & set(L1)) > 1 for b in A1)
            stats["sets"] += 1
            if len(L1) > 6:
                continue
            for Ys in range(1 << len(L1)):
                Y = [L1[i] for i in range(len(L1)) if Ys >> i & 1]
                Vb = sp.span([vecs[l] for l in L if l not in Y], spB)
                assert len(sp.span([vecs[l] for l in Y], Vb)) == len(Vb) + len(Y)
                tot3 = 0
                for l in Y:
                    A3l = [b for b in A1 if Lb[b] & set(Y) == {l}]
                    tot3 += len(A3l)
                    if A3l:
                        cl = {}
                        for b in A3l:
                            cl.setdefault(coef[b, l], []).append(b)
                            assert sp.contains(Vb, [(x - coef[b, l] * y) % p for x, y in zip(vecs[b], vecs[l])])
                        best = max(cl.values(), key=len)
                        assert (p - 1) * len(best) >= len(A3l)
                        assert len(best) <= g[l] <= G
                stats["Ychecks"] += 1
    stats["cases"] += 1


for p, dim, sizes, reps in ((2, 3, (4, 5, 6, 7), 6), (2, 4, (6, 7, 8), 6), (3, 2, (4, 5, 6), 6), (3, 3, (6, 7), 6), (5, 2, (5, 6), 5), (2, 5, (8, 9), 3), (3, 4, (8,), 3)):
    allv = [v for v in itertools.product(range(p), repeat=dim) if any(v)]
    for n in sizes:
        for rep in range(reps):
            if rep % 2:
                vecs = [random.choice(allv) for _ in range(n)]                       # multiplicities possible
            else:
                basis = [tuple(int(i == j) for i in range(dim)) for j in range(dim)]
                pool = [tuple((x + c * y) % p for x, y in zip(basis[i], basis[j])) for i in range(dim) for j in range(dim) if i != j for c in range(p)]
                vecs = [random.choice(pool) for _ in range(n)]
            run(p, vecs)
    print(p, dim, "ok", flush=True)
print(stats)
