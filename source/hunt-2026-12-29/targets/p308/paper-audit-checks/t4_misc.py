"""Lemma 6 (tail), Lemma 7/8 (sanity), Combes-Thomas (7.2), cell inequality (7.3), lower-edge symmetry, Theorem 5 chain, V=0 remark."""
import numpy as np
rng = np.random.default_rng(99)

# ---------- Lemma 6: conditional tail of |a|/|uv-a^2| for uniform densities (exact integration in u, fine grid in v)
w = 0
for _ in range(20000):
    L1 = np.exp(rng.uniform(-3, 3))                 # V uniform on an interval of length L1: ||rho|| = 1/L1
    rho = 1 / L1
    a1, a2 = rng.normal(size=2) * L1
    a = np.exp(rng.uniform(-4, 4))
    t = rho * np.exp(rng.uniform(-1, 6))
    v = a2 + (np.arange(4000) + 0.5) / 4000 * L1
    lo = (a * a - a / t) / v
    hi = (a * a + a / t) / v
    lo, hi = np.minimum(lo, hi), np.maximum(lo, hi)
    m = np.maximum(0, np.minimum(hi, a1 + L1) - np.maximum(lo, a1)) / L1
    p = m.mean()
    w = max(w, p / min(1, 8 * rho / t))
print(f'Lemma 6: max P(|G_xy|>t)/min(1,8|rho|/t) over 20000 cases = {w:.3f} (<= 1 required)')


def box(R):
    n = 2 * R + 1
    idx = lambda x, y: (x + R) * n + (y + R)
    A = np.zeros((n * n, n * n))
    X = np.array([(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)])
    for x, y in X:
        for dx, dy in ((1, 0), (0, 1)):
            if x + dx <= R and y + dy <= R:
                A[idx(x, y), idx(x + dx, y + dy)] = A[idx(x + dx, y + dy), idx(x, y)] = 1
    return A, X, idx(0, 0)


# ---------- Combes-Thomas
w = 0
for _ in range(200):
    R = int(rng.integers(1, 10))
    A, X, o = box(R)
    n = len(A)
    V = rng.uniform(-1, 1, n) * np.exp(rng.uniform(-3, 2))
    H = A + np.diag(V)
    eps = np.exp(rng.uniform(-6, 0))
    E = np.linalg.eigvalsh(H)[-1] + eps
    G = np.linalg.inv(H - E * np.eye(n))[o]
    w = max(w, np.max(np.abs(G) / (2 / eps * np.exp(-eps * np.abs(X).max(1) / 16))))
print(f'(7.2): max |G(0,u)|/bound = {w:.3f} (<= 1 required)')

# ---------- cell inequality (7.3) for good cells, and the lower-edge symmetry
w = 9
for _ in range(400):
    L = int(rng.integers(2, 7))
    s1, s2 = rng.integers(L, 2 * L, 2)
    Lap = lambda k: np.diag([1.0] + [2.0] * (k - 2) + [1.0]) - np.diag(np.ones(k - 1), 1) - np.diag(np.ones(k - 1), -1) if k >= 2 else np.zeros((1, 1))
    K = np.kron(Lap(s1), np.eye(s2)) + np.kron(np.eye(s1), Lap(s2))
    # adversarial U: mass delta0*|cell| concentrated in a corner, values in [0,1]
    d0 = rng.uniform(0.01, 0.5)
    U = np.zeros(s1 * s2)
    k = int(np.ceil(d0 * s1 * s2))
    order = np.argsort([i + j * rng.choice([1, 0.01]) for i in range(s1) for j in range(s2)]) if rng.random() < 0.7 else rng.permutation(s1 * s2)
    U[order[:k]] = 1
    lam = np.linalg.eigvalsh(K + np.diag(U))[0]
    w = min(w, lam / (d0 / (16 * L * L)))
print(f'(7.3): min lowest eigenvalue / eps_R = {w:.2f} (>= 1 required)')
A, X, o = box(4)
V = rng.normal(size=len(A))
E = -1.234
g1 = np.linalg.inv(A + np.diag(V) - E * np.eye(len(A)))[o]
g2 = np.linalg.inv(A - np.diag(V) + E * np.eye(len(A)))[o]
print(f'lower edge: max ||G(0,u;E,V)|-|G(0,u;-E,-V)|| = {np.max(np.abs(np.abs(g1) - np.abs(g2))):.1e}')


