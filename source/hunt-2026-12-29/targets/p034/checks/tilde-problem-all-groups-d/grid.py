# Test set Lambda_n = {e_i + f_j : i, j <= n} in the dual of the Cantor group (|Lambda_n| = n^2, q <= 2n).
# p(s,t) = n^{-3/2} sum H_ij s_i t_j has sup norm <= 1.
# nu: s uniform on {-1,1}^n; given s the t_j are independent with E(t_j | s) = rho*sgn((H s)_j).
# nu^(A,B) = rho^|B| * E[ chi_A(s) prod_{j in B} sgn((H s)_j) ].
# The script computes  int p dnu  and  max over (A,B) != (0,0) of |nu^(A,B)|  exactly (up to rounding).
import numpy as np, sys
from scipy.linalg import hadamard

def wht(a):
    a = a.copy()
    h = 1
    n = a.shape[-1]
    while h < n:
        a = a.reshape(a.shape[0], -1, 2, h) if a.ndim == 2 else a
        x = a[:, :, 0, :] + a[:, :, 1, :]
        y = a[:, :, 0, :] - a[:, :, 1, :]
        a = np.stack([x, y], axis=2).reshape(a.shape[0], n)
        h *= 2
    return a

def run(n, rho):
    H = hadamard(n)
    N = 2 ** n
    idx = np.arange(N)
    s = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)
    Y = s @ H
    sg = np.sign(Y).astype(np.float32)
    val = rho * np.abs(Y).sum() / N / n ** 1.5
    best = {}
    for start in range(1, N, 64):
        Bs = np.arange(start, min(N, start + 64))
        bits = ((Bs[:, None] >> np.arange(n)) & 1).astype(bool)
        F = np.ones((len(Bs), N), dtype=np.float32)
        for j in range(n):
            F[bits[:, j]] *= sg[:, j]
        W = np.abs(wht(F)).max(axis=1) / N
        for b, w in zip(bits.sum(axis=1), W):
            best[int(b)] = max(best.get(int(b), 0.0), float(w))
    m = max(rho ** b * w for b, w in best.items())
    print(f"n={n} rho={rho}: int p dnu={val:.4f} (>= rho/sqrt2={rho/2**.5:.4f}), max|nu^|={m:.4f}")
    print("   max_A |E chi_A prod sgn| by |B|:", {b: round(w, 3) for b, w in sorted(best.items())})

for n in (2, 4, 8, 16):
    run(n, 0.5)
