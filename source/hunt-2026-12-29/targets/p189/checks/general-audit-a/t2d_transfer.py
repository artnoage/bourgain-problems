r"""Section 3.2 in the L2-isometric coordinate x = tan(theta); kernel integrated exactly over cells (second antiderivative of rho).
(1) identity E Q(c,y) = int Xi(E) dE against Monte Carlo; (2) norm of K_E U K_E for uniform densities."""
import math
import numpy as np
rng = np.random.default_rng(8)

def R2(s, half):
    return np.where(s <= -half, 0.0, np.where(s >= half, s, (s + half) ** 2 / (4 * half)))

def R1(s, half):
    return np.clip((s + half) / (2 * half), 0, 1)

def build(NT, E, half):
    k = np.arange(NT); dth = math.pi / NT
    th = (k + 0.5) * dth - math.pi / 2
    x = np.tan(th); cs = np.cos(th)
    ed = np.tan(np.clip(np.arange(NT + 1) * dth - math.pi / 2, -math.pi / 2 + dth / 20, math.pi / 2 - dth / 20))
    a, b = ed[:-1], ed[1:]
    A = E - a[:, None] - a[None, :]; Bm = E - b[:, None] - a[None, :]
    C = E - a[:, None] - b[None, :]; Dm = E - b[:, None] - b[None, :]
    I = R2(A, half) - R2(Bm, half) - R2(C, half) + R2(Dm, half)          # int int rho(E-x-w) dx dw over the cells
    K = I * cs[:, None] * cs[None, :] / dth                               # weight 1/sqrt(1+x^2) = cos(theta)
    perm = (3 * NT // 2 - k - 1) % NT
    phiE = (R1(E - a, half) - R1(E - b, half)) * cs / dth                 # cell average of rho(E-x)/cos(theta): (1/dth) int rho(E-x) cos dx
    return K, perm, x, dth, phiE

def EQ_transfer(n, c, y, half=1.0, NT=1200, NE=121):
    tot = []
    Es = np.linspace(-half - 2, half + 2, NE)
    for E in Es:
        K, perm, x, dth, phiE = build(NT, E, half)
        T1 = lambda F: K @ F[perm]
        T0 = lambda F: K @ (F[perm] / np.abs(x))
        f = phiE.copy()
        for _ in range(n - y): f = T0(f)
        for _ in range(y - c - 1): f = T1(f)
        h = phiE.copy()
        for _ in range(c - 1): h = T0(h)
        tot.append(np.sum(h[perm] * f) * dth)
    return np.trapezoid(tot, Es)

def EQ_mc(n, c, y, S=400000):
    V = rng.uniform(-1, 1, (S, n)); H = np.zeros((S, n, n))
    H[:, np.arange(n), np.arange(n)] = V
    H[:, np.arange(n - 1), np.arange(1, n)] = 1; H[:, np.arange(1, n), np.arange(n - 1)] = 1
    w, U = np.linalg.eigh(H)
    q = np.sum(np.abs(U[:, c - 1, :] * U[:, y - 1, :]), axis=1)
    return float(round(q.mean(), 5)), float(round(q.std() / math.sqrt(S), 5))

for (n, c, y) in [(2, 1, 2), (3, 1, 3), (4, 2, 4), (5, 2, 4), (5, 1, 5)]:
    print(f"n={n}, c={c}, y={y}: MC =", EQ_mc(n, c, y), " transfer =", round(float(EQ_transfer(n, c, y, NT=1200, NE=121)), 5), flush=True)
for half in (0.1, 0.3, 1.0, 3.0, 10.0):
    for E in (0.0, 1.3):
        K, perm, x, dth, phiE = build(2000, E, half)
        M = K @ K[perm, :]
        print(f"rho uniform on [-{half},{half}], E={E}: |K|={np.linalg.norm(K,2):.4f}  |K U K| = {np.linalg.norm(M,2):.5f}", flush=True)
