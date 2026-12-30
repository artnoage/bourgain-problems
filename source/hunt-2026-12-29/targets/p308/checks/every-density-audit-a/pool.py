# Sample generator for a cell with the law of Section 6.4 (own code).  Everything is computed without cancellation:
# b_v = B(psi^s + (A°)^{-1} h),  E + p^T (A°)^{-1} p - c_s = phi_v^T h,  so double precision is enough even if sigma ~ 1e-14.
# F = union of v_k + Cset (v_k = values of the design); Cset = [-del,del] minus gaps +-del 2^-n [1-g_n,1], g_n -> 0:
# gaps on all scales at every v_k, density one at v_k.
import numpy as np, math, sys
import scipy.sparse as sp, scipy.sparse.linalg as sla
from multiprocessing import Pool
from geom import Shape, nb, CORN

class Design:
    def __init__(self, L, K, nu, E=0.0, a=1.3, q=3, g0=0.3, wfac=0.1, wpow=2, ks=None, us=None):
        self.L, self.K, self.nu, self.E, self.q = L, K, nu, E, q
        self.sh = Shape(L, ks if ks else {c: K for c in CORN})
        th = math.acos((E-a)/4)
        C = np.array([math.cos(th*(j-q/2)) for j in range(q)])
        s = [np.sign(C[j]*C[(j+1) % q]) for j in range(q)]
        f = [0.5*sum((-1)**i*s[(j+i) % q] for i in range(q)) for j in range(q)]
        self.C, self.f = C, f
        best = None
        for u in (us if us is not None else np.linspace(-0.2, 0.2, 41)):
            nrm = self._setup(u)
            if best is None or nrm < best[0]: best = (nrm, u)
        self.nrm = self._setup(best[1]); self.u = best[1]
        self.eps = math.exp(-nu*L); self.sig = self.eps**2; self.s0 = self.eps**1.5
        self.w = {x: wfac*L**(-wpow)*math.exp(-2*nu*(L-max(abs(x[0]), abs(x[1])))) for x in self.sh.V}
        self.w['wb'] = 0
        # F
        vals = sorted(set(round(self.v0[x], 12) for x in Shape(L, {c: K for c in CORN}).V if x in self.v0))
        uniq = []
        for v in vals:
            if not uniq or v-uniq[-1] > 1e-9: uniq.append(v)
        self.vals = np.array(uniq)
        gap = np.diff(self.vals).min() if len(uniq) > 1 else 1
        self.dl = min(0.1, gap/2.05)
        self.g0 = g0
        nmax = int(math.log2(self.dl/(1e-4*self.sig)))+2
        self.gn = np.array([g0/(1+0.1*n) for n in range(nmax)])
        r = self.dl*2.0**(-np.arange(nmax))
        lo = r[1:]; hi = r[:-1]*(1-self.gn[:-1])           # positive intervals [r_{n+1}, r_n(1-g_n)]
        self.loc = np.concatenate([np.stack([-hi, -lo], 1), np.array([[-r[-1], r[-1]]]), np.stack([lo, hi], 1)])
        c0 = self.v0[(0, 0)]; self.c0 = c0
        iv = [self.loc]
        far = self.loc[np.abs(self.loc).max(1) > self.dl*2.0**-9]
        core = np.array([[-far[far > 0].min(), far[far > 0].min()]])
        for v in self.vals:
            if abs(v-c0) > 1e-9: iv.append(np.concatenate([far, core])+(v-c0))
        self.iv = np.concatenate(iv)
        self.NN = nb((0, 0))
        hs = self.h(np.array([1e-3j*self.sig]))[0]
        self.cPhi = hs.imag/math.pi; self.cN = self.cPhi/2
    def _setup(self, u):
        L, nu, q = self.L, self.nu, self.q
        def ph(x):
            j = (x[0]+x[1]+1) % q
            return math.exp(-nu*max(abs(x[0]), abs(x[1])))*self.C[j]*math.exp(u*self.f[j])
        p0 = ph((0, 0))
        Q = self.sh.V if self.sh.ks == {c: self.K for c in CORN} else Shape(L, {c: self.K for c in CORN}).V
        self.psi = {}
        for x in Q:
            for y in [x]+nb(x):
                if y not in self.psi: self.psi[y] = ph(y)/p0
        self.v0 = {x: self.E-sum(self.psi[y] for y in nb(x))/self.psi[x] for x in Q}
        sh = self.sh
        self.Vos = [x for x in sh.Vo if x != (0, 0)]
        self.io = {x: i for i, x in enumerate(self.Vos)}
        self.iz = {z: i for i, z in enumerate(sh.Z)}
        r, c = [], []
        for x in self.Vos:
            for y in nb(x):
                if y in self.io: r.append(self.io[x]); c.append(self.io[y])
        n = len(self.Vos)
        self.A0 = sp.csc_matrix((np.ones(len(r)), (r, c)), shape=(n, n))
        self.Bm = np.zeros((len(sh.Z), n))
        self.AZ = np.zeros((len(sh.Z),)*2)
        for z in sh.Z:
            for y in nb(z):
                if y in self.io: self.Bm[self.iz[z], self.io[y]] = 1
                if y in self.iz: self.AZ[self.iz[z], self.iz[y]] = 1
        self.v0o = np.array([self.v0[x]-self.E for x in self.Vos]); self.v0z = np.array([self.v0[z]-self.E for z in sh.Z])
        self.psio = np.array([self.psi[x] for x in self.Vos]); self.psiz = np.array([self.psi[z] for z in sh.Z])
        lu = sla.splu((self.A0+sp.diags(self.v0o)).tocsc())
        op = sla.LinearOperator((n, n), matvec=lu.solve, rmatvec=lambda y: lu.solve(y, trans='T'), dtype=float)
        return float(sla.svds(op, k=1, return_singular_vectors=False)[0])
    def h(self, z):
        """z relative to c° = v0(root); Im z > 0"""
        z = np.asarray(z, complex).ravel()
        G1 = np.zeros(z.shape, complex)
        for k in range(0, len(z), 2000):
            zz = z[k:k+2000, None]
            G1[k:k+2000] = 0.5*(np.log(self.iv[None, :, 1]-zz)-np.log(self.iv[None, :, 0]-zz)).sum(1)
        ww = np.exp(G1)
        return np.pi*(ww-1)/(ww+1)
    def inF(self, y):
        """membership of v_k + y in F, y relative"""
        y = abs(y)
        if y > self.dl: return False
        if y == 0: return True
        n = int(math.floor(math.log2(self.dl/y)))
        for m in (n-1, n, n+1):
            if 0 <= m < len(self.gn):
                r = self.dl*2.0**-m
                if r*(1-self.gn[m]) < y < r: return False
        return True
    def sample(self, rng):
        sh, w = self.sh, self.w
        def draw(wx):
            while True:
                y = rng.uniform(-wx, wx)
                if self.inF(y): return y
        NNs = set(self.NN)
        dz = np.array([draw(w[z]) for z in sh.Z])
        jx = {x: rng.uniform(-w[x], w[x]) for x in self.NN}
        while True:
            s = rng.uniform(-self.s0, self.s0)
            dl = {x: s/((1+s)*self.psi[x]) for x in self.NN}
            if not all(self.inF(dl[x]+jx[x]) for x in self.NN): continue
            cs = s*(self.c0-self.E)
            Ns = self.h(np.array([cs+1j*self.sig]))[0].imag/math.pi
            if Ns >= self.cN: break
        dev = np.array([jx[x] if x in NNs else draw(w[x]) for x in self.Vos])       # v - v0(s)
        pot = self.v0o+dev
        for x in self.NN: pot[self.io[x]] += dl[x]
        psis_o, psis_z = (1+s)*self.psio, (1+s)*self.psiz
        lu = sla.splu((self.A0+sp.diags(pot)).tocsc())
        hv = self.Bm.T@psis_z-dev*psis_o
        df = lu.solve(hv)
        phi = psis_o+df
        b = self.Bm@phi
        cal = phi@hv
        X1 = lu.solve(self.Bm.T)
        S = self.AZ+np.diag(self.v0z+dz)-self.Bm@X1
        return (S+S.T)/2, b/self.eps, cal/self.sig, cs, Ns

