"""Numerical test (floating point, no proof) of Lemma 4 and Proposition 5 for real Schottky groups in Isom(H^(d+1)), d=2,3.

gamma(x) = p + lam*O*J(x-q). A generator maps the outside of B(q,sqrt(lam)) onto the inside of B(p,sqrt(lam)).
S_tau: reduced words w with lam_w <= tau < lam_(w without its last letter).
"""
import sys
import numpy as np

rng = np.random.default_rng(402)


def refl(v):
    v = v / np.linalg.norm(v)
    return np.eye(len(v)) - 2 * np.outer(v, v)


def rand_orth(d, sign=None):
    Q, R = np.linalg.qr(rng.normal(size=(d, d)))
    Q = Q * np.sign(np.diag(R))
    if sign is not None and np.sign(np.linalg.det(Q)) != sign:
        Q[:, 0] = -Q[:, 0]
    return Q


def compose(g, h):
    """(p,q,lam,O) of g h"""
    p1, q1, l1, O1 = g
    p2, q2, l2, O2 = h
    v = p2 - q1
    n = v @ v
    p = p1 + l1 * O1 @ (v / n)
    # q = h^(-1)(q1), h^(-1)(y) = q2 + l2 O2^T J(y-p2)
    w = q1 - p2
    q = q2 + l2 * O2.T @ (w / (w @ w))
    return p, q, l1 * l2 / n, O1 @ refl(v) @ O2


def act(g, x):
    p, q, l, O = g
    v = x - q
    return p + l * O @ (v / (v @ v))


def generators(d, centres, rad, flat=False):
    k = len(centres) // 2
    gens = []
    for i in range(k):
        O = rand_orth(d, -1 if d == 2 else None)
        g = (centres[2 * i], centres[2 * i + 1], rad ** 2, O)
        gens.append(g)
        gens.append((g[1], g[0], g[2], O.T))
    return gens  # gens[2i+1] is the inverse of gens[2i]


def words(gens, tau, cap=200000):
    out = []
    stack = [(g, i) for i, g in enumerate(gens)]
    while stack:
        g, last = stack.pop()
        if g[2] <= tau:
            out.append(g)
            if len(out) > cap:
                raise RuntimeError("too many words")
            continue
        for j, h in enumerate(gens):
            if j != last ^ 1:
                stack.append((compose(g, h), j))
    return out


def dimension(gens, taus):
    N = [len(words(gens, t)) for t in taus]
    return np.polyfit(np.log(1 / np.array(taus)), np.log(N), 1)[0], N


def arrays(S):
    return (np.array([g[0] for g in S]), np.array([g[1] for g in S]), np.array([g[2] for g in S]),
            np.array([g[3] for g in S]))


def xb(A, tau, y, x, J, d):
    """the vectors (Z, zeta^2,...,zeta^(2J)); M is identified with R^2 for d=2"""
    P, Q, L, O = A
    u, w = P - y, x - Q
    nu, nw = (u ** 2).sum(1), (w ** 2).sum(1)
    zero = (nu < 1e-24) | (nw < 1e-24)  # letters with p_b = y or q_b = x: they have omega = 0 and are removed by the caller
    u, w = np.where(zero[:, None], 1.0, u), np.where(zero[:, None], 1.0, w)
    nu, nw = np.where(zero, d, nu), np.where(zero, d, nw)
    Ru = np.eye(d) - 2 * u[:, :, None] * u[:, None, :] / nu[:, None, None]
    Rw = np.eye(d) - 2 * w[:, :, None] * w[:, None, :] / nw[:, None, None]
    z = L / tau / (nu * nw)
    Z = z[:, None, None] * (Ru @ O @ Rw)
    if d == 2:
        assert np.allclose(Z[:, 0, 1], Z[:, 1, 0]) and np.allclose(Z[:, 0, 0], -Z[:, 1, 1])
        Zc = np.stack([Z[:, 0, 0], Z[:, 0, 1]], 1) * np.sqrt(2)
    else:
        Zc = Z.reshape(len(P), -1)
    return np.concatenate([Zc] + [(z ** (2 * j))[:, None] for j in range(1, J + 1)], 1), np.where(zero, 0, np.sqrt(nu)), np.where(zero, 0, np.sqrt(nw))


def concentration(X, rhos, starts=300, its=6):
    """lower bound for sup_W #{b: dist(x_b,W) <= rho}/N by a local search (PCA on the nearest points)"""
    N, D = X.shape
    best = np.zeros(len(rhos))
    for _ in range(starts):
        idx = rng.choice(N, D, replace=False)
        Y = X[idx]
        c = Y.mean(0)
        nrm = np.linalg.svd(Y - c)[2][-1]
        for it in range(its):
            dist = np.abs((X - c) @ nrm)
            for i, r in enumerate(rhos):
                best[i] = max(best[i], (dist <= r).mean())
            k = max(D + 1, int(N * rng.choice([0.03, 0.06, 0.12, 0.25, 0.5])))
            near = np.argpartition(dist, k - 1)[:k]
            c = X[near].mean(0)
            nrm = np.linalg.svd(X[near] - c, full_matrices=False)[2][-1]
    return best


