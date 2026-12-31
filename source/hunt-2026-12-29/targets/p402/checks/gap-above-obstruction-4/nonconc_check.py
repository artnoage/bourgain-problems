"""Floating-point test of the geometric statement behind (3.1) (no part of a proof).

Claim (audit, second derivation): let S1 be a subspace of V, dim S1 = l, x in B_0 with dist(v(x),S1) <= eps.
 (i)  n(S1) <  eps^(1/2): all such x lie in one ball of radius C eps^(1/4);
 (ii) n(S1) >= eps^(1/2): x has distance <= C eps^(1/4) from {y: v(y) in S1}, a round (l-2)-sphere (l >= 2).
Test for d = 2 (points of a grid) and l = 1,2,3 with random S1, among them many with small n(S1).
"""
import numpy as np

rng = np.random.default_rng(7)
N = 161
g = np.linspace(-1, 1, N)
X, Y = np.meshgrid(g, g)
pts = np.column_stack([X.ravel(), Y.ravel()])
pts = pts[(pts ** 2).sum(1) <= 1]
V = np.column_stack([pts, (pts ** 2).sum(1), np.ones(len(pts))])
G = np.array([[-2, 0, 0, 0], [0, -2, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], float)      # form


def n_of(Q):
    return max(0.0, np.linalg.eigvalsh(Q.T @ G @ Q)[-1])


def null_dist(Q, xs):
    """distance of the points xs from {y: v(y) in S1}, by projection: minimise over the sphere (parametrised)"""
    M = Q.T @ G @ Q
    lam, U = np.linalg.eigh(M)
    l = Q.shape[1]
    # null vectors: w = U (c / sqrt|lam|) with c_last = 1, |c_rest| = 1
    if l == 2:
        C = np.array([[1.0], [-1.0]])
    else:
        t = np.linspace(0, 2 * np.pi, 4001)
        C = np.column_stack([np.cos(t), np.sin(t)])
    c = np.column_stack([C, np.ones(len(C))]) / np.sqrt(np.abs(lam))
    W = (Q @ (U @ c.T)).T
    W = W[np.abs(W[:, 3]) > 1e-9]
    y = W[:, :2] / W[:, 3:4]
    d = np.full(len(xs), np.inf)
    for i in range(0, len(y), 500):
        d = np.minimum(d, np.sqrt(((xs[:, None, :] - y[None, i:i + 500, :]) ** 2).sum(2)).min(1))
    return d


worst = {1: 0.0, 2: 0.0}
cnt = {1: 0, 2: 0}
for trial in range(3000):
    l = int(rng.integers(1, 4))
    # span of vectors near v(points); small mutual distances give small n(S1)
    c0 = rng.uniform(-.6, .6, 2)
    r = 10 ** rng.uniform(-2, 0)
    P = c0 + r * rng.normal(size=(l, 2))
    A = np.column_stack([P, (P ** 2).sum(1) + rng.choice([0, 1]) * r ** 2 * rng.normal(size=l), np.ones(l)])
    if np.linalg.matrix_rank(A, tol=1e-10) < l:
        continue
    Q = np.linalg.qr(A.T)[0]
    n = n_of(Q)
    dist = np.linalg.norm(V - (V @ Q) @ Q.T, axis=1)
    for eps in (3e-2, 1e-2, 3e-3):
        E = pts[dist <= eps]
        if len(E) < 2:
            continue
        if n < eps ** .5:
            diam = np.sqrt(((E - E.mean(0)) ** 2).sum(1)).max()
            worst[1] = max(worst[1], diam / eps ** .25)
            cnt[1] += 1
        elif l >= 2:
            worst[2] = max(worst[2], null_dist(Q, E[:400]).max() / eps ** .25)
            cnt[2] += 1
print("case (i): ", cnt[1], "sets, largest radius / eps^(1/4)   =", round(worst[1], 3))
print("case (ii):", cnt[2], "sets, largest distance / eps^(1/4) =", round(worst[2], 3))
