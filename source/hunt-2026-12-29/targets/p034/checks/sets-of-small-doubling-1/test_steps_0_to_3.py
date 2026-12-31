"""Steps 0-3 of the proof of Theorem 2, and the two claims after Theorem 2, run as algorithms with every claim asserted."""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb, exp, log, ceil
import numpy as np

rnd = random.Random(5)
rng = np.random.default_rng(5)
e = lambda u: np.exp(2j * np.pi * u)

# ---------------------------------------------------------------- Step 0
def max_matching(adj, nright):
    """adj[i] = list of right vertices; returns match of left vertices or None"""
    mr = [-1] * nright
    def aug(i, seen):
        for v in adj[i]:
            if not seen[v]:
                seen[v] = True
                if mr[v] < 0 or aug(mr[v], seen):
                    mr[v] = i; return True
        return False
    for i in range(len(adj)):
        if not aug(i, [False] * nright): return None
    return mr

def step0_kernels():
    """kernels on T^k (grid of M-th roots of unity) for which one b feels many letters: phi_b(w) = u(sum_x c_x conj(w_x)), |u| <= 1"""
    out = []
    for k, M in [(1, 32), (2, 32), (3, 16), (4, 10), (5, 8)]:
        ax = e(np.arange(M) / M)
        W = np.meshgrid(*([ax] * k), indexing='ij')
        for trial in range(6):
            c = rng.normal(size=k) + 1j * rng.normal(size=k) if trial else np.ones(k)
            s = sum(ci * np.conj(w) for ci, w in zip(c, W))
            for phi in (s / np.maximum(1e-9, np.abs(s)), s / np.maximum(1, np.abs(s))):
                a = np.array([np.mean(w * phi) for w in W])
                assert (np.abs(a) ** 2).sum() <= np.mean(np.abs(phi) ** 2) + 1e-12 <= 1 + 2e-12
                beta = np.abs(a).min()
                out.append(k * beta ** 2)                 # multiplicity k at level beta: k <= beta^-2
                assert k <= beta ** -2 + 1e-9
    return max(out)
print("Step 0: multiplicity * beta^2, largest value found (must be <= 1):", round(step0_kernels(), 4))

