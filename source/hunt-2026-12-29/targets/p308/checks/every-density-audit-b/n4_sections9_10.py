"""Own numerical check of (9.2), (9.4), a^{-1} = -G(1,n), Lemma 9.2 (distribution), and Theorem 10.1."""
import numpy as np
rng = np.random.default_rng(3)

def cyc(W):
    J = np.zeros((W, W))
    for i in range(W): J[i, (i + 1) % W] = J[(i + 1) % W, i] = 1
    return J
def ham(V):                       # V: (n,W)
    n, W = V.shape; J = cyc(W); H = np.zeros((n * W, n * W))
    for j in range(n):
        H[j * W:(j + 1) * W, j * W:(j + 1) * W] = J + np.diag(V[j])
        if j + 1 < n:
            H[j * W:(j + 1) * W, (j + 1) * W:(j + 2) * W] = np.eye(W); H[(j + 1) * W:(j + 2) * W, j * W:(j + 1) * W] = np.eye(W)
    return H
blk = lambda G, W, i, j: G[i * W:(i + 1) * W, j * W:(j + 1) * W]

err = [0, 0, 0]
for trial in range(200):
    W = rng.integers(3, 6); n1 = rng.integers(1, 5); n2 = rng.integers(1, 5); E = rng.uniform(-3, 3)
    V = rng.uniform(-2, 2, (n1 + n2, W)); H = ham(V); n = n1 + n2
    G = np.linalg.inv(H - E * np.eye(n * W)); G1 = np.linalg.inv(ham(V[:n1]) - E * np.eye(n1 * W)); G2 = np.linalg.inv(ham(V[n1:]) - E * np.eye(n2 * W))
    lhs = blk(G, W, 0, n - 1)
    rhs = -blk(G1, W, 0, n1 - 1) @ (np.eye(W) + blk(G, W, n1, n1) @ blk(G1, W, n1 - 1, n1 - 1)) @ blk(G2, W, 0, n2 - 1)
    err[0] = max(err[0], np.linalg.norm(lhs - rhs) / (1 + np.linalg.norm(lhs)))
    A = np.eye(2 * W)
    for j in range(n):
        T = np.block([[E * np.eye(W) - np.diag(V[j]) - cyc(W), -np.eye(W)], [np.eye(W), np.zeros((W, W))]]); A = T @ A
    a = A[:W, :W]
    err[1] = max(err[1], np.linalg.norm(a @ lhs + np.eye(W)) )
    s = np.linalg.svd(A, compute_uv=False)
    assert s[W - 1] >= 1 / np.linalg.norm(lhs, 2) * (1 - 1e-6)
    # (9.2)
    if n >= 2:
        P = np.zeros(n * W); P[:W] = 1; P[-W:] = 1
        Gh = np.linalg.inv(H - E * np.eye(n * W) - 1j * np.diag(P))
        K00, K01, K11, Kh01 = blk(G, W, 0, 0), blk(G, W, 0, n - 1), blk(G, W, n - 1, n - 1), blk(Gh, W, 0, n - 1)
        I = np.eye(W)
        r = (I - 1j * K00 + K01 @ np.linalg.inv(I - 1j * K11) @ K01.T) @ Kh01 @ (I - 1j * K11)
        err[2] = max(err[2], np.linalg.norm(K01 - r) / (1 + np.linalg.norm(K01)))
        assert np.linalg.norm(K01, 2) <= (1 + np.linalg.norm(K00, 2) + np.linalg.norm(K01, 2) ** 2) * (1 + np.linalg.norm(K11, 2)) * np.linalg.norm(Kh01, 2) * (1 + 1e-9)
print('(9.4), a^{-1}=-G(1,n), (9.2): max errors', err)

# Lemma 9.2: P(|G(x,y)|>t) <= 8 D0/t ; narrow density uniform on [-d,d] (D0 = 1/(2d)), at a resonant energy, worst pairs
W, n = 3, 3
for d in (0.05, 0.5, 3.0):
    D0 = 1 / (2 * d); M = 40000
    H0 = ham(np.zeros((n, W)))
    lam = np.linalg.eigvalsh(H0); E = lam[len(lam) // 2]
    V = rng.uniform(-d, d, (M, n * W))
    Hs = H0[None] + np.einsum('ij,jk->ijk', V, np.eye(n * W)) - E * np.eye(n * W)
    G = np.abs(np.linalg.inv(Hs))
    worst = 0
    for t in np.geomspace(2 * D0, 2000 * D0, 12):
        p = (G > t).mean(0).max(); worst = max(worst, p * t / (8 * D0))
    print('Lemma 9.2: d=%.2f  max over x,y,t of P*t/(8D0) = %.3f (must be <=1)' % (d, worst))

# Theorem 10.1
def gammaW(W, sampler, E, nsteps, rng):
    Q = np.linalg.qr(rng.normal(size=(2 * W, W)))[0]; J = cyc(W); acc = np.zeros(W)
    for j in range(nsteps):
        v = sampler(W)
        top = (E - v)[:, None] * Q[:W] - J @ Q[:W] - Q[W:]
        Q = np.vstack([top, Q[:W]])
        if j % 2 == 1 or True:
            Q, R = np.linalg.qr(Q); acc += np.log(np.abs(np.diag(R)))
    return acc / nsteps
print('Theorem 10.1, E=0')
for name, lo, hi, twosided in (('uniform [4,5]', 4, 5, False), ('uniform [4,4.1]', 4, 4.1, False), ('uniform [4,4.01]', 4, 4.01, False), ('uniform +-[4,4.1]', 4, 4.1, True), ('uniform [4,8]', 4, 8, False)):
    zeta = 4 * np.log(hi / lo) / (hi - lo)
    def samp(W):
        v = rng.uniform(lo, hi, W)
        return v * rng.choice([-1, 1], W) if twosided else v
    res = [gammaW(W, samp, 0.0, 20000, rng)[-1] for W in (3, 4, 6, 8)]
    print('  %-18s log(1/zeta) = %.5f   gamma_W, W=3,4,6,8: %s' % (name, np.log(1 / zeta), np.round(res, 5)))
