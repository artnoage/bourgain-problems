"""(1) Universal case of Lemma 8/9.  With w_j = chi_{a_j-a_{j+1}} (j<m) and N in {0,1}^{m-1}, the alternating sums of a_1..a_m are
exactly the elements a_m + sum N_j (a_j-a_{j+1}); the a_j are the 'suffix' vertices (0..0,1..1), a maximal chain of the cube.
Norm of the indicator of the chain, tested against multi-affine polynomials: LP; compare with max_c m c/(1+c^2)^{m/2}.
(2) Transfer matrices: exact check that the product of D(w_j)P gives the same f as the recursion.
(3) Counting in Lemma 10: brute force check of the pigeonhole steps on random sets (D=1,2), s=3 and s=5."""
import numpy as np, itertools, math, random
from scipy.optimize import linprog
from collections import Counter
random.seed(5)

# (1)
for m in range(2, 7):
    M = m - 1
    cube = list(itertools.product((0, 1), repeat=M))
    chain = {tuple([0] * (M - j) + [1] * j) for j in range(M + 1)}
    L = {1: 64, 2: 48, 3: 24, 4: 12, 5: 8}[M]
    x = 2 * np.pi * np.arange(L) / L
    idx = [q for q in itertools.product(range(L), repeat=M) if q <= tuple((-a) % L for a in q)]
    pts = np.array([[x[a] for a in q] for q in idx])
    E = np.exp(1j * pts @ np.array(cube).T)
    dirs = 24
    A = np.vstack([(np.exp(-2j * np.pi * j / dirs) * E).real for j in range(dirs)])
    ph = np.array([1.0 if q in chain else 0.0 for q in cube])
    r = linprog(-ph, A_ub=A, b_ub=np.ones(A.shape[0]), bounds=(None, None), method="highs-ipm")
    low = -r.fun * math.cos(math.pi / dirs) * math.cos(math.pi / (2 * L)) ** M      # degree 1 in each variable
    best = m * (1 / math.sqrt(m - 1)) / (1 + 1 / (m - 1)) ** (m / 2)
    print(f"m={m}: norm of chain indicator on the cube: LP value in [{low:.4f},{-r.fun:.4f}], Rudin-Shapiro test function {best:.4f}, sqrt(m/e)={math.sqrt(m/math.e):.4f}")

# (2)
def cube_poly(m):                      # coefficients p(N), N in {0,1}^m, N_m=1, as (sign, power of c)
    out = {}
    for N in itertools.product((0, 1), repeat=m):
        if N[-1] != 1: continue
        prev = 0; up = down = 0
        for x_ in N:
            if x_ > prev: up += 1
            if x_ < prev: down += 1
            prev = x_
        out[N] = ((-1) ** down, up + down)
    return out
for trial in range(200):
    m = random.randint(1, 7); D = random.randint(1, 3)
    a = [tuple(random.randint(-9, 9) for _ in range(D)) for _ in range(m)]
    f1 = Counter()
    for N, (sg, pw) in cube_poly(m).items():
        v = tuple(sum(N[j] * (a[j][i] - (a[j + 1][i] if j + 1 < m else 0)) for j in range(m)) for i in range(D))
        f1[(v, pw)] += sg
    f2 = Counter()
    for s in range(1, m + 1, 2):
        for Jn in itertools.combinations(range(m), s):
            v = tuple(sum((-1) ** r * a[j][i] for r, j in enumerate(Jn)) for i in range(D))
            f2[(v, s)] += (-1) ** ((s - 1) // 2)
    assert {k: v for k, v in f1.items() if v} == {k: v for k, v in f2.items() if v}
print("(2) transfer matrix expansion = alternating sums, exact, 200 random sequences (no monotonicity needed for the identity)")

# (3)
def lemma10_check(S, T, n, s, i):
    S = set(S); T = list(T); r = (s + 1) // 2
    R = []
    for t in itertools.product(T, repeat=s):
        t0 = tuple(sum((-1) ** k * t[k][q] for k in range(s)) for q in range(len(T[0])))
        if t0 in S:
            R.append((t0,) + t)
    if not R: return None
    cnt = Counter()
    for tu in R:
        left = [0] + list(range(2, s, 2)); right = list(range(1, s + 1, 2))
        assert len(left) == len(right) == r
        v = [x[i] for x in tu]
        assert sum(v[q] for q in left) == sum(v[q] for q in right) and min(v) >= 0
        j = max(range(s + 1), key=lambda q: v[q])
        side = right if j in left else left
        jp = max(side, key=lambda q: v[q])
        assert v[jp] <= v[j] <= r * v[jp]
        cnt[(j, jp)] += 1
    (j, jp), c = cnt.most_common(1)[0]
    assert c >= len(R) / (s + 1) ** 2
    k, l = (j, jp) if j != 0 else (jp, j)
    if l != 0 and k == 0: k, l = l, k
    pairs = Counter((tu[l], tu[k]) for tu in R if tu[j][i] <= r * tu[jp][i] and tu[jp][i] <= r * tu[j][i])
    assert max(pairs.values()) <= len(T) ** (s - 2)
    assert all(p[0] in S and p[1] in set(T) for p in pairs)
    c1 = len(R) / len(T) ** s
    assert len(pairs) >= c1 * len(T) ** 2 / (s + 1) ** 2 - 1e-9
    per = Counter(p[0] for p in pairs)
    a, num = per.most_common(1)[0]
    assert num >= c1 * len(T) ** 2 / ((s + 1) ** 2 * n) - 1e-9
    dy = Counter(-1 if b[i] == 0 else int(math.floor(math.log2(b[i]))) for (aa, b) in pairs if aa == a)
    assert len(dy) <= 2 + 2 * math.log2(r)
    if a[i] == 0: assert set(dy) == {-1}
    return c1

rows = []
for D in (1, 2):
    for name in ("random", "interval/box", "line", "lacunary", "with zeros"):
        for s, size in ((3, 14), (5, 6)):
            if name == "random":
                U = list(itertools.product(range(60 if D == 1 else 12), repeat=D)); A = random.sample(U, size)
            elif name == "interval/box":
                A = [(x_,) for x_ in range(size)] if D == 1 else list(itertools.product(range(4), repeat=2))[:size]
            elif name == "line":
                A = [(2 * x_ + 3,) for x_ in range(size)] if D == 1 else [(x_, size - 1 - x_) for x_ in range(size)]
            elif name == "lacunary":
                A = [(2 ** x_,) for x_ in range(size)] if D == 1 else [(2 ** x_, 2 ** (size - x_)) for x_ in range(size)]
            else:
                A = [(0,), (1,), (2,), (3,), (50,), (100,)][:size] if D == 1 else [(0, x_) for x_ in range(size // 2)] + [(x_ + 1, 0) for x_ in range(size - size // 2)]
            T = A[: max(3, 2 * len(A) // 3)]
            for i in range(D):
                c1 = lemma10_check(A, T, len(A), s, i)
            rows.append((D, name, s, len(A), len(T), c1))
for r_ in rows:
    print("(3) D=%d %-13s s=%d |S|=%2d |T|=%2d  fraction of tuples with alternating sum in S: %s   counting steps ok" % (*r_[:5], "none" if r_[5] is None else f"{r_[5]:.4f}"))
