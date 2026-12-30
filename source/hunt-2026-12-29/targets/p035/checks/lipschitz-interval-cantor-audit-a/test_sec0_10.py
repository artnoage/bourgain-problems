"""Lemma 0.2 (coding), Lemma 0.3 (exact probabilities) and the operators of Section 10, small random examples."""
import random, sys, itertools
from fractions import Fraction as Fr
from collections import defaultdict
import math

rng = random.Random(int(sys.argv[1])); runs = int(sys.argv[2])
mx = defaultdict(float)


def doubling(Y, d):
    """smallest D such that every closed ball of radius r is covered by D closed balls of radius r/2 (centres in Y), exact"""
    n = len(Y); best = 1
    ds = sorted({d[a][b] for a in range(n) for b in range(n)} | {2 * d[a][b] for a in range(n) for b in range(n)})
    for r in ds:
        if r == 0:
            continue
        # radii in [r, next) : the ball B(y,r) may be the same with a larger r/2; the worst case is the smallest radius
        cov = [frozenset(b for b in range(n) if d[a][b] <= r / 2) for a in range(n)]
        for y in range(n):
            B = frozenset(b for b in range(n) if d[y][b] <= r)
            k = 1
            sets = {c & B for c in cov if c & B}
            sets = [s for s in sets if not any(s < t for t in sets)]
            while True:
                if any(frozenset().union(*cc) == B for cc in itertools.combinations(sets, k)):
                    break
                k += 1
            best = max(best, k)
    return best


def random_metric(n):
    kind = rng.choice(['plane', 'line', 'graph', 'cantor'])
    if kind == 'plane':
        pts = rng.sample([(x, y) for x in range(8) for y in range(8)], n)
        d = [[Fr(max(abs(a[0] - b[0]), abs(a[1] - b[1]))) for b in pts] for a in pts]
    elif kind == 'line':
        pts = rng.sample(range(40), n)
        d = [[Fr(abs(a - b)) for b in pts] for a in pts]
    elif kind == 'graph':
        d = [[Fr(0) if i == j else Fr(rng.randint(1, 20)) for j in range(n)] for i in range(n)]
        for i in range(n):
            for j in range(i):
                d[i][j] = d[j][i]
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    else:
        pts = rng.sample(list(itertools.product(range(3), repeat=3)), n)
        d = [[Fr(0) if a == b else Fr(1, 3 ** next(i for i in range(3) if a[i] != b[i])) for b in pts] for a in pts]
    diam = max(max(r) for r in d)
    s = rng.choice([Fr(1), Fr(1), Fr(3, 4), Fr(1, 3)])
    return [[x / diam * s for x in r] for r in d]


