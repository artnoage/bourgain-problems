"""Test 6. Labels on moving slices: E_J int lambda |D_t T_J|^2 dy at n_0 (first estimate (17.1)), E_J int_{n_0}^{n_0+1} int lambda |T_J'|^2, the Lipschitz constant sup|U_J'|,
as functions of the number N of labels, #J = nJ fixed. Scheme of moving.py (Crank--Nicolson, second order), forward part once for all J, central differences in t.
f_i(t,y) = sum over dyadic scales k and arcs q of 2^{-k} psi(2^k y - q - b_k t), only if i is one of the M labels of the scale k (disjoint random sets S_k); so every place sees at most (scales) x M labels."""
import numpy as np, sys, time
from law import Psi, eta, batch_tri
from fd import tri_periodic
from moving import d1
class Fwd:
    def __init__(self, t, Ny, dn, n_a, n0, nS, flow, fam):
        eps, k, om, ph = flow; y = (np.arange(Ny)+0.5)/Ny; h = 1/Ny; self.h = h; self.dn = dn; self.y = y
        z = 2*np.pi*np.outer(y, k)+om*t+ph
        lam = 1+(eps*np.cos(z)).sum(1); Mt = (eps*om*np.cos(z)/(2*np.pi*k)).sum(1); v = -Mt/lam
        G = fam(t, y); w = np.sqrt(lam); s = 0.0; al = np.ones(Ny); self.v0 = np.abs(v).max(); self.lmin = lam.min(); self.lmax = lam.max(); self.gmax = np.abs(G).max()*np.sqrt(G.shape[1])
        lap = lambda f: (np.roll(f, -1, 0)-2*f+np.roll(f, 1, 0))/h**2; one = np.ones(Ny)/h**2
        def newton(r, beta, w):
            for _ in range(30):
                res = r-w*w+beta*lap(w); dw = tri_periodic(-beta*one, 2*w+2*beta*one, -beta*one, res); w = w+dw
                if np.abs(dw).max() < 1e-14: break
            return w
        def cons(X, hs, w, rate=0.0, src=0.0):
            c = 1/w; cf = (np.sqrt(c*np.roll(c, -1)))**3; up = cf/h**2; lo = np.roll(cf, 1)/h**2; q = w*w
            ap = lambda V: (up*(np.roll(V, -1, 0)-V).T).T-(lo*(V-np.roll(V, 1, 0)).T).T
            r = X+hs/2*(ap((q*X.T).T)-rate*X)+hs*src
            return tri_periodic(-hs/2*lo*np.roll(q, 1), 1+hs/2*((up+lo)*q+rate), -hs/2*up*np.roll(q, -1), r)
        self.lev = []; Qb = None; steps = int(round((nS-n_a)/dn))
        for n in n_a+dn*np.arange(steps+1):
            s1 = np.exp(n); hs = s1-s; wm = newton(w*w+hs/4*lap(w), hs/4, w); w1 = newton(w*w+hs/2*lap(w), hs/2, wm)
            c = 1/wm; cp = d1(c, h); di = 0.5*c/h**2; dr = -1.5*cp/(2*h); L = lambda f: di*(np.roll(f, -1)-2*f+np.roll(f, 1))+dr*(np.roll(f, -1)-np.roll(f, 1))
            v = tri_periodic(-hs/2*(di-dr), 1+hs*di, -hs/2*(di+dr), v+hs/2*L(v)); Q0 = (G**2).sum(1)/al
            both = cons(np.column_stack([al, G]), hs, wm); al = both[:, 0]; G = both[:, 1:]; Q1 = (G**2).sum(1)/al
            if Qb is not None: sm = 0.5*(s+s1); Qb = cons(Qb, hs, wm, 24/sm, 24/sm*0.5*(Q0+Q1))
            elif n >= n0-3-1e-9: Qb = Q1.copy()
            w = w1; s = s1
            if n >= n0-1e-9:
                c = 1/w; l = np.sqrt(s*c); g = (G.T/al).T; Dg = (l*d1(g, h).T).T; Z = 2*al*(Dg**2).sum(1)
                self.lev.append(dict(n=n, c=c, v=v.copy(), al=al.copy(), g=g, Dg=Dg, S=Q1+Qb, Del=0.5*(Z+24*(Qb-Q1)), l=l, a=l*d1(np.log(c), h)))
    def back(self, xi, A, K1, kap):
        """xi: labels x samples; all samples at once. returns T(n_0), T'(n) for n in [n_0,n_0+1], sup|U'|, sup|u|"""
        A1 = K1*A; h = self.h; dn = self.dn; L_ = self.lev; K = xi.shape[1]; Ny = len(self.y); u = np.zeros((Ny, K)); mxU = 0; mxu = 0; Tps = []
        P = [None, None]; ph1 = L_[-1]['g']@xi; xd1 = L_[-1]['Dg']@xi
        for j in range(len(L_)-2, -1, -1):
            X, Y = L_[j], L_[j+1]; ph0 = X['g']@xi; xd0 = X['Dg']@xi; av = lambda q: 0.5*(X[q]+Y[q])
            c, l, a, S, De, al = (av(q) for q in ('c', 'l', 'a', 'S', 'Del', 'al')); s = np.exp(0.5*(X['n']+Y['n'])); ph = 0.5*(ph0+ph1); xDg = 0.5*(xd0+xd1)
            D = lambda f: (l*d1(f, h).T).T; P0, P1, P2 = Psi(ph, A); DP = (D(al)*P0.T).T+(al*(P1*xDg).T).T; DS = D(S)
            cf = np.sqrt(c*np.roll(c, -1)); up0 = (s*cf/h**2)[:, None]; lo0 = (s*np.roll(cf, 1)/h**2)[:, None]; un = u.copy(); e_ = (l/(2*h))[:, None]
            for it in range(4):
                um = 0.5*(u+un); et, e1, e2 = eta(um, A1); Th = e1*(al*P0.T).T+(0.5*kap*S)[:, None]; Thu = e2*(al*P0.T).T
                DyT = e1*DP+(0.5*kap*DS)[:, None]; b = (-2*(DyT-a[:, None]*Th)-Thu*D(um))*e_; up = up0*(1-Th); lo = lo0*(1-Th); rate = kap*De[:, None]
                src = -et*(al*(P2*xDg**2).T).T; ap = up*(np.roll(u, -1, 0)-u)-lo*(u-np.roll(u, 1, 0))+b*(np.roll(u, -1, 0)-np.roll(u, 1, 0))-rate*u
                un = batch_tri(-dn/2*(lo-b), 1+Th+dn/2*(up+lo+rate), -dn/2*(up+b), (1+Th)*u+dn/2*ap+dn*src)
            u = un; ph1, xd1 = ph0, xd0; al = X['al']; F = eta(u, A1)[0]*(al*Psi(ph0, A)[0].T).T+(0.5*kap*X['S'])[:, None]*u; Up = F+u
            mxU = max(mxU, np.abs(Up).max()); mxu = max(mxu, np.abs(u).max())
            if X['n'] <= L_[0]['n']+1+1e-9: Tps.append(Up-(al*ph0.T).T)
        Tp = Tps[-1]; mean = Tp.sum(0)*h; T = (np.cumsum(Tp, 0)-0.5*Tp)*h-np.outer(self.y, mean); lam = 1/L_[0]['c']**2
        # normalisation of T: int lambda T dy is constant in s and = 0 for large s, because d/ds int lambda T = 0 (lambda-weighted mean)
        T = T-(lam@T)/lam.sum(); phm = np.abs(L_[0]['g']@xi)
        return T, Tp, Tps, mxU, mxu, np.abs(mean).max(), phm
