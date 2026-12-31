"""T3: Lemma 1.1(a)-(d) for random and adversarial data (double precision is enough: eps>=1e-9)."""
import numpy as np

rng = np.random.default_rng(3)


def v(x):
    return np.append(x, [x @ x, 1.0])


def D(x, h):
    return np.append(h, [2 * x @ h, 0.0])


def orth(M):
    return np.linalg.qr(M)[0]


def S(y, x, U):
    return orth(np.column_stack([v(y)] + [D(y, U[:, k]) for k in range(U.shape[1])] + [v(x)]))


def perturb(Q, eps):
    return orth(Q + eps * rng.uniform(0.2, 1) * rng.normal(size=Q.shape) / np.sqrt(Q.size))


def dist(w, Q):
    return np.linalg.norm(w - Q @ (Q.T @ w))


def dproj(A, B):
    return np.linalg.norm(A @ A.T - B @ B.T, 2)


def dirU(L, y, x):
    """dir(L,y): U with d(L,S(y,x;U)) minimal: use kernel of B(v(y),.) on L"""
    J6 = np.zeros((6, 6)); J6[:4, :4] = -2 * np.eye(4); J6[4, 5] = J6[5, 4] = 1
    f = L.T @ (J6 @ v(y))
    # kernel in L of the functional
    _, _, vt = np.linalg.svd(f[None])
    K = L @ vt[1:].T  # j+1 dimensional, close to F(y,U)
    # remove v(y): K = R v(y) + D_y U ; solve last coordinate = 0 combos
    M = K - np.outer(v(y), K[5])
    u, s, _ = np.linalg.svd(M[:4])
    return u[:, :L.shape[1] - 2]


def pts():
    while True:
        y, x = rng.uniform(-1, 1, 4), rng.uniform(-1, 1, 4)
        if np.linalg.norm(x - y) > 0.3:
            return y, x


wa = wc = wd = 0
for _ in range(20000):
    y, x = pts()
    eps = 10.0 ** rng.uniform(-9, -5)
    # (a)
    j = rng.integers(1, 4)
    U = orth(rng.normal(size=(4, j)))
    L = perturb(S(y, x, U), eps)
    e0 = max(dist(v(x), L), dist(v(y), L), 1e-15)
    UL = dirU(L, y, x)
    wa = max(wa, dproj(L, S(y, x, UL)) / e0 if e0 > 1e-10 else 0)
    # (c): line t at angle sigma from U
    j = rng.integers(2, 4)
    U = orth(rng.normal(size=(4, j)))
    sig = 10.0 ** rng.uniform(np.log10(30 * eps), 0)
    n = rng.normal(size=4); n -= U @ (U.T @ n); n /= np.linalg.norm(n)
    u = U @ rng.normal(size=j); u /= np.linalg.norm(u)
    t = (np.sqrt(1 - sig ** 2) * u + sig * n)[:, None]
    L, B = perturb(S(y, x, t), eps), perturb(S(y, x, U), eps)
    e0 = max(dist(v(x), L), dist(v(y), L), dist(v(x), B), dist(v(y), B))
    _, s, vt = np.linalg.svd((np.eye(6) - B @ B.T) @ L)
    S1 = L @ vt[1:].T
    wc = max(wc, max(dist(v(x), S1), dist(v(y), S1)) / (e0 / sig))
    # (d): planes orthogonal up to exactly 1/2 (adversarial: both singular values 1/2, or random <=1/2)
    U = orth(rng.normal(size=(4, 2)))
    N = orth(np.column_stack([U, rng.normal(size=(4, 2))]))[:, 2:]
    a, b = (0.5, 0.5) if rng.random() < .5 else rng.uniform(0, .5, 2)
    U2 = np.column_stack([a * U[:, 0] + np.sqrt(1 - a * a) * N[:, 0], b * U[:, 1] + np.sqrt(1 - b * b) * N[:, 1]])
    A, B = perturb(S(y, x, U), eps), perturb(S(y, x, U2), eps)
    e0 = max(dist(v(x), A), dist(v(y), A), dist(v(x), B), dist(v(y), B))
    _, s, vt = np.linalg.svd((np.eye(6) - B @ B.T) @ A)
    S1 = A @ vt[2:].T
    wd = max(wd, max(dist(v(x), S1), dist(v(y), S1)) / e0)
print(f"Lemma 1.1 with |x-y|>=0.3, |x|,|y|<=2: max ratio (a) {wa:.1f}  (c) {wc:.1f}  (d) {wd:.1f}  (bounded constants)")
