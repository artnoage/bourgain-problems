"""Numerical test of Lemma 4 on T and T^2 (quadrature with N points; degrees much smaller than N).
For given nu, S, S', T: weights w by the fixed point iteration B <- n * int s s^* / <B^-1 s, s> dnu,
kernels K_S, K', the function k, its marginals, and the inequality
      ||Pi_T a|| <= c^(1/2) + (int int k conj(a(x)) a(x') dnu dnu)^(1/2)
for random functions a and for functions found by an ascent method (|a| <= 1)."""
import numpy as np, random, math
rng = np.random.default_rng(7); random.seed(7)


def chars(grid, freqs):
    return np.exp(1j * (grid @ np.array(freqs, float).T)).T        # rows: characters


def setup(dim):
    if dim == 1:
        N = 400
        th = 2 * np.pi * np.arange(N) / N
        return th[:, None]
    n = 24
    t = 2 * np.pi * np.arange(n) / n
    a, b = np.meshgrid(t, t, indexing="ij")
    return np.stack([a.ravel(), b.ravel()], 1)


def weights(s, nu):
    """w <- w (n / K_w(x,x))^(1/2), K_w the kernel of the projection onto w*span(S), with a new orthonormal
    basis in every step (numerically stable)"""
    n = s.shape[0]
    e = onb(s, nu)
    w = np.ones(s.shape[1])
    for it in range(20000):
        kd = np.einsum("ix,ix->x", e, e.conj()).real
        if np.abs(kd - n).max() < 1e-10:
            break
        r = np.sqrt(n / kd)
        w = w * r
        e = onb(e * r, nu)
    return w, it, e


def onb(phi, nu):
    """orthonormal basis (rows) of the span of the rows of phi in L2(nu), in the given order"""
    G = (phi * nu) @ phi.conj().T
    L = np.linalg.cholesky(G)
    return np.linalg.solve(L, phi)


def one(dim, trials_a=30, ascent=60):
    grid = setup(dim)
    P = grid.shape[0]
    # density
    kind = random.randint(0, 2)
    f = np.zeros(P)
    for _ in range(6):
        k = rng.integers(-4, 5, size=dim)
        f += rng.normal() * np.cos(grid @ k + rng.uniform(0, 6.28))
    nu = np.exp(random.choice([0.3, 1, 2]) * f)
    if kind == 2:                                  # nearly concentrated on a part of the group
        nu *= (np.cos(grid[:, 0]) > random.uniform(-0.5, 0.3)) + 0.02
    nu /= nu.sum()
    # sets
    if dim == 1:
        L = random.randint(1, 3); R = random.randint(L, 7)
        T = sorted(random.sample(range(-L, L + 1), random.randint(1, 2 * L + 1)))
        T = [(t,) for t in T]
        Sp = [(s,) for s in range(-R, R + 1)]
    else:
        T = random.sample([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)], random.randint(1, 5))
        R = random.randint(1, 2)
        Sp = [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1)]
    S = list(Sp) + sorted({tuple(np.add(s, t)) for s in Sp for t in T} - set(Sp))
    n, n1 = len(S), len(Sp)
    c = 1 - n1 / n
    if nu.max() * n > 0.4:                          # the grid is too coarse for this density (atoms), take a flatter one
        return one(dim, trials_a, ascent)
    s = chars(grid, S)
    w, it, e = weights(s, nu)                       # Cholesky keeps the order: the first n1 rows span W' = w*span(S')
    K = e.T @ e.conj()                              # K_S(x,x')
    Kd = np.einsum("ix,ix->x", e, e.conj()).real
    K1d = np.einsum("ix,ix->x", e[:n1], e[:n1].conj()).real
    k = np.abs(K) ** 2 / n
    err_diag = np.abs(Kd - n).max()
    err_marg = np.abs(k @ nu - 1).max()
    assert err_diag < 1e-6 and err_marg < 1e-6, (err_diag, err_marg, it)
    assert k.max() <= n * (1 + 1e-6) and K1d.max() <= n * (1 + 1e-6)
    tb = onb(chars(grid, T), nu)

    def values(a):
        co = (tb.conj() * nu) @ a
        h = co @ tb
        nh = math.sqrt((np.abs(h) ** 2 @ nu))
        J = ((nu * a.conj()) @ k @ (nu * a)).real
        return nh, J, h

    worst = 0; worst2 = 0
    for _ in range(trials_a):
        mode = random.randint(0, 3)
        if mode == 0:
            a = np.exp(1j * rng.uniform(0, 6.28, P))
        elif mode == 1:
            a = np.exp(1j * (grid @ rng.integers(-6, 7, size=dim)))
        elif mode == 2:
            a = np.sign(np.cos(grid @ rng.integers(-3, 4, size=dim) + rng.uniform(0, 6.28))).astype(complex)
        else:
            h = (rng.normal(size=len(T)) + 1j * rng.normal(size=len(T))) @ tb
            a = h / np.maximum(np.abs(h), 1e-12)
        # ascent for ||Pi a|| - c^(1/2) - J^(1/2)
        for step in range(ascent):
            nh, J, h = values(a)
            assert J > -1e-12
            q1 = nh / (math.sqrt(c) + math.sqrt(max(J, 0)))
            q2 = nh ** 2 / (2 * c + 2 * J)
            worst = max(worst, q1); worst2 = max(worst2, q2)
            assert q1 <= 1 + 1e-7, (q1, dim, T, n, n1)
            grad = h / max(nh, 1e-12) - (k @ (nu * a)) / max(math.sqrt(max(J, 1e-16)), 1e-8)
            a = a + 0.5 * grad
            a = a / np.maximum(1, np.abs(a))
    return worst, worst2, n, c, it


res1 = [one(1) for _ in range(40)]
res2 = [one(2) for _ in range(25)]
for name, r in (("T", res1), ("T^2", res2)):
    print(name, "cases", len(r), " max ||Pi a||/(c^.5+J^.5) =", round(max(x[0] for x in r), 4),
          " max ||Pi a||^2/(2c+2J) =", round(max(x[1] for x in r), 4), " |S| up to", max(x[2] for x in r),
          " c from", round(min(x[3] for x in r), 3), "to", round(max(x[3] for x in r), 3), " iterations up to", max(x[4] for x in r))
