# Exact test of (29.2), (29.3), (29.4), {W,H4}+{E4,Lambda}=0 and of the order eta^2 of the modified energy, by polynomial brackets on a finite set of modes.
# {F,G} = -i B(F,G), B(F,G) = sum_l (d_{v_l}F d_{vb_l}G - d_{vb_l}F d_{v_l}G); all coefficients are rational, lambda = 1.
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
import random

def bracket(F, G):
    dF = [defaultdict(list), defaultdict(list)]; dG = [defaultdict(list), defaultdict(list)]
    for P, D in ((F, dF), (G, dG)):
        for (a, b), c in P.items():
            for l in set(a):
                r = list(a); r.remove(l); D[0][l].append((tuple(r), b, c * a.count(l)))
            for l in set(b):
                r = list(b); r.remove(l); D[1][l].append((a, tuple(r), c * b.count(l)))
    out = defaultdict(Q)
    for sgn, X, Y in ((1, dF[0], dG[1]), (-1, dF[1], dG[0])):
        for l in X:
            for (a, b, c) in X[l]:
                for (a2, b2, c2) in Y.get(l, ()):
                    out[(tuple(sorted(a + a2)), tuple(sorted(b + b2)))] += sgn * c * c2
    return {k: v for k, v in out.items() if v}

def add(*Ps):
    out = defaultdict(Q)
    for P in Ps:
        for k, v in P.items(): out[k] += v
    return {k: v for k, v in out.items() if v}

def run(d, modes, seed):
    rnd = random.Random(seed); S = set(modes)
    g = [[Q(0)] * d for _ in range(d)]
    for i in range(d):
        g[i][i] = Q(rnd.randint(200, 900), rnd.randint(101, 199))
        for j in range(i): g[i][j] = g[j][i] = Q(rnd.randint(-99, 99), 211)
    om = {n: sum(g[i][j] * n[i] * n[j] for i in range(d) for j in range(d)) for n in modes}
    w = {n: Q(rnd.randint(-50, 50), rnd.randint(1, 9)) for n in modes}
    plus = lambda p, q: tuple(x + y for x, y in zip(p, q)); minus = lambda p, q: tuple(x - y for x, y in zip(p, q))
    key = lambda a, b: (tuple(sorted(a)), tuple(sorted(b)))
    H4, E4 = defaultdict(Q), defaultdict(Q)
    def data(n1, n2, m1, m2): return om[n1] + om[n2] - om[m1] - om[m2], w[n1] + w[n2] - w[m1] - w[m2]
    for n1, n2, m1 in product(modes, repeat=3):
        m2 = minus(plus(n1, n2), m1)
        if m2 not in S: continue
        O, gg = data(n1, n2, m1, m2); H4[key((n1, n2), (m1, m2))] += Q(1, 2)
        if O != 0: E4[key((n1, n2), (m1, m2))] += Q(1, 2) * gg / O
        else: assert sorted((n1, n2)) == sorted((m1, m2))
    W = {key((n,), (n,)): w[n] for n in modes}; L = {key((n,), (n,)): om[n] for n in modes}
    t1 = add(bracket(W, H4), bracket(E4, L)) == {}
    rhs, E6, form, nres = defaultdict(Q), defaultdict(Q), True, 0
    def e(a, b, c, dd):
        O, gg = data(a, b, c, dd); return (gg / O if O != 0 else Q(0)), O, gg
    for n1, n2, n3, m1, m2 in product(modes, repeat=5):
        l = minus(plus(n1, n2), m1); m3 = minus(plus(l, n3), m2)
        if l not in S or m3 not in S: continue
        e1, O1, g1 = e(n1, n2, m1, l); e2, O2, g2 = e(l, n3, m2, m3); O, gg, D = O1 + O2, g1 + g2, e2 - e1
        k = key((n1, n2, n3), (m1, m2, m3)); rhs[k] += D
        if O != 0:
            E6[k] += -D / O
            if O1 and O2: form = form and D / O == gg / (O * O2) - g1 / (O1 * O2) == -gg / (O * O1) + g2 / (O1 * O2)
            else: form = form and abs(D / O) == abs(gg / O**2)
    B = bracket(E4, H4); t2 = B == {k: v for k, v in rhs.items() if v}          # (29.2): {E4,H4} = -i sum Delta v
    omega = lambda k: sum(om[n] for n in k[0]) - sum(om[n] for n in k[1])
    rest = add(B, bracket(E6, L)); t3 = all(omega(k) == 0 for k in rest)          # (29.3) on the non-resonant monomials
    # what remains is resonant and must come from sextuples with an inner index outside the finite set
    small = [k for k in rest if all(minus(plus(k[0][i], k[0][j]), k[1][c]) in S for i in range(3) for j in range(i) for c in range(3))]
    print(f"d={d}, {len(modes)} modes: {{W,H4}}+{{E4,L}}=0: {t1}; (29.2) with sign: {t2} ({len(B)} monomials); (29.3) on non-resonant monomials: {t3}; "
          f"(29.4): {form}; resonant rest: {len(rest)} monomials, with all inner indices in the set: {len(small)}")

run(1, [(n,) for n in range(-4, 5)], 1)
run(1, [(n,) for n in range(-6, 7)], 2)
run(2, [(a, b) for a in range(-1, 2) for b in range(-1, 2)], 3)
run(2, [(a, b) for a in range(-2, 2) for b in range(-1, 2)], 4)
run(3, [(a, b, c) for a in range(2) for b in range(2) for c in range(2)] + [(-1, 0, 0), (0, -1, 0), (0, 0, -1)], 5)
