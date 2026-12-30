"""Pointwise test of Lemma 4.1 for true enriched waves (3.5) with n=3, N=2, V=R e_3.

u_j = |U(F_j;mu)|^2 for exponential sums F_j whose frequencies satisfy w=0 exactly, so (4.1)
holds with w_0=0.  We evaluate

    Psi0 = Phi (1 - eta sum phi^2),   phi = h_{jl}/f_j,  Phi = G(prod f_j^w)

(1) check the identity for (d_t - Delta) Psi0 against finite differences,
(2) check d_j u_j = mu sum d_l H_{jl} and |H| <= 2u,
(3) minimum of  (d_t-Delta)Psi0 / (Phi D^2/t)  outside of the bad set B.
"""
import numpy as np
rng = np.random.default_rng(3)
TWO_PI = 2*np.pi


class Wave:
    def __init__(self, i, C, B, gam, z, a, mu):
        self.i, self.C, self.mu = i, C, mu
        self.z = z
        g = z@B.T+gam
        self.g = g
        gram = g@g.T/mu**2
        A = np.outer(a, a.conj())/(1-gram)
        self.dz = (z[:, None, :]-z[None, :, :]).reshape(-1, 3)
        self.A = A.reshape(-1)
        gg = (g[:, None, :]+g[None, :, :])/mu
        self.H = (-C*A[:, :, None]*gg).reshape(-1, 3)      # coefficients of H_l
        self.d2 = (self.dz**2).sum(1)

    def eval(self, t, x):
        """x: (P,3), t: (P,)   returns f, grad f, h, grad h"""
        e = np.exp(1j*TWO_PI*(x@self.dz.T)-4*np.pi**2*t[:, None]*self.d2[None, :])
        f = (e@self.A).real
        df = ((1j*TWO_PI)*(e*self.A[None, :])@self.dz).real
        h = (e@self.H).real
        dh = np.stack([((1j*TWO_PI)*(e*self.H[None, :, l])@self.dz).real for l in range(3)], 1)  # P,l,m
        return f, df, h, dh


def make_wave(i, C, B, mu, kap, K, collinear):
    gam = rng.normal(size=3)*kap/4
    z = rng.normal(size=(K, 3))*kap/4
    if collinear:      # variation mainly in the V direction
        z[:, 0] *= rng.random()*.3; z[:, 1] *= rng.random()*.3
    z *= 10**(-1.5*rng.random())
    if rng.random() < .3:
        z[1:] = z[0]+(z[1:]-z[0])*10**(-1.0*rng.random())
    # solve w(z)=0 for z_i
    for _ in range(60):
        g = z@B.T+gam
        w = z[:, i]/C+2*z@gam+np.einsum('ka,ab,kb->k', z, B, z)
        z[:, i] -= w/(1/C+2*g[:, i])
    g = z@B.T+gam
    w = z[:, i]/C+2*z@gam+np.einsum('ka,ab,kb->k', z, B, z)
    assert np.abs(w).max() < 1e-12*max(1, 1/C)*1e2
    a = rng.normal(size=K)+1j*rng.normal(size=K)
    a *= 10**(-1.5*rng.random(K)*(rng.random() < .5))
    assert np.linalg.norm(g, axis=1).max()/mu < .6
    return Wave(i, C, B, gam, z, a, mu)


def quantities(W, t, x, w, kap0, Th, eta):
    ev = [v.eval(t, x) for v in W]
    f = np.stack([e[0] for e in ev], 1)
    X = np.stack([e[1]/e[0][:, None] for e in ev], 1)            # P,j,m
    z = np.prod(f**w, 1)
    s = z/Th
    G = z*(1+s)**(-kap0)
    zG1 = G*(1-kap0*s/(1+s))
    z2G2 = z*(1+s)**(-kap0-2)*s*(-2*kap0-kap0*(1-kap0)*s)
    Y = w*X.sum(1)                                                # grad log z
    Q = w*(X**2).sum(1)-w*w*X.sum(1)**2                           # P,m
    T1 = zG1*Q.sum(1)-z2G2*(Y**2).sum(1)
    ph = np.stack([e[2]/e[0][:, None] for e in ev], 1)            # P,j,l
    dph = np.stack([(e[3]-(e[2]/e[0][:, None])[:, :, None]*e[1][:, None, :])/e[0][:, None, None] for e in ev], 1)
    gfac = 1-eta*(ph**2).sum((1, 2))
    gradPhi = zG1[:, None]*Y
    E = gfac*T1
    E += eta*G*(2*(dph**2).sum((1, 2, 3))-4*np.einsum('pjl,pjm,pjlm->p', ph, X, dph))
    E += 4*eta*np.einsum('pjl,pm,pjlm->p', ph, gradPhi, dph)
    D2t = (X**2).sum((1, 2))
    return dict(f=f, X=X, Phi=G, E=E, D2t=D2t, Psi=G*gfac, ph=ph, dph=dph)


