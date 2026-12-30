"""Monte Carlo test of the closing chain of Section 6.6: all candidate blocks active, uniform laws at the outer neighbours,
truncated Cauchy laws q_d on the blocks, random order of closing.  E_k = mean energy with k open blocks.
Data: a deterministic function that is constant on the blocks (0 in the slice 0, 1 in the slices +-N), which is allowed in Lemmas 20, 21.
Compared with the inequality E_{k-1} <= (1 + 1/(2k)) E_k and with the exact Cauchy law (E_{k-1} <= E_k)."""
import sys
import numpy as np
d = float(sys.argv[1])           # np.inf = exact Cauchy law
E = float(sys.argv[2])
seed = int(sys.argv[3])
W, N, nsamp = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
law = sys.argv[7] if len(sys.argv) > 7 else 'gauss'
rng = np.random.default_rng(seed)
L = 2 * N + 1
idx = lambda j, i: (j + N) * W + (i % W)
A = np.zeros((L * W, L * W))
for j in range(-N, N + 1):
    for i in range(W):
        A[idx(j, i), idx(j, i + 1)] = A[idx(j, i + 1), idx(j, i)] = 1
        if j < N:
            A[idx(j, i), idx(j + 1, i)] = A[idx(j + 1, i), idx(j, i)] = 1
blocks = []
for J in range(-N, N + 1):
    if 5 * J - 1 >= -N + 1 and 5 * J + 2 <= N - 1 and not (5 * J - 1 <= 0 <= 5 * J + 2):
        for I in range(W // 5):
            blocks.append([(5 * J + a, 5 * I + b) for a in (0, 1) for b in (0, 1)])
U = [[idx(*q) for q in B] for B in blocks]
Uplus = []
for B, u in zip(blocks, U):
    s = set()
    for (j, i) in B:
        s |= {idx(j + 1, i), idx(j - 1, i), idx(j, i + 1), idx(j, i - 1)}
    Uplus.append(sorted(s - set(u)))
phi = np.array([abs(j) / N for j in range(-N, N + 1) for _ in range(W)])
for u in U:
    phi[u] = phi[u].mean()
hard = [idx(j, i) for j in (-N, 0, N) for i in range(W)]
n = len(blocks)


def smooth_chi(x):
    x = abs(x)
    f = lambda y: np.where(y > 0, np.exp(-1 / np.maximum(y, 1e-300)), 0)
    return f(2 - x) / (f(2 - x) + f(x - 1))


def sample_q(size):
    if np.isinf(d):
        return rng.standard_cauchy(size)
    out = []
    while len(out) < size:
        t = rng.standard_cauchy()
        if rng.random() < smooth_chi(t / d):
            out.append(t)
    return np.array(out)


def energy(v, ports):
    D = (A + np.diag(v) - E * np.eye(L * W)).astype(complex)
    D[ports, ports] -= 1j
    rhs = np.zeros((L * W, len(ports)), complex)
    rhs[ports, range(len(ports))] = 1
    G = np.linalg.solve(D, rhs)[ports]
    S = np.eye(len(ports)) + 2j * G
    f = phi[ports]
    return 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None]) ** 2)


Q = np.zeros((nsamp, n + 1))
for m in range(nsamp):
    if law == 'gauss':
        V = rng.normal(size=L * W)
    else:
        V = 0.5 * rng.normal(size=L * W)
    for u, up in zip(U, Uplus):
        V[u] = sample_q(4)
        V[up] = rng.uniform(-1, 1, len(up))
    order = rng.permutation(n)
    openb = list(range(n))
    v = V.copy()
    for u in U:
        v[u] = 0
    Q[m, n] = energy(v, hard + sum((U[b] for b in openb), []))
    for q, b in enumerate(order):
        openb.remove(b)
        v[U[b]] = V[U[b]]
        Q[m, n - 1 - q] = energy(v, hard + sum((U[c] for c in openb), []))
mean, err = Q.mean(0), Q.std(0) / nsamp ** .5
print(f'd={d} E={E} W={W} N={N} blocks={n} samples={nsamp} law={law}')
print(' k :', ' '.join(f'{k:8d}' for k in range(n, -1, -1)))
print('E_k:', ' '.join(f'{mean[k]:8.4f}' for k in range(n, -1, -1)))
print('err:', ' '.join(f'{err[k]:8.4f}' for k in range(n, -1, -1)))
rat = [(mean[k - 1] - mean[k]) / mean[k] * 2 * k for k in range(n, 0, -1)]
se = [np.std(Q[:, k - 1] - Q[:, k]) / nsamp ** .5 / mean[k] * 2 * k for k in range(n, 0, -1)]
print('2k(E_{k-1}/E_k - 1) (allowed: <= 1):', ' '.join(f'{r:.3f}+-{s:.3f}' for r, s in zip(rat, se)))
