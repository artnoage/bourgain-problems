"""Sanity checks (no proof uses them).
(1) For a coupling pi with common marginal mu and e = 1 - sum_a max_{a'} pi(a,a') one has
    r^2 >= 1 - e/(mu(A)(1-mu(A))) for every A.  (Not used in the final version of the report.)
(2) Remark R1: two levels of uniform random increments: a frequency lambda with |lambda w_1 U_{1,j}|_T small and
    |lambda w_2 U_{2,j} + m j/M_2|_T small exists, and then |int e(lambda beta + m y) dy| is close to 1."""
import numpy as np

rng = np.random.default_rng(5)


def maxcorr(P):
    mu = P.sum(1)
    d = np.sqrt(mu)
    Q = P / np.outer(d, d) - np.outer(d, d)
    return np.linalg.svd(Q, compute_uv=False)[0]


worst = 1e9
count = 0
for _ in range(20000):
    n = rng.integers(2, 7)
    mu = rng.dirichlet(np.ones(n) * rng.choice([0.2, 1, 5]))
    if mu.min() < 1e-6:
        continue
    P = np.diag(mu)
    K = np.outer(mu, mu)
    t = rng.choice([0.0, 1e-4, 1e-3, 1e-2, 0.1, 0.5]) * rng.random()
    P = (1 - t) * P + t * K
    # random mass exchanges which keep both marginals
    for _ in range(rng.integers(0, 6)):
        i, j = rng.integers(0, n, 2)
        a, b = rng.integers(0, n, 2)
        h = min(P[i, a], P[j, b]) * rng.random() * rng.choice([0.01, 0.1, 1])
        P[i, a] -= h
        P[j, b] -= h
        P[i, b] += h
        P[j, a] += h
    assert np.allclose(P.sum(0), mu) and np.allclose(P.sum(1), mu)
    e = 1 - P.max(1).sum()
    r = maxcorr(P)
    for mask in range(1, 2 ** n - 1):
        m = sum(mu[i] for i in range(n) if mask >> i & 1)
        worst = min(worst, r * r - (1 - e / (m * (1 - m))))
        count += 1
print('(1) min of r^2 - (1 - e/(m(1-m))) over', count, 'cases:', worst, '(must be >= 0 up to rounding)')

M1, M2, m = 2, 6, 1
U1 = rng.random(M1)
U2 = rng.random(M2)
w1, w2 = 0.05, 0.002
tau = 0.1
best = None
for _ in range(60):
    lam = rng.random(2_000_000) * 5e6
    dist = np.zeros(lam.size)
    for u in U1:
        x = lam * w1 * u
        dist = np.maximum(dist, np.abs(x - np.round(x)))
    for j, u in enumerate(U2):
        x = lam * w2 * u + m * j / M2
        dist = np.maximum(dist, np.abs(x - np.round(x)))
    i = dist.argmin()
    if best is None or dist[i] < best[0]:
        best = (dist[i], lam[i])
tau, lam = best
y = (np.arange(600000) + 0.5) / 600000
beta = w1 * U1[(y * M1).astype(int)] + w2 * U2[(y * M2).astype(int)]
I = np.exp(2j * np.pi * (lam * beta + m * y)).mean()
print('(2) R1: largest distance %.4f, lambda = %.3f, |int e(lambda beta + m y)| = %.4f; lower bound cos(2 pi (2 tau + m/M2)) is used only for small arguments' % (tau, lam, abs(I)))
