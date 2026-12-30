"""Numerical sanity checks (not part of the proof) of the operator lemmas.

(a) Lemma 1 (two steps) on random unitaries.
(b) Lemma 5 (one scale): smallest value of (|f-rho(e^{dX})f| + |f-rho(e^{dY})f|)/|f| for spectrum in [N,4N], d = c3/N.
(c) Lemma 8 (localisation) on examples.
(d) Contraction of P^j e_n in the adapted coordinates for energies at the centre, in the bulk and at the edges.
"""
import numpy as np
rng = np.random.default_rng(1)

# ---------------------------------------------------------------- (a)
def haar(n):
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))

worst = 1e9
for trial in range(3000):
    n = rng.integers(2, 6)
    a, b = haar(n), haar(n)
    if trial % 2:                                  # nearly commuting / nearly equal pairs
        h = rng.normal(size=(n, n)); h = h + h.T
        w, V = np.linalg.eigh(h)
        b = a @ (V * np.exp(1j * w * 10 ** rng.uniform(-3, 0))) @ V.T
    T = (a + b) / 2
    f = rng.normal(size=n) + 1j * rng.normal(size=n); f /= np.linalg.norm(f)
    h = a @ f
    D = np.linalg.norm(h - b @ a.conj().T @ h) + np.linalg.norm(h - a.conj().T @ b @ h)
    lhs = 1 - np.linalg.norm(T @ T @ f) ** 2
    worst = min(worst, lhs / (D ** 2 / 36))
print("(a) min of (1-|T^2 f|^2)/(D^2/36) =", worst, "(must be >= 1)")

# ---------------------------------------------------------------- representation on a grid
def rho(g, F, th):
    """rho_g F for a trigonometric polynomial F given as dict n->coef, evaluated on the grid th."""
    gi = np.array([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])
    x, y = np.cos(th), np.sin(th)
    X, Y = gi[0, 0] * x + gi[0, 1] * y, gi[1, 0] * x + gi[1, 1] * y
    r = np.hypot(X, Y); t = np.arctan2(Y, X)
    return r, t

# ---------------------------------------------------------------- (b)
def one_scale(N, c3=1 / 70):
    d = c3 / N
    freqs = [n for n in range(-4 * N, 4 * N + 1) if N <= abs(n) <= 4 * N]
    M = 64 * N
    th = 2 * np.pi * np.arange(M) / M
    B = np.exp(1j * np.outer(th, freqs))
    Gram = 0
    rows = []
    for g in (np.array([[1, d], [0, 1]]), np.array([[1, 0], [d, 1]])):
        r, t = rho(g, None, th)
        rows.append((B - np.exp(1j * np.outer(t, freqs)) / r[:, None]) / np.sqrt(M))
    A = np.vstack(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    return sv[-1]                                   # min sqrt(|.|^2+|.|^2) <= min of the sum

for N in (2, 4, 8, 16, 32, 64):
    print(f"(b) N={N:3d}  min (l2-combination) = {one_scale(N):.5f}   vs 1/280 = {1/280:.5f}")

# ---------------------------------------------------------------- (c)
def loc(B, n, K=4):
    q = np.array([[B, 0], [0, 1 / B]])
    M = int(64 * B * B * n)
    th = 2 * np.pi * np.arange(M) / M
    X, Y = q[0, 0] * np.cos(th), q[1, 1] * np.sin(th)
    F = np.exp(1j * n * np.arctan2(Y, X))
    c = np.fft.fft(F) / M
    k = np.fft.fftfreq(M, 1 / M)
    low = lambda L: np.sqrt((abs(c[abs(k) <= L]) ** 2).sum())
    high = lambda L: np.sqrt((abs(c[abs(k) > L]) ** 2).sum())
    out = []
    for L in (n // 32, n // 16, n // 8, n // 4):
        out.append((L, low(L), min(1, B * (B * B * (L + 2 * K + 1) / n) ** K)))
    for L in (2 * n, 4 * n, 8 * n, 16 * n):
        out.append((L, high(L), min(1, B * (B * B * (n + 2 * K + 1) / L) ** K)))
    return out

for B in (1.2, 2.0):
    for (L, val, bound) in loc(B, 256):
        assert val <= bound + 1e-9
print("(c) localisation bounds hold on the examples")

# ---------------------------------------------------------------- (d)
def adapted(E, lam):
    c = E / 2
    kappa = max(np.sqrt(abs(1 - c * c)), lam ** (2 / 3))
    return [np.array([[c - v, (c * c - 1 - v * c) / kappa], [kappa, c]]) for v in (lam, -lam)]

def contraction(E, lam, n, J, M=1 << 14):
    G = adapted(E, lam)
    th = 2 * np.pi * np.arange(M) / M
    F = np.exp(1j * n * th)
    from scipy.interpolate import CubicSpline
    out = []
    for j in range(J + 1):
        out.append(np.sqrt((abs(F) ** 2).mean()))
        cs = CubicSpline(np.append(th, 2 * np.pi), np.append(F, F[0]), bc_type='periodic')
        new = 0
        for g in G:
            t = np.arctan2(g[1, 0] * np.cos(th) + g[1, 1] * np.sin(th), g[0, 0] * np.cos(th) + g[0, 1] * np.sin(th))
            new = new + cs(np.mod(t, 2 * np.pi)) / 2
        F = new
    return out

for lam in (0.05, 0.02):
    for name, E in (("0", 0.0), ("1", 1.0), ("2-l43", 2 - lam ** (4 / 3)), ("2", 2.0), ("2+lam/2", 2 + lam / 2), ("2+lam", 2 + lam)):
        J = int(1 / lam ** (1 / 3)) * 4
        for n in (32, 128):
            o = contraction(E, lam, n, J)
            print(f"(d) lam={lam} E={name:8s} n={n:4d}: |P^j e_n|_2 at j=0,{J//4},{J//2},{J}: "
                  + ", ".join(f"{o[i]:.3f}" for i in (0, J // 4, J // 2, J)))
