#!/usr/bin/env python3
"""Numerical illustration (evidence only) of Theorem 6.3 (cell inequality) at small sizes.

For a fixed exterior (Theta: complex symmetric, Im Theta >= 0, any norm) t is linear in r in C^Z.  So the best
constant in  E|mu||t|^2 <= theta E|t|^2  for this Theta is the largest generalized eigenvalue of the two
sample covariance matrices.  We print it for random exteriors, and for exteriors found by a random search that
tries to make it large; the value of the search is confirmed with fresh samples.
F has a Cantor-like structure (gaps on all scales down to 1e-6) near the reference potential c0.
"""
import sys
import numpy as np
from scipy.linalg import eigh
rng = np.random.default_rng(77)
K = 3; E = 0.3; a = 1.1; q = 7
th = np.arccos((E-a)/4); C = np.cos(th*(np.arange(q)-q/2))
s_ = np.sign(C*np.roll(C, -1)); fj = 0.5*sum((-1)**i*np.roll(s_, -i) for i in range(q))
nb = lambda s: [(s[0]+1, s[1]), (s[0]-1, s[1]), (s[0], s[1]+1), (s[0], s[1]-1)]
def prof(nu, u, x):
    j = (x[0]+x[1]+1) % q; return np.exp(-nu*max(abs(x[0]), abs(x[1])))*C[j]*np.exp(u*fj[j])

def cantor(c0, depth):
    """intervals of a fat Cantor set on [c0-0.5,c0+0.5]; the gap of level n in an interval of length l has length 0.35*l*0.55^n"""
    iv = [(c0-0.5, c0+0.5)]
    for n in range(depth):
        new = []
        for lo, hi in iv:
            m = lo+(hi-lo)*(0.5+0.18*np.sin(7*n+len(new))); g = 0.35*(hi-lo)*0.55**n/2
            new += [(lo, m-g), (m+g, hi)]
        iv = new
    return np.array(iv)

class Cell:
    def __init__(self, L, nu, u, wfac, depth=11):
        self.L, self.nu = L, nu
        self.eps = np.exp(-nu*L); self.sg = self.eps**2; self.s0 = self.eps**1.5
        cs = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        V = [(x, y) for x in range(-L, L+1) for y in range(-L, L+1) if all(c[0]*x+c[1]*y <= 2*L-K for c in cs)]
        Vs = set(V); self.Vst = [s for s in V if s != (0, 0)]; self.ix = {s: k for k, s in enumerate(self.Vst)}
        self.Z = [self.ix[s] for s in self.Vst if any(t not in Vs for t in nb(s))]
        n = len(self.Vst); A = np.zeros((n, n))
        for s, i in self.ix.items():
            for t in nb(s):
                if t in self.ix: A[i, self.ix[t]] = 1
        self.A = A; self.N = [self.ix[s] for s in nb((0, 0))]
        self.psi = np.array([prof(nu, u, s)/prof(nu, u, (0, 0)) for s in self.Vst])
        v0 = lambda s: E-sum(prof(nu, u, y) for y in nb(s))/prof(nu, u, s)
        self.v0 = np.array([v0(s) for s in self.Vst]); c00 = v0((0, 0))
        dep = np.array([L-max(abs(s[0]), abs(s[1])) for s in self.Vst]); self.w = wfac*np.exp(-2*nu*dep)
        iv = cantor(c00, depth)
        # move c0 to a point of the set with a large density at the scales <= 2 eps
        best = None
        for x in np.concatenate([np.linspace(lo, hi, 7)[1:-1] for lo, hi in iv[np.argsort(iv[:, 0]-iv[:, 1])[:60]]]):
            d = min(np.clip(np.minimum(iv[:, 1], x+r)-np.maximum(iv[:, 0], x-r), 0, None).sum()/(2*r)
                    for r in self.eps*np.array([2, 1, .5, .2, .1, .03]))
            if best is None or d > best[0]: best = (d, x)
        self.dens = best[0]
        self.iv = iv+(c00-best[1]); self.c0 = c00
    def h(self, z):
        z = np.asarray(z, complex); g = np.zeros(z.shape, complex)
        for i in range(0, z.size, 2000):
            zz = z.ravel()[i:i+2000, None]
            g.ravel()[i:i+2000] = np.log((self.iv[None, :, 1]-zz)/(self.iv[None, :, 0]-zz)).sum(1)
        w = np.exp(0.5*g); return np.pi*(w-1)/(w+1)
    def samples(self, Th, m, ns, rng):
        """returns tau (rows: samples, |Z| columns), |mu|"""
        n = len(self.Vst); Z = self.Z; TAU = []; MU = []
        sv = np.linspace(-self.s0, self.s0, 401); cs = E+(1+sv)*(self.c0-E)
        Ns = self.h(cs+1j*self.sg).imag/np.pi; good = sv[Ns >= 0.1]
        R = np.zeros((n, 4)); R[self.N, range(4)] = 1; I4 = np.eye(4)
        base = (self.A-E*np.eye(n)).astype(complex); base[np.ix_(Z, Z)] -= Th
        for k in range(m):
            v = self.v0+self.w*rng.uniform(-1, 1, n)
            M = base.copy(); M[range(n), range(n)] += v
            g0 = np.linalg.solve(M, R).T                      # rows: G(x,.) for x in N
            for s in rng.choice(good, ns, replace=False):
                D = np.diag(s/((1+s)*self.psi[self.N])); gs = np.linalg.solve(I4+g0[:, self.N]@D, g0)
                pg = gs.sum(0); xi = E+pg[self.N].sum(); c = E+(1+s)*(self.c0-E)
                X = (xi-c)/self.sg; g = -1/(X+1j)
                TAU.append(g*pg[Z]/self.eps); MU.append((X, xi, c))
        X, xi, c = map(np.array, zip(*MU)); nn = self.h(c+1j*self.sg)
        with np.errstate(all="ignore"):
            hx = self.h(np.where(X.imag > 0, xi, 1j)); MU = abs((X+1j)/(X-1j)*(hx-nn)/(2j*nn.imag))
        MU = np.where(X.imag > 0, MU, 0.0)
        T = np.array(TAU); return T@(np.eye(len(Z))-1j*Th), np.array(MU)
    def ratio(self, Th, m, ns, rng):
        T, mu = self.samples(Th, m, ns, rng)
        T = T/np.sqrt((abs(T)**2).sum(1).mean())
        B = T.conj().T@T/len(mu); A_ = T.conj().T@(mu[:, None]*T)/len(mu)
        reg = 1e-9*np.trace(B).real*np.eye(B.shape[0])
        lam, U = eigh(A_, B+reg); return lam[-1], mu.mean()

