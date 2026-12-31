"""Exact test of Lemma 2.1: P_red(u; m), no simple pairs, identity P(u) = P_red(u; m(u)), bounds independent of N.

A polynomial is a dict {(alpha, beta, mu): Fraction}; alpha, beta are tuples of exponents of u_n, ubar_n (n=-N..N), mu is the
exponent of m.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import factorial
from collections import defaultdict
import sys


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for i in range(total + 1):
        for rest in compositions(total - i, parts - 1):
            yield (i,) + rest


def mul(P, Q, maxdeg=None):
    R = defaultdict(Fr)
    for (a, b, mu), c in P.items():
        for (a2, b2, mu2), c2 in Q.items():
            R[(tuple(x + y for x, y in zip(a, a2)), tuple(x + y for x, y in zip(b, b2)), mu + mu2)] += c * c2
    return {k: v for k, v in R.items() if v != 0}


def add(P, Q, s=Fr(1)):
    R = defaultdict(Fr)
    for k, v in P.items():
        R[k] += v
    for k, v in Q.items():
        R[k] += s * v
    return {k: v for k, v in R.items() if v != 0}


def fact(t):
    r = 1
    for x in t:
        r *= factorial(x)
    return r


def run(N, p):
    modes = list(range(-N, N + 1))
    K = len(modes)
    zero = (0,) * K

    def unit(j, a=1):
        v = [0] * K
        v[j] = a
        return tuple(v)

    # P = fint |u|^{2p+2}
    comps = list(compositions(p + 1, K))
    bymom = defaultdict(list)
    for a in comps:
        bymom[sum(n * x for n, x in zip(modes, a))].append(a)
    P = {}
    for M, lst in bymom.items():
        for a in lst:
            for b in lst:
                P[(a, b, 0)] = Fr(factorial(p + 1) ** 2, fact(a) * fact(b))

    # group by kappa
    kappas = set()
    for h in range(0, p + 2):  # all kappa as in the text, also those for which e_t vanishes for small N
        cs = list(compositions(h, K))
        for a in cs:
            for b in cs:
                if any(x == 1 and y == 1 for x, y in zip(a, b)):
                    continue
                if sum(n * (x - y) for n, x, y in zip(modes, a, b)) == 0:
                    kappas.add((a, b))
    Pred = {}
    for ka, kb in kappas:
        size = sum(ka) + sum(kb)
        t = p + 1 - size // 2
        supp = [j for j in range(K) if ka[j] or kb[j]]
        # generating function coefficients: log-series L_a, a=1..t, then exp up to z^t via recursion t e_t = sum (-1)^{a-1} p_a e_{t-a}
        ps = {}
        for a in range(1, t + 1):
            q = defaultdict(Fr)
            if a == 1:
                q[(zero, zero, 1)] += 1
            else:
                for j in range(K):
                    q[(unit(j, a), unit(j, a), 0)] += 1
            for j in supp:
                q[(unit(j, a), unit(j, a), 0)] -= 1
            ps[a] = {k: v for k, v in q.items() if v != 0}
        e = [{(zero, zero, 0): Fr(1)}]
        for s in range(1, t + 1):
            acc = {}
            for a in range(1, s + 1):
                acc = add(acc, mul(ps[a], e[s - a]), Fr((-1) ** (a - 1)))
            e.append({k: v / s for k, v in acc.items()})
        coeff = Fr(factorial(p + 1) ** 2, fact(ka) * fact(kb))
        Pred = add(Pred, mul({(ka, kb, 0): coeff}, e[t]))
    # checks
    for (a, b, mu) in Pred:
        assert not any(x == 1 and y == 1 for x, y in zip(a, b)), "simple pair"
        assert sum(a) == sum(b)
        assert sum(n * (x - y) for n, x, y in zip(modes, a, b)) == 0
        assert sum(a) + sum(b) != 2
        assert sum(a) + sum(b) + 2 * mu == 2 * p + 2
    # substitute m = sum u ubar
    mpoly = {(unit(j), unit(j), 0): Fr(1) for j in range(K)}
    maxmu = max(mu for (_, _, mu) in Pred)
    powm = [{(zero, zero, 0): Fr(1)}]
    for _ in range(maxmu):
        powm.append(mul(powm[-1], mpoly))
    S = {}
    for mu in range(maxmu + 1):
        part = {(a, b, 0): v for (a, b, m), v in Pred.items() if m == mu}
        S = add(S, mul(part, powm[mu]))
    ok = (add(S, P, Fr(-1)) == {})
    # new in NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS: coefficient depends only on the multiplicities; invariance under n -> -n (the symmetry S)
    grp = {}
    for (a, b, mu), v in Pred.items():
        key = (tuple(sorted((x, y) for x, y in zip(a, b) if x or y)), mu)
        assert grp.setdefault(key, v) == v, "coefficient depends on more than the multiplicities"
        assert Pred[(a[::-1], b[::-1], mu)] == v, "not S-invariant"
    # and: if a monomial with (2.5) has the same multiplicities as an occurring one, it occurs, too
    pats = {}
    for (a, b, mu) in Pred:
        pats.setdefault((tuple(sorted((x, y) for x, y in zip(a, b) if x or y)), mu), 0)
    allm = {}
    for h in range(0, p + 2):
        cs = list(compositions(h, K))
        for a in cs:
            for b in cs:
                if sum(n * (x - y) for n, x, y in zip(modes, a, b)) == 0:
                    pt = tuple(sorted((x, y) for x, y in zip(a, b) if x or y))
                    for mu in range(p + 2):
                        if (pt, mu) in pats:
                            assert (a, b, mu) in Pred, "renaming changes the coefficient to 0"
    big = max(abs(v) for v in Pred.values())
    deg4k0 = {k: v for k, v in Pred.items() if sum(k[0]) == 2 and k[0] == k[1]}
    vals4 = set((mu, v) for (a, b, mu), v in deg4k0.items())
    deg0 = {k: v for k, v in Pred.items() if sum(k[0]) == 0}
    return ok, len(Pred), big, vals4, len(deg4k0), [(k[2], v) for k, v in deg0.items()]


for p, Ns in [(1, [1, 2, 3, 4, 6]), (2, [1, 2, 3, 4]), (3, [1, 2, 3]), (4, [1, 2])]:
    for N in Ns:
        ok, n, big, v4, n4, d0 = run(N, p)
        print(f"p={p} N={N}: identity {ok}; #monomials {n}; max coeff {big}; deg4,k=0: (m-power, coeff) {v4} for {n4} modes; deg0 {d0}")
        sys.stdout.flush()
