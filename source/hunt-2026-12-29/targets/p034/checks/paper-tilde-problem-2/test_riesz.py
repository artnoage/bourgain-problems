"""(1) Lemma 6.1 on finite groups, with elements of order 2, 3, 4: |K|_1 <= 1, the coefficients int gamma K dx for ALL gamma,
    and the bound 16 (the exact minimum of |p|_inf over sum |c_g| = 1 with prescribed phases is a convex problem; cvxpy).
(2) The use of Lemma 6.1 in Appendix C: Q inside a larger set A with relations.
(3) Rider: the coefficients k_b(m), also for pairs g, -g and for elements of order 2; the identity for lambda_b(g).
(4) Lemma A.1: E W = 1, E[FW] >= N/4, E W^2 <= 1/|V| by exact summation on small groups (omega in the 4th roots of unity has the
    same first two moments as the uniform distribution on T, except E omega^2 = 0, which holds, too)."""
import itertools
import math

import cvxpy as cp
import numpy as np

rng = np.random.default_rng(61)


def group(Ns):
    pts = np.array(list(itertools.product(*[range(n) for n in Ns])), dtype=np.int64)
    X = np.exp(2j * np.pi * ((pts / np.array(Ns)) @ pts.T))
    return pts, X


def index(v, Ns):
    v = np.mod(v, Ns)
    i = 0
    for k in range(len(Ns)):
        i = i * Ns[k] + v[..., k]
    return i


def is_qi(v, Ns):
    E = np.array(list(itertools.product((-1, 0, 1), repeat=len(v))), dtype=np.int64)
    return (np.mod(E @ v, Ns) == 0).all(1).sum() == 1


worst1 = worst2 = 0.
low = 9.
cnt = o2 = 0
for trial in range(240):
    Ns = [(2,) * 7, (3,) * 4, (4, 4, 4), (2, 3, 25), (127,), (2, 2, 2, 16), (6, 6, 6), (4, 32)][trial % 8]
    pts, X = group(Ns)
    G = len(pts)
    N = int(rng.integers(1, 7))
    for _ in range(300):
        q = rng.choice(np.arange(1, G), size=N, replace=False)
        if is_qi(pts[q], Ns):
            break
    else:
        continue
    cnt += 1
    o2 += int((np.mod(2 * pts[q], Ns) == 0).all(1).any())
    b = np.exp(2j * np.pi * rng.random(N))
    for theta in (.05, .25, .5, 1.):
        R1 = np.prod(1 + theta * (b * X[:, q]).real, axis=1)
        R2 = np.prod(1 + theta * (1j * b * X[:, q]).real, axis=1)
        K = (R1 + 1j * R2) / 2
        assert np.abs(K).mean() <= 1 + 1e-12 and R1.min() >= -1e-12
        co = X.T @ K / G                                                # int gamma K dx for all gamma
        for i, g in enumerate(q):
            d = abs(co[g] - theta / 2 * np.conj(b[i]))
            assert d <= theta ** 2 + 1e-12
            worst1 = max(worst1, d / theta ** 2)
        rest = np.ones(G, bool)
        rest[0] = False
        rest[q] = False
        d = np.abs(co[rest]).max()
        assert d <= theta ** 2 + 1e-12
        worst2 = max(worst2, d / theta ** 2)
    if trial < 100:
        r = cp.Variable(N, nonneg=True)                                 # c_g = r_g b_g with |b_g| = 1 fixed
        p = [X[:, q] * b]
        P = cp.Problem(cp.Minimize(cp.max(cp.norm(cp.vstack([p[0].real @ r, p[0].imag @ r]), axis=0))), [cp.sum(r) == 1])
        low = min(low, P.solve(solver=cp.CLARABEL))
print("(1) sets:", cnt, " with an element of order 2:", o2, " largest error/theta^2 on Q: %.3f, outside: %.3f (must be <= 1)" % (worst1, worst2))
print("    smallest |p|_inf / sum|c| found: %.4f  (Lemma: >= 1/16 = 0.0625)" % low)

