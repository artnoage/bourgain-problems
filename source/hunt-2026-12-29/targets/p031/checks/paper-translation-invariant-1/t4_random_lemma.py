"""Lemma 2.2 with random projections in real l_infty^N, inside the range m <= N/(6 mu^2).
V : l_infty^m -> l_infty^N is an isometric embedding (an identity block and rows of l_1-norm <= 1),
U a random left inverse, P = V U.  The asserts in cancel() check: at most m+1 fractional coordinates of the
extreme point, at least m ones, ||P f|| <= ||f||/2 on l_infty^sigma, pq = qp = 0, p^2 = p, q^2 = q."""
import numpy as np
import t1_induction_cyclic as t1
rng = np.random.default_rng(7)
worst = {}
cnt = 0
for trial in range(400):
    N = int(rng.integers(40, 260))
    m = int(rng.integers(1, max(2, N // 12)))
    V = rng.normal(size=(N, m)) * (rng.random((N, m)) < rng.choice([0.1, 0.5, 1.0]))
    V /= np.maximum(1, np.abs(V).sum(axis=1))[:, None]
    pos = rng.choice(N, m, replace=False)
    V[pos] = np.eye(m) * rng.choice([-1, 1], m)[:, None]
    E = np.zeros((m, N)); E[np.arange(m), pos] = np.diag(V[pos])
    W = rng.normal(size=(m, N)) * (rng.random((m, N)) < rng.choice([0.02, 0.2, 1.0]))
    W *= rng.uniform(0, 1.5) / max(1e-9, np.abs(W).sum(axis=1).max())
    U = E + W @ (np.eye(N) - V @ E)
    P = V @ U
    mu = max(t1.opnorm(P), t1.opnorm(U @ P) * t1.opnorm(V))
    if m > N / (6 * mu ** 2):
        continue
    log = []
    VV, UU = t1.cancel(P, V, U, log)
    assert np.abs(UU @ VV - np.eye(N - m)).max() < 1e-7 and np.abs(P @ VV).max() < 1e-7
    e = log[0]; cnt += 1
    b = int(np.floor(mu * 2) / 2 * 10)
    worst.setdefault(b, [0, 0, 0, 0])
    w = worst[b]
    w[0] += 1; w[1] = max(w[1], e['dist']); w[2] = max(w[2], e['frac'] - (m + 1)); w[3] = max(w[3], m - e['ones'])
print('instances in the range of the lemma:', cnt)
for b in sorted(worst):
    w = worst[b]
    print(f'mu in [{b/10:.1f},{b/10+0.5:.1f}): {w[0]:4d} instances, max distortion bound {w[1]:8.2f}, '
          f'max(frac-(m+1)) = {w[2]}, max(m-ones) = {w[3]}')
