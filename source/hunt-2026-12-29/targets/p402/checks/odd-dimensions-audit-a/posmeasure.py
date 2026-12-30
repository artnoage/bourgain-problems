# Case "Lambda of positive measure in S" of Theorem G, p = 1: a fat Cantor set K (positive length, no interior) in S^1.
# Claim (coherent states at two density points): N_1(h; chi, r, Lambda) >= c for all small h, hence beta_1^*(Lambda) = 0
# and beta_d^*(Lambda) = (d-1)/2.  We measure || 1_K B_chi(h) 1_K || itself (smaller than any N_1(h; chi, r, K)).
import numpy as np
from thmG_circle import chi

def fat_cantor(level):
    # remove the middle open interval of relative length 3^{-j-1} at step j: positive length, nowhere dense
    I = [(0.0, 1.0)]
    for j in range(1, level + 1):
        J = []
        for a, b in I:
            m, w = (a + b) / 2, (b - a) * 3.0 ** (-j - 1) / 2
            J += [(a, m - w), (m + w, b)]
        I = J
    return np.array(I)

I = fat_cantor(12)
print("length of K (one of the two copies):", round(float((I[:, 1] - I[:, 0]).sum()), 4), "; longest interval left:", float((I[:, 1] - I[:, 0]).max()))

def in_K(t):
    k = np.clip(np.searchsorted(I[:, 0], t, side="right") - 1, 0, len(I) - 1)
    return (t >= I[k, 0]) & (t <= I[k, 1])

for h in (1/50, 1/100, 1/200, 1/400, 1/800):
    M = int(2 * np.pi * 6 / h); th = 2 * np.pi * (np.arange(M) + 0.5) / M; d = 2 * np.pi / M
    keep = in_K(th + 0.5) | in_K(th - np.pi + 0.5) | in_K(th - 2 * np.pi + 0.5)     # K on two opposite arcs of length 1
    x = th[keep]
    D2 = 2 - 2 * np.cos(x[:, None] - x[None, :])
    B = (2 * np.pi * h) ** -0.5 * np.exp(1j / h * np.log(np.maximum(D2, 1e-300))) * chi(D2) * d
    v = np.random.default_rng(0).normal(size=len(x)) + 0j
    for _ in range(150):
        v = B.conj().T @ (B @ v); s = np.linalg.norm(v); v /= s
    print(f"h=1/{round(1/h)}: ||1_K B 1_K|| = {np.sqrt(s):.4f}   (whole circle: 1.4142)", flush=True)
