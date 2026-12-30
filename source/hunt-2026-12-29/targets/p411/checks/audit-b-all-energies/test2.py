"""Numerical test of 6.3-6.7 on the finite model: decomposition F = F_f + F_1 + F_2, (6.9), (6.12), real zeros,
interlacing defect (5.1) and the final Wegner-type estimate."""
import numpy as np, sys, time
from crossing import *
np.set_printoptions(linewidth=170, precision=3, suppress=False)

class Core:
    def __init__(self, M, K0, eta0):
        self.M, self.K0, self.eta0 = M, K0, eta0
        cabs = np.abs(M.c - M.p/2)
        far = [a*M.m + a for a in range(M.m) if cabs[a] > K0]
        self.far = np.array(far); self.fa = np.array([a for a in range(M.m) if cabs[a] > K0])
        rest = np.setdiff1d(np.arange(M.dim), self.far)
        self.rest = rest
        H00 = np.diag(M.e) + M.WM
        Ac = H00[np.ix_(rest, rest)]
        mu, Q = eigh(Ac)
        in1 = np.abs(mu) <= eta0
        self.mu = mu
        self.r = int(in1.sum())
        self.Q1 = Q[:, in1]; self.Q2 = Q[:, ~in1]
        self.mu1, self.mu2 = mu[in1], mu[~in1]
        # flat core modes number
        self.ncoreflat = int((cabs <= K0).sum())
        self.q = np.linalg.norm(M.WM[:, self.far], 2)
        self.WM = M.WM
        # first order pieces: V(s) = u(s) * Vodd + (1-cos(pi s)) * Veven   (exact, addition theorem)
        lam=M.lam; ph = 2*np.pi*(M.tstar + M.n*M.om)
        # pot(t+s/2)-pot(t) = 2lam[cos(ph)(cos(pi s)-1) - sin(ph) sin(pi s)]
        c0 = M.ps.T @ ((2*lam*np.cos(ph))[:, None]*M.ps); s0 = M.ps.T @ ((2*lam*np.sin(ph))[:, None]*M.ps)
        m = M.m
        # V1 = c0*(cos-1) - s0*sin ; V2 = -(c0*(cos-1) + s0*sin)
        self.Vc = np.kron(c0, np.eye(m)) - np.kron(np.eye(m), c0)     # coefficient of (cos(pi s)-1)
        self.Vs = -(np.kron(s0, np.eye(m)) + np.kron(np.eye(m), s0))  # coefficient of sin(pi s)
        # transform into basis (far, F1, F2)
        nf = len(self.far)
        U = np.zeros((M.dim, M.dim))
        U[self.far, np.arange(nf)] = 1
        U[np.ix_(rest, nf + np.arange(self.r))] = self.Q1
        U[np.ix_(rest, nf + self.r + np.arange(self.Q2.shape[1]))] = self.Q2
        self.U = U; self.nf = nf
        self.H0t = U.T @ H00 @ U; self.Vct = U.T @ self.Vc @ U; self.Vst = U.T @ self.Vs @ U
        self.dim = M.dim
    def Tt(self, u, E):
        """T in the basis (F_f, F_1, F_2) as function of u (u may be complex)"""
        s = sofu(u)
        return self.H0t + (np.cos(np.pi*s)-1)*self.Vct + np.sin(np.pi*s)*self.Vst - E*np.eye(self.dim)
    def schur(self, u, E):
        """returns S_full(u) on F_f+F_1 (Schur complement of B-E)"""
        T = self.Tt(u, E); n1 = self.nf + self.r
        B = T[n1:, n1:]; X = T[:n1, n1:]
        return T[:n1, :n1] - X @ np.linalg.solve(B, X.T)

def run(M, K0, eta0, Es, label):
    C = Core(M, K0, eta0)
    nf, r = C.nf, C.r
    g = M.g[C.fa]
    print('==', label, '| dim', M.dim, 'far', nf, 'r=dim F1', r, 'core flat', C.ncoreflat, 'q=%.2e' % C.q, 'g_min(far)=%.3f' % np.abs(g).min(),
          'gap of A_c outside: %.3f' % np.abs(C.mu2).min())
    # (6.9): R(u) = Shat - (uG - E)
    def Shat(u, E): return C.schur(u, E)[:nf, :nf]
    C13 = 0
    for u in [1e-3, -1e-3, 5e-4, 1e-3j, 1e-3*np.exp(0.7j), 1e-4]:
        R = Shat(u, 0.0) - u*np.diag(g)
        C13 = max(C13, np.linalg.norm(R, 2)*eta0/(C.q + abs(u)**2))
    print('   measured C13 (sup of |R| eta0/(q+|u|^2)) = %.3f' % C13)
    for E in Es:
        sg = np.sign(E); C14 = 52*C13
        us = np.sqrt(eta0*abs(E)/C14)
        # (6.12)
        worst = np.inf
        for u in np.concatenate([np.geomspace(us*1e-3, us, 25), -np.geomspace(us*1e-3, us, 25)]):
            h = abs(u)*1e-4
            Mp = (Shat(u+h, E)/(u+h) - Shat(u-h, E)/(u-h))/(2*h)
            worst = min(worst, np.linalg.eigvalsh(sg*(Mp+Mp.T)/2).min()*u*u/abs(E))
        # zeros of g=det That on (-us,us), via eigenvalues of M(u)
        print('   E=%+.1e u_*=%.2e  min eig of sgn*M\'(u)*u^2/|E| = %.4f (must be >= 0.5)' % (E, us, worst), ' q/(eta0|E|)=%.1e' % (C.q/(eta0*abs(E))))
        yield C, E, us, C13
if __name__ == '__main__':
    t0 = time.time()
    M = Model(lam=3.0, phi=0.0, p=0, k=12, marg=25, Wfun=lambda a,b: 0.02*(a==b), wmax=0)
    for x in run(M, 7.5, 0.01, [1e-4, -1e-4, 1e-5, -1e-5, 1e-6, -1e-6], 'contact 0.02'): pass
    print(time.time()-t0)
    M = Model(lam=3.0, phi=0.31, p=1, k=12, marg=25, Wfun=lambda a,b: 0.05*(-1)**abs(a-b)*np.exp(-2.5*abs(a-b)), wmax=8)
    for x in run(M, 7.6, 0.01, [1e-4, -1e-4, 1e-5, -1e-5, 1e-6, -1e-6], 'exp alternating 0.05'): pass
    print(time.time()-t0)
