r"""Small exact / numerical checks for NOTE-TILDE-PROBLEM, the audited version (evidence, not proof).

A. Theorem 1 (a): P(v in U) = (p^(m-1)-1)/(p^M-1) by enumeration of all (m-1)-dimensional subspaces, and the ratio <= p^2+p+1.
B. Theorem 3: (1-1/(2r))^r >= 1/2, |{Q: |Q| <= l}| <= (M+1)^l for non-integral l, kappa-hat = rho^|Q|, S and its size; the same for q = 2^(-1/r).
C. Lemma 3: greedy basis inequality; mean of m(omega z).
D. Theorem R: k_b(m), ||K_b||_1 <= 1 and lambda_b for A = {g} over F_2 where g = -g.
E. deterministic selection (step 2' of the second derivation) with the number k of the proposition.
F. explicit measures for random blocks |A| = D m: random Riesz product w = prod(1 + s eps_i gamma_i), s^2 = 1/(8D).
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(11)


# ---------- A ----------
def rref_subspaces(p, M, d):
    """all d-dimensional subspaces of F_p^M as reduced row echelon matrices"""
    for piv in itertools.combinations(range(M), d):
        free = [(i, j) for i in range(d) for j in range(piv[i] + 1, M) if j not in piv]
        for vals in itertools.product(range(p), repeat=len(free)):
            B = np.zeros((d, M), int)
            for i, c in enumerate(piv):
                B[i, c] = 1
            for (i, j), v in zip(free, vals):
                B[i, j] = v
            yield B


print("A. probability that a fixed v != 0 lies in a random U, dim U = m-1, in V, dim V = M")
for p, m, M in [(2, 2, 2), (2, 2, 3), (2, 3, 3), (2, 3, 4), (2, 4, 4), (3, 2, 2), (3, 2, 3), (3, 3, 3), (3, 3, 4), (5, 2, 3)]:
    d = m - 1
    cnt = {}
    tot = 0
    for B in rref_subspaces(p, M, d):
        tot += 1
        for co in itertools.product(range(p), repeat=d):
            v = tuple(np.dot(co, B) % p)
            cnt[v] = cnt.get(v, 0) + 1
    zero = (0,) * M
    vals = {cnt.get(v, 0) for v in itertools.product(range(p), repeat=M) if v != zero}
    assert len(vals) == 1
    pr = vals.pop() / tot
    th = (p ** (m - 1) - 1) / (p ** M - 1)
    print(f"   p={p} m={m} M={M}: enumerated {pr:.6f} formula {th:.6f}  1/prob*(m-1)/m={(m-1)/m/pr:.3f} <= p^2+p+1={p*p+p+1}")
    assert abs(pr - th) < 1e-12
for p in (2, 3, 5, 7, 11):
    for m in range(2, 40):
        assert (p ** (m + 1) - 1) <= (p * p + p + 1) * (p ** (m - 1) - 1)

# ---------- B ----------
print("B. Theorem 3")
worst = 1.0
for r in range(1, 3000):
    worst = min(worst, (1 - 1 / (2 * r)) ** r)
    assert math.log(1 / (1 - 1 / (2 * r))) >= 1 / (2 * r)
print("   min_r (1-1/2r)^r =", worst)
for M in range(1, 60):
    for l in np.arange(0.0, 30.0, 0.37):
        cnt = sum(math.comb(M, i) for i in range(0, min(M, int(math.floor(l))) + 1))
        assert cnt <= (M + 1) ** l * (1 + 1e-12)
for M in range(1, 9):
    H = np.array(list(itertools.product([1, -1], repeat=M)))
    for r in range(1, M + 1):
        for q, name in ((1 - 1 / (2 * r), "rho"), (2 ** (-1 / r), "2^(-1/r)")):
            dens = np.prod(1 + q * H, axis=1)
            for Q in itertools.product([0, 1], repeat=M):
                chi = np.prod(np.where(np.array(Q) == 1, H, 1), axis=1)
                val = np.mean(dens * chi)
                assert abs(val - q ** sum(Q)) < 1e-10
                if sum(Q) <= r:
                    assert val >= 0.5 - 1e-10
        for delta in (0.5, 0.2, 0.05, 0.01):
            rho = 1 - 1 / (2 * r)
            S = sum(math.comb(M, i) for i in range(1, M + 1) if rho ** i > delta)
            assert S <= (M + 1) ** (2 * r * math.log(1 / delta))
            x = r * math.log2(1 / delta)
            j = math.ceil(x - 1e-12) - 1
            S2 = sum(math.comb(M, i) for i in range(1, M + 1) if 2 ** (-i / r) > delta * (1 + 1e-12))
            assert S2 <= (M + 1) ** j - 1 + 1e-9, (M, r, delta, S2, j)
print("   kappa-hat, size of S (both choices of kappa): ok for M <= 8, all r <= M")
for M in range(1, 2000):
    for delta in (0.5, 0.1, 0.01):
        k = math.floor(32 * delta ** -2 * math.log(4) + 32 * delta ** -2 * M * math.log(2)) + 1
        assert k <= 68 * delta ** -2 * M
print("   k <= 68 delta^-2 M: ok")

# ---------- C ----------
print("C. Lemma 3")


def rank_mod_p(vs, p):
    A = [list(v) for v in vs]
    r = 0
    if not A:
        return 0
    for c in range(len(A[0])):
        piv = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r


for p, m in ((2, 4), (2, 5), (3, 3)):
    allv = [v for v in itertools.product(range(p), repeat=m) if any(v)]
    minrat = 9
    for _ in range(60):
        n = rng.integers(2, min(12, len(allv)))
        idx = rng.choice(len(allv), n, replace=False)
        A = [allv[i] for i in idx]
        # D = max over subsets of |B|/dim span B
        D = max(len(Bs) / rank_mod_p(Bs, p) for r in range(1, n + 1) for Bs in itertools.combinations(A, r))
        c = np.sort(rng.exponential(size=n) ** 2)[::-1]
        if rng.random() < .4:
            c = np.round(c * 2) / 2 + 0.5  # ties
        E = [i for i in range(n) if rank_mod_p(A[: i + 1], p) > rank_mod_p(A[:i], p)]
        rat = c[E].sum() / (c.sum() / D)
        minrat = min(minrat, rat)
        assert rat >= 1 - 1e-12
    print(f"   p={p} m={m}: min of sum_E|c| / (sum_A|c|/D) = {minrat:.4f} >= 1")
for p in (2, 3, 5, 7):
    th = np.linspace(0, 2 * np.pi, 200001)[:-1]
    U = np.exp(2j * np.pi * np.arange(p) / p)
    mv = np.max(np.real(U[:, None] * np.exp(1j * th)[None, :]), axis=0).mean()
    print(f"   p={p}: mean m = {mv:.8f}, sin(pi/p)/(pi/p) = {math.sin(math.pi/p)/(math.pi/p):.8f}, 2/pi = {2/math.pi:.8f}")

# ---------- D ----------
print("D. Theorem R, K_b")
for n in (1, 2, 3):
    b = np.exp(2j * np.pi * rng.random(n))
    tau = 0.5 * rng.random() + 1e-3
    L = 48
    grid = np.exp(2j * np.pi * np.arange(L) / L)
    mesh = np.meshgrid(*[grid] * n, indexing="ij")
    R = np.ones_like(mesh[0]).real
    R2 = np.ones_like(mesh[0]).real
    for i in range(n):
        R = R * (1 + 2 * tau * np.real(b[i] * mesh[i]))
        R2 = R2 * (1 + 2 * tau * np.real(1j * b[i] * mesh[i]))
    K = 0.5 * (R - 1j * R2)
    assert np.abs(K).mean() <= 1 + 1e-12
    for m in itertools.product((-1, 0, 1), repeat=n):
        mon = np.ones_like(mesh[0])
        for i in range(n):
            mon = mon * mesh[i] ** m[i]
        coef = np.mean(K * np.conj(mon))
        am = sum(map(abs, m))
        th = 0.5 * tau ** am * np.prod([b[i] ** m[i] for i in range(n)]) * (1 - 1j * 1j ** sum(m))
        assert abs(coef - th) < 1e-12
        if am >= 2:
            assert abs(coef) <= tau ** 2 + 1e-12
        if am == 1 and sum(m) == -1:
            assert abs(coef) < 1e-12
print("   coefficients of K_b as stated, k_b(-e_g) = 0, |k_b(m)| <= tau^2 for |m| >= 2, ||K_b||_1 <= 1")

# ---------- E ----------
print("E. deterministic selection, c = c0, beta = 2 sqrt2 c0/delta, k = smallest integer > 32 delta^-2 log(4N)")
c0 = np.exp(-2) / (3 * np.sqrt(2))


def fmt(x):
    return f"{x:.4f}"


for m, delta in ((3, 1.0), (4, 1.0), (5, 1.0), (4, 0.5), (6, 0.5)):
    N = 2 ** m
    X = np.array([[(-1) ** bin(h & c).count("1") for h in range(N)] for c in range(1, N)], float)
    beta = 2 * math.sqrt(2) * c0 / delta
    Z = [np.zeros(N, complex)] + [beta * 1j ** j * X[i] for i in range(N - 1) for j in range(4)]
    Z = np.array(Z)
    k = math.floor(32 / delta ** 2 * math.log(4 * N)) + 1
    s = c0 / (math.sqrt(2) * beta ** 2)
    res = []
    for _ in range(6):
        pi = rng.dirichlet(np.full(len(Z), 0.2))
        g = pi @ Z
        D = np.zeros(N, complex)
        Phi = 2.0 * N
        for l in range(k):
            C = D[None, :] + Z - g[None, :]
            val = np.cosh(s * C.real).sum(1) + np.cosh(s * C.imag).sum(1)
            i = int(np.argmin(val))
            assert val[i] <= Phi * math.exp(s * s * beta * beta / 2) * (1 + 1e-12)
            Phi = val[i]
            D = C[i]
        res.append(np.abs(D).max() / k / c0)
    print(f"   N={N} delta={delta} k={k}: max|mean z - g|/c0 = {fmt(max(res))} < 1")
    assert max(res) < 1

# ---------- F ----------
print("F. random blocks A in F_2^m, |A| = D m; w = prod(1 + s eps gamma), s^2 = 1/(8D)")


def fwht(a):
    a = a.copy()
    h = 1
    n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1)
        h *= 2
    return a


def parity(x):
    x = x.copy()
    for sh in (16, 8, 4, 2, 1):
        x ^= x >> sh
    return x & 1


for m in (12, 16, 20):
    N = 2 ** m
    pts = np.arange(N, dtype=np.int64)
    for D in (2, 4, 8, 16, 32):
        n = D * m
        A = rng.choice(np.arange(1, N), size=n, replace=False)
        eps = rng.choice([-1.0, 1.0], size=n)
        s = math.sqrt(1 / (8 * D))
        lw = np.zeros(N)
        P = np.zeros(N)
        for a, e in zip(A, eps):
            ch = 1.0 - 2.0 * parity(pts & a)
            lw += np.log1p(s * e * ch)
            P += e * ch
        w = np.exp(lw)
        mass = w.mean()
        w /= mass
        wh = fwht(w) / N
        dA = np.abs(wh[A]).max()
        wh[0] = 0
        dW = np.abs(wh).max()
        print(f"   m={m} D={D:2d}: int w = {mass:.4f}, max_A|w^| = {dA:.4f}, max_(W-0)|w^| = {dW:.4f} (s={s:.4f}), int P w/||P|| = {np.mean(P*w)/np.abs(P).max():.4f} > c0 = {c0:.4f}")
print("all assertions passed")
