"""Small checks: Lemma 2.2, Lemma 2.3, [[Q]] >= |Q|/2, monotonicity (3.2) of h_N, comment (1), Corollaries 2 and 4."""
import random
from itertools import product, combinations
from math import log, pi, sqrt, gcd
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from common import *

rng = np.random.default_rng(7)
random.seed(7)


def subgroup(mods, els):
    S = {zero(mods)}; todo = [zero(mods)]
    while todo:
        x = todo.pop()
        for e in els:
            y = add(mods, x, e)
            if y not in S:
                S.add(y); todo.append(y)
    return S


def lemma22():
    print("Lemma 2.2: mean of the norm divided by sum|c_i| (must be >= 2/pi = 0.6366)")
    for k in (1, 2, 4, 6, 8, 10, 12):
        # basis of F_2^k: sup over signs of |sum +- w_i|; the maximum is over all 2^k points
        vals = []
        sg = np.array(list(product((1, -1), repeat=k)), float) if k <= 12 else None
        for _ in range(400 if k < 12 else 100):
            w = np.exp(2j * pi * rng.random(k)); vals.append(np.abs(sg @ w).max())
        print(f"   basis of F_2^{k:2d}, c=1: {np.mean(vals)/k:.4f} +- {np.std(vals)/k/sqrt(len(vals)):.4f}")
    worst = 9
    for _ in range(120):
        mods = random.choice([(2, 4), (4, 4), (6, 2), (3, 3, 2), (8, 2), (12,), (2, 2, 2, 2), (9, 3)])
        els = [x for x in product(*[range(m) for m in mods]) if any(x)]
        seq = []; S = {zero(mods)}
        while True:
            cand = [x for x in els if x not in S]
            if not cand: break
            g = random.choice(cand); seq.append(g); S = subgroup(mods, seq)
        c = rng.random(len(seq)) ** 2 + 0.01
        pts = np.array(list(product(*[range(m) for m in mods])))
        ch = np.array([np.exp(2j * pi * sum(g[j] * pts[:, j] / mods[j] for j in range(len(mods)))) for g in seq])
        v = [np.abs((np.exp(2j * pi * rng.random(len(seq))) * c) @ ch).max() for _ in range(400)]
        worst = min(worst, np.mean(v) / c.sum())
    print(f"   random progressive sequences in 8 finite groups, random c: smallest ratio {worst:.4f}")


def lemma23():
    bad = 0; tight = 0
    for _ in range(1500):
        mods = random.choice([(2, 2, 2), (12,), (3, 3), (4, 2), (5,), (2, 6), (16,)])
        pts = np.array(list(product(*[range(m) for m in mods])))
        g = rng.random(len(pts)) ** random.choice([1, 3, 8, 20]); g /= g.mean()
        D = np.where(g > 0, g * np.log(np.where(g > 0, g, 1)), 0).mean()
        els = [x for x in product(*[range(m) for m in mods]) if any(x)]
        co = {a: float((np.cos(sum(2 * pi * a[j] * pts[:, j] / mods[j] for j in range(len(mods)))) * g).mean()) for a in els}
        for th in sorted({c for c in co.values() if c > 1e-3}):
            A = [a for a in els if co[a] >= th]
            q, _ = q_family(mods, A)
            r = q * th * th / (2 * D)
            tight = max(tight, r)
            if r > 1 + 1e-9: bad += 1
    print(f"Lemma 2.3: random densities on 7 groups: violations {bad}, largest q*theta^2/(2D) = {tight:.4f}")
    for t in (0.1, 0.5, 1.0):
        D = ((1 + t) * log(1 + t) + ((1 - t) * log(1 - t) if t < 1 else 0)) / 2
        print(f"   order two, g = prod(1+t a) over a basis: q theta^2/(2D) = {t*t/(2*D):.4f}")


def qi_norm():
    print("[[Q]] >= |Q|/2 for quasi-independent Q:")
    for Q in ([3, 5, 6, 7], [6, 9, 11, 12, 13], [11, 17, 20, 22, 23, 24], [20, 31, 37, 40, 42, 43, 44], [40, 60, 71, 77, 80, 82, 83, 84]):
        assert is_qi((0,), [(a,) for a in Q])
        n = 4096; v = []
        for _ in range(1500):
            b = np.zeros(n, complex); b[Q] = np.exp(2j * pi * rng.random(len(Q))); v.append(np.abs(np.fft.fft(b)).max())
        print(f"   Q={Q}: [[Q]]/|Q| = {np.mean(v)/len(Q):.3f}")


def order_mod_N(mods, A, N):
    """|<A>/N<A>| by Smith normal form of the relation lattice {n in Z^A : sum n_a a = 0}: <A> = Z^A/K."""
    # relation lattice K = kernel of Z^A -> group; <A>/N<A> = Z^A/(K + N Z^A)
    k = len(A); n = len(mods)
    # columns: a in A, then m_j e_j ; kernel of the integer matrix, projected on the first k coordinates
    M = [[a[j] for a in A] + [mods[i] if i == j else 0 for i in range(n) if mods[i]] for j in range(n)]
    rows = kernel_Z(M)
    gens = [r[:k] for r in rows] + [[N if i == j else 0 for i in range(k)] for j in range(k)]
    D = smith_normal_form(Matrix(gens), domain=ZZ)
    r = 1
    for i in range(k):
        r *= abs(int(D[i, i]))
    return r


