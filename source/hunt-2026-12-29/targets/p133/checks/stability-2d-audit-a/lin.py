"""Linearised operator in angular momentum sectors; resolvents, D_pm(k), M_pm(k), tilde D."""
import numpy as np
from scipy.special import jv, yv, hankel1, hankel2, ive, kve
from rad import Grid, default_breaks, yuk_kernel, ground_state

EG = 0.57721566490153286


class Lin:
    def __init__(self, Rmax=24.0, p=16, hmax=1.0):
        self.g = Grid(default_breaks(Rmax, hmax), p)
        self.Q, self.q0 = ground_state(self.g)
        g = self.g
        r = g.r
        Q = self.Q
        self.r, self.w = r, g.w
        self.rQp = g.Tleft @ ((Q - Q ** 3) * r)       # r Q'
        self.Qp = self.rQp / r
        n = g.n
        self.n = n
        self.V11 = -2 * Q ** 2
        self.V12 = -Q ** 2
        self.V21 = Q ** 2
        self.V22 = 2 * Q ** 2
        self.c_star = 0.25j - (EG - np.log(2)) / (2 * np.pi)   # then c' = 0

    def lam(self, k):
        return -np.log(k) / (2 * np.pi) + self.c_star

    # kernels in the sector m (acting on F(r'), measure r'dr' included)
    def R0(self, k, m, sign=+1):
        r = self.r
        J = jv(m, k * r)
        H = hankel1(m, k * r) if sign > 0 else hankel2(m, k * r)
        return sign * 0.5j * np.pi * self.g.kernel(J, H)

    def Rcal(self, k, m):
        return yuk_kernel(self.g, np.sqrt(2 + k * k), m)

    def Jcal(self, k, m):
        J = jv(m, k * self.r)
        return 2 * np.pi * J[:, None] * (J * self.r * self.w)[None, :]

    def Rtilde(self, k, m):
        if k == 0:
            r = self.r
            cp = 0.25j - (EG - np.log(2)) / (2 * np.pi) - self.c_star
            if m == 0:
                one = np.ones_like(r)
                K = self.g.kernel(one, -np.log(r)) + 2 * np.pi * cp * one[:, None] * (r * self.w)[None, :]
                return K
            return self.g.kernel(r ** m, r ** (-float(m))) / (2 * m)
        # real formula, no cancellation of the imaginary part
        r = self.r
        J = jv(m, k * r)
        Y = yv(m, k * r)
        K = -0.5 * np.pi * self.g.kernel(J, Y) + (0.5j * np.pi - 2 * np.pi * self.lam(k)) * J[:, None] * (J * r * self.w)[None, :]
        return K

    def block(self, R1, Rc):
        """diag(R1,-Rc) V as 2n x 2n matrix"""
        n = self.n
        A = np.empty((2 * n, 2 * n), complex)
        A[:n, :n] = R1 * self.V11[None, :]
        A[:n, n:] = R1 * self.V12[None, :]
        A[n:, :n] = -Rc * self.V21[None, :]
        A[n:, n:] = -Rc * self.V22[None, :]
        return A

    def D(self, k, m, sign=+1):
        return np.eye(2 * self.n) + self.block(self.R0(k, m, sign), self.Rcal(k, m))

    def Dt(self, k, m):
        return np.eye(2 * self.n) + self.block(self.Rtilde(k, m), self.Rcal(k, m))

    def V(self, Psi):
        n = self.n
        a, b = Psi[:n], Psi[n:]
        return np.concatenate([self.V11 * a + self.V12 * b, self.V21 * a + self.V22 * b])

    def weights(self):
        """sqrt of the weight of the norm of the space E: rho^2 r dr"""
        rho = np.exp(-np.sqrt(1 + self.r ** 2) / 8)
        s = rho * np.sqrt(self.r * self.w)
        return np.concatenate([s, s])

    def opnorm_inv(self, D):
        s = self.weights()
        B = (s[:, None] * D) / s[None, :]
        sv = np.linalg.svd(B, compute_uv=False)
        return 1 / sv[-1]


if __name__ == '__main__':
    L = Lin()
    g, r, w, Q = L.g, L.r, L.w, L.Q
    ip = lambda f, h: 2 * np.pi * np.sum(w * r * f * h)
    Q1 = Q + L.rQp
    # y.grad Q1 = r Q1' ; Q1' from the equation: (r Q1')' = r (Q1 + 2Q - 3 Q^2 Q1)
    rQ1p = g.Tleft @ ((Q1 + 2 * Q - 3 * Q ** 2 * Q1) * r)
    Q2 = Q1 + rQ1p
    q1 = ip(Q1, Q1)
    print('q1', q1, '(Q,Q1)', ip(Q, Q1), '(Q,Q2)', ip(Q, Q2))
    # check rQ' against spectral derivative, L_+ Q1 = -2Q is used in rQ1p: independent test
    print('test rQ1p by spectral derivative', np.max(np.abs(r * (g.Dm @ Q1) - rQ1p)))
    # rho: L_+ rho = r^2 Q  : rho = (1-Delta)^{-1}(r^2 Q + 3Q^2 rho)
    K = yuk_kernel(g, 1.0, 0)
    rho = np.linalg.solve(np.eye(L.n) - K * (3 * Q ** 2)[None, :], K @ (r ** 2 * Q))
    print('(Q,rho)', ip(Q, rho), ' half int r^2Q^2', 0.5 * ip(r ** 2 * Q, Q))
    print('(r^2 Q,Q1)', ip(r ** 2 * Q, Q1), ' -int r^2 Q^2', -ip(r ** 2 * Q, Q))
    # t_0
    n = L.n
    e1 = np.concatenate([np.ones(n), np.zeros(n)]).astype(complex)
    D0 = L.Dt(0, 0)
    sv = 1 / L.opnorm_inv(D0)
    Psi0 = np.linalg.solve(D0, e1)
    t0 = 2 * np.pi * np.sum(w * r * L.V(Psi0)[:n])
    print('smallest singular value of tilde D(0), sector 0:', sv, ' t0 =', t0, ' 1/t0 + c_* =', 1 / t0 + L.c_star)
    for cst in [L.c_star + 0.3, L.c_star - 0.2 + 0.1j]:
        L2 = L
        old = L.c_star
        L.c_star = cst
        D0 = L.Dt(0, 0)
        Psi0 = np.linalg.solve(D0, e1)
        t0 = 2 * np.pi * np.sum(w * r * L.V(Psi0)[:n])
        print('  other c_*', cst, 't0', t0, '1/t0 + c_*', 1 / t0 + cst)
        L.c_star = old
    for m in range(1, 5):
        D0 = L.Dt(0, m)
        print('m', m, 'smallest singular value of tilde D(0)', 1 / L.opnorm_inv(D0))
    print('norms of M_+(k) in E')
    for k in [1e-6, 1e-4, 1e-3, 1e-2, 0.03, 0.1, 0.2, 0.3, 0.5, 0.7, 1, 1.5, 2, 3, 5, 8]:
        print('%8.1e ' % k, ' '.join('%9.4f' % L.opnorm_inv(L.D(k, m, +1)) for m in range(0, 5)))