def lemma03():
    n = rng.choice([2, 3, 4, 5, 6]); d = random_metric(n); D = doubling(range(n), d); al = rng.choice([.3, .5, .7, .9])
    J = 0
    while Fr(1, 2 ** J) >= min(d[a][b] for a in range(n) for b in range(a)):
        J += 1
    # exact law of P_j: break points of u_j
    laws = []
    for j in range(1, J + 1):
        order = list(range(n)); rng.shuffle(order); Z = []
        for y in order:
            if all(d[y][z] > Fr(1, 2 ** (j + 2)) for z in Z):
                Z.append(y)
        lo, hi = Fr(1, 2 ** (j + 2)), Fr(1, 2 ** (j + 1))
        br = sorted({lo, hi} | {d[y][z] for y in range(n) for z in Z if lo < d[y][z] < hi})
        law = []
        for a, b in zip(br, br[1:]):
            u = (a + b) / 2
            law.append(((b - a) / (hi - lo), [next(i for i, z in enumerate(Z) if d[y][z] <= u) for y in range(n)]))
        assert sum(p for p, _ in law) == 1
        for a in range(n):
            for b in range(a):
                pr = sum(p for p, c in law if c[a] != c[b])
                assert pr <= 8 * D ** 3 * 2 ** j * d[a][b]                          # (a)
                mx['(a) ratio'] = max(mx['(a) ratio'], float(pr / (8 * D ** 3 * 2 ** j * d[a][b])))
        for p, c in law:
            for a in range(n):
                for b in range(a):
                    if c[a] == c[b]:
                        assert d[a][b] <= Fr(1, 2 ** j)
        laws.append(law)
    # independent u_j: sample some omegas for the doubling constants, exact expectation of d_omega
    E = defaultdict(float)
    nn = math.ceil(1 / al - 1e-12)
    tot = 1
    for law in laws:
        tot *= len(law)
    it = itertools.product(*laws) if tot <= 600 else None
    if it is None:
        return
    count = 0
    for om in it:
        pr = Fr(1)
        for p, _ in om:
            pr *= p
        cells = [[(0,)] * n]
        for p, c in om:
            cells.append([cells[-1][y] + (c[y],) for y in range(n)])
        assert len(set(cells[-1])) == n
        dw = [[0.0] * n for _ in range(n)]
        for a in range(n):
            for b in range(n):
                if a != b:
                    jj = max(j for j in range(J + 1) if cells[j][a] == cells[j][b])
                    dw[a][b] = 2 ** (-al * jj)
                    assert float(d[a][b]) ** al <= dw[a][b] + 1e-12
                    E[a, b] += float(pr) * dw[a][b]
        for j in range(J):
            for cc in set(cells[j]):
                k = len({cells[j + 1][y] for y in range(n) if cells[j][y] == cc})
                assert k <= D ** 6
        for a, b, c in itertools.product(range(n), repeat=3):
            assert dw[a][b] <= max(dw[a][c], dw[c][b]) + 1e-12
        count += 1
        if count <= 6:
            Dw = doubling(range(n), dw)
            assert Dw <= D ** (6 * nn)
            mx['doubling of d_omega'] = max(mx['doubling of d_omega'], Dw)
            coding(dw, Dw)
    K = 1 / (1 - 2 ** -al) + 32 * D ** 3 * 2 ** (1 - al) / (2 ** (1 - al) - 1)
    for (a, b), x in E.items():
        assert x <= K * float(d[a][b]) ** al + 1e-9
        mx['E d_omega / rho^a'] = max(mx['E d_omega / rho^a'], x / float(d[a][b]) ** al)


def coding(d, D):
    """Lemma 0.2 for the finite ultrametric space (Y,d)"""
    n = len(d); m = max(2, D ** 3)
    pos = [d[a][b] for a in range(n) for b in range(a)]
    I = 1
    while 4.0 ** -I >= min(pos):
        I += 1
    code = [()] * n
    for i in range(1, I + 1):
        new = list(code)
        for a in range(n):
            ball = [b for b in range(n) if d[a][b] <= 4.0 ** (-(i - 1)) + 1e-15]
            sub = []
            for b in ball:
                s = frozenset(c for c in range(n) if d[b][c] <= 4.0 ** -i + 1e-15)
                if s not in sub:
                    sub.append(s)
            assert len(sub) <= m
            assert sorted(sum((sorted(s) for s in sub), [])) == ball
            new[a] = code[a] + (next(k for k, s in enumerate(sub) if a in s),)
        code = new
    for a in range(n):
        for b in range(a):
            first = next(i for i in range(I) if code[a][i] != code[b][i]) + 1
            cc = 4.0 ** -first
            assert cc <= d[a][b] + 1e-15 and d[a][b] <= 4 * cc + 1e-15
    # embedding into R^{k0}
    k0 = 0
    while 2 ** k0 < m:
        k0 += 1
    vec = lambda x: [2 * ((x >> q) & 1) for q in range(k0)]
    im = [[sum(4.0 ** -(i + 1) * vec(c[i])[q] for i in range(I)) for q in range(k0)] for c in code]
    for a in range(n):
        for b in range(a):
            first = next(i for i in range(I) if code[a][i] != code[b][i]) + 1
            dd = max(abs(x - y) for x, y in zip(im[a], im[b]))
            assert 4 / 3 * 4.0 ** -first - 1e-12 <= dd <= 8 / 3 * 4.0 ** -first + 1e-12


