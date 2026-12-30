"""Ground state Q of  Q'' + Q'/r - Q + Q^3 = 0 (d = 2), and rho with L_+ rho = r^2 Q, by Chebyshev collocation.
Even functions on [-L, L]; only the half grid r > 0 is used."""
import numpy as np
from scipy.special import k0e, k1e


def cheb(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    c = np.ones(n + 1); c[0] = 2; c[-1] = 2
    c = c * (-1.0) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    dX = X - X.T
    D = np.outer(c, 1 / c) / (dX + np.eye(n + 1))
    D = D - np.diag(D.sum(axis=1))
    return D, x


class HalfCheb:
    """collocation for even functions of r on [0, L] with an odd number of intervals (r = 0 is not a node)"""
    def __init__(self, L, n):
        assert n % 2 == 1
        D, x = cheb(n)
        m = (n + 1) // 2
        self.L, self.n, self.m = L, n, m
        self.r = L * x[:m]                      # decreasing, r[0] = L
        D = D / L
        D2 = D @ D
        # even extension f(x[n-j]) = f(x[j])
        flip = np.arange(n, m - 1, -1)
        self.D1 = D[:m, :m] + D[:m, flip][:, :]
        self.D2 = D2[:m, :m] + D2[:m, flip][:, :]
        self.Lap = self.D2 + np.diag(1 / self.r) @ self.D1
        self.xfull = L * x
        w = np.ones(n + 1); w[0] = .5; w[-1] = .5
        self.w = w * (-1.0) ** np.arange(n + 1)
        # weights for int_0^L f(r) r dr: interpolation to Gauss-Legendre points on panels
        xg, wg = np.polynomial.legendre.leggauss(32)
        ed = np.linspace(0, L, 41)
        rg = np.concatenate([(a + b) / 2 + (b - a) / 2 * xg for a, b in zip(ed[:-1], ed[1:])])
        wgl = np.concatenate([(b - a) / 2 * wg for a, b in zip(ed[:-1], ed[1:])])
        d = rg[:, None] - self.xfull[None, :]
        d[d == 0] = 1e-300
        q = self.w[None, :] / d
        P = q / q.sum(axis=1, keepdims=True)
        P = P[:, :m] + P[:, flip]
        self.wr = (wgl * rg) @ P

    def interp(self, f, r):
        """barycentric interpolation of the even function with nodal values f at the points r in [0, L]"""
        F = np.concatenate([f, f[::-1]])
        r = np.atleast_1d(r).astype(float)
        out = np.zeros(r.shape, dtype=F.dtype)
        for i in range(0, len(r), 512):
            rr = r[i:i + 512]
            d = rr[:, None] - self.xfull[None, :]
            ex = np.where(d == 0)
            d[ex] = 1.0
            q = self.w[None, :] / d
            val = (q @ F) / q.sum(axis=1)
            val[ex[0]] = F[ex[1]]
            out[i:i + 512] = val
        return out


def solve_ground(L=30.0, n=301, verbose=False):
    H = HalfCheb(L, n)
    r = H.r
    # initial guess for Newton: from a shooting-type profile
    Q = 2.2062 / np.cosh(1.2 * r) ** 0.9
    from scipy.integrate import solve_ivp
    f = lambda s, y: [y[1], -y[1] / s + y[0] - y[0] ** 3]
    a0 = 2.20620086465
    s0 = 1e-6
    sol = solve_ivp(f, [s0, 8.0], [a0 + (a0 - a0 ** 3) * s0 ** 2 / 4, (a0 - a0 ** 3) * s0 / 2], method='DOP853', rtol=1e-12, atol=1e-13, dense_output=True)
    rr = np.clip(r, s0, 8.0)
    Q = sol.sol(rr)[0]
    big = r > 7.0
    q7 = sol.sol(7.0)[0]
    from scipy.special import k0
    Q[big] = q7 * k0(r[big]) / k0(7.0)
    for it in range(30):
        F = H.Lap @ Q - Q + Q ** 3
        J = H.Lap - np.eye(H.m) + np.diag(3 * Q ** 2)
        rob = -k1e(L) / k0e(L)
        F[0] = (H.D1 @ Q)[0] - rob * Q[0]
        J[0, :] = H.D1[0, :]; J[0, 0] -= rob
        dQ = np.linalg.solve(J, -F)
        Q = Q + dQ
        if verbose:
            print(it, np.abs(dQ).max())
        if np.abs(dQ).max() < 1e-14:
            break
    J = -H.Lap + np.eye(H.m) - np.diag(3 * Q ** 2)
    rhs = r ** 2 * Q
    J[0, :] = 0; J[0, 0] = 1; rhs = rhs.copy(); rhs[0] = 0.0
    rho = np.linalg.solve(J, rhs)
    Qp = H.D1 @ Q
    Q1 = Q + r * Qp
    return H, Q, Qp, Q1, rho


if __name__ == '__main__':
    for n in (601, 901, 1201):
        H, Q, Qp, Q1, rho = solve_ground(30.0, n)
        w = 2 * np.pi * H.wr
        q0 = H.interp(Q, 0.0)[0]
        print(n, 'Q(0)=%.13f' % q0, 'mass=%.12f' % (w @ Q ** 2), 'grad=%.12f' % (w @ Qp ** 2), 'half int Q^4=%.12f' % (w @ Q ** 4 / 2),
              '(Q,rho)=%.12f' % (w @ (Q * rho)), 'half int r^2 Q^2=%.12f' % (w @ (H.r ** 2 * Q ** 2) / 2), '(Q,Q1)=%.2e' % (w @ (Q * Q1)))
