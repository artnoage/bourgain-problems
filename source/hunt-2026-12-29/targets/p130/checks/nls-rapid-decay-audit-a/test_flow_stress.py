"""Test 2: stress test of (8) for the majorant system
      p_g' = -1_fast |D_g| p_g + sum_l sum_{g',g''} d_l(g') d_l(g'') p_{g'} p_{g''} 1_{g'' fast}
 (all monomials, also not gauge invariant, also odd degrees), started from dense / sparse random p >= 0.
 The proof of (8) (and my second derivation) bounds exactly this system.  Claims tested:
   Y(t) = sup_k k^3 sum d_k w_g(t) p_g(t) Pi^{-3/2}  is nonincreasing if Y(0) <= 3/2;  Y(1) <= 2 eps.
 Then: how small may A be before monotonicity fails (to see that the test has content)."""
import numpy as np, sys
from flow import *
rng = np.random.default_rng(5)
N = 3; rmax = 8; C0 = 1.5
j = np.arange(1, N+1)
class Maj(Flow):
    def __init__(self, N, C0, rmax):
        lam = (j**2 + rng.uniform(-C0, C0, N))[None, :]
        super().__init__(N, lam, np.zeros((1, N, 0)), C0, rmax)
        al = self.alg
        d1 = self.d
        # absolute coefficients d_l d_l : recompute l from the codes
        self.ab = None
    def build(self):
        al = self.alg
        G = self.G; N = self.N
        s = G[al.i1]+G[al.i2]-G[al.ir]
        l = np.argmax(s[:, :N], axis=1)
        self.co = (self.d[al.i1, l]*self.d[al.i2, l]).astype(float)
    def rhsm(self, p):
        al = self.alg
        q = p*self.fast
        t = self.co*p[al.i1]*q[al.i2]
        return -np.where(self.fast, np.abs(self.D[:, 0]), 0)*p+np.bincount(al.ir, t, len(p))
    def Ym(self, p, w): return (self.j**3.0*((w*p*self.Pi**-1.5) @ self.d))
m = Maj(N, C0, rmax); m.build()
print("monomials", len(m.G), "triples", len(m.alg.i1), "fast", m.fast.sum(), "C0", C0, "A", m.A_)
def run(p, A, rho, nt=400):
    m.A_ = A
    Y = [m.Ym(p, m.w(0, rho)).max()]; dt = 1/nt
    for it in range(nt):
        k1 = m.rhsm(p); k2 = m.rhsm(p+dt/2*k1); k3 = m.rhsm(p+dt/2*k2); k4 = m.rhsm(p+dt*k3)
        p = p+dt/6*(k1+2*k2+2*k3+k4); Y.append(m.Ym(p, m.w((it+1)*dt, rho)).max())
        if not np.isfinite(Y[-1]) or Y[-1] > 1e6: return np.array(Y)
    return np.array(Y)
A0 = 2*C0+6
for kind in ["dense", "fast only", "few", "low modes"]:
    for eps in [0.125, 0.5, 1.0, 1.5]:
        worst = 0; wm = -np.inf
        for rep in range(3):
            x = rng.exponential(size=len(m.G))
            if kind == "fast only": x *= m.fast
            if kind == "few": x *= rng.uniform(size=len(x)) < 0.02
            if kind == "low modes": x *= np.where(m.d[:, 2] <= 1, 1, 0.0)
            x *= m.Pi**1.5/np.array([1.0]*len(x))*rng.uniform(0.2, 1)**m.deg
            p = x/m.Ym(x, 1.0*np.ones(len(x))).max()*eps     # rho = 1
            Y = run(p, A0, 1.0)
            worst = max(worst, Y.max()/eps); wm = max(wm, np.diff(Y).max())
        print(f"{kind:10s} eps={eps}: max_t Y/eps = {worst:.6f}, largest increment {wm:.2e}")
print("smaller A (monotonicity must fail at some point if the inequality has content):")
for A in [A0, 6, 4, 3, 2, 1, 0.5, 0]:
    x = rng.exponential(size=len(m.G))*m.Pi**1.5*0.5**m.deg
    p = x/m.Ym(x, np.ones(len(x))).max()*0.5
    Y = run(p, A, 1.0)
    print(f"  A={A}: max Y/eps = {Y.max()/0.5:.4f}")
