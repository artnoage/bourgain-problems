"""Part 3 of the audited text: coordinates (w1,w2,y1,y2) on Herm(F), H_D, f, third critical point, second Dirac point."""
import numpy as np
from qw import haar, critical_points, Z, summary, eig_unitary
from walls import dirac_plane, complement, dirac_coin, balanced_in, g1, herm, Dk, refine

I1 = np.array([1., 1, 0, 0])
I2 = np.array([0., 0, 1, 1])


def comp(F, d):
    return F.conj().T @ (np.asarray(d)[:, None] * F)


def hvec(M):
    return np.array([M[0, 0].real, M[1, 1].real, M[0, 1].real, M[0, 1].imag])


def bform(X, Y):
    """polarisation of det on Hermitian 2x2: b(X,X)=det X"""
    return 0.5 * (np.trace(X) * np.trace(Y) - np.trace(X @ Y)).real


class Plane:
    def __init__(self, E):
        self.E = E
        self.F = complement(E)
        F = self.F
        self.basis = [comp(F, I1), comp(F, I2), comp(F, Z[0]), comp(F, Z[1])]
        self.mat = np.stack([hvec(b) for b in self.basis], 1)
        self.cond = np.linalg.cond(self.mat)
        eta = balanced_in(F)
        # eta are vectors of F in C^4 that are balanced: these are the eta_i'
        self.etap = eta
        c = [F.conj().T @ e for e in eta]
        c = [x / np.linalg.norm(x) for x in c]
        # eta_i orthogonal to eta_i' in F
        self.eta = [np.array([-np.conj(x[1]), np.conj(x[0])]) for x in c]
        self.N = [np.outer(e, e.conj()) for e in self.eta]
        n12 = bform(self.N[0], self.N[1])
        self.al = [bform(self.basis[0], self.N[1]) / n12, bform(self.basis[0], self.N[0]) / n12]
        self.be = [bform(self.basis[1], self.N[1]) / n12, bform(self.basis[1], self.N[0]) / n12]

    def K(self, w1, w2, y1, y2):
        b = self.basis
        return w1 * b[0] + w2 * b[1] + y1 * b[2] + y2 * b[3]

    def coords(self, K):
        return np.linalg.solve(self.mat, hvec(K))

    def f(self, w1, w2):
        a, b = self.al, self.be
        return (w1 * a[0] + w2 * b[0]) * (w1 * a[1] + w2 * b[1])

    def rho(self):
        return [self.al[i] / self.be[i] for i in (0, 1)]


def HD(c):
    w1, w2, y1, y2 = c
    return (w1 ** 2 - y1 ** 2 - 1) * w2 - (w2 ** 2 - y2 ** 2 - 1) * w1


def third_point(P, i, w1, y1, y2):
    """f=0 on the line w2=-rho_i w1. returns C, kappa, v"""
    w2 = -P.rho()[i] * w1
    K = P.K(w1, w2, y1, y2)
    # K = t.Z|_F + c|eta_j><eta_j| , j = the other index
    j = 1 - i
    M = np.stack([hvec(P.basis[2]), hvec(P.basis[3]), hvec(P.N[j])], 1)
    sol, res, *_ = np.linalg.lstsq(M, hvec(K), rcond=None)
    err = np.linalg.norm(M @ sol - hvec(K))
    t = sol[:2]
    kap = 2 * (np.pi / 2 - np.arctan(t))  # cot(kap/2)=t, kap in (0,2pi)
    y = P.etap[j]
    th = kap @ Z
    x = -1j / np.tan(th / 2) * y
    v = (x + y) / 2
    C = dirac_coin(P.E, K, P.F)
    return C, kap, v, err


if __name__ == '__main__':
    rng = np.random.default_rng(11)
    print('--- (g1) for E and for F, alpha, beta > 0, third critical point on f=0')
    mn = 9
    for t in range(2000):
        P = Plane(dirac_plane(rng))
        assert g1(P.F) > 0
        assert min(P.al + P.be) > 0
        mn = min(mn, min(P.al + P.be))
        i = rng.integers(0, 2)
        w1 = rng.standard_normal() * 2
        y1, y2 = rng.standard_normal(2) * 2
        C, kap, v, err = third_point(P, i, w1, y1, y2)
        r = np.linalg.norm(Dk(kap) * (C @ v) - v) / np.linalg.norm(v)
        bal = max(abs(np.vdot(v, Z[a] * v).real) for a in (0, 1)) / np.vdot(v, v).real
        assert err < 1e-8 * P.cond * 10 and r < 1e-7 * P.cond and bal < 1e-7 * P.cond, (err, r, bal, P.cond)
    print('ok, 2000 samples; smallest alpha/beta %.2e' % mn)
    print('--- second double eigenvalue => H_D=0 ; also with angles equal to pi and w_j=0')
    worst = 0
    for t in range(2000):
        P = Plane(dirac_plane(rng))
        om = rng.uniform(0, 2 * np.pi)
        k = rng.uniform(0, 2 * np.pi, 2)
        mode = t % 4
        if mode == 1:
            om = 0.0  # w_j = 0 : theta_W = -theta_E
        if mode == 2:
            k[0] = np.pi - om  # theta_E = pi
        th = om + k @ Z
        cot = np.cos(th / 2) / np.sin(th / 2)
        if max(abs(cot)) > 50:
            continue
        K = comp(P.F, cot)
        C = dirac_coin(P.E, K, P.F)
        T = np.exp(1j * th)
        s = np.linalg.svd(np.eye(4) - T[:, None] * C, compute_uv=False)
        c = P.coords(K)
        scale = 1 + max(abs(c)) ** 3
        worst = max(worst, abs(HD(c)) / scale / P.cond, s[2], s[3])
        assert abs(HD(c)) / scale < 1e-9 * P.cond and s[2] < 1e-9 * (1 + max(abs(cot))), (HD(c), s, P.cond)
    print('ok, worst', worst)
