"""Numerical torus of a truncated toy system with 5 modes (double precision, FFT on a 16^5 grid).
Same Hamiltonian as in toy_first_order.py, normalised actions I_j = j^{-M} exp(-2 r a (j-1)).
Fixed point iteration for the Fourier coefficients, the actions (iii) are prescribed exactly.
Printed: low(j), high(j) relative to I_j^{1/2}; residual of the equation; action error.
"""
import itertools
import numpy as np

N, G = 5, 16
a, r, M, c0, mu = 0.5, 2.0, 4.0, 0.05, 2e-6
rng = np.random.default_rng(3)
j = np.arange(1, N + 1)
kt = c0 * np.exp(-a * j) / (2 * j)
lam = j + kt * rng.uniform(-1, 1, N)
I = j ** (-M) * np.exp(-2 * r * a * (j - 1))
freq = np.fft.fftfreq(G, 1.0 / G).round().astype(int)
K = np.meshgrid(*[freq] * N, indexing="ij")
trip2 = [(x, y, c, x + y - c) for x in j for y in j for c in j if 1 <= x + y - c <= N]
trip3 = [(x, y, c, x + y + c) for x in j for y in j for c in j if x + y + c <= N]


def grad(Q):
    """dP/dqbar_j on the grid; Q: list of arrays"""
    out = [np.zeros_like(Q[0]) for _ in range(N)]
    Qb = [np.conj(q) for q in Q]
    for x, y, c, d in trip2:
        out[d - 1] += 2 * mu / np.sqrt(x * y * c * d) * Q[x - 1] * Q[y - 1] * Qb[c - 1]
    for x, y, c, d in trip3:
        f = mu / np.sqrt(x * y * c * d)
        out[d - 1] += f * Q[x - 1] * Q[y - 1] * Q[c - 1]
        out[x - 1] += 3 * f * Q[d - 1] * Qb[y - 1] * Qb[c - 1]
    return out


idx = []
for i in range(N):
    t = [0] * N
    t[i] = -1
    idx.append(tuple(t))
q = [np.zeros((G,) * N, complex) for _ in range(N)]
for i in range(N):
    q[i][idx[i]] = np.sqrt(I[i])
om = lam.copy()
mask = sum(abs(k) for k in K) <= 7
for it in range(60):
    Q = [np.fft.ifftn(x) * G ** N for x in q]
    F = [np.fft.fftn(x) / G ** N for x in grad(Q)]
    om_new = np.array([lam[i] + (F[i][idx[i]] / q[i][idx[i]]).real for i in range(N)])
    div0 = sum(om_new[i] * K[i] for i in range(N))
    qn = []
    for i in range(N):
        d = div0 + lam[i]
        d[idx[i]] = 1.0
        x = np.where(mask, -F[i] / np.where(np.abs(d) < 1e-14, 1, d), 0)
        x[idx[i]] = 0
        qn.append(x)
    for i in range(N):  # exact actions: I_i = - sum_{k,l} l_i |q_{k,l}|^2
        rest = -sum((K[i] * np.abs(x) ** 2).sum() for x in qn)
        for_i = I[i] - rest
        qn[i][idx[i]] = np.sqrt(for_i) if for_i > 0 else np.nan
    # the other coefficients at -e_k do not contribute to action i (l_i = 0), so this is exact
    err = max(np.abs(qn[i] - q[i]).max() / np.sqrt(I[i]) for i in range(N)) + np.abs(om_new - om).max()
    q, om = qn, om_new
    if err < 1e-15:
        break
print("iterations", it + 1, "last change", err)
Q = [np.fft.ifftn(x) * G ** N for x in q]
F = [np.fft.fftn(x) / G ** N for x in grad(Q)]
div0 = sum(om[i] * K[i] for i in range(N))
for i in range(N):
    res = np.abs((div0 + lam[i]) * q[i] + F[i])
    act = -sum((K[i] * np.abs(x) ** 2).sum() for x in q)
    A = np.abs(q[i]) / np.sqrt(I[i])
    dev = abs(q[i][idx[i]] / np.sqrt(I[i]) - 1)
    A[idx[i]] = 0
    lowmask = np.ones((G,) * N, bool)
    for k in range(i, N):
        lowmask &= (K[k] == 0)
    print(f"j={i+1}: I_j^(1/2)={np.sqrt(I[i]):.3e}  low={A[lowmask].sum():.4e}  high={A[~lowmask].sum() + dev:.4e}"
          f"  residual/I^(1/2)={res.max()/np.sqrt(I[i]):.1e}  action error={abs(act/I[i]-1):.1e}")
    top = np.argsort(A.ravel())[::-1][:3]
    print("      largest coefficients:", [(tuple(int(K[k].ravel()[t]) for k in range(N)), float(f"{A.ravel()[t]:.3e}")) for t in top])
