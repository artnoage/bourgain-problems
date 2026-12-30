r"""Section 3.2 in the L2-isometric coordinate x = tan(theta), F(theta) = f(tan theta)/cos(theta).
There U is the permutation theta -> pi/2 - theta (mod pi), T_1 = K_E U, T_0 = K_E |x|^{-1} U.
(1) identity E Q(c,y) = int Xi(E) dE against Monte Carlo; (2) norm of K_E U K_E."""
import math
import numpy as np

rng = np.random.default_rng(8)


def build(NT, E, half, sub=6):
    k = np.arange(NT)
    dth = math.pi / NT
    th = (k + 0.5) * dth - math.pi / 2
    s = (np.arange(sub) + 0.5) / sub - 0.5
    tt = (th[:, None] + s[None, :] * dth)  # NT x sub
    xs = np.tan(tt).ravel()
    cs = np.cos(tt).ravel()
    # K_ij = (1/dth) int int rho(E - tan t - tan t') / (cos t cos t') dt dt' ~ dth * average over subpoints
    K = np.zeros((NT, NT))
    order = np.argsort(xs)
    rho0 = 1 / (2 * half)
    for i in range(NT):
        row = np.zeros(NT * sub)
        for a in range(sub):
            x = xs[i * sub + a]
            m = np.abs(E - x - xs) <= half
            row += m * rho0 / (cs[i * sub + a] * cs)
        K[i] = row.reshape(NT, sub).mean(axis=1) / sub * dth
    # permutation theta -> pi/2 - theta mod pi:  index k -> k' with th[k'] = pi/2 - th[k]  (mod pi)
    # th = (k+1/2)d - pi/2;  pi/2 - th = pi - (k+1/2) d = (k'+1/2) d - pi/2 (mod pi) => k' = 3NT/2 - k - 1 mod NT
    perm = (3 * NT // 2 - k - 1) % NT
    x = np.tan(th)
    assert np.allclose(np.tan(th[perm]) * x, 1, rtol=1e-6)
    phiE = np.zeros(NT * sub)
    phiE[np.abs(E - xs) <= half] = rho0
    phiE = (phiE / cs).reshape(NT, sub).mean(axis=1)
    return K, perm, x, dth, phiE


def EQ_transfer(n, c, y, half=1.0, NT=1200, NE=121):
    tot = []
    Es = np.linspace(-half - 2, half + 2, NE)
    for E in Es:
        K, perm, x, dth, phiE = build(NT, E, half)
        T1 = lambda F: K @ F[perm]
        T0 = lambda F: K @ (F[perm] / np.abs(x))
        f = phiE.copy()
        for _ in range(n - y):
            f = T0(f)
        for _ in range(y - c - 1):
            f = T1(f)
        h = phiE.copy()
        for _ in range(c - 1):
            h = T0(h)
        tot.append(np.sum(h[perm] * f) * dth)
    return np.trapezoid(tot, Es)


def EQ_mc(n, c, y, S=400000):
    V = rng.uniform(-1, 1, (S, n))
    H = np.zeros((S, n, n))
    H[:, np.arange(n), np.arange(n)] = V
    H[:, np.arange(n - 1), np.arange(1, n)] = 1
    H[:, np.arange(1, n), np.arange(n - 1)] = 1
    w, U = np.linalg.eigh(H)
    q = np.sum(np.abs(U[:, c - 1, :] * U[:, y - 1, :]), axis=1)
    return float(round(q.mean(), 5)), float(round(q.std() / math.sqrt(S), 5))


if __name__ == "__main__":
    for (n, c, y) in [(3, 1, 3), (4, 2, 4), (5, 2, 4), (5, 1, 5)]:
        print(f"n={n}, c={c}, y={y}: MC =", EQ_mc(n, c, y), " transfer =", round(float(EQ_transfer(n, c, y, NT=800, NE=61)), 5), flush=True)
    for half in (0.3, 1.0, 3.0):
        for E in (0.0, 1.3):
            K, perm, x, dth, phiE = build(1600, E, half)
            M = K @ K[perm, :]
            print(f"rho uniform on [-{half},{half}], E={E}: |K|={np.linalg.norm(K,2):.4f}  |K U K| = {np.linalg.norm(M,2):.4f}", flush=True)
