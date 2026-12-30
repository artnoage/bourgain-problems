"""Numerical checks of formulas that are new in version 2 (not a proof).

1. (2.1): log||M_N(x)|| versus sum_{j<N}(u(x+j om)-w(x+j om)),
   u = l^{-1} log||M_{2l}||, w = l^{-1} log||M_l||, complex energies and y != 0 included.
2. (2.2): L_N versus 2 L_{2l} - L_l, error times N/l.
3. Proposition 11.5: H_t Psi = E_0 Psi for v2(x) = E0 - v1(sigma x + b).
"""
import numpy as np

om = (np.sqrt(5) - 1) / 2
rng = np.random.default_rng(1)


def amo(lam):
    return lambda z: 2 * lam * np.cos(2 * np.pi * z)


def two_harm(z):
    return 4 * np.cos(2 * np.pi * z) + 5 * np.cos(4 * np.pi * z)


def step_products(v, x, e, n):
    """Return log||M_k(x,e)|| for k = 1..n, vectorised in x (complex allowed)."""
    x = np.atleast_1d(x).astype(complex)
    a = np.ones_like(x); b = np.zeros_like(x)
    c = np.zeros_like(x); d = np.ones_like(x)
    s = np.zeros(x.shape)
    out = np.empty((n,) + x.shape)
    for k in range(n):
        t = e - v(x + k * om)
        a, b, c, d = t * a - c, t * b - d, a, b
        # operator norm of 2x2 with det 1 (after scaling): use singular values
        f = np.abs(a)**2 + np.abs(b)**2 + np.abs(c)**2 + np.abs(d)**2
        r = np.sqrt(f)
        a, b, c, d = a / r, b / r, c / r, d / r
        s = s + np.log(r)
        det = np.abs(a * d - b * c)
        top = np.sqrt((1 + np.sqrt(np.maximum(0, 1 - 4 * det**2))) / 2)
        out[k] = s + np.log(top)
    return out


def test21(name, v, e, y, N, ls, nx=40):
    xs = rng.random(nx) + 1j * y
    full = step_products(v, xs, e, N)[-1]
    # sums over shifts
    for l in ls:
        grid = (xs[:, None] + np.arange(N)[None, :] * om).ravel()
        lg = step_products(v, grid, e, 2 * l)
        u = lg[2 * l - 1].reshape(nx, N) / l
        w = lg[l - 1].reshape(nx, N) / l
        diff = full - (u - w).sum(axis=1)
        print(f"  (2.1) {name:10s} e={e} y={y} N={N} l={l:3d}: max|diff| = {np.abs(diff).max():8.3f}, /l = {np.abs(diff).max()/l:6.3f}")


def Ln(v, e, y, n, m=20011):
    xs = np.arange(m) / m + 1j * y
    return step_products(v, xs, e, n) / np.arange(1, n + 1)[:, None]


def test22(name, v, e, y, N, ls):
    t = Ln(v, e, y, N).mean(axis=1)
    for l in ls:
        err = t[N - 1] - (2 * t[2 * l - 1] - t[l - 1])
        print(f"  (2.2) {name:10s} e={e} y={y} N={N} l={l:3d}: error = {err: .3e}, error*N/l = {err*N/l: .3e}, L_N={t[N-1]:.6f}")


def test115():
    worst = 0
    for sigma in (1, -1):
        for _ in range(20):
            b, E0, t = rng.random(), rng.normal(), rng.random()
            v1 = lambda x: 3 * np.cos(2 * np.pi * x) + 1.3 * np.sin(4 * np.pi * x + 0.4)
            v2 = lambda x: E0 - v1(sigma * x + b)
            R = 25
            n = np.arange(-R, R + 1)
            P = np.where(n[None, :] == sigma * n[:, None], (-1.0) ** np.abs(n)[:, None], 0.0)
            V = v1(t + n * om)[:, None] + v2(-sigma * b + sigma * t + n * om)[None, :]
            H = np.zeros_like(P)
            H[1:-1, 1:-1] = (P[2:, 1:-1] + P[:-2, 1:-1] + P[1:-1, 2:] + P[1:-1, :-2]
                             + V[1:-1, 1:-1] * P[1:-1, 1:-1])
            worst = max(worst, np.abs(H - E0 * P)[1:-1, 1:-1].max())
    print(f"  Prop. 11.5: max |(H_t - E0) Psi| in the interior = {worst:.2e}")


if __name__ == "__main__":
    for name, v, e, y in [("AMO 2", amo(2.0), 0.3, 0.0), ("AMO 2", amo(2.0), 0.3 + 0.2j, 0.0),
                          ("AMO 2", amo(2.0), 0.3, 0.03), ("4c1+5c2", two_harm, 1.1, 0.0),
                          ("4c1+5c2", two_harm, 1.1 + 0.05j, 0.02)]:
        test21(name, v, e, y, 2000, (10, 20, 40, 80))
    for name, v, e, y in [("AMO 2", amo(2.0), 0.3, 0.0), ("AMO 2", amo(2.0), 0.3 + 0.2j, 0.0),
                          ("4c1+5c2", two_harm, 1.1, 0.0), ("4c1+5c2", two_harm, 1.1 + 0.05j, 0.02)]:
        test22(name, v, e, y, 640, (10, 20, 40, 80, 160))
    test115()
