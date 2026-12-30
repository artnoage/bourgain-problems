"""Finite model for Section 6 (crossing lemma).  Own program of audit B.

One-particle box symmetric about p/2, so that all exact identities of 6.1 and (6.8) hold in the box:
h(phi+t*+s/2) R = - R h(t*-s/2) with (R psi)(n)=(-1)^n psi(p-n).
Basis of mode space: Psi_{a,a'} = psi_a (x) R psi_{a'} , energy e = E_a - E_{a'}; flat modes a=a'.
"""
import numpy as np
from numpy.linalg import eigh, norm, inv, eigvalsh, slogdet, svd

class Model:
    def __init__(self, lam=3.0, om=(np.sqrt(5)-1)/2, phi=0.0, p=0, k=10, marg=25, Wfun=None, wmax=6):
        self.lam, self.om, self.phi, self.p, self.k = lam, om, phi, p, k
        self.tstar = 0.25 - phi/2 - p*om/2
        L = k + marg
        # sites n with |n-p/2| <= L
        self.n = np.arange(int(np.ceil(p/2 - L)), int(np.floor(p/2 + L)) + 1)
        assert (self.n[0] + self.n[-1]) == p
        self.Nn = len(self.n)
        self.pot = lambda t: 2*lam*np.cos(2*np.pi*(t + self.n*om))
        h = np.diag(self.pot(self.tstar)) + np.diag(np.ones(self.Nn-1), 1) + np.diag(np.ones(self.Nn-1), -1)
        en, ps = eigh(h)
        # label by greedy maximal overlap (label only used to select modes with |a-p/2|<=k)
        cen = (ps**2 * self.n[:, None]).sum(0)
        amax = self.n[np.argmax(np.abs(ps), axis=0)]
        self.cen = cen
        sel = np.where(np.abs(cen - p/2) <= k)[0]
        order = np.argsort(cen[sel])
        sel = sel[order]
        self.en, self.ps, self.c = en[sel], ps[:, sel], cen[sel]
        self.m = len(sel)
        sgn = np.where(self.n % 2 == 0, 1.0, -1.0)
        # R psi (n) = (-1)^n psi(p-n) ; index reversal because the box is symmetric about p/2
        self.Rps = sgn[:, None] * self.ps[::-1, :]
        self.idx = [(a, b) for a in range(self.m) for b in range(self.m)]
        self.dim = self.m**2
        A = np.array([i[0] for i in self.idx]); B = np.array([i[1] for i in self.idx])
        self.A, self.B = A, B
        self.e = self.en[A] - self.en[B]
        self.flat = np.where(A == B)[0]
        # interaction
        rows = []
        w = []
        for i1, n1 in enumerate(self.n):
            for i2, n2 in enumerate(self.n):
                if abs(n1 - n2) <= wmax and abs(n1+n2-p) <= 2*L:
                    val = Wfun(n1, n2)
                    if val != 0:
                        rows.append(self.ps[i1, A] * self.Rps[i2, B]); w.append(val)
        M = np.array(rows); w = np.array(w)
        self.WM = M.T @ (w[:, None] * M)
        dh = -4*np.pi*lam*np.sin(2*np.pi*(self.tstar + self.n*om))
        self.g = (self.ps**2 * dh[:, None]).sum(0)          # slopes g_a = <psi_a,h'psi_a>

    def V(self, s):
        """matrix of V(s) in the mode basis (s may be complex)"""
        d1 = self.pot(self.tstar + s/2) - self.pot(self.tstar)
        d2 = self.pot(self.tstar - s/2) - self.pot(self.tstar)
        V1 = self.ps.T @ (d1[:, None] * self.ps)
        V2 = -(self.ps.T @ (d2[:, None] * self.ps))
        m = self.m
        return np.kron(V1, np.eye(m)) + np.kron(np.eye(m), V2)

    def V_direct2(self, s):
        """second factor computed directly from h(phi+t*+s/2) (check of (6.3))"""
        pot2 = lambda t: 2*self.lam*np.cos(2*np.pi*(self.phi + t + self.n*self.om))
        d2 = pot2(self.tstar + s/2) - pot2(self.tstar)
        return self.Rps.T @ (d2[:, None] * self.Rps)

    def T(self, s, E):
        return np.diag(self.e - E) + self.WM + self.V(s)

def uofs(s): return np.sin(np.pi*s)/np.pi
def sofu(u): return np.arcsin(np.pi*u)/np.pi
