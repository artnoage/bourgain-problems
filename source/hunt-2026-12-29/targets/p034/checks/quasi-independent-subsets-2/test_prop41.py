r"""Sanity check of the measure nu_(M) in Proposition 4.1 for the infinite group W'=Z^2, V=2Z^2, Z=F_2^2 (floating point).

W'^ = T^2, Z^ = {0,1/2}^2. For M in C^{A'} the optimal measure nu*_M on the 4 points (max of int H dnu - D(nu|dy) under
|nu^(chi)| <= delta) is computed from the dual problem  min_lambda  log mean exp(H - sum lambda_chi chi) + delta sum |lambda_chi|.
Checked: strong duality (value), coefficients of nu_(M) on a box of W' (|.|<=delta, 0 on V\{0}), and (4.3).
"""
import numpy as np

rng = np.random.default_rng(3)
pts = np.array([[0, 0], [0, .5], [.5, 0], [.5, .5]])
chi = np.array([[0, 1], [1, 0], [1, 1]])
X = np.rint(np.cos(2 * np.pi * chi @ pts.T))          # 3 x 4, values +-1


def optimum(H, delta, it=20000):
    """H: (n,4). returns nu (n,4), primal value, dual value"""
    lam = np.zeros((len(H), 3))
    step = 1 / 3.0
    y, t = lam.copy(), 1.0
    for k in range(it):
        E = H - y @ X
        E = E - E.max(1, keepdims=True)
        w = np.exp(E)
        w /= w.sum(1, keepdims=True)
        g = -(w @ X.T)
        z = y - step * g
        new = np.sign(z) * np.maximum(np.abs(z) - step * delta, 0)
        t2 = (1 + np.sqrt(1 + 4 * t * t)) / 2
        y = new + (t - 1) / t2 * (new - lam)
        done = np.abs(new - lam).max() < 1e-13
        lam, t = new, t2
        if done:
            break
    E = H - lam @ X
    m = E.max(1, keepdims=True)
    w = np.exp(E - m)
    dual = np.log(w.mean(1)) + m[:, 0] + delta * np.abs(lam).sum(1)
    w /= w.sum(1, keepdims=True)
    ent = (w * np.log(np.maximum(w * 4, 1e-300))).sum(1)
    return w, (w * H).sum(1) - ent, dual


L = 32
grid = np.array([[i / L, j / L] for i in range(L) for j in range(L)])   # a finite subgroup of T^2 containing Z^
idx = {(i, j): i * L + j for i in range(L) for j in range(L)}
for delta in (0.2, 0.5, 0.8):
    for rep in range(3):
        A = []
        while len(A) < 8:
            a = rng.integers(-3, 4, 2)
            if (a % 2).any() and tuple(a) not in A:
                A.append(tuple(a))
        A = np.array(A)
        M = (rng.normal(size=8) + 1j * rng.normal(size=8)) * 0.6
        az = np.exp(2j * np.pi * grid @ A.T)               # a(zeta)
        ay = np.exp(2j * np.pi * pts @ A.T)                # a(y)
        H = np.real((az * M) @ ay.T)                       # H_{M^zeta}(y)
        nu, val, dual = optimum(H, delta)
        assert np.abs(val - dual).max() < 1e-7
        assert (np.abs(nu @ X.T) <= delta + 1e-7).all()
        # the measure on the grid group (zeta uniform on the grid instead of T^2)
        dens = np.zeros((L, L))
        for k, (i, j) in enumerate((i, j) for i in range(L) for j in range(L)):
            for l, y in enumerate(pts):
                dens[(i + int(y[0] * L)) % L, (j + int(y[1] * L)) % L] += nu[k, l] / L ** 2
        assert abs(dens.sum() - 1) < 1e-9
        co = np.abs(np.fft.fft2(dens))
        co[0, 0] = 0
        assert co.max() <= delta + 1e-7
        assert max(co[i, j] for i in range(0, L, 2) for j in range(0, L, 2)) < 1e-9
        p = np.exp(2j * np.pi * grid @ A.T) @ M
        integral = (p.reshape(L, L) * dens).sum().real
        assert integral >= val.mean() - 1e-7 and val.min() >= -1e-9
        print("delta %.1f: int p dnu = %.4f >= mean V(M^zeta) = %.4f, max coefficient %.4f, |M|_1 = %.3f"
              % (delta, integral, val.mean(), co.max(), np.abs(M).sum()))
