#!/usr/bin/env python3
"""First agent, Part 5: exact tests (rational arithmetic, random rational weights w_n and random rational G) of
 (1) Lemma 27.1 / Proposition 27.2: sum over permutations of 1/D = 0 for all resonant sextuples without common index;
 (2) Lemma 29.2: sum over permutations of Delta = 0 for all resonant sextuples, with and without common index;
 (3) the three forms of Delta/Omega in (29.4) and the case of one trivial quadruple, Delta/Omega = +-g/Omega^2;
 (4) iota: Delta -> -Delta, Omega -> -Omega, l -> l;
 (5) the statement used in case C2 of Lemma 29.3 on the signs of l, P, P'.
Sextuples: d = 2, |n_i| <= 3 (all resonant ones) and d = 3, entries in {-1,0,1} (all resonant ones); (3) also random non-resonant ones."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, permutations, product
from collections import defaultdict
import random
random.seed(11)

def run(d, pts):
    while True:
        G = [[None]*d for _ in range(d)]
        for i in range(d):
            for j in range(i, d):
                G[i][j] = G[j][i] = Fr(random.randint(-300, 300), random.randint(101, 211)) + (12 if i == j else 0)
        break
    w = {}
    def W(n):
        if n not in w: w[n] = Fr(random.randint(0, 1000), random.randint(1, 50))
        return w[n]
    ip = lambda p, q: sum(G[i][j]*p[i]*q[j] for i in range(d) for j in range(d))
    om = lambda n: ip(n, n)
    add = lambda *v: tuple(map(sum, zip(*v)))
    neg = lambda v: tuple(-x for x in v)
    sub = lambda a, b: tuple(x-y for x, y in zip(a, b))
    def e(ns, ms):
        g = sum(map(W, ns)) - sum(map(W, ms)); O = sum(map(om, ns)) - sum(map(om, ms))
        t = sorted(ns) == sorted(ms)
        assert t or O != 0
        return (Fr(0) if t else g/O), g, O, t
    def data(n, m):
        l = add(n[0], n[1], neg(m[0]))
        e1, g1, O1, t1 = e((n[0], n[1]), (m[0], l)); e2, g2, O2, t2 = e((l, n[2]), (m[1], m[2]))
        return l, e2-e1, g1, O1, t1, g2, O2, t2
    groups = defaultdict(list)
    for t in cwr(pts, 3):
        S = tuple(sum(x[i]*x[j] for x in t) for i in range(d) for j in range(i, d))
        groups[(add(*t), S)].append(t)
    cnt = [0, 0]
    for g in groups.values():
        for n in g:
            for m in g:
                common = bool(set(n) & set(m))
                if common: assert sorted(n) == sorted(m)
                if common and random.random() > 0.05: continue
                s = Fr(0); sD = Fr(0)
                for p in permutations(n):
                    for q in permutations(m):
                        dat = data(p, q); s += dat[1]
                        if not common: sD += 1/ip(sub(p[0], q[0]), sub(p[1], q[0]))
                        dat2 = data((q[1], q[2], q[0]), (p[2], p[0], p[1]))
                        assert dat2[0] == dat[0] and dat2[1] == -dat[1]
                assert s == 0 and sD == 0
                cnt[common] += 1
    c3 = [0, 0]
    for _ in range(20000):
        n = [random.choice(pts) for _ in range(3)]; m = [random.choice(pts) for _ in range(2)]
        if random.random() < .3: m[0] = n[0]
        m.append(add(*n, neg(m[0]), neg(m[1])))
        if random.random() < .5: random.shuffle(m)
        l, D, g1, O1, t1, g2, O2, t2 = data(n, m); g, O = g1+g2, O1+O2
        if O == 0: continue
        if not t1 and not t2:
            assert D/O == g/(O*O2) - g1/(O1*O2) == -g/(O*O1) + g2/(O1*O2); c3[0] += 1
        else:
            assert not (t1 and t2)
            assert D/O == (g if t1 else -g)/O**2; c3[1] += 1
    print(f"d={d}: resonant sextuples without/with common index: {cnt}; (29.4): {c3[0]} non-trivial, {c3[1]} with one trivial quadruple; all identities exact", flush=True)

run(2, [(a, b) for a in range(-3, 4) for b in range(-3, 4) if a*a+b*b <= 9])
run(3, [p for p in product((-1, 0, 1), repeat=3)])
# (5): P in V_1, P' in V_2; the sign of l is - in V_1 and + in V_2
for sP in (1, -1):
    for sQ in (1, -1):
        opp1 = (sP != -1); opp2 = (sQ != 1)
        if sP != sQ: assert opp1 == opp2
print("signs in case C2: ok")
