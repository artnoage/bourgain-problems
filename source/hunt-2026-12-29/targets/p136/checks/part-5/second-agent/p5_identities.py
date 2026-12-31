"""Independent exact checks for Part 5: Lemma 27.1, (27.4), Prop. 26.1(ii), Lemma 28.1(i), Lemma 29.2, (29.2)-(29.4)."""
from fractions import Fraction as F
from itertools import product, permutations, combinations_with_replacement
from collections import defaultdict
import random
from p5_order8 import Poly, bracket, setup, orders, CQ
random.seed(11)

def second(t):
    d = len(t[0]); return tuple(sum(x[a] * x[b] for x in t) for a in range(d) for b in range(a, d))
def total(t): return tuple(map(sum, zip(*t)))
def resonant(points, disjoint=True):
    cl = defaultdict(list)
    for t in combinations_with_replacement(sorted(points), 3): cl[(total(t), second(t))].append(t)
    for v in cl.values():
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                c = set(v[i]) & set(v[j])
                if disjoint and c: raise SystemExit("resonant sextuple with a common index which is not trivial")
                yield v[i], v[j]
def form(d):
    G = [[0] * d for _ in range(d)]
    for a in range(d):
        for b in range(a, d): G[a][b] = G[b][a] = F(random.randint(-50, 50), random.randint(1, 20))
    return G
def bil(G, p, q): return sum(G[a][b] * p[a] * q[b] for a in range(len(p)) for b in range(len(q)))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))

# 1. Lemma 27.1 on integer configurations
for d, r in ((1, 12), (2, 4), (3, 2)):
    pts = list(product(range(-r, r + 1), repeat=d)); cnt = bad = zero = part = 0
    for n, m in resonant(pts):
        G = form(d)
        D = [[bil(G, sub(n[(c + 1) % 3], m[k]), sub(n[(c + 2) % 3], m[k])) for k in range(3)] for c in range(3)]
        if any(x == 0 for r_ in D for x in r_): zero += 1; continue
        cnt += 1; bad += sum(1 / x for r_ in D for x in r_) != 0
    print(f"Lemma 27.1, d={d}, |n|_max<={r}: {cnt} integer configurations with random rational b, violations: {bad}, skipped (some D=0): {zero}")

# 2. Prop. 26.1(ii) with a free entry g12=g (g22=3 g11 makes the monomial resonant): formula -(2/(4-g^2)+4/(1-g^2)); g^2=2 gives 3
n, m = ((0, -1), (0, 0), (0, 1)), ((-2, 0), (1, 0), (1, 0)); ok = True
for _ in range(25):
    g = F(random.randint(1, 60), 37)
    if g in (1, 2): continue
    om, Om, H4, h0, chi, h1, A, B = setup([[F(1), g], [g, F(3)]])
    c = h1(n, m) * F(1, 2) * (orders(n) * orders(m))
    ok &= Om(n, m) == 0 and c.b == 0 and c.a == -(2 / (4 - g * g) + 4 / (1 - g * g))
print("26.1(ii): coefficient in h_1 is -(2/(4-g^2)+4/(1-g^2)) for 25 rational g:", ok, "; at g^2=2:", -(F(2, 4 - 2) + F(4, 1 - 2)), "; ordered sextuples:", orders(n) * orders(m))

# 3. Lemma 28.1(i): h_1 of the truncated system, all indices (also l) in B_N, d=2
G = [[F(1), F(7, 11)], [F(7, 11), F(19, 13)]]
for N in (3, 4, 5, 6):
    B_N = {(a, b) for a in range(-N, N + 1) for b in range(-N, N + 1) if a * a + b * b <= N * N}
    om, Om, H4, h0, chi, h1, A, B = setup(G, modes=B_N)
    tot = nz = 0; xmin = 10**9; second_min = 10**9; viol = 0
    for n, m in resonant(B_N):
        tot += 1
        c = h1(n, m)
        if not c.zero():
            nz += 1; s = sorted((a * a + b * b for a, b in n + m), reverse=True)
            xmin = min(xmin, s[0]); second_min = min(second_min, s[1] / N**2)
            viol += 9 * s[0] <= N * N or 225 * s[1] <= N * N
    print(f"h_1 of the truncated system, N={N}: {tot} non-trivial resonances, {nz} with a coefficient different from 0; the smallest x/N among them: {(xmin**0.5 / N) if nz else None}, violations of (i): {viol}")

# 4. Lemma 29.2 with arbitrary weights, also with a common index
def lemma292(d, r, trials):
    pts = list(product(range(-r, r + 1), repeat=d)); G = form(d); w = defaultdict(lambda: F(random.randint(-99, 99), 7)); w0 = {}
    W = lambda p: w[p]
    omg = lambda p: bil(G, p, p)
    def e(a, b, c, dd):
        if sorted((a, b)) == sorted((c, dd)): return F(0)
        return (W(a) + W(b) - W(c) - W(dd)) / (omg(a) + omg(b) - omg(c) - omg(dd))
    allr = list(resonant(pts)); random.shuffle(allr); bad = cnt = 0
    triv = [(t, t) for t in random.sample(list(combinations_with_replacement(pts, 3)), min(trials, 200))]
    for n, m in allr[:trials] + triv:
        s = F(0)
        try:
            for a in set(permutations(n)):
                for b in set(permutations(m)):
                    l = tuple(x + y - z for x, y, z in zip(a[0], a[1], b[0]))
                    s += e(l, a[2], b[1], b[2]) - e(a[0], a[1], b[0], l)
        except ZeroDivisionError: continue
        cnt += 1; bad += s != 0
    print(f"Lemma 29.2, d={d}: random rational weights, {cnt} resonant sextuples (with and without common index), violations: {bad}")
lemma292(1, 12, 300); lemma292(2, 4, 1500); lemma292(3, 2, 1500)