w = 9.
for trial in range(150):
    Ns = [(2,) * 7, (3,) * 4, (4, 4, 4), (127,), (2, 3, 25)][trial % 5]
    pts, X = group(Ns)
    G = len(pts)
    n = int(rng.integers(3, 25))
    a = rng.choice(np.arange(1, G), size=n, replace=False)
    c = (rng.normal(size=n) + 1j * rng.normal(size=n)) * 2. ** -rng.integers(0, 5, size=n)
    order = np.argsort(-np.abs(c))
    Q = []
    for i in order:                                                     # greedy quasi-independent subset, heavy coefficients first
        if len(Q) < 8 and is_qi(pts[a[Q + [i]]], Ns):
            Q.append(i)
    alpha = np.abs(c[Q]).sum() / np.abs(c).sum()
    theta = alpha / 4
    b = c[Q] / np.abs(c[Q])                                             # c_g conj(b_g) = |c_g|
    R1 = np.prod(1 + theta * (b * X[:, a[Q]]).real, axis=1)
    R2 = np.prod(1 + theta * (1j * b * X[:, a[Q]]).real, axis=1)
    K = (R1 + 1j * R2) / 2
    p = X[:, a] @ c
    val = abs((p * K).mean())
    assert np.abs(p).max() >= val - 1e-9 and val >= alpha ** 2 / 16 * np.abs(c).sum() - 1e-12
    w = min(w, val / (alpha ** 2 / 16 * np.abs(c).sum()))
print("(2) smallest |int pK| / (alpha^2/16 sum|c|) = %.3f  (must be >= 1)" % w)

# (3) Rider's coefficients, by the discrete Fourier transform in omega (Z_8 in place of T is enough for |m_g| <= 1)
M = 8
z = np.exp(2j * np.pi * np.arange(M) / M)
for N in (1, 2, 3, 4):
    for theta in (.1, .5):
        b = np.exp(2j * np.pi * rng.random(N))
        W = np.meshgrid(*[z] * N, indexing="ij")
        Rb = np.prod([1 + 2 * theta * (b[g] * W[g]).real for g in range(N)], axis=0)
        Ri = np.prod([1 + 2 * theta * (1j * b[g] * W[g]).real for g in range(N)], axis=0)
        K = (Rb - 1j * Ri) / 2
        assert np.abs(K).mean() <= 1 + 1e-12
        k = np.fft.fftn(K) / K.size                                     # coefficient of omega^m
        for m in itertools.product((-1, 0, 1), repeat=N):
            s, t = sum(m), sum(map(abs, m))
            bm = np.prod([b[g] ** m[g] for g in range(N)])
            want = theta ** t * bm * (1 - 1j * 1j ** s) / 2
            got = k[tuple(x % M for x in m)]
            assert abs(got - want) < 1e-12
            if t == 1:
                assert abs(got - (theta * b[m.index(1)] if s == 1 else 0)) < 1e-12
            if t >= 2:
                assert abs(got) <= theta ** 2 + 1e-12
print("(3) k_b(e_g) = theta b_g, k_b(-e_g) = 0, |k_b(m)| <= theta^2 for |m| >= 2: verified for |A| <= 4")

# (4)
z4 = np.array([1, 1j, -1, -1j])
for trial in range(12):
    Ns = [(2,) * 5, (3, 3, 3, 3), (4, 16), (61,)][trial % 4]
    pts, X = group(Ns)
    G = len(pts)
    N = 4
    for _ in range(5000):
        q = rng.choice(np.arange(1, G), size=N, replace=False)
        if is_qi(pts[q], Ns):
            break
    else:
        raise SystemExit('no quasi-independent set found')
    V = rng.choice(G, size=int(rng.integers(1, G)), replace=False)
    c = rng.uniform(.5, 1, size=N)
    EW = EFW = EW2 = 0.
    for om in itertools.product(z4, repeat=N):
        u = np.array(om) * X[np.ix_(V, q)]
        w_ = np.prod(1 + u.real, axis=1).mean()
        F = (u.real @ c).max()
        EW += w_
        EFW += F * w_
        EW2 += w_ ** 2
    n4 = 4 ** N
    assert abs(EW / n4 - 1) < 1e-12 and EFW / n4 >= c.sum() / 2 - 1e-12 >= N / 4 - 1e-12 and EW2 / n4 <= G / len(V) + 1e-9
print("(4) E W = 1, E[FW] >= sum c/2 >= N/4, E W^2 <= 1/|V|: verified in 12 cases")