def run(q, kap0, eta, c1, mu=.02, ratio=.12, trials=400, P=400):
    worst, worstB = 1e9, 1e9
    fd_err, id_err, Hmax = 0, 0, 0
    fracB = []
    w = q/2/(1-kap0)
    assert w < 1, w
    for tr in range(trials):
        kap = ratio*mu
        b = 10**(-1.0*rng.random())
        ev = np.exp(rng.uniform(np.log(b), np.log(1/b)))
        C = np.array([1., 1.])
        if rng.random() < .5: C[rng.integers(0, 2)] = 10**(-3*rng.random())
        v = np.array([C[0], C[1], 0]); vp = np.array([-C[1], C[0], 0])/np.hypot(*C)
        B = ev*np.outer(vp, vp); B[2, 2] = 1
        W = [make_wave(j, C[j], B, mu, kap, rng.integers(2, 6), rng.random() < .5) for j in range(2)]
        dmin = min(np.sqrt(v_.d2[v_.d2 > 0]).min() for v_ in W)
        dmax = max(np.sqrt(v_.d2).max() for v_ in W)
        t = np.exp(rng.uniform(np.log(1e-3/dmax**2), np.log(1/dmin**2), P))
        x = rng.normal(size=(P, 3))*np.exp(rng.uniform(np.log(.1/dmax), np.log(3/dmin), P))[:, None]
        Th = 10**rng.uniform(-3, 3)
        r = quantities(W, t, x, w, kap0, Th, eta)
        good = (r['f'].min(1) > 1e-9*r['f'].max(1).max())
        # (2) identity (4.1)
        for v_ in W:
            f, df, h, dh = v_.eval(t, x)
            err = np.abs(df[:, v_.i]-mu*np.einsum('pll->p', dh))/(np.abs(df).max(1)+1e-300)
            id_err = max(id_err, np.median(err))
            Hmax = max(Hmax, (np.abs(h).max(1)/np.abs(f))[good].max())
        # (1) finite differences at 3 points
        for k in np.where(good)[0][:3]:
            L = 1/dmax
            hx = 1e-3*min(L, np.sqrt(t[k])*2); ht = 1e-4*t[k]
            def Ps(tt, xx): return quantities(W, np.array([tt]), xx[None, :], w, kap0, Th, eta)['Psi'][0]
            lap = 0
            for m in range(3):
                e = np.zeros(3); e[m] = hx
                lap += (-Ps(t[k], x[k]+2*e)+16*Ps(t[k], x[k]+e)-30*Ps(t[k], x[k])+16*Ps(t[k], x[k]-e)-Ps(t[k], x[k]-2*e))/(12*hx*hx)
            dt = (Ps(t[k]+ht, x[k])-Ps(t[k]-ht, x[k]))/(2*ht)
            scale = r['Phi'][k]*r['D2t'][k]+abs(r['E'][k])
            fd_err = max(fd_err, abs(dt-lap-r['E'][k])/scale) if scale > 1e-3*r['Phi'][k]/min(L**2,t[k]) else fd_err
        inB = (np.abs(r['X'][:, :, 2]).min(1) >= c1*np.sqrt(r['D2t']))
        rat = r['E']/(r['Phi']*r['D2t'])
        sel = good & ~inB
        if sel.any(): worst = min(worst, rat[sel].min())
        sel = good & inB
        if sel.any(): worstB = min(worstB, rat[sel].min())
        fracB.append(inB[good].mean())
    print(f"q={q} kappa_0={kap0} w={w:.3f} eta={eta} c1'={c1}: (4.1) residual {id_err:.1e}, max|H|/u {Hmax:.3f} (<=2), "
          f"finite-difference error {fd_err:.1e}")
    print(f"     min of (d_t-Lap)Psi/(Phi D^2/t): outside B {worst:.4f} (must be >0), inside B {worstB:.3f} (may be <0), share of B {np.mean(fracB):.2f}")



# c_1' = (1-w)/(8w), eta = w(1-w)/40, mu so small that mu^2 << eta(1-w)
for q,k0 in [(1.2,0.),(1.5,0.),(1.8,0.),(1.9,0.),(1.96,0.),(1.5,.2),(1.2,.35),(1.05,.45)]:
    w=q/2/(1-k0)
    run(q,k0,w*(1-w)/40,(1-w)/(8*w),mu=.1*(1-w)**1.5,ratio=.15,trials=600)
