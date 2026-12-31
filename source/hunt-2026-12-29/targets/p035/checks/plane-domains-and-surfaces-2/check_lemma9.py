#!/usr/bin/env python3
"""Test of the operator E of Lemma 9 (NOTE-DUNFORD-PETTIS-PLANE-DOMAINS-AND-SURFACES.md (audited version), 5.1) on random finite trees.

For the constructed E every Ef(x) is a mean of f over a probability measure mu_x on F,
so the best Lipschitz constant of E is max_{x,y} W_1(mu_x, mu_y)/d(x,y), and on a tree
W_1 is the sum over the edges e of len(e)*|mu_x(below e) - mu_y(below e)|.
The means over t are computed exactly (the class of x is piecewise constant in t);
only the dyadic weights theta_j use floating point (log2).
Claims tested: mu_x = delta_x on F; classes have diameter < 2s;
P(x,y not equivalent) <= d(x,y)/s; Lipschitz constant <= 112.
"""
import math
import random
import sys
from fractions import Fraction as Fr


def random_tree(n, rng):
    kind = rng.randrange(4)
    par, ln = [None], [Fr(0)]
    for v in range(1, n):
        if kind == 0:
            p = rng.randrange(v)
        elif kind == 1:
            p = v - 1
        elif kind == 2:
            p = (v - 1) // 2
        else:
            p = max(0, v - rng.randint(1, 3))
        par.append(p)
        ln.append(Fr(rng.choice([1, 1, 2, 3, 7, 50])) if rng.random() < 0.8 else Fr(1, rng.randint(2, 30)))
    return par, ln


def run(n, rng):
    par, ln = random_tree(n, rng)
    h = [Fr(0)] * n
    anc = [[0]]
    for v in range(1, n):
        h[v] = h[par[v]] + ln[v]
        anc.append(anc[par[v]] + [v])

    def meet(x, y):
        m = 0
        for a, b in zip(anc[x], anc[y]):
            if a != b:
                break
            m = a
        return m
    M = [[h[meet(x, y)] for y in range(n)] for x in range(n)]
    d = [[h[x] + h[y] - 2 * M[x][y] for y in range(n)] for x in range(n)]
    F = sorted(rng.sample(range(n), rng.randint(1, max(1, n // 2))))
    inF = set(F)
    rho = [min(d[x][z] for z in F) for x in range(n)]
    out = [x for x in range(n) if x not in inF]
    if not out:
        return Fr(0)
    js = set()
    th = {}
    for x in out:
        l = math.log2(rho[x])
        for j in range(math.floor(l) - 1, math.ceil(l) + 2):
            w = 1 - abs(l - j)
            if w > 0:
                js.add(j)
                th[(x, j)] = w
    mean = {}
    for j in js:
        s = Fr(2) ** j
        # breakpoints of t: residues of the heights mod s
        br = sorted({hh % s for hh in h} | {Fr(0)}) + [s]
        nonint = {}
        for a, b in zip(br, br[1:]):
            t = (a + b) / 2
            k = [math.floor((hh - t) / s) for hh in h]
            lab = [-1] * n
            classes = []
            for x in range(n):
                if lab[x] < 0:
                    c = len(classes)
                    Q = [y for y in range(n) if k[y] == k[x] and math.floor((M[x][y] - t) / s) == k[x]]
                    for y in Q:
                        assert lab[y] < 0, 'not an equivalence relation'
                        lab[y] = c
                    classes.append(Q)
            for Q in classes:
                assert max(d[x][y] for x in Q for y in Q) < 2 * s, 'diameter'
                z = min(F, key=lambda z: min(d[z][q] for q in Q))
                for x in Q:
                    if (x, j) in th:
                        m = mean.setdefault((x, j), {})
                        m[z] = m.get(z, Fr(0)) + (b - a) / s
            for x in range(n):
                for y in range(x):
                    if lab[x] != lab[y]:
                        nonint[(x, y)] = nonint.get((x, y), Fr(0)) + (b - a) / s
        for (x, y), p in nonint.items():
            assert p <= d[x][y] / s, 'probability'
    below = [[0.0] * n for _ in range(n)]
    for x in range(n):
        mu = {x: 1.0} if x in inF else {}
        if x not in inF:
            for j in js:
                if (x, j) in th:
                    for z, p in mean[(x, j)].items():
                        mu[z] = mu.get(z, 0.0) + th[(x, j)] * float(p)
        assert abs(sum(mu.values()) - 1) < 1e-9
        for z, p in mu.items():
            for a in anc[z]:
                below[x][a] += p
    worst = 0.0
    for x in range(n):
        for y in range(x):
            w = sum(float(ln[e]) * abs(below[x][e] - below[y][e]) for e in range(1, n))
            worst = max(worst, w / float(d[x][y]))
    return worst


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    vals = [float(run(rng.randint(2, 40), rng)) for _ in range(N)]
    print(f'{N} random trees: all assertions held; largest Lipschitz constant of E: {max(vals):.3f} (bound in the text: 112)')
    assert max(vals) <= 112


if __name__ == '__main__':
    main()
