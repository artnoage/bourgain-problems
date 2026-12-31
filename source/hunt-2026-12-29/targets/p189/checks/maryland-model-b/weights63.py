"""(6.3): ||w Phi w^{-1}|| and ||w Phi^T w^{-1}|| <= 1 + C2/R, uniformly in q >= 1, for w(x) = (|x|+qR)^{q/2}.

Maryland operator, D = 1, on a finite box (Phi = orthogonal matrix of the box, modes numbered by the largest entry).
C1, g1 are measured, C2 as in Section 4.1. Numerics, not a proof.
Also (W2), (W3) for the weights of 6.1 with an arbitrary 1-Lipschitz d >= 0 (random), uniformly in q and n0.
"""
import numpy as np

g, eps, om, th, N = 2.0, 0.25, (np.sqrt(5) - 1) / 2, 0.1234567, 200
x = np.arange(-N, N + 1)
H = np.diag(g * np.tan(np.pi * (th + x * om))) + eps * (np.eye(2 * N + 1, k=1) + np.eye(2 * N + 1, k=-1))
E, F = np.linalg.eigh(H)
Phi = np.zeros_like(F)
for j in range(2 * N + 1):
    Phi[np.argmax(np.abs(F[:, j])), :] = F[:, j]          # Phi[y, x] = phi_y(x)
assert np.linalg.norm(Phi @ Phi.T - np.eye(2 * N + 1)) < 1e-10
dist = np.abs(x[:, None] - x[None, :])
ok = np.abs(Phi) > 1e-13
g1 = 0.9 * np.min(-np.log(np.abs(Phi[ok & (dist > 0)])) / dist[ok & (dist > 0)])
C1 = max(1.0, np.max(np.abs(Phi[ok]) * np.exp(g1 * dist[ok])))
z = np.arange(-2000, 2001)
C2 = C1 * np.sum((1 + np.abs(z)) * np.exp(-g1 * np.abs(z) / 2))
print(f"g1={g1:.3f} C1={C1:.3f} C2={C2:.2f} 4/g1={4/g1:.2f}")
for R in [int(np.ceil(4 / g1)), 20, 50, 200]:
    worst = 0
    for q in [1, 1.5, 2, 3.7, 10, 50, 200, 1000]:
        lw = q / 2 * np.log(np.abs(x) + q * R)
        A = np.exp(lw[:, None] - lw[None, :])
        worst = max(worst, np.linalg.norm(Phi * A, 2), np.linalg.norm(Phi.T * A, 2))
    print(f"R={R:4d}: sup over q of the two norms = {worst:.6f};  1+C2/(2R) = {1+C2/(2*R):.4f}; 1+C2/R = {1+C2/R:.4f};  ok={worst <= 1 + C2/(2*R)}")

rng = np.random.default_rng(1)
bad = 0
for trial in range(200):
    d = np.maximum(0, np.cumsum(rng.integers(-1, 2, size=400)))
    R = int(rng.integers(int(np.ceil(4 / g1)), 60)); q = float(rng.choice([1, 1.3, 2, 5, 40, 500])); n0 = int(rng.integers(1, 80))
    dd = np.minimum(d, n0); i = np.arange(400); D = np.abs(i[:, None] - i[None, :])
    lr = (q - 1) * np.log(dd + q * R)                      # log(rho/q)
    # |W(y)-W(x)|/rho(x) with W = (dd+qR)^q
    b = dd + q * R
    ratio = np.abs(np.expm1(q * (np.log(b)[None, :] - np.log(b)[:, None]))) * b[:, None] / q
    c1 = np.all(ratio <= D * np.exp(D / R) * (1 + 1e-9) + 1e-9)
    c2 = np.all(lr[None, :] - lr[:, None] <= D / R + 1e-9)
    near = D <= R
    c3 = np.all(ratio[near] <= 3 * D[near] + 1e-9) and np.all((lr[None, :] - lr[:, None])[near] <= np.log(3))
    bad += not (c1 and c2 and c3)
print("weights of 6.1, (W2) with e^{|x-y|/R} and (W3): violations in 200 random trials:", bad)