def norm(f, R, Np, N, m):
    H = R ** Np; C = list(itertools.product(range(m), repeat=N)); x = Fr(0)
    for c in C:
        for t in range(H):
            x = max(x, abs(f[c][t + 1] - f[c][t]) * H)
    for c, e in itertools.combinations(C, 2):
        i = next(i for i in range(N) if c[i] != e[i]) + 1
        for t in range(H + 1):
            x = max(x, abs(f[c][t] - f[e][t]) * R ** i)
    return x


def rnd(R, Np, N, m):
    H = R ** Np; C = list(itertools.product(range(m), repeat=N))
    f = {c: [Fr(rng.randint(-9, 9), rng.randint(1, 9)) for _ in range(H + 1)] for c in C}
    if rng.random() < .7:
        x = {c: Fr(0) for c in C}
        for c in C:
            v = Fr(rng.randint(-3, 3), 7); f[c] = [v]
            for t in range(H):
                f[c].append(f[c][-1] + Fr(rng.choice([-1, 0, 1]), H))
    v = f[C[0]][0]
    return {c: [y - v for y in f[c]] for c in C}


def section10():
    m, R = rng.choice([(2, 2), (3, 2), (2, 3)])
    Na = rng.choice([1, 2]); Npa = Na + rng.choice([1, 2]); N = Na + rng.choice([0, 1]); Np = max(Npa, N + 1) + rng.choice([0, 1])
    if m ** N * R ** Np > 3000:
        return
    # (i)
    C, Ca = list(itertools.product(range(m), repeat=N)), list(itertools.product(range(m), repeat=Na))
    q = R ** (Np - Npa)
    itp = lambda vals, t: vals[t // q] if t % q == 0 else vals[t // q] + (vals[t // q + 1] - vals[t // q]) * Fr(t % q, q)
    g = rnd(R, Npa, Na, m); Ag = {c: [itp(g[c[:Na]], t) for t in range(R ** Np + 1)] for c in C}
    assert norm(Ag, R, Np, N, m) <= norm(g, R, Npa, Na, m)
    f = rnd(R, Np, N, m); tail = (0,) * (N - Na)
    Bop = lambda f: {c: [f[c + tail][t * q] for t in range(R ** Npa + 1)] for c in Ca}
    assert norm(Bop(f), R, Npa, Na, m) <= norm(f, R, Np, N, m) and Bop(Ag) == g
    # (ii) with j = 1 or 2
    j = rng.choice([1, 2]); M = rng.randint(1, m ** j); N, Np = Na, Npa
    if m ** (N + j) * R ** (Np + j) > 3000:
        return
    C, Cj = list(itertools.product(range(m), repeat=N)), list(itertools.product(range(m), repeat=N + j))
    pre = rng.sample(list(itertools.product(range(m), repeat=j)), M)
    gs = [rnd(R, Np, N, m) for _ in range(M)]
    Hb = R ** (Np + j); Hs = R ** Np
    A = {c: [Fr(0)] * (Hb + 1) for c in Cj}
    for a in range(M):
        for c in C:
            A[pre[a] + c] = [gs[a][c][min(t, Hs)] / R ** j for t in range(Hb + 1)]
    v = A[Cj[0]][0]; A = {c: [x - v for x in A[c]] for c in Cj}
    ng = max(norm(g, R, Np, N, m) for g in gs)
    na = norm(A, R, Np + j, N + j, m); assert na <= 4 * ng
    if ng:
        mx['(ii) |A|'] = max(mx['(ii) |A|'], float(na / ng))
    B2 = lambda f: [{c: [R ** j * (f[pre[a] + c][t] - f[pre[a] + C[0]][0]) for t in range(Hs + 1)] for c in C} for a in range(M)]
    assert B2(A) == gs
    f = rnd(R, Np + j, N + j, m)
    assert max(norm(g, R, Np, N, m) for g in B2(f)) <= norm(f, R, Np + j, N + j, m)


for _ in range(runs):
    lemma03(); section10()
print('ok', {k: round(v, 3) for k, v in mx.items()})
