"""S=R^2x0, C=unit circle of 0xR^2 (linked with S), x in C fixed, T_xS'=span(T_xC, cos(a)e1+sin(a)x).
Area of {y in S: d(R_{x-y}(T_yS)^perp, T_xS') <= eps} for eps -> 0: ~eps^2 means isolated y, ~eps means a curve."""
import numpy as np

n = 4001
g = np.linspace(-4, 4, n)
Y1, Y2 = np.meshgrid(g, g, indexing="ij")
th = 0.7
x = np.array([0, 0, np.cos(th), np.sin(th)])
tC = np.array([0, 0, -np.sin(th), np.cos(th)])
D = np.stack([-Y1, -Y2, np.full_like(Y1, x[2]), np.full_like(Y1, x[3])], -1)
q = (D ** 2).sum(-1)
for a in (0.0, 0.4, 1.0):
    m = np.cos(a) * np.eye(4)[0] + np.sin(a) * x
    # R_{x-y} maps (TS)^perp to T iff R_{x-y}T=(TS)^perp, i.e. the first two coordinates of R t vanish for t in T
    P = []
    for t in (tC, m):
        Rt = t - 2 * (D @ t)[..., None] * D / q[..., None]
        P.append(Rt[..., :2])
    M = np.stack(P, -1)
    s = np.linalg.norm(M, 2, axis=(-2, -1))
    area = [float((s <= e).mean() * 64) for e in (0.08, 0.04, 0.02, 0.01)]
    i = np.unravel_index(s.argmin(), s.shape)
    print("a =", a, "areas", [f"{v:.2e}" for v in area], "ratios", [f"{area[k]/area[k+1]:.2f}" for k in range(3)],
          "min at y =", (round(g[i[0]], 3), round(g[i[1]], 3)), "value", f"{s.min():.1e}")