def rand_theta(nz, rng, kind):
    if kind == 0: s1, s2 = 0.3, 0.3
    elif kind == 1: s1, s2 = 3.0, 1.0
    else: s1, s2 = 10**rng.uniform(-1, 3), 10**rng.uniform(-3, 2)
    X = rng.normal(size=(nz, nz)); X = s1*(X+X.T)/np.sqrt(2*nz)
    if kind == 2:
        d = 10**rng.uniform(-2, 2, nz); X = X*np.sqrt(d)[:, None]*np.sqrt(d)[None, :]
    rk = rng.integers(1, nz); Y = rng.normal(size=(nz, rk))*np.sqrt(s2/rk)
    return X+1j*Y@Y.T

if __name__ == "__main__":
    lines = []
    def say(s): print(s, flush=True); lines.append(s)
    for L, nu, wf in ((6, 0.75, 0.3), (8, 0.75, 0.3), (10, 0.75, 0.3)):
        c = Cell(L, nu, 0.05, wf); nz = len(c.Z)
        say(f"L={L} |V*|={len(c.Vst)} |Z|={nz} eps={c.eps:.1e} s0={c.s0:.1e} density of F near c0 (scales<=2eps) >= {c.dens:.2f}"
            f"  v0 in [{c.v0.min():.2f},{c.v0.max():.2f}] c0={c.c0:.2f}")
        for kind in (0, 1, 2):
            rs = [c.ratio(rand_theta(nz, rng, kind), 250, 4, rng) for _ in range(4)]
            say(f"  random exteriors, kind {kind}: best constants "+" ".join(f"{x[0]:.3f}" for x in rs)
                + "   mean |mu| "+" ".join(f"{x[1]:.3f}" for x in rs))
        best = (-1, None)
        for it in range(60 if L < 10 else 25):
            Th = rand_theta(nz, rng, 2) if best[1] is None or it % 3 == 0 else best[1]*10**rng.uniform(-.5, .5)+0.3*rand_theta(nz, rng, 2)*rng.uniform(0, 1)
            val = c.ratio(Th, 90, 3, np.random.default_rng(5))[0]
            if val > best[0]: best = (val, Th)
        val, mm = c.ratio(best[1], 600, 4, rng)
        say(f"  search for a bad exterior: {best[0]:.3f} with 270 samples; with fresh 2400 samples: {val:.3f} (mean |mu| {mm:.3f})")
    open("cell_out.txt", "w").write("\n".join(lines)+"\n")
