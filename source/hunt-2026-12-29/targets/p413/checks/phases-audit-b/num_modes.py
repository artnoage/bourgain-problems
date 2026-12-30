"""Small-model version of 25.6: mode space F (modes at the regular phase s0, far diagonal modes removed), corners C,
T_zeta(s) = P(H^0_{t_*+s/2} + U_zeta - E)P.
All operators normalized (divided by lambda).
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

OM = (np.sqrt(5) - 1) / 2


class Model:
    def __init__(self, lam, phi, f, p, k, b0, Lc, K0, s0, om=OM, pad=8, tshift=0.0, drop_far_diag=True):
        self.lam, self.phi, self.f, self.p, self.k, self.b0, self.Lc, self.K0, self.s0, self.om = lam, phi, f, p, k, b0, Lc, K0, s0, om
        self.eta = phi - 0.5
        self.ts = (0.5 - phi - p * om) / 2 + tshift
        lo = int(np.ceil(p / 2 - k - pad)); hi = p - lo
        self.n = np.arange(lo, hi + 1)
        self.lo = lo
        self.m = len(self.n)
        self.a = np.array([a for a in self.n if abs(a - p / 2) <= k])
        self.psi, self.eps = self.eig(s0)          # psi_a^{[s0]}, columns labelled by self.a
        psim, epsm = self.eig(-s0)                 # psi_a^{[-s0]}
        self.psim = psim
        # phi_c = R psi^{[-s0]}_{p-c}; (R psi)(n) = (-1)^n psi(p-n)
        sg = np.where(self.n % 2 == 0, 1.0, -1.0)
        idx = {a: i for i, a in enumerate(self.a)}
        self.idx = idx
        self.ph = np.zeros_like(psim); self.nu = np.zeros(len(self.a))
        for j, c in enumerate(self.a):
            col = psim[:, idx[p - c]]
            self.ph[:, j] = sg * col[::-1]          # n -> p-n reverses the symmetric interval
            self.nu[j] = -epsm[idx[p - c]]
        # mode list
        self.I = [(a, c) for a in self.a for c in self.a if not (drop_far_diag and a == c and abs(a - p / 2) > b0)]
        self.pos = {ac: i for i, ac in enumerate(self.I)}
        ia = np.array([idx[a] for a, c in self.I]); ic = np.array([idx[c] for a, c in self.I])
        self.ia, self.ic = ia, ic
        self.e = self.eps[ia] + self.nu[ic]
        # strip sites
        xi = lambda n1, n2: (n1 + n2 - p) / 2
        self.strip = [(n1, n2) for n1 in self.n for n2 in self.n if abs(n1 - n2) <= Lc and abs(xi(n1, n2)) <= b0 + Lc]
        self.U = np.array([f.get(n1 - n2, 0.0) / lam for n1, n2 in self.strip])
        self.C = np.array([1.0 if b0 - Lc <= abs(xi(n1, n2)) else 0.0 for n1, n2 in self.strip])
        r1 = np.array([n1 - lo for n1, n2 in self.strip]); r2 = np.array([n2 - lo for n1, n2 in self.strip])
        self.r1, self.r2 = r1, r2
        self.Q = self.psi[np.ix_(r1, ia)] * self.ph[np.ix_(r2, ic)]    # strip sites x modes

    def h1(self, s):
        x = self.ts + s / 2
        A = np.diag(np.cos(2 * np.pi * (x + self.n * self.om)))
        return A + (np.eye(self.m, k=1) + np.eye(self.m, k=-1)) / self.lam

    def h2(self, s):
        x = self.phi + self.ts + s / 2
        A = np.diag(np.cos(2 * np.pi * (x + self.n * self.om)))
        return A + (np.eye(self.m, k=1) + np.eye(self.m, k=-1)) / self.lam

    def eig(self, s):
        w, v = np.linalg.eigh(self.h1(s))
        # label by localization centre (Hungarian assignment on |v|^2), restricted to labels in self.a
        r, c = linear_sum_assignment(-(v ** 2))
        lab = dict(zip(self.n[r], c))
        sel = [lab[a] for a in self.a]
        V = v[:, sel]
        for j, a in enumerate(self.a):
            i = np.argmax(np.abs(V[:, j])); V[:, j] *= np.sign(V[i, j])
        return V, w[sel]

    def H0(self, s):
        """P H^0_{t*+s/2} P in the mode basis"""
        A = self.psi.T @ self.h1(s) @ self.psi
        B = self.ph.T @ self.h2(s) @ self.ph
        ia, ic = self.ia, self.ic
        M = np.where(ic[:, None] == ic[None, :], A[np.ix_(ia, ia)], 0.0) + np.where(ia[:, None] == ia[None, :], B[np.ix_(ic, ic)], 0.0)
        return M

    def T(self, s, zeta, E):
        d = self.U + zeta * self.C
        M = self.H0(s).astype(complex if np.iscomplexobj(zeta) else float)
        M = M + (self.Q.T * d) @ self.Q
        M[np.diag_indices_from(M)] -= E
        return M

    def cls(self):
        """index sets: far flat, core flat, core diag, far diag, others"""
        p, K0 = self.p, self.K0
        ff, fc, dc, df, ot = [], [], [], [], []
        for i, (a, c) in enumerate(self.I):
            if a + c == p:
                (ff if abs(a - p / 2) > K0 else fc).append(i)
            elif a == c:
                (df if abs(a - p / 2) > K0 else dc).append(i)
            else:
                ot.append(i)
        return tuple(map(np.array, (ff, fc, dc, df, ot)))


if __name__ == "__main__":
    np.set_printoptions(linewidth=160, precision=3)
    lam = 10.0
    for phi, f, name in ((0.5, {0: 3.0}, "phi=1/2 u=3"), (0.5, {0: 0.5}, "phi=1/2 u=.5"), (0.5, {0: 14., 1: -2., -1: 5.}, "phi=1/2 u=14,-2,5"), (0.501, {0: 3.0}, "phi=.501 u=3")):
        for p in (0, 1):
            M = Model(lam, phi, f, p, k=16, b0=9, Lc=3, K0=4.0, s0=1e-9)
            ff, fc, dc, df, ot = M.cls()
            h = M.h1(0.3); R = np.diag(np.where(M.n % 2 == 0, 1., -1.))[:, ::-1]
            err = np.abs(M.h2(-0.3) @ R + R @ h).max()
            H = M.H0(M.s0)
            offd = np.abs(H - np.diag(np.diag(H))).max()
            print(f"--- {name} p={p}: modes {len(M.I)} (ff {len(ff)} fc {len(fc)} dc {len(dc)} df {len(df)} ot {len(ot)}), |C|={int(M.C.sum())}, reflection err {err:.1e}, offdiag of H_0 {offd:.1e}, min|e| of the 'other' modes {np.abs(M.e[ot]).min():.2e}, max|e| flat {np.abs(M.e[np.r_[ff, fc]]).max():.1e}, max |e| diag {np.abs(M.e[np.r_[dc, df]]).max():.1e}")
            # (25.22): coupling among far flat modes at s: diag u(s) g_a
            s = 1e-3
            Hs = M.H0(s)
            Dff = Hs[np.ix_(ff, ff)]
            g = np.array([M.psi[:, M.ia[i]] @ (-2 * np.pi * np.sin(2 * np.pi * (M.ts + M.n * OM)) * M.psi[:, M.ia[i]]) for i in ff])
            u = np.sin(np.pi * s) / np.pi
            print("   (25.22) max|D_ff - u g| =", np.abs(Dff - np.diag(u * g)).max(), " min|g| =", np.abs(g).min())
            print("   (25.23) coupling far flat <-> core flat/diag:", np.abs(Hs[np.ix_(ff, np.r_[fc, dc])]).max(), "  far flat <-> far diag:", np.abs(Hs[np.ix_(ff, df)]).max(), " far flat <-> others:", np.abs(Hs[np.ix_(ff, ot)]).max())
            for E in (0.0, 1e-4):
                s1 = 1.0e-3
                row = f"   E={E:.0e} s1={s1:.0e}: "
                for z in (1j, 0.0, 1.0, -1.0, 0.37, 2.0):
                    sv = np.linalg.svd(M.T(s1, z, E), compute_uv=False)
                    row += f" zeta={z}: {sv[-1]:.2e}"
                print(row)
            # number of small eigenvalues of P_c T_zeta(0) P_c
            c = np.r_[fc, dc, df, ot]
            for z in (0.0, 0.9):
                w = np.linalg.eigvalsh(M.T(0.0, z, 0.0)[np.ix_(c, c)])
                print(f"   zeta={z}: # eigenvalues of P_c T(0) P_c in [-1e-2,1e-2]: {(np.abs(w) <= 1e-2).sum()}, in [-1e-3,1e-3]: {(np.abs(w) <= 1e-3).sum()}, smallest {np.sort(np.abs(w))[:14]}")
