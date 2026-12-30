"""
Numerical test of the normalization flow (Prop. 1 of ADDENDUM-NLS-RAPID-DECAY.md, Section 2.2) in truncated systems.

Series in q_1..q_N, qbar_1..qbar_N truncated at degree <= rmax (this truncation is closed under the flow (11)).
Coefficients carry a finite set S of sample points v and the derivatives with respect to np parameters:
array shape (n_mon, nS, 1+np).   ||f||_S = sup_S|f| + sum_i sup_S |d_i f|   (submultiplicative; the proof of
Prop. 1 is valid for every finite subset S of V_N, or for V_N itself).
"""
import numpy as np, itertools, sys, math

def monomials(nv, degs, filt=None):
    out = []
    for d in degs:
        for comb in itertools.combinations_with_replacement(range(nv), d):
            e = [0]*nv
            for c in comb: e[c] += 1
            if filt is None or filt(e): out.append(tuple(e))
    return np.array(sorted(set(out), key=lambda e: (sum(e), e)), dtype=np.int64).reshape(-1, nv)

class Alg:
    """monomials of all degrees in degs, bracket tables"""
    def __init__(self, N, degsA, degsB, rmax, filtA=None, filtB=None):
        # A : space of f (first slot), B: space of F (second slot); result in A
        self.N = N
        self.A = monomials(2*N, degsA, filtA)
        self.B = monomials(2*N, degsB, filtB)
        self.rmax = rmax
        base = rmax + 3
        self.pw = base ** np.arange(2*N, dtype=np.int64)
        cA = self.A @ self.pw
        order = np.argsort(cA)
        self.sA = cA[order]; self.oA = order
        dA = self.A.sum(1); dB = self.B.sum(1)
        I1=[];I2=[];IR=[];CO=[]
        # group by degree
        for d1 in np.unique(dA):
            for d2 in np.unique(dB):
                if d1 + d2 - 2 > rmax: continue
                i1 = np.where(dA == d1)[0]; i2 = np.where(dB == d2)[0]
                for l in range(N):
                    a1 = self.A[i1][:, l]; b1 = self.A[i1][:, N+l]
                    a2 = self.B[i2][:, l]; b2 = self.B[i2][:, N+l]
                    co = np.outer(a1, b2) - np.outer(b1, a2)   # times -i
                    J1, J2 = np.nonzero(co)
                    if len(J1) == 0: continue
                    code = (self.A[i1[J1]] @ self.pw) + (self.B[i2[J2]] @ self.pw) - self.pw[l] - self.pw[N+l]
                    pos = np.searchsorted(self.sA, code)
                    pos = np.minimum(pos, len(self.sA)-1)
                    ok = self.sA[pos] == code
                    assert ok.all() or filtA is not None
                    I1.append(i1[J1][ok]); I2.append(i2[J2][ok]); IR.append(self.oA[pos][ok]); CO.append(co[J1, J2][ok])
        self.i1 = np.concatenate(I1); self.i2 = np.concatenate(I2); self.ir = np.concatenate(IR)
        self.co = -1j*np.concatenate(CO).astype(float)
        self.nA = len(self.A)

    def br0(self, f, g):
        """f, g shape (n,) + rest ; bilinear bracket"""
        rest = f.shape[1:]
        f2 = f.reshape(f.shape[0], -1); g2 = g.reshape(g.shape[0], -1)
        out = np.zeros((self.nA, f2.shape[1]), complex)
        for m in range(f2.shape[1]):
            t = self.co * f2[self.i1, m] * g2[self.i2, m]
            out[:, m] = np.bincount(self.ir, t.real, self.nA) + 1j*np.bincount(self.ir, t.imag, self.nA)
        return out.reshape((self.nA,) + rest)

    def bracket(self, f, g):
        """with derivatives: arrays (n, nS, 1+np)"""
        npar = f.shape[2]-1
        out = np.zeros((self.nA, f.shape[1], npar+1), complex)
        out[:, :, 0] = self.br0(f[:, :, 0], g[:, :, 0])
        for i in range(1, npar+1):
            out[:, :, i] = self.br0(f[:, :, i], g[:, :, 0]) + self.br0(f[:, :, 0], g[:, :, i])
        return out

def star(f):
    """||.||_* over the sample set: (n,nS,1+np) -> (n,)"""
    return np.abs(f).max(axis=1).sum(axis=1)

class Flow:
    def __init__(self, N, lam, dlam, C0, rmax, filt=None, degmin=4):
        """lam: (nS,N), dlam: (nS,N,np)"""
        self.N=N; self.C0=C0; self.rmax=rmax; self.A_=2*C0+6
        self.alg = Alg(N, range(degmin, rmax+1), range(degmin, rmax+1), rmax, filt, filt)
        G = self.alg.A
        self.G = G
        self.deg = G.sum(1)
        self.l = G[:, N:] - G[:, :N]                 # alpha' - alpha
        j = np.arange(1, N+1)
        self.j = j
        self.e = self.l @ (j**2)
        self.d = G[:, N:] + G[:, :N]
        self.Pi = np.prod(j[None, :].astype(float)**self.d, axis=1)
        self.fast = np.abs(self.e) >= 2*C0*self.deg
        self.D = self.l @ lam.T                     # (n,nS)
        self.dD = np.einsum('gj,sjp->gsp', self.l, dlam)
        # (7)
        assert (np.sign(self.D[self.fast]) == np.sign(self.e[self.fast])[:, None]).all()
        assert (np.abs(self.D[self.fast]) >= 0.5*np.abs(self.e[self.fast])[:, None]).all()
        self.sg = np.where(self.fast, np.sign(self.e), 0)

    def F(self, P):
        return -1j*self.sg[:, None, None]*P

    def lin(self, P):
        """- 1_fast |D| P with product rule"""
        out = np.empty_like(P)
        aD = self.sg[:, None]*self.D
        daD = self.sg[:, None, None]*self.dD
        out[:, :, 0] = -aD*P[:, :, 0]
        out[:, :, 1:] = -aD[:, :, None]*P[:, :, 1:] - daD*P[:, :, :1]
        return out

    def rhs(self, P):
        return self.lin(P) + self.alg.bracket(P, self.F(P))

    def w(self, t, rho):
        return (np.exp(-self.A_*t)*rho)**(self.deg-2.0)*np.exp(t*np.abs(self.e)/4)

    def Y(self, P, wt, rfac=None):
        """vector over k of k^3 sum d_k w ||P||_* Pi^{-3/2}"""
        x = wt*star(P)*self.Pi**-1.5
        if rfac is not None: x = x*rfac
        return self.j**3.0*(x @ self.d)
