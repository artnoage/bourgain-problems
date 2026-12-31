"""Brute-force check of the bookkeeping of Section 3.3 (pairs / singles / inert pairs) and of Steps 1-3 of Section 3.2.
Elements are integer vectors; group = Z^r x prod Z_{n_i} (mods[i] = 0: Z)."""
import itertools, math, random
from collections import defaultdict
random.seed(3)

def red(v, mods): return tuple((x % n) if n else x for x, n in zip(v, mods))
def add(a, b, mods): return red([x + y for x, y in zip(a, b)], mods)
def mul(c, a, mods): return red([c * x for x in a], mods)
def comb(cs, hs, mods):
    s = [0] * len(mods)
    for c, h in zip(cs, hs):
        for i in range(len(s)): s[i] += c * h[i]
    return red(s, mods)
def overlap(A, B, mods):
    best = 0
    for s in (1, -1):
        cnt = defaultdict(int)
        for a in A:
            for b in B:
                cnt[add(mul(s, b, mods), mul(-1, a, mods), mods)] += 1
        best = max(best, max(cnt.values()))
    return best
def divides(q, c): return c == 0 if q is None else c % q == 0

def check33(H, q, xs, cs, mods):
    """H: dict x -> list, q: dict x -> type; B_1 = range(len(xs)). Checks every claim made on pairs (h,h')"""
    b1 = len(xs); f = math.factorial(b1)
    fam = defaultdict(list)
    for h in itertools.product(*[H[x] for x in xs]):
        if any(xs[i] == xs[j] and h[i] == h[j] for i in range(b1) for j in range(i)): continue
        fam[comb(cs, h, mods)].append(h)
    lhs = 0; sumbeta = 0
    dec = defaultdict(int)          # decomposition -> number of pairs (h,h')
    for w, L in fam.items():
        rho = len(L); inertall = 0; beta = 0
        for h in L:
            for hp in L:
                mate = {}
                for b in range(b1):
                    ms = [bb for bb in range(b1) if xs[b] == xs[bb] and h[b] == hp[bb]]
                    assert len(ms) <= 1
                    if ms: mate[b] = ms[0]
                assert len(set(mate.values())) == len(mate)
                pairs = tuple(sorted(mate.items()))
                s1 = [b for b in range(b1) if b not in mate]; s2 = [b for b in range(b1) if b not in mate.values()]
                inert = [(b, bb) for b, bb in pairs if divides(q[xs[b]], cs[b] - cs[bb])]
                for b, bb in pairs: assert cs[b] - cs[bb] in (0, 2, -2)
                for b, bb in inert: assert not any(mul(cs[b] - cs[bb], h[b], mods))
                act = [(xs[b], cs[b] - cs[bb], h[b]) for b, bb in pairs if (b, bb) not in inert] + [(xs[b], cs[b], h[b]) for b in s1] + [(xs[b], -cs[b], hp[b]) for b in s2]
                # (3.9), distinctness, coefficients not divisible by the type
                assert not any(comb([c for _, c, _ in act], [e for _, _, e in act], mods)) if act else True
                for i in range(len(act)):
                    assert not divides(q[act[i][0]], act[i][1])
                    for j in range(i): assert not (act[i][0] == act[j][0] and act[i][2] == act[j][2])
                if len(inert) == b1: inertall += 1
                else:
                    beta += 1; dec[(pairs,)] += 1
        assert inertall <= f * rho
        assert beta == rho * rho - inertall
        if rho > 2 * f:
            lhs += rho * rho
            assert 2 * beta >= rho * rho
        sumbeta += beta
    assert lhs <= 2 * sumbeta
    # count for every decomposition against the bound d^i * (number of solutions of Sigma')
    d = len(next(iter(H.values())))
    for (pairs,), n in dec.items():
        mate = dict(pairs)
        i = sum(divides(q[xs[b]], cs[b] - cs[bb]) for b, bb in pairs); p2 = len(pairs) - i; p = 2 * (b1 - len(pairs))
        sys_ = [(xs[b], cs[b] - cs[bb]) for b, bb in pairs if not divides(q[xs[b]], cs[b] - cs[bb])] + [(xs[b], cs[b]) for b in range(b1) if b not in mate] + [(xs[b], -cs[b]) for b in range(b1) if b not in mate.values()]
        assert len(sys_) == p + p2 >= 1 and 2 * i + 2 * p2 + p == 2 * b1
        if d ** len(sys_) <= 300000:
            r0 = 0
            for h in itertools.product(*[H[x] for x, _ in sys_]):
                if any(sys_[a][0] == sys_[b][0] and h[a] == h[b] for a in range(len(sys_)) for b in range(a)): continue
                r0 += not any(comb([c for _, c in sys_], h, mods))
            assert n <= d ** i * r0, (n, i, r0)
            if p2 == 0 and len({x for x, _ in sys_}) == 1: assert r0 <= math.factorial(p)
    return lhs, 2 * sumbeta, max(len(L) for L in fam.values())

def basis(n, k, off=0): return [tuple(int(i == j + off) for i in range(n)) for j in range(k)]
def fam_sets(qs, d, kind):
    """three free sets with types qs, sharing translates / matched sums"""
    n = 3 * d + 4
    mods = [0] * n
    H = {}
    if kind == 'same':     # translates of one set in different positions, same type
        q = qs[0]; mods = [q or 0] * n
        A = basis(n, d); z = basis(n, 4, 3 * d)
        H = {0: A, 1: [add(a, z[i % 2], mods) for i, a in enumerate(A)], 2: [add(mul(-1, a, mods), z[2 + (i // 2) % 2], mods) for i, a in enumerate(A)]}
        T = {0: q, 1: q, 2: q}
    elif kind == 'sums':
        q = qs[0]; mods = [q or 0] * n
        A = basis(n, d); B = basis(n, d, d)
        H = {0: A, 1: B, 2: [add(a, b, mods) for a, b in zip(A, B)]}; T = {0: q, 1: q, 2: q}
    else:                  # mixed types in Z_4^n x Z^..: type 4, type 2 = doubled, type inf
        mods = [4] * (2 * d) + [0] * (d + 4)
        A = basis(n, d); B = basis(n, d, d); C = basis(n, d, 2 * d)
        H = {0: A, 1: [mul(2, add(a, b, mods), mods) for a, b in zip(A, B)], 2: [add(c, a, mods) for a, c in zip(A, C)]}; T = {0: 4, 1: 2, 2: None}
    return H, T, mods

def main():
    print("3.3: all claims on pairs/singles/inert pairs")
    cnt = 0
    for kind in ('same', 'sums', 'mixed'):
        for q in ((2,), (3,), (4,), (None,)) if kind != 'mixed' else ((0,),):
            for d in (3, 4, 5):
                H, T, mods = fam_sets(q, d, kind)
                for xs in ((0, 1), (0, 2), (1, 2), (0, 0, 1), (0, 1, 1), (0, 1, 2), (0, 2, 2), (0, 0, 1, 1)):
                    if len(xs) == 4 and d > 4: continue
                    for cs in itertools.product((1, -1), repeat=len(xs)):
                        if cs[0] < 0: continue
                        r = check33(H, T, xs, cs, mods); cnt += 1
                print(f"  {kind:6s} types {tuple(T.values())} d={d}: ok; last (lhs, 2*sum beta, max rho_1) = {r}")
    print("  systems checked:", cnt)

if __name__ == "__main__":
    main()
