"""Numerical check of the energy identity (16.2) and of Theorem 22 for the nonlinear law on moving slices.
Data: M(t,y) = y + sum eps_k sin(2 pi k y + om_k t + ph_k)/(2 pi k), lambda_0 = M', v_0 = -M_t/M' (so d_t lambda_0 = -(v_0 lambda_0)').
f_i = sin(2 pi k_i y + nu_i t)/(2 pi k_i) b_i.  t-derivatives: central differences of three complete runs at t - dt, t, t + dt."""
import numpy as np, sys
from law import Psi, eta, batch_tri
from fd import tri_periodic
def d1(f, h): return (np.roll(f, -1, 0)-np.roll(f, 1, 0))/(2*h)
class Run:
    def __init__(self, t, N, dn, n_a, n0, nS, xi, A, K1, kap, par):
        eps, k, om, ph, b, kf, nu = par; y = (np.arange(N)+0.5)/N; h = 1/N; self.h = h
        z = 2*np.pi*np.outer(y, k)+om*t+ph
        lam = 1+(eps*np.cos(z)).sum(1); Mt = (eps*om*np.cos(z)/(2*np.pi*k)).sum(1); v = -Mt/lam
        G = b*np.cos(2*np.pi*np.outer(y, kf)+nu*t); al = np.ones(N); w = np.sqrt(lam); s = 0.0
        self.v0max = np.abs(v).max(); self.gmax = np.sqrt((G**2).sum(1)).max()
        lap = lambda f: (np.roll(f, -1, 0)-2*f+np.roll(f, 1, 0))/h**2
        one = np.ones(N)/h**2
        def newton(r, beta, w):
            for _ in range(30):
                res = r-w*w+beta*lap(w); dw = tri_periodic(-beta*one, 2*w+2*beta*one, -beta*one, res); w = w+dw
                if np.abs(dw).max() < 1e-14: break
            return w
        def cons(X, h_s, w, rate=0.0, src=0.0):          # Crank--Nicolson for d_s X = (c^3 (X/c^2)')' - rate X + src
            c = 1/w; cf = (np.sqrt(c*np.roll(c, -1)))**3; up = cf/h**2; lo = np.roll(cf, 1)/h**2; q = w*w
            ap = lambda V: ((up*(np.roll(V, -1, 0)-V).T).T if V.ndim == 1 else (up*(np.roll(V, -1, 0)-V).T).T)-(lo*(V-np.roll(V, 1, 0)).T).T
            r = X+h_s/2*(ap((q*X.T).T)-rate*X)+h_s*src
            return tri_periodic(-h_s/2*lo*np.roll(q, 1), 1+h_s/2*((up+lo)*q+rate), -h_s/2*up*np.roll(q, -1), r)
        self.lev = []; Qb = None; steps = int(round((nS-n_a)/dn)); ns = n_a+dn*np.arange(steps+1)
        for j, n in enumerate(ns):
            s1 = np.exp(n); hs = s1-s
            wm = newton(w*w+hs/4*lap(w), hs/4, w); w1 = newton(w*w+hs/2*lap(w), hs/2, wm)
            c = 1/wm; cp = d1(c, h)
            di = 0.5*c/h**2; dr = -1.5*cp/(2*h)
            L = lambda f: di*(np.roll(f, -1)-2*f+np.roll(f, 1))+dr*(np.roll(f, -1)-np.roll(f, 1))
            v = tri_periodic(-hs/2*(di-dr), 1+hs*di, -hs/2*(di+dr), v+hs/2*L(v))
            Q0 = (G**2).sum(1)/al
            G = cons(G, hs, wm); al = cons(al, hs, wm); Q1 = (G**2).sum(1)/al
            if Qb is not None:
                sm = 0.5*(s+s1); Qb = cons(Qb, hs, wm, 24/sm, 24/sm*0.5*(Q0+Q1))
            elif n >= n0-3-1e-9: Qb = Q1.copy()
            w = w1; s = s1
            if n >= n0-1e-9: self.lev.append(dict(n=n, c=1/w, v=v.copy(), al=al.copy(), G=G.copy(), Q=Q1, Qb=Qb.copy()))
        # backward: u
        A1 = K1*A; self.A1 = A1; u = np.zeros(N); L_ = self.lev; self.dn = dn
        def coef(D_):
            c = D_['c']; s = np.exp(D_['n']); l = np.sqrt(s*c); D = lambda f: (l*d1(f, h).T).T
            g = (D_['G'].T/D_['al']).T; ph = g@xi; Dg = D(g); xDg = Dg@xi; a = D(np.log(c)); S = D_['Q']+D_['Qb']
            Z = 2*D_['al']*(Dg**2).sum(1); return dict(c=c, s=s, l=l, D=D, ph=ph, xDg=xDg, a=a, S=S, Del=0.5*(Z+24*(D_['Qb']-D_['Q'])), al=D_['al'], g=g)
        def rhs(C, u):
            P0, P1, P2 = Psi(C['ph'], A); et, e1, e2 = eta(u, A1); al = C['al']; D = C['D']
            Th = e1*al*P0+0.5*kap*C['S']; Thu = e2*al*P0; DyT = e1*(D(al)*P0+al*P1*C['xDg'])+0.5*kap*D(C['S'])
            cf = np.sqrt(C['c']*np.roll(C['c'], -1)); up = C['s']*cf/h**2; lo = C['s']*np.roll(cf, 1)/h**2
            return Th, up*(1-Th), lo*(1-Th), (-2*(DyT-C['a']*Th)-Thu*D(u))*C['l']/(2*h), -et*al*P2*C['xDg']**2, kap*C['Del']
        Cn = coef(L_[-1]); L_[-1].update(u=u, C=Cn)
        for j in range(len(L_)-2, -1, -1):
            Cj = coef(L_[j]); un = u.copy(); avg = {k_: 0.5*(Cn[k_]+Cj[k_]) for k_ in ('c', 'l', 'ph', 'xDg', 'a', 'S', 'Del', 'al')}
            avg['s'] = np.exp(0.5*(L_[j]['n']+L_[j+1]['n'])); avg['D'] = lambda f, l=avg['l']: (l*d1(f, h).T).T
            for it in range(6):
                um = 0.5*(u+un); Th, up, lo, b_, src, rate = rhs(avg, um)
                ap = up*(np.roll(u, -1)-u)-lo*(u-np.roll(u, 1))+b_*(np.roll(u, -1)-np.roll(u, 1))-rate*u
                un2 = tri_periodic(-dn/2*(lo-b_), 1+Th+dn/2*(up+lo+rate), -dn/2*(up+b_), (1+Th)*u+dn/2*ap+dn*src)
                if np.abs(un2-un).max() < 1e-13: un = un2; break
                un = un2
            u = un; L_[j].update(u=u, C=Cj); Cn = Cj
        for D_ in L_:
            C = D_['C']; P0, P1, _ = Psi(C['ph'], A); et, e1, _ = eta(D_['u'], A1)
            D_['FF'] = et*C['al']*P0+0.5*kap*D_['u']*C['S']-C['al']*C['ph']; D_['Tp'] = D_['FF']+D_['u']
            D_['mean'] = D_['Tp'].sum()*h; lam = 1/C['c']**2
            T = (np.cumsum(D_['Tp'])-0.5*D_['Tp'])*h; T = T-D_['mean']*(np.arange(N)+0.5)*h      # primitive (the mean is a discretisation error)
            D_['T'] = T-(lam*T).sum()/lam.sum(); D_['et'] = et; D_['P0'] = P0; D_['P1'] = P1; D_['lam'] = lam