_D = None
def _init(D):
    global _D
    _D = D
def _job(a):
    seed, n = a
    rng = np.random.default_rng(seed)
    return [_D.sample(rng) for _ in range(n)]
def make_pool(D, ns, seed=0, procs=8):
    ch = 25
    with Pool(procs, initializer=_init, initargs=(D,)) as p:
        out = [t for r in p.map(_job, [(seed*100003+i, ch) for i in range((ns+ch-1)//ch)]) for t in r]
    return [np.array([o[k] for o in out]) for k in range(5)]

if __name__ == '__main__':
    import time
    L, K, nu = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    D = Design(L, K, nu)
    print('L', L, 'K', K, 'nu', nu, 'eps %.2e sigma %.2e s0 %.2e' % (D.eps, D.sig, D.s0), 'values', len(D.vals), 'del %.3g' % D.dl,
          '||A0^-1|| %.3g (u=%.3f)' % (D.nrm, D.u), 'c_Phi %.3f' % D.cPhi, 'intervals', len(D.iv), 'c0 %.4f' % D.c0)
    t = time.time(); P = make_pool(D, 200, procs=4); print('time for 200 samples %.1f' % (time.time()-t), P[0].shape, 'median cal/sigma %.3g' % np.median(abs(P[2])), 'median |b|/eps %.3g' % np.median(np.linalg.norm(P[1], axis=1)))