def family(NL, M, scales, rng):
    sets = rng.permutation(NL)[:M*len(scales)].reshape(len(scales), M)      # disjoint sets: every label has slope +-1 at one scale
    b = rng.uniform(-1, 1, len(scales)); off = rng.uniform(0, 1, len(scales)); sgn = rng.choice([-1, 1], (len(scales), M))
    def G(t, y):
        H = np.zeros((len(y), NL))
        for q, k in enumerate(scales):                      # y-slope: profile with values in [-1,1], |slope| = 1 on most of the arc; t-slope = -b * y-slope
            x = 2.0**k*(y-b[q]*t)+off[q]; p = np.tanh(3*np.sin(2*np.pi*x))/np.tanh(3)
            for i, m in enumerate(sets[q]): H[:, m] += sgn[q, i]*p
        return H/np.sqrt(NL)
    return G
def slope_bound(G, ts, y, NL): return max(np.abs(G(t, y)).max()*np.sqrt(NL) for t in ts)
if __name__ == '__main__':
    nJ, M, A, K1, kap = 6, 2, 2.0, 4.0, 0.1; Ny, dn, dt = 256, 0.02, 1e-3; tot = 480; Kb = 96
    flow = (np.array([0.35, 0.3, 0.25]), np.array([1., 3., 7.]), np.array([1.0, -2.0, 6.0]), np.array([0.3, 2.0, 4.1]))
    for NL in (12, 24, 48, 96, 192):
        rng = np.random.default_rng(7); om = []; tp = []; mU = mu = mm = 0; act = 0; t0 = time.time(); lg = []
        for rep in range(tot//Kb):                          # a new family for every batch of samples
            scales = [0, 1, 2, 3]; fam0 = family(NL, M, scales, rng); y = (np.arange(4096)+0.5)/4096; sb = slope_bound(fam0, (0.3, 0.7), y, NL)
            fam = lambda t, y: fam0(t, y)/max(1.0, sb); xi = np.zeros((NL, Kb))
            for q in range(Kb): xi[rng.choice(NL, nJ, replace=False), q] = np.sqrt(NL)
            R = [Fwd(0.37+e*dt, Ny, dn, -14.0, -8.0, 4.0, flow, fam) for e in (-1, 0, 1)]; B = [r.back(xi, A, K1, kap) for r in R]
            h = 1/Ny; X = R[1].lev[0]; lam = 1/X['c']**2; dT = (B[2][0]-B[0][0])/(2*dt)+(X['v']*B[1][1].T).T
            om.append((lam@dT**2)*h); tp.append(sum((1/L['c']**2)@Tp**2*h for L, Tp in zip(R[1].lev, B[1][2][::-1]))*dn); mU = max(mU, B[1][3]); mu = max(mu, B[1][4]); mm = max(mm, B[1][5]); act = max(act, B[1][6].max())
        om = np.concatenate(om); tp = np.concatenate(tp)
        print(f'N={NL:3d} nJ={nJ} M={M} A={A} kappa={kap} K1={K1} samples {len(om)}: E_J int lambda|D_t T_J|^2 (n_0) = {om.mean():.3e} +- {om.std()/len(om)**.5:.1e}; E_J int int lambda|T_J\'|^2 = {tp.mean():.3e} +- {tp.std()/len(tp)**.5:.1e}; '
              f'max|U_J\'| {mU:.2f}, max|u| {mu:.3f} (A_1 = {A*K1}), max|phat_J(n_0)| {act:.2f}, max|int T\'| {mm:.1e}, |v_0|<={R[1].v0:.2f}, lambda_0 in [{R[1].lmin:.2f},{R[1].lmax:.2f}] [{time.time()-t0:.0f}s]', flush=True)
