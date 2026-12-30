"""Lemma 4.1 with w_0>0: exponential sums whose frequencies satisfy only |w(z)|<=w_0
(clusters of frequencies = exponentials times slowly varying envelopes), enriched by words AND the
modulation variable v with density beta(v)=sech(pi v) (|beta'|<=pi beta, hat beta = sech(pi .)).
Checks (4.1) incl. the J-term, |J|<=pi C_i u, and the minimum of
[(d_t-Lap)Psi0 + C3/2 w_0^2 Phi]/(Phi D^2/t) outside B for w_0^2 t<=1."""
import numpy as np
src = open('test2_energy_pointwise.py').read().split("\n# c_1' =")[0]
exec(src)
rng = np.random.default_rng(5)

class WaveV(Wave):
    def __init__(self, i, C, B, gam, z, a, mu, w0):
        super().__init__(i, C, B, gam, z, a, mu)
        g = self.g
        wz = z[:, i]/C+2*z@gam+np.einsum('ka,ab,kb->k', z, B, z)
        self.wz = wz
        dw = (wz[:, None]-wz[None, :])/w0
        bh = 1/np.cosh(np.pi*dw)
        A = np.outer(a, a.conj())/(1-g@g.T/mu**2)*bh
        self.A = A.reshape(-1)
        gg = (g[:, None, :]+g[None, :, :])/mu
        self.H = (-C*A[:, :, None]*gg).reshape(-1, 3)
        self.J = (C*2j*np.pi*dw*A).reshape(-1)
    def evalJ(self, t, x):
        e = np.exp(1j*TWO_PI*(x@self.dz.T)-4*np.pi**2*t[:, None]*self.d2[None, :])
        return (e@self.J).real

def make(i, C, B, mu, kap, w0, K):
    while True:
        gam = rng.normal(size=3)*kap/4
        z = rng.normal(size=(K, 3))*kap/4*10**(-1.5*rng.random())
        if rng.random() < .5: z[:, :2] *= .1
        target = w0*rng.uniform(-1, 1, K)
        for _ in range(80):
            g = z@B.T+gam
            w = z[:, i]/C+2*z@gam+np.einsum('ka,ab,kb->k', z, B, z)-target
            z[:, i] -= w/(1/C+2*g[:, i])
        g = z@B.T+gam
        if np.linalg.norm(g, axis=1).max()/mu < .6: break
    a = rng.normal(size=K)+1j*rng.normal(size=K)
    return WaveV(i, C, B, gam, z, a, mu, w0)

def go(q, k0, trials=600, P=400):
    w = q/2/(1-k0); eta = w*(1-w)/40; c1 = (1-w)/(8*w); mu = .1*(1-w)**1.5
    id_err = Jm = 0; need = 0; worst0 = 1e9
    for tr in range(trials):
        kap = .15*mu; w0 = kap*10**(-rng.random()*3)*.3
        b = 10**(-rng.random()); ev = np.exp(rng.uniform(np.log(b), np.log(1/b)))
        C = np.array([1., 1.])
        if rng.random() < .5: C[rng.integers(0, 2)] = 10**(-3*rng.random())
        vp = np.array([-C[1], C[0], 0])/np.hypot(*C)
        B = ev*np.outer(vp, vp); B[2, 2] = 1
        W = [make(j, C[j], B, mu, kap, w0, rng.integers(3, 8)) for j in range(2)]
        dmax = max(np.sqrt(v.d2).max() for v in W)
        t = np.exp(rng.uniform(np.log(min(1e-3/dmax**2, .1/w0**2)), np.log(1/w0**2), P))
        x = rng.normal(size=(P, 3))*np.exp(rng.uniform(np.log(.1/dmax), np.log(3/w0), P))[:, None]
        Th = 10**rng.uniform(-3, 3)
        r = quantities(W, t, x, w, k0, Th, eta)
        good = r['f'].min(1) > 1e-9*r['f'].max()
        for v in W:
            f, df, h, dh = v.eval(t, x); J = v.evalJ(t, x)
            err = np.abs(df[:, v.i]-mu*np.einsum('pll->p', dh)-w0*J)/(np.abs(df).max(1)+w0*np.abs(f)+1e-300)
            id_err = max(id_err, np.median(err)); Jm = max(Jm, (np.abs(J)/f)[good].max())
        inB = np.abs(r['X'][:, :, 2]).min(1) >= c1*np.sqrt(r['D2t'])
        sel = good & ~inB
        if not sel.any(): continue
        E, Phi, D2t = r['E'][sel], r['Phi'][sel], r['D2t'][sel]
        # C3 needed so that E + C3 w0^2 Phi/2 >= (w(1-w)/4) Phi D^2/t
        c2 = w*(1-w)/4
        need = max(need, ((c2*Phi*D2t-E)/(.5*w0**2*Phi)).max())
        worst0 = min(worst0, (E/(Phi*D2t)).min())
    print(f"q={q} k0={k0} w={w:.3f}: residual of (4.1) with J: {id_err:.1e}; max|J|/u={Jm:.3f} (<= pi C_i);"
          f" min E/(Phi D^2/t) outside B = {worst0:.3f} (may be <0 now); C_3 needed for c_2=w(1-w)/4: {need:.2f}")

for q, k0 in [(1.2, 0.), (1.5, 0.), (1.8, 0.), (1.9, 0.), (1.5, .2), (1.2, .35)]:
    go(q, k0)