def step0_hall(reps):
    ok = 0
    for _ in range(reps):
        nx = rnd.randint(2, 6); mult = rnd.randint(1, 4)          # mult = floor(beta^-2)
        beta2 = Fr(1, mult) if rnd.random() < .5 else Fr(2, 2 * mult + 1)   # beta^2 with floor(1/beta^2) = mult
        base = rnd.randint(1, 4)                                  # K_0 + |Phi|
        K = math.ceil(1 / beta2) * base
        # random sets A_x with |A_x| >= K, every b in at most mult of them
        nb = 0; A = [set() for _ in range(nx)]
        b = 0
        while min(map(len, A)) < K:
            xs = sorted(range(nx), key=lambda x: (len(A[x]), rnd.random()))[:rnd.randint(1, min(mult, nx))]
            for x in xs: A[x].add(b)
            b += 1
        for r in range(1, nx + 1):
            for X1 in itertools.combinations(range(nx), r):
                U = set().union(*[A[x] for x in X1])
                assert len(U) >= beta2 * sum(len(A[x]) for x in X1) >= base * r
        adj = [sorted(A[x]) for x in range(nx) for _ in range(base)]
        mr = max_matching(adj, b)
        assert mr is not None
        A0 = [[v for v in range(b) if mr[v] >= 0 and mr[v] // base == x] for x in range(nx)]
        assert all(len(A0[x]) == base and set(A0[x]) <= A[x] for x in range(nx))
        ok += 1
    return ok
print("Step 0: Hall with multiplicities, instances:", step0_hall(400))

# ---------------------------------------------------------------- Step 2
def step2(reps):
    cnt = 0; negs = 0
    for _ in range(reps):
        orders = rnd.choice([(10007,), (2,) * 14, (3,) * 9, (4,) * 7, (101, 103)])
        add = lambda a, b: tuple((x + y) % o for x, y, o in zip(a, b, orders))
        neg = lambda a: tuple((-x) % o for x, o in zip(a, orders))
        sm = lambda s, a: a if s == 1 else neg(a)
        ran = lambda: tuple(rnd.randrange(o) for o in orders)
        d1 = 12; N1 = rnd.choice([1, 2, 3]); size = rnd.randint(2 * N1, 9)
        A0 = set()
        while len(A0) < d1: A0.add(ran())
        A0 = sorted(A0)
        used = set(A0); sets = []; data = []
        l = rnd.randint(4, 30)
        for i in range(l):
            for _try in range(500):
                s = rnd.choice([1, -1]); v = ran(); Q = rnd.sample(A0, size)
                Ai = {sm(s, add(b, v)) for b in Q}
                if Ai & used: continue
                while len(Ai) < d1:
                    z = ran()
                    if z not in used: Ai.add(z)
                sets.append(Ai); used |= Ai
                Qi = {b for b in A0 if add(b, v) in {sm(s, c) for c in Ai}}    # b+v in s A_i
                assert len(Qi) >= size
                data.append((s, v, Qi)); break
        l = len(data)
        # proportion of the N1-subsets contained in Q_i and the lower bound used in the text
        tot = Fr(0)
        for (s, v, Qi) in data:
            pr = Fr(comb(len(Qi), N1), comb(d1, N1))
            prod = Fr(1)
            for j in range(N1): prod *= Fr(len(Qi) - j, d1 - j)
            assert pr == prod >= Fr(len(Qi) - N1, d1) ** N1 >= Fr(len(Qi), 2 * d1) ** N1
            tot += pr
        best = max(itertools.combinations(A0, N1), key=lambda Q: sum(set(Q) <= D[2] for D in data))
        I = [i for i in range(l) if set(best) <= data[i][2]]
        assert len(I) >= tot >= l * Fr(size, 2 * d1) ** N1
        s = 1 if sum(data[i][0] == 1 for i in I) * 2 >= len(I) else -1
        R = [i for i in I if data[i][0] == s]
        assert 2 * len(R) >= len(I)
        sv = [sm(s, data[i][1]) for i in R]
        assert len(set(sv)) == len(R)                                        # distinct
        Lam = set().union(*sets)
        for i, z in zip(R, sv):
            for b in best:
                assert add(z, sm(s, b)) in sets[i] and add(z, sm(s, b)) in Lam
        cnt += 1; negs += (s == -1)
    return cnt, negs
print("Step 2: instances, of these with s = -1:", step2(600))

# ---------------------------------------------------------------- constants and the hypergeometric tail
def tail(d, d1, j):
    return sum(Fr(comb(d, i) * comb(d1 - d, d - i), comb(d1, d)) for i in range(j, d + 1))
worst = 0; n = 0
for th in (Fr(1, 10), Fr(1, 5), Fr(1, 3), Fr(1, 2), Fr(7, 10), Fr(9, 10), Fr(99, 100)):
    for d in range(1, 61):
        if th * d < 1: continue
        d1 = ceil(8 * d / th); j = ceil(th * d)
        assert d1 <= 9 * d / th and th * th / 9 * d1 <= th * d and j <= d <= d1
        single = Fr(1)
        for i in range(j): single *= Fr(d - i, d1 - i)
        assert single == Fr(comb(d1 - j, d - j), comb(d1, d)) <= Fr(d, d1) ** j
        p = tail(d, d1, j)
        assert p <= comb(d, j) * single <= comb(d, j) * Fr(d, d1) ** j
        q = float(comb(d, j) * Fr(d, d1) ** j) * exp(float(th) * d)
        assert q <= 1
        worst = max(worst, q); n += 1
print("Step 3: hypergeometric tail, cases:", n, " largest C(d,j)(d/d1)^j e^{theta d} =", round(worst, 4))
def choose_d(N1, th, d0=1):
    th1 = th ** 2 / 9; logM = log(2 * N1) + N1 * log(2 / th1)
    d = max(d0, ceil(2 * N1 / th))
    while log(81) + logM - 2 * log(th) + 2 * log(d) - th * d > log(1 / 16): d += 1
    d1 = ceil(8 * d / th)
    assert th * d >= 2 * N1 and logM + 2 * log(d1) - th * d <= log(1 / 16) + 1e-12
    return d, d1
print("(3.1) can be satisfied: (N1,theta) -> (d,d_1):", {(N1, th): choose_d(N1, th) for N1 in (1, 5, 50) for th in (.5, .1, .01)})

# ---------------------------------------------------------------- (L6) with |u_i| <= 1, E exp(|S|^2/4) <= 5
def bessel_I0(x): return sum((x / 2) ** (2 * k) / math.factorial(k) ** 2 for k in range(80))
for lam in np.linspace(0, 12, 60):
    for u in (0, .1, .5, .9, 1):
        assert bessel_I0(lam * u) <= exp(lam ** 2 / 4) * (1 + 1e-12)
wm = 0; ratio = 0
for nvar in (1, 2, 3, 5, 10, 40):
    for t in range(4):
        u = rng.random(nvar) if t else np.ones(nvar)
        z = np.abs((u * e(rng.random((200000, nvar)))).sum(axis=1))
        wm = max(wm, np.mean(np.exp(z ** 2 / nvar / 4)))
        for s in np.linspace(0, nvar, 25):
            p = np.mean(z >= s)
            ratio = max(ratio, p / (4 * exp(-s * s / (2 * nvar))))
print("(L6): max simulated P / bound =", round(float(ratio), 3), "  max E exp(|S|^2/4) =", round(float(wm), 3), "(bound 5)")
assert exp(log(5) - 4) <= .25
print("net step: e^{log5-4} =", round(exp(log(5) - 4), 4), "<= 1/4")

# ---------------------------------------------------------------- after Theorem 2: integrating out letters
def integrate_out(reps):
    worst = 0
    for _ in range(reps):
        N = rnd.choice([5, 6, 8, 9, 12]); M = 6; k = 3
        G = np.arange(N); ch = e(np.outer(G, G) / N)
        T = rng.dirichlet(np.ones(N) * .3, size=(M,) * k)                       # T[w1,w2,w3,g], constant on cells
        That = np.einsum('abcg,xg->abcx', T, np.conj(ch))
        arc = (e((np.arange(M) + 1) / M) - e(np.arange(M) / M)) / (2j * np.pi)     # int_cell w dw
        one = np.full(M, 1 / M)
        T1 = np.einsum('abcg,c->abg', T, one)                                    # integrate letter 3 out
        assert np.allclose(T1.sum(-1), 1) and T1.min() >= 0
        T1hat = np.einsum('abg,xg->abx', T1, np.conj(ch))
        a = np.einsum('abcx,a,b,c->x', That, arc, one, one); a1 = np.einsum('abx,a,b->x', T1hat, arc, one)
        b = np.einsum('abcx,a,b,c->x', That, one, arc, one); b1 = np.einsum('abx,a,b->x', T1hat, one, arc)
        worst = max(worst, np.abs(a - a1).max(), np.abs(b - b1).max())
    return worst
print("letters integrated out: largest change of an influence", integrate_out(50))

# Theorem E as a special case: Gamma finite, Gamma_1 a subgroup, X quasi-independent modulo Gamma_1
def special(orders, gens1, X):
    Gam = list(itertools.product(*[range(o) for o in orders]))
    add = lambda a, b: tuple((x + y) % o for x, y, o in zip(a, b, orders))
    mul = lambda n, a: tuple((n * x) % o for x, o in zip(a, orders))
    zero = tuple(0 for _ in orders)
    G1 = {zero}
    while True:
        new = {add(a, g) for a in G1 for g in gens1} | G1
        if new == G1: break
        G1 = new
    k = len(X)
    qi = True
    for n in itertools.product((-1, 0, 1), repeat=k):
        if any(n):
            s = zero
            for ni, x in zip(n, X): s = add(s, mul(ni, x))
            if s in G1: qi = False
    val = lambda c, g: e(sum(ci * gi / o for ci, gi, o in zip(c, g, orders)))
    perp = [g for g in Gam if all(abs(val(c, g) - 1) < 1e-9 for c in G1)]
    assert len(perp) * len(G1) == len(Gam)
    M = 4; grid = list(itertools.product(range(M), repeat=k))
    mass = []; infl = {}
    for w in grid:
        ws = [e(j / M) for j in w]
        dens = np.array([np.prod([1 + (np.conj(wx) * val(x, g)).real for wx, x in zip(ws, X)]) for g in perp]) / len(perp)
        assert dens.min() >= -1e-12
        mass.append(dens.sum())
        for i, x in enumerate(X):
            for h in G1:
                b = add(x, h)
                That = sum(np.conj(val(b, g)) * m for g, m in zip(perp, dens))
                infl[i, h] = infl.get((i, h), 0) + ws[i] * That / len(grid)
    return qi, max(abs(m - 1) for m in mass), max(abs(v - .5) for v in infl.values())
for orders, g1, X in [((2,) * 5, [(1, 0, 0, 0, 0), (0, 1, 0, 0, 0)], [(0, 0, 1, 0, 0), (1, 0, 0, 1, 0), (0, 1, 1, 1, 1)]),
                      ((12, 3), [(4, 0)], [(1, 0), (0, 1)]),
                      ((8, 4), [(4, 0), (0, 2)], [(1, 0), (2, 1)]),
                      ((64,), [(32,)], [(1,), (2,), (4,)])]:
    print("Theorem E as special case:", orders, " (X q.i. mod Gamma_1, |mass-1|, |influence-1/2|) =", special(orders, g1, X))
# if X is NOT quasi-independent modulo Gamma_1 the total mass need not be 1 (the hypothesis is needed)
print("  not q.i.:", special((12,), [(6,)], [(1,), (5,)])[:2])
print("all assertions passed")