def check(N, dn, dt, xi, A, K1, kap, par, n_a=-16.0, n0=-9.0, nS=4.0, t=0.37, verbose=True):
    R = [Run(t+e*dt, N, dn, n_a, n0, nS, xi, A, K1, kap, par) for e in (-1, 0, 1)]; h = 1/N; m = R[1]
    dd = lambda key, j: (R[2].lev[j][key]-R[0].lev[j][key])/(2*dt)
    I1, I2, I3 = [], [], []; om = []; ens = []
    for j, D_ in enumerate(m.lev):
        C = D_['C']; v = D_['v']; vp = d1(v, h); lam = D_['lam']; W = C['s']/C['c']
        Dt = lambda key: dd(key, j)+(v*d1(D_[key], h).T).T
        w_ = Dt('T'); Du, DF = Dt('u'), Dt('FF'); FF, u = D_['FF'], D_['u']
        I1.append((W*(Du+0.75*vp*FF+0.25*vp*u)**2).sum()*h); I2.append((W*(DF+0.25*vp*FF+0.75*vp*u)**2).sum()*h)
        dG, da, dQ, dQb = Dt('G'), Dt('al'), Dt('Q'), Dt('Qb')
        Y = (D_['et']*D_['P0']-C['ph'])*da+(D_['et']*D_['P1']-1)*(dG@xi-C['ph']*da)+0.5*kap*u*(dQ+dQb)
        I3.append((W*(Y**2+vp**2*(FF**2+u**2))).sum()*h); om.append((lam*w_**2).sum()*h); ens.append(D_['n'])
    I1, I2, I3, om, ens = map(np.array, (I1, I2, I3, om, ens)); w = np.full(len(ens), dn)
    cum = lambda I: np.array([dn*(I[j:].sum()-0.5*(I[j]+I[-1])) for j in range(len(I))])
    L, Rr, Th22 = om+2*cum(I1), 2*cum(I2), 16*cum(I3)
    if verbose:
        print(f'N={N} dn={dn} dt={dt}: |v_0|<={max(r.v0max for r in R):.3f} |h\'|<={m.gmax:.3f} max|u| {max(np.abs(D_["u"]).max() for D_ in m.lev):.3f} max|p| {max(np.abs(D_["C"]["ph"]).max() for D_ in m.lev):.3f} max|int T\'| {max(abs(D_["mean"]) for D_ in m.lev):.1e}')
        for q in np.linspace(0, len(ens)-1, 7).astype(int)[:-1]:
            print(f'   n_*={ens[q]:6.2f}: left side of (16.2) {L[q]:.6e}  right side {Rr[q]:.6e}  quotient {L[q]/Rr[q]:.5f} | int lambda omega^2 {om[q]:.4e} <= {Th22[q]:.4e} (16.3)')
    return L, Rr, om, Th22
if __name__ == '__main__':
    rng = np.random.default_rng(3)
    eps = np.array([0.35, 0.3, 0.2]); k = np.array([1., 3., 7.]); om = np.array([1.0, -2.0, 6.0])*1.0; ph = rng.uniform(0, 6, 3)
    b = np.array([0.6, 0.6, 0.5]); kf = np.array([1., 4., 9.]); nu = np.array([3., -5., 11.])
    par = (eps, k, om, ph, b, kf, nu); xi = np.array([2.2, -1.9, 1.7])
    for N, dn in ((256, 0.02), (512, 0.01), (1024, 0.005)):
        check(N, dn, 1e-3, xi, 1.0, 4.0, 0.1, par)
