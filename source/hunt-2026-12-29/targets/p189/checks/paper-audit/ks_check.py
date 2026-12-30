"""Monte Carlo test of the integral formula (5.2) of the paper p189 (Lemma 2), of the Jacobian and of (5.1).
Left:  E sum_i |phi_i(x) phi_i(y)|   (diagonalization of random matrices)
Right: int dE E_{V_z, z != x} [ prod_{z=x+1}^{y} |xi_z|^{-1} rho(E - 1/xi_{x-1} - 1/xi_{x+1}) ]
which is (5.2) after the substitution xi_z -> V_z (z != x), whose Jacobian is triangular with entries -1.
Density: triangular-like density rho(v) = (3/4)(1-v^2) on [-1,1] (bounded, compact support).
"""
import numpy as np

rng = np.random.default_rng(7)


def sample(size):
    # median of three uniforms on [-1,1] has the density (3/4)(1-v^2)
    return np.median(rng.uniform(-1, 1, (3,) + size), axis=0)


rho = lambda v: 0.75 * np.clip(1 - v * v, 0, None)
B = 1.0


def left(n, x, y, N=400000):
    V = sample((N, n))
    H = np.zeros((N, n, n))
    idx = np.arange(n)
    H[:, idx, idx] = V
    H[:, idx[:-1], idx[1:]] = 1
    H[:, idx[1:], idx[:-1]] = 1
    _, ph = np.linalg.eigh(H)
    s = np.abs(ph[:, x - 1, :] * ph[:, y - 1, :]).sum(1)
    return s.mean(), s.std() / np.sqrt(N)


def right(n, x, y, N=20000000, chunks=10):
    tot = []
    for _ in range(chunks):
        M = N // chunks
        E = rng.uniform(-B - 2, B + 2, M)
        inv_l = np.zeros(M)  # 1/xi_{z-1}
        for z in range(1, x):
            xi = E - sample((M,)) - inv_l
            inv_l = 1 / xi
        inv_r = np.zeros(M)
        w = np.ones(M)
        for z in range(n, x, -1):
            xi = E - sample((M,)) - inv_r
            inv_r = 1 / xi
            if z <= y:
                w *= np.abs(inv_r)
        tot.append((w * rho(E - inv_l - inv_r) * 2 * (B + 2)).mean())
    tot = np.array(tot)
    return tot.mean(), tot.std() / np.sqrt(chunks)


# exact Jacobian
worst = 0
for _ in range(200):
    n = int(rng.integers(3, 9))
    x = int(rng.integers(1, n + 1))
    xi = rng.normal(size=n + 2) * 1.5
    E = rng.normal()

    def Vof(E, xi):
        inv = np.zeros(n + 2)
        inv[1:n + 1] = 1 / xi[1:n + 1]
        V = np.zeros(n + 2)
        for z in range(1, n + 1):
            if z < x:
                V[z] = E - xi[z] - inv[z - 1]
            elif z > x:
                V[z] = E - xi[z] - inv[z + 1]
            else:
                V[z] = E - (inv[x - 1] if x > 1 else 0) - (inv[x + 1] if x < n else 0)
        return V[1:n + 1]

    J = np.zeros((n, n))
    J[:, 0] = 1
    c = 1
    for zp in range(1, n + 1):
        if zp == x:
            continue
        J[zp - 1, c] = -1
        if zp < x:
            J[zp, c] = xi[zp] ** -2
        else:
            J[zp - 2, c] = xi[zp] ** -2
        c += 1
    phi = np.zeros(n + 2)
    phi[x] = 1
    for z in range(x - 1, 0, -1):
        phi[z] = phi[z + 1] / xi[z]
    for z in range(x + 1, n + 1):
        phi[z] = phi[z - 1] / xi[z]
    phi /= np.linalg.norm(phi)
    V = Vof(E, xi)
    H = np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)
    res = np.abs(H @ phi[1:n + 1] - E * phi[1:n + 1]).max()
    worst = max(worst, abs(abs(np.linalg.det(J)) * phi[x] ** 2 - 1), res / (1 + np.abs(V).max()))
print("Jacobian |det J| phi(x)^2 = 1 and eigenvalue equation, worst error:", worst)

for (n, x, y) in [(2, 1, 2), (3, 1, 3), (3, 2, 3), (4, 1, 2), (4, 2, 4), (5, 2, 4), (5, 1, 5), (6, 3, 6)]:
    l, sl = left(n, x, y)
    r, sr = right(n, x, y)
    print(f"n={n} x={x} y={y}: left {l:.5f} +- {sl:.5f}   right {r:.5f} +- {sr:.5f}   diff/sigma {(l - r) / np.hypot(sl, sr):+.2f}")