# ---------- Theorem 5: E T_N <= 2W/(kappa^2 N) for several cross-sections, W = 1, 2, 4, also a disconnected one
def slab(N, J):
    W = len(J)
    n = 2 * N + 1
    P = np.diag(np.ones(n - 1), 1)
    return np.kron(P + P.T, np.eye(W)) + np.kron(np.eye(n), J)


def cyc(W):
    J = np.zeros((W, W))
    for i in range(W):
        J[i, (i + 1) % W] = J[(i + 1) % W, i] = 1
    return J


graphs = {'point (W=1)': np.zeros((1, 1)), 'bond (W=2)': np.array([[0, 1.], [1, 0]]), 'two points without bond': np.zeros((2, 2)), 'cycle W=4': cyc(4), 'complete W=5': np.ones((5, 5)) - np.eye(5)}
for name, J in graphs.items():
    W = len(J)
    out = []
    for kappa, N, E in ((0.5, 6, 0.0), (0.2, 20, 0.7), (1.0, 12, -1.5)):
        A = slab(N, J)
        n = len(A)
        P = np.zeros(n)
        for sl in (0, N, 2 * N):
            P[sl * W:(sl + 1) * W] = 1
        acc = []
        for _ in range(1500):
            Y = rng.choice([-1.0, 1.0], n) * 0.3
            V = kappa * rng.standard_cauchy(n) + Y
            G = np.linalg.inv(A + np.diag(V) - E * np.eye(n) - 1j * np.diag(P))
            acc.append(np.sum(np.abs(G[N * W:(N + 1) * W][:, np.r_[0:W, 2 * N * W:(2 * N + 1) * W]]) ** 2))
        out.append(f'{np.mean(acc):.4f} <= {min(W / 4, 2 * W / kappa ** 2 / N):.3f}')
    print(f'Theorem 5, {name}: E T_N <= min(W/4, 2W/(kappa^2 N)):  ', ' ;  '.join(out))

# the open system itself: Q <= 8W/(kappa^2 N), deterministic Y
w = 0
for _ in range(200):
    J = graphs[rng.choice(list(graphs))]
    W = len(J)
    N = int(rng.integers(1, 12))
    kappa = np.exp(rng.uniform(-2, 1.5))
    A = slab(N, J)
    n = len(A)
    Y = rng.standard_cauchy(n)
    Up = np.sqrt(kappa) * np.eye(n)
    hard = np.r_[0:W, N * W:(N + 1) * W, 2 * N * W:(2 * N + 1) * W]
    Up = np.concatenate([Up, np.eye(n)[:, hard]], axis=1)
    G = np.linalg.inv(A + np.diag(Y) - rng.normal() * np.eye(n) - 1j * Up @ Up.T)
    S = np.eye(Up.shape[1]) + 2j * Up.T @ G @ Up
    phi = np.repeat(np.abs(np.arange(-N, N + 1)) / N, W)
    f = np.concatenate([phi, phi[hard]])
    Q = 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None]) ** 2)
    w = max(w, Q / (8 * W / kappa ** 2 / N))
print(f'(9.1): max Q/(8W/(kappa^2 N)) = {w:.3f} (<= 1 required)')

# ---------- V = 0 remark of Section 10
for W, N in ((8, 40), (16, 80), (24, 120)):
    A = slab(N, cyc(W))
    n = len(A)
    P = np.zeros(n)
    for sl in (0, N, 2 * N):
        P[sl * W:(sl + 1) * W] = 1
    for E in (0.0, 1.3, 3.0):
        G = np.linalg.inv(A - E * np.eye(n) - 1j * np.diag(P))
        T = np.sum(np.abs(G[N * W:(N + 1) * W][:, np.r_[0:W, 2 * N * W:(2 * N + 1) * W]]) ** 2)
        Go = np.linalg.inv(A - E * np.eye(n) - 1j * np.eye(n) - 1j * np.diag(P))
        print(f'   V=0, W={W}, N={N}, E={E}: closed energy 4T_N/W = {4 * T / W:.3f}', end='')
    print()
