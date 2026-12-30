"""Numerical model of the crossing (own code, not the author's).
Finite symmetric box around p/2, so that the reflection identity (9.3) is exact.
Everything in double precision; numerics is a check, not a proof."""
import numpy as np
from numpy.linalg import eigh, eigvalsh, svd, inv, norm, slogdet

OM = (np.sqrt(5) - 1) / 2

class Crossing:
    def __init__(self, lam, phi, p, L, w, K0, om=OM):
        """w: dict k -> W value (already divided by lambda) on n1-n2=k"""
        self.lam, self.phi, self.p, self.L, self.om = lam, phi, p, L, om
        if p % 2 == 0:
            self.n = np.arange(p // 2 - L, p // 2 + L + 1)
        else:
            self.n = np.arange((p - 1) // 2 - L + 1, (p + 1) // 2 + L)
        n = self.n
        self.N1 = len(n)
        self.ts = ((0.5 - phi - p * om) % 1.0) / 2.0
        self.w = w
        e, psi = eigh(self.h(self.ts))
        self.e1, self.psi = e, psi
        # reflection: (R psi)(n) = (-1)^n psi(p-n)
        sgn = np.where(n % 2 == 0, 1.0, -1.0)
        self.Rpsi = sgn[:, None] * psi[::-1, :]
        self.center = (n[:, None] * psi**2).sum(0)
        # check eigen relation for the second particle
        self.err_reflect = np.abs(self.h(phi + self.ts) @ self.Rpsi + self.Rpsi * e[None, :]).max()
        N1 = self.N1
        # basis: Psi_{ab} = psi_a (x) R psi_b ; energy e_a - e_b ; flat: a=b
        self.B = np.einsum('ia,jb->ijab', psi, self.Rpsi).reshape(N1 * N1, N1 * N1)
        self.Eab = (e[:, None] - e[None, :]).reshape(-1)
        a, b = np.meshgrid(np.arange(N1), np.arange(N1), indexing='ij')
        self.flat = (a == b).reshape(-1)
        n1, n2 = np.meshgrid(n, n, indexing='ij')
        self.n1, self.n2 = n1.reshape(-1), n2.reshape(-1)
        d = self.n1 - self.n2
        self.Wd = np.array([w.get(int(x), 0.0) for x in d])
        self.g = -2 * np.pi * (psi**2 * np.sin(2 * np.pi * (self.ts + n * om))[:, None]).sum(0)
        far = np.abs(self.center - p / 2) > K0
        self.far_a = np.where(far)[0]
        idx = np.arange(N1 * N1)
        self.idx_f = np.array([aa * N1 + aa for aa in self.far_a], dtype=int)
        core = np.ones(N1 * N1, bool); core[self.idx_f] = False
        self.idx_c = idx[core]
        self.W_modes = self.B.T @ (self.Wd[:, None] * self.B)
        self.q = norm(self.Wd[:, None] * self.B[:, self.idx_f], 2) if len(self.idx_f) else 0.0

    def h(self, t):
        n = self.n
        m = np.diag(np.cos(2 * np.pi * (t + n * self.om)).astype(complex if np.iscomplexobj(np.array(t)) else float))
        off = np.ones(len(n) - 1) / self.lam
        return m + np.diag(off, 1) + np.diag(off, -1)

    def V(self, s):
        """matrix of V(s) in the mode basis"""
        n = self.n
        t1, t2 = self.ts, self.phi + self.ts
        d1 = np.cos(2 * np.pi * (t1 + s / 2 + n * self.om)) - np.cos(2 * np.pi * (t1 + n * self.om))
        d2 = np.cos(2 * np.pi * (t2 + s / 2 + n * self.om)) - np.cos(2 * np.pi * (t2 + n * self.om))
        A1 = self.psi.T @ (d1[:, None] * self.psi)
        A2 = self.Rpsi.T @ (d2[:, None] * self.Rpsi)
        I = np.eye(self.N1)
        return np.kron(A1, I) + np.kron(I, A2)

    def Hmodes(self, s):
        return np.diag(self.Eab) + self.W_modes + self.V(s)

    def split(self, eta0):
        """core matrix A_c, its small spectral subspace F1, and F2"""
        ic = self.idx_c
        Ac = np.diag(self.Eab[ic]) + self.W_modes[np.ix_(ic, ic)]
        ev, U = eigh(Ac)
        small = np.abs(ev) <= eta0
        self.r = int(small.sum())
        self.ev_core = ev
        D = self.N1**2
        self.Q1 = np.zeros((D, self.r)); self.Q1[ic, :] = U[:, small]
        self.Q2 = np.zeros((D, (~small).sum())); self.Q2[ic, :] = U[:, ~small]
        self.Qf = np.zeros((D, len(self.idx_f))); self.Qf[self.idx_f, np.arange(len(self.idx_f))] = 1.0
        self.Qh = np.hstack([self.Qf, self.Q2])
        return self.r

    def S_hat(self, u, E):
        """Schur complement of B-E in That, on the far flat modes"""
        s = np.arcsin(np.pi * u) / np.pi
        H = self.Hmodes(s)
        D = self.Qf.T @ H @ self.Qf
        X = self.Qf.T @ H @ self.Q2
        Bm = self.Q2.T @ H @ self.Q2 - E * np.eye(self.Q2.shape[1])
        return D - E * np.eye(D.shape[0]) - X @ np.linalg.solve(Bm, X.T)

    def T(self, u):
        return self.Hmodes(np.arcsin(np.pi * u) / np.pi)

    def That(self, u):
        T = self.T(u)
        return self.Qh.T @ T @ self.Qh
