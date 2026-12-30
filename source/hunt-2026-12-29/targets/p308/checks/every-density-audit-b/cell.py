"""Own implementation of the cell of Sections 2, 4, 6 (small sizes; K is a parameter here), cancellation-free formulas (4.3)-(4.7).
Everything of size eps is stored divided by eps, so double precision is enough for X (which is a number of size O(1))."""
import numpy as np

class Cell:
    def __init__(self, L=8, k=3, nu=1.0, E=0.3, a=-0.9, q=3, u=0.17, D1=1.0, seed=0):
        self.L, self.k, self.nu, self.E = L, k, nu, E
        self.eps = np.exp(-nu * L); self.sig = self.eps ** 2; self.s0 = self.eps ** 1.5
        th = np.arccos((E - a) / 4)
        C = np.array([np.cos(th * (j - q / 2)) for j in range(q + 1)])
        self.C = C[:q]
        s = np.array([np.sign(self.C[j % q] * self.C[(j + 1) % q]) for j in range(q)])
        f = np.array([0.5 * sum((-1) ** i * s[(j + i) % q] for i in range(q)) for j in range(q)])
        def psihat(x):
            j = (x[0] + x[1] + 1) % q
            return np.exp(-nu * max(abs(x[0]), abs(x[1]))) * self.C[j] * np.exp(u * f[j])
        self.psihat = psihat
        inV = lambda x: max(abs(x[0]), abs(x[1])) <= L and abs(x[0]) + abs(x[1]) <= 2 * L - k
        sites = [(i, j) for i in range(-L, L + 1) for j in range(-L, L + 1) if inV((i, j))]
        nb = lambda x: [(x[0] + 1, x[1]), (x[0] - 1, x[1]), (x[0], x[1] + 1), (x[0], x[1] - 1)]
        Z = [x for x in sites if any(not inV(y) for y in nb(x))]
        Zs = set(Z)
        Vo = [x for x in sites if x not in Zs and x != (0, 0)]
        self.Z, self.Vo = Z, Vo
        iz = {x: i for i, x in enumerate(Z)}; io = {x: i for i, x in enumerate(Vo)}
        self.iz, self.io = iz, io
        nz, no = len(Z), len(Vo)
        self.nz, self.no = nz, no
        self.A0 = np.zeros((no, no)); self.B = np.zeros((nz, no)); self.AZ = np.zeros((nz, nz)); self.p = np.zeros(no)
        for x in Vo:
            for y in nb(x):
                if y in io: self.A0[io[x], io[y]] = 1
                elif y == (0, 0): self.p[io[x]] = 1
        for x in Z:
            for y in nb(x):
                if y in io: self.B[iz[x], io[y]] = 1
                elif y in iz: self.AZ[iz[x], iz[y]] = 1
        p0 = psihat((0, 0))
        self.psi = lambda x: psihat(x) / p0
        self.v0 = lambda x: E - sum(psihat(y) for y in nb(x)) / psihat(x)
        self.c0 = self.v0((0, 0))
        self.v0o = np.array([self.v0(x) for x in Vo]); self.v0z = np.array([self.v0(x) for x in Z])
        dep = lambda x: L - max(abs(x[0]), abs(x[1]))
        self.wo = L ** (-D1) * np.exp(-2 * nu * np.array([dep(x) for x in Vo])); self.wz = L ** (-D1) * np.exp(-2 * nu * np.array([dep(x) for x in Z]))
        self.psio = np.array([self.psi(x) for x in Vo]); self.psiz = np.array([self.psi(x) for x in Z])
        self.N = self.p > 0
        self.nrm = np.linalg.norm(np.linalg.inv(self.A0 + np.diag(self.v0o - E)), 2)

    def sample(self, rng, s=0.0, xi_o=None, xi_z=None):
        """returns H (nz x nz, real), beta = b/eps, x = phi^T h/sigma for a random v (deviation uniform in +-w)"""
        no, nz, eps = self.no, self.nz, self.eps
        if xi_o is None: xi_o = rng.uniform(-1, 1, no)
        if xi_z is None: xi_z = rng.uniform(-1, 1, nz)
        # psi^s and v0(s)
        ps_o = (1 + s) * self.psio; ps_z = (1 + s) * self.psiz
        dv = self.wo * xi_o                      # v - v0(s)
        v0s = self.v0o + np.where(self.N, s / ((1 + s) * self.psio), 0.0)
        Ao = self.A0 + np.diag(v0s + dv - self.E)
        he = (self.B.T @ ps_z - dv * ps_o) / eps   # h/eps
        rhs = np.column_stack([he, self.B.T])
        sol = np.linalg.solve(Ao, rhs)
        phi_o_minus = sol[:, 0]                  # (phi-psi^s)/eps
        beta = self.B @ (ps_o / eps + phi_o_minus)
        # phi^T h / eps^2 :  (psi^s/eps + (phi-psi^s)/eps)^T (h/eps)
        x = (beta @ ps_z) / eps - np.sum((ps_o / eps + phi_o_minus) * (dv * ps_o) / eps)
        H = self.AZ + np.diag(self.v0z + self.wz * xi_z - self.E) - self.B @ sol[:, 1:]
        return (H + H.T) / 2, beta, x

