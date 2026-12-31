"""Section 4.4: letters, words, the final family. Structural identities, exact.

W is a finite abelian group, W1 a subgroup with p W in W1, E a subset of W minus W1. For subsets S of E:
  - letters L = {l in S : l not in <S-l> + W1}, B = S - L; the letters are independent modulo span B;
  - for l in L the number of b in E with k_l(b) != 0 equals g(l) as defined in Section 4.3;
  - for Y in L, V = preimage of span(B + (L-Y)): words with L_b cap Y = {l}, k_l(b) = k lie in k*l + V;
  - the family (k_l l), l in Y, is quasi-independent modulo V (k_l in 1..p-1);
  - identities E|B| = q beta, E n_1 >= beta with q = P(b in S), as polynomials in q (exact rationals).
"""
import itertools
import random
from fractions import Fraction

from abgroup import AbGroup


def analyse(g, W1, E, S, p):
    base = sorted(W1)
    sp = lambda T: g.span(list(T) + base)
    L = [l for l in S if l not in sp([x for x in S if x != l])]
    B = [x for x in S if x not in L]
    full, spB = sp(S), sp(B)
    ok = len(full) == len(spB) * p ** len(L)  # independence of the letters modulo span B

    def word(b):
        for ks in itertools.product(range(p), repeat=len(L)):
            x = b
            for k, l in zip(ks, L):
                x = g.add_table[x][g.neg[g.mult(k, l)]]
            if x in spB:
                yield ks

    words = {}
    for b in E:
        if b in full:
            sol = list(word(b))
            ok &= len(sol) == 1  # uniqueness of (4.10)
            words[b] = sol[0]
    for i, l in enumerate(L):
        Ql = sp([x for x in S if x != l])
        big = g.span(list(Ql) + [l])
        ok &= big == full
        gl = sum(1 for b in E if b in big and b not in Ql)
        ok &= gl == sum(1 for w in words.values() if w[i] != 0)
    return ok, L, B, words, full


def final_family(g, W1, E, L, B, words, p, rng):
    base = sorted(W1)
    Y = [i for i in range(len(L)) if rng.random() < 0.6]
    V = g.span(B + [L[i] for i in range(len(L)) if i not in Y] + base)
    ok = True
    gam = {}
    for i in Y:
        cls = {}
        for b, w in words.items():
            if w[i] != 0 and all(w[k] == 0 for k in Y if k != i):
                cls.setdefault(w[i], []).append(b)
        if not cls:
            continue
        k, members = max(cls.items(), key=lambda kv: len(kv[1]))
        gam[i] = g.mult(k, L[i])
        coset = {g.add_table[gam[i]][v] for v in V}
        ok &= set(members) <= coset
    fam = list(gam.values())
    for ns in itertools.product((-1, 0, 1), repeat=len(fam)):
        if any(ns):
            x = 0
            for n, f in zip(ns, fam):
                if n:
                    x = g.add_table[x][f if n == 1 else g.neg[f]]
            ok &= x not in V
    return ok, len(fam)


def main():
    rng = random.Random(11)
    settings = [([4, 4], 2), ([4, 2, 2], 2), ([8, 4], 2), ([9, 3], 3), ([9, 9], 3), ([2, 2, 2, 2], 2), ([3, 3, 3], 3),
                ([12, 6], 2), ([12, 6], 3), ([5, 5], 5), ([4, 4, 4], 2), ([6, 6], 3)]
    cases = bad = fams = 0
    for orders, p in settings:
        g = AbGroup(orders)
        everything = frozenset(range(g.size))
        low = g.scaled(p, everything)
        subs = [U for U in g.subgroups() if low <= U and len(U) < g.size]
        for _ in range(25):
            W1 = rng.choice(subs)
            pool = sorted(everything - W1)
            E = rng.sample(pool, min(len(pool), rng.randint(3, 14)))
            S = [x for x in E if rng.random() < rng.choice([0.2, 0.4, 0.6])]
            ok, L, B, words, full = analyse(g, W1, E, S, p)
            cases += 1
            bad += not ok
            for _ in range(3):
                ok, m = final_family(g, W1, E, L, B, words, p, rng)
                fams += m > 1
                bad += not ok
    print(f"letters and words: {cases} cases, {fams} final families with more than one element, failures: {bad}")

    # E|B| = q*beta(q) and E n_1 >= beta(q), exact, for all q = i/12.
    bad = cases = 0
    for orders, p in [([2, 2, 2], 2), ([3, 3], 3), ([4, 2], 2), ([4, 4], 2), ([9, 3], 3)]:
        g = AbGroup(orders)
        everything = frozenset(range(g.size))
        low = g.scaled(p, everything)
        subs = [U for U in g.subgroups() if low <= U and len(U) < g.size]
        for _ in range(4):
            W1 = rng.choice(subs)
            base = sorted(W1)
            pool = sorted(everything - W1)
            E = rng.sample(pool, min(len(pool), rng.randint(3, 8)))
            n = len(E)
            span = {m: g.span([E[i] for i in range(n) if m >> i & 1] + base) for m in range(1 << n)}
            for i in range(1, 12):
                q = Fraction(i, 12)
                beta = EB = En1 = Fraction(0)
                for m in range(1 << n):
                    k = bin(m).count("1")
                    pr = q ** k * (1 - q) ** (n - k)
                    for a in range(n):
                        inside = E[a] in span[m & ~(1 << a)]
                        beta += pr * inside
                        EB += pr * (inside and bool(m >> a & 1))
                        En1 += pr * (E[a] in span[m])
                cases += 1
                bad += not (EB == q * beta and En1 >= beta)
    print(f"E|B| = (u/K) beta(u), E n_1 >= beta(u): {cases} cases (exact), failures: {bad}")


if __name__ == "__main__":
    main()