def kernel_Z(M):
    """basis of the integer kernel by column operations."""
    m, n = len(M), len(M[0])
    A = [row[:] for row in M]
    U = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    piv = 0
    for i in range(m):
        while True:
            nz = [j for j in range(piv, n) if A[i][j]]
            if not nz: break
            j0 = min(nz, key=lambda j: abs(A[i][j]))
            for X in (A, U):
                for row in X: row[piv], row[j0] = row[j0], row[piv]
            done = True
            for j in range(piv + 1, n):
                f = A[i][j] // A[i][piv]
                if f:
                    for X in (A, U):
                        for row in X: row[j] -= f * row[piv]
                if A[i][j]: done = False
            if done:
                piv += 1; break
    return [[U[r][j] for r in range(n)] for j in range(piv, n)]


def monotone():
    bad = 0; tests = 0; c1 = 0
    for _ in range(400):
        mods = random.choice([(0, 0), (4, 0), (12, 2), (0, 9, 3), (8, 4), (2, 2, 0)])
        rnd = lambda: tuple(random.randint(-4, 4) if m == 0 else random.randrange(m) for m in mods)
        B = list(dict.fromkeys(rnd() for _ in range(random.randint(2, 6))))
        A = random.sample(B, random.randint(1, len(B)))
        for N in (2, 3, 4, 6, 12):
            tests += 1
            x, y = order_mod_N(mods, A, N), order_mod_N(mods, B, N)
            if x > y: bad += 1; print("not monotone", mods, A, B, N, x, y)
        # comment (1): Q maximal quasi-independent => h_N(Q) = h_N(B) <= |Q| log N ; comment (4): h_N <= h_{N'}
        if any(any(b) for b in B):
            Q = []
            for b in B:
                if is_qi(mods, Q + [b]) and any(b): Q.append(b)
            for N in (2, 3, 4, 6, 12):
                if order_mod_N(mods, Q, N) != order_mod_N(mods, B, N) or order_mod_N(mods, B, N) > N ** len(Q): c1 += 1
            if order_mod_N(mods, B, 2) > order_mod_N(mods, B, 6): c1 += 1
    print(f"(3.2) h_N(A) <= h_N(B) for A in B: {tests} tests, violations {bad}; comments (1), (4): violations {c1}")
    # sanity: a finite group, h_N = log|W| if NW = 0
    assert order_mod_N((4, 6), [(1, 0), (0, 1)], 12) == 24 and order_mod_N((0, 0), [(2, 0), (0, 5)], 7) == 49


def cor2_cor4():
    # Corollary 2 with free letters: q(ball) versus 2 theta^-2 D ; and Corollary 4 for r = 1, 2
    for d, R in ((1, 7), (1, 13), (2, 2), (2, 3)):
        A = [x for x in product(range(-R, R + 1), repeat=d) if 0 < sum(map(abs, x)) <= R]
        A = [x for x in A if x > tuple(-c for c in x)]       # one of x, -x is enough
        q, Q = q_family((0,) * d, A) if len(A) <= 13 else (None, None)
        if q: print(f"Cor. 2, {d} free letters, R={R}: q = {q} <= 32*d*(1+log R) = {32*d*(1+log(R)):.1f}")
    # Cor. 4: Q quasi-independent in Z^2, volume of Q° by the polygon area
    worst = 0
    for _ in range(300):
        Q = []
        for _ in range(12):
            x = (random.randint(-9, 9), random.randint(-9, 9))
            if any(x) and is_qi((0, 0), Q + [x]): Q.append(x)
        M = Matrix(Q)
        idx = 0
        for (a, b) in combinations(Q, 2):
            idx = gcd(idx, a[0] * b[1] - a[1] * b[0])
        if idx == 0: continue
        # area of {phi in R^2 : |<phi,a>| <= 1} w.r.t. Lebesgue measure; Hom(W,Z) is the dual lattice of W with covolume 1/idx
        th = np.linspace(0, 2 * pi, 20001)[:-1]
        r = 1 / np.max(np.abs(np.array(Q) @ np.array([np.cos(th), np.sin(th)])), axis=0)
        area = 0.5 * np.mean(r ** 2) * 2 * pi * idx
        C = max(1.0, area ** (-1 / 2))
        assert area <= 4 + 1e-3
        worst = max(worst, len(Q) / (8 * 2 * log(4 * pi * C)))
    print(f"Cor. 4, r=2: vol <= 2^r always; largest |Q|/(8 r log(4 pi C)) = {worst:.3f} (must be <= 1)")


if __name__ == "__main__":
    lemma22(); lemma23(); qi_norm(); monotone(); cor2_cor4()