def G_from_S(H, Sext):
    """G_ZZ = (H-Theta)^{-1}, Theta = K(1+iK)^{-1}, K=(S-1)/(2i);  H: (...,n,n)"""
    n = Sext.shape[-1]; I = np.eye(n)
    K = (Sext - I) / 2j
    P = I + 1j * K
    M = H @ P - K
    # G = P M^{-1}  -> G^T = M^{-T} P^T ; G symmetric
    return np.linalg.solve(np.swapaxes(M, -1, -2), np.broadcast_to(P.T, M.shape))

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    # consistency test against the direct definition, small cell, moderate eps
    c = Cell(L=6, k=3, nu=0.6)
    print('L=6: |Z|, |Vo|, norm inv, c0-E, values v0:', c.nz, c.no, round(c.nrm, 2), round(c.c0 - c.E, 3), np.round(np.unique(np.round(np.r_[c.v0o, c.v0z] - c.E, 6))[:3], 3), np.round(max(abs(np.r_[c.v0o, c.v0z] - c.E)), 3))
    xi_o = rng.uniform(-1, 1, c.no); xi_z = rng.uniform(-1, 1, c.nz)
    for s in (0.0, 0.7 * c.s0, -c.s0):
        H, beta, x = c.sample(rng, s, xi_o, xi_z)
        # direct
        n = c.nz
        R = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); R = R + R.T; R = R / np.linalg.norm(R, 2) * 0.93
        G = G_from_S(H[None], R)[0]
        K = (R - np.eye(n)) / 2j; Th = K @ np.linalg.inv(np.eye(n) + 1j * K)
        print('  Theta symmetric/dissipative:', np.linalg.norm(Th - Th.T), np.linalg.eigvalsh((Th - Th.conj()) / 2j).min())
        NV = np.zeros((n + c.no, n + c.no), complex)
        v0s = c.v0o + np.where(c.N, s / ((1 + s) * c.psio), 0.0)
        NV[:c.no, :c.no] = c.A0 + np.diag(v0s + c.wo * xi_o - c.E); NV[c.no:, :c.no] = c.B; NV[:c.no, c.no:] = c.B.T
        NV[c.no:, c.no:] = c.AZ + np.diag(c.v0z + c.wz * xi_z - c.E) - Th
        GV = np.linalg.inv(NV)
        P = np.r_[c.p, np.zeros(n)]
        cs = c.E + (1 + s) * (c.c0 - c.E)
        Xd = (c.E + P @ GV @ P - cs) / c.sig
        Xf = x + beta @ G @ beta
        r = rng.normal(size=n) + 1j * rng.normal(size=n)
        g = -1 / (Xd + 1j)
        zd = -GV @ np.r_[np.zeros(c.no), r - 1j * Th @ r]
        td = -g * (P @ zd) / c.eps
        tf = -1 / (Xf + 1j) * (beta @ (1j * r + G @ (r - 1j * H @ r)))
        print('  s=%.3g  X direct %s  X formula %s   |t direct - t formula|/|t| = %.2e' % (s, np.round(Xd, 6), np.round(Xf, 6), abs(td - tf) / abs(td)))