def run(name, d, gens, tau, Js, npairs, c2):
    S = words(gens, tau)
    A = arrays(S)
    N = len(S)
    dim, cnt = dimension(gens, [8 * tau, 4 * tau, 2 * tau, tau])
    print(f"\n== {name}: d={d}, tau={tau}, #S_tau={N}, delta ~ {dim:.2f}, lam/tau in [{A[2].min()/tau:.2f},{A[2].max()/tau:.2f}]")
    rhos = np.array([0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 0.0003])
    print("   concentration near hyperplanes, coordinates scaled to interquartile range 1; rho =", rhos)
    for J in Js:
        res = []
        tries = 0
        while len(res) < npairs and tries < 50 * npairs:
            tries += 1
            a, a1 = rng.integers(N, size=2)
            X, du, dw = xb(A, tau, A[1][a], A[0][a1], J, d)
            m = (du >= c2) & (dw >= c2)
            if m.mean() < 0.2:
                continue
            X = X[m]
            iqr = np.quantile(X, 0.75, axis=0) - np.quantile(X, 0.25, axis=0)
            X = (X - np.median(X, axis=0)) / np.where(iqr > 1e-12, iqr, 1.0)
            res.append(concentration(X, rhos, starts=120 if d == 2 else 60))
        res = np.array(res)
        slope = [np.polyfit(np.log(rhos[1:6]), np.log(r[1:6]), 1)[0] for r in res]
        print(f"   J={J}: median over {len(res)} pairs", np.round(np.median(res, 0), 4), " max", np.round(res.max(0), 4),
              f" slope (0.1 to 0.001): min {min(slope):.2f}, median {np.median(slope):.2f}")
    return A


def lemma4(A, tau, d, n, tuples, R2=3.0, npts=40):
    """lower tail of ||Omega_b^(n)||, m = dim E_n; the maximum is taken over random points (y,x) of B(0,R2)^2"""
    N = len(A[2])
    D = 2 if d == 2 else d * d
    m = D + n + 1
    l = 4 if n == 0 else 4 * n
    pts = rng.normal(size=(npts, 2, d))
    pts *= (R2 * rng.random((npts, 2, 1)) ** (1 / d)) / np.linalg.norm(pts, axis=2, keepdims=True)
    T = rng.integers(N, size=(tuples, m))
    val = np.zeros(tuples)
    for y, x in pts:
        X, du, dw = xb(A, tau, y, x, n, d)
        U = np.concatenate([X, np.ones((N, 1))], 1) * ((du * dw) ** l)[:, None]
        val = np.maximum(val, np.abs(np.linalg.det(U[T])))
    q = np.quantile(val, [0.001, 0.01, 0.1, 0.5])
    med = q[-1]
    r = np.array([1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6])
    frac = [(val < t * med).mean() for t in r]
    print(f"   Lemma 4, n={n}, m={m}: P(||Omega|| < t*median), t={r}:", np.round(frac, 5))


if __name__ == "__main__":
    # d = 2: six discs, not on a circle, orientation preserving
    c = np.array([[1.0, 0.1], [-0.9, 0.35], [0.25, 1.05], [-0.3, -1.0], [0.05, 0.1], [0.95, -0.95]])
    A = run("Schottky group in PSL(2,C)", 2, generators(2, c, 0.40), 6e-6, (0, 1, 2, 3), 12, 0.25)
    for n in (0, 1, 2):
        lemma4(A, 6e-6, 2, n, 20000)
    # almost Fuchsian: centres almost on a line, rotations almost trivial -> small alpha
    c = np.array([[1.0, 0.0], [-1.0, 0.0], [0.33, 0.0], [-0.33, 0.0], [1.7, 0.0], [-1.7, 0.0]])
    g = generators(2, c, 0.32)
    F = np.diag([-1.0, 1.0])
    g = [(p, q, lam, F) for p, q, lam, O in g]
    A = run("Fuchsian group (limit set on a line, alpha = 0; the hypothesis fails)", 2, g, 1e-3, (0, 1), 4, 0.15)
    # d = 3: eight balls near the vertices of a cube
    V = np.array([[i, j, k] for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], float)
    V = V[[0, 7, 1, 6, 2, 5, 3, 4]] * 0.6 + 0.06 * rng.normal(size=(8, 3))
    A = run("Schottky group in Isom(H^4)", 3, generators(3, V, 0.50), 0.0015, (0, 1, 2), 8, 0.2)
    for n in (0, 1):
        lemma4(A, 0.0015, 3, n, 8000)
