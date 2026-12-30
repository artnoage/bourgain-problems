#!/usr/bin/env python3
"""Section 2 of NOTE-COTYPE-STRIPS.md: facts on fl, F, p, Psi, H, B and Lemmas 3,4,5 with explicit constants, adversarial random data."""
import numpy as np
rng = np.random.default_rng(0)

def g0(s):
    s = np.clip(s, 0, 1); return 1-(6*s**5-15*s**4+10*s**3)
def g0p(s):
    i = (s > 0) & (s < 1); return np.where(i, -(30*s**4-60*s**3+30*s**2), 0.)
def g0pp(s):
    i = (s > 0) & (s < 1); return np.where(i, -(120*s**3-180*s**2+60*s), 0.)

def make(lam):
    g = lambda s: g0((s-lam)/lam); gp = lambda s: g0p((s-lam)/lam)/lam; gpp = lambda s: g0pp((s-lam)/lam)/lam**2
    def lg(r):
        with np.errstate(divide='ignore'): return np.where(r == 0, -1e300, np.log(np.abs(r)))
    fl = lambda r: r*g(lg(r))
    flp = lambda r: g(lg(r))+gp(lg(r))
    flpp = lambda r: np.where(r == 0, 0, (gp(lg(r))+gpp(lg(r)))/np.where(r == 0, 1, r))
    s = np.linspace(lam, 2*lam, 400001)
    C0 = lam*np.max(np.abs(gp(s)+gpp(s)))
    e1, e2 = np.exp(lam), np.exp(2*lam)
    def pp(r):      # p'
        a = np.abs(r); return np.sign(r)*(C0/lam)*np.where(a <= e1, 0, np.log(np.clip(a, e1, e2)/e1))
    def p(r):
        a = np.abs(r); b = np.clip(a, e1, e2)
        # int_{e1}^{b} (C0/lam) log(x/e1) dx = (C0/lam) (b log(b/e1) - b + e1)
        return (C0/lam)*(b*np.log(b/e1)-b+e1)+np.where(a > e2, C0*(a-e2), 0)
    return dict(g=g, fl=fl, flp=flp, flpp=flpp, C0=C0, p=p, pp=pp, e1=e1, e2=e2)

def main():
    for lam in (2., 3., 5.):
        M = make(lam); fl, flp, flpp, p, pp, C0 = M['fl'], M['flp'], M['flpp'], M['p'], M['pp'], M['C0']
        r = np.concatenate([-np.exp(np.linspace(-3, 2*lam+2, 200001)), np.exp(np.linspace(-3, 2*lam+2, 200001))])
        print("lam %.0f: C0=%.3f  max|fl|/e^{2lam}=%.3f  max|fl'|=%.3f  max lam|rho fl''|=%.3f" % (lam, C0, np.max(np.abs(fl(r)))/M['e2'], np.max(np.abs(flp(r))), np.max(lam*np.abs(r*flpp(r)))))
        # p +- fl convex: p' +- fl' nondecreasing
        rr = np.sort(r)
        for sgn in (1, -1):
            d = np.diff(pp(rr)+sgn*flp(rr)); assert d.min() > -1e-9, d.min()
        assert np.all(p(r) >= -1e-12) and np.all(p(r) <= C0*np.abs(r)*(np.abs(r) >= M['e1'])+1e-9)
        # partial_nu bounds
        assert np.all(np.abs(fl(r)-r*flp(r)) <= (2/lam)*np.abs(r)+1e-9) and np.all(np.abs(p(r)-r*pp(r)) <= (C0/lam)*np.abs(r)+1e-9)
        # Bregman inequality, dense grid incl. the critical region
        L = 2*M['e2']
        H = lambda x: np.where(np.abs(x) <= L, x*x/2, L*np.abs(x)-L*L/2); Hp = lambda x: np.clip(x, -L, L)
        x = np.concatenate([np.linspace(-3*L, 3*L, 3001), np.linspace(-1.1*M['e2'], 1.1*M['e2'], 1001)])
        X, Y = np.meshgrid(x, x); B = H(X)-H(Y)-Hp(Y)*(X-Y)
        ratio = np.where(B > 1e-9*L*L, (fl(X)-fl(Y))**2/np.maximum(B, 1e-300), 0)
        print("   Bregman: max |fl(x)-fl(y)|^2/B = %.3f  (claim <= 8)" % ratio.max())
        # deterministic subadditivity inequality
        F = lambda N, v: v*fl(N/v); Psi = lambda N, v: v*p(N/v)
        worst = -1e9
        for m in (2, 3, 7):
            q = 400000
            v = np.exp(rng.uniform(-8, 3, size=(q, m))); N = v*np.exp(rng.uniform(-2, 2*lam+1.5, size=(q, m)))*rng.choice([-1, 1], size=(q, m), p=[.3, .7])
            lhs = np.abs(F(N.sum(1), v.sum(1))-F(N, v).sum(1)); rhs = Psi(N, v).sum(1)-Psi(N.sum(1), v.sum(1))
            worst = max(worst, np.max((lhs-rhs)/(np.abs(N).sum(1))))
        print("   subadditivity: max (|defect of F| - gap of Psi)/sum|N| = %.2e (claim <= 0)" % worst)
        # Lemmas 3,4,5 on random trees with a finite probability space of J atoms, heavy tailed fluxes
        w3 = w4 = w5 = 0; w3b = 0; l3a = 0
        for trial in range({2.:4000,3.:1500,5.:250}[lam]):
            depth = rng.integers(1, 6); m = 1; ch = []
            sizes = [1]
            for k in range(depth):
                nc = rng.integers(1, 5, size=sizes[-1]); 
                if nc.sum() > 200: nc[:] = 1
                ch.append(nc); sizes.append(nc.sum())
            J = {2.:64, 3.:512, 5.:4096}[lam]
            # leaf fluxes at two consecutive times, heavy tails
            def leaf():
                prob = np.exp(rng.uniform(np.log(1/J), 0, size=sizes[-1])); amp = np.exp(rng.uniform(-3, 3, size=sizes[-1]))
                on = rng.random((J, sizes[-1])) < prob
                return on*amp/prob*rng.choice([-1, 1], size=(J, sizes[-1]))
            Nl = [leaf()]; Nl.append(np.where(rng.random((J, sizes[-1])) < rng.random(), Nl[0], leaf()))
            res = []
            for Nk in Nl:
                lev = [None]*(depth+1); lev[depth] = Nk
                for k in range(depth-1, -1, -1):
                    idx = np.repeat(np.arange(sizes[k]), ch[k]); A = np.zeros((J, sizes[k])); np.add.at(A.T, idx, lev[k+1].T); lev[k] = A
                eps = 1e-3
                sz = [None]*(depth+1); sz[depth] = np.ones(sizes[-1])
                for k in range(depth-1, -1, -1):
                    idx = np.repeat(np.arange(sizes[k]), ch[k]); sz[k] = np.bincount(idx, weights=sz[k+1], minlength=sizes[k])
                nu = [np.abs(lev[k]).mean(0)+eps*sz[k] for k in range(depth+1)]
                res.append((lev, nu))
            lev, nu = res[0]
            gsum = 0; bsum = 0; e5 = 0
            for k in range(depth):
                idx = np.repeat(np.arange(sizes[k]), ch[k])
                S = np.bincount(idx, weights=nu[k+1], minlength=sizes[k]); bsum += (S-nu[k]).sum(); assert (S-nu[k]).min() > -1e-9*S.max()
                Fc = F(lev[k+1], nu[k+1]); FF = np.zeros((J, sizes[k])); np.add.at(FF.T, idx, Fc.T)
                gsum += np.abs(F(lev[k], nu[k])-FF).mean(0).sum()
                rh = lev[k]/S
                e5 += (nu[k+1]*(fl(lev[k+1]/nu[k+1])-fl(rh)[:, idx])**2).mean(0).sum()
            leafpsi = Psi(lev[depth], nu[depth]).mean(0).sum()
            exc = (np.abs(lev[depth])*(np.abs(lev[depth]) >= M['e1']*nu[depth])).mean(0).sum()
            den = leafpsi+(2+C0)/lam*bsum
            if den < 1e-12*nu[depth].sum(): assert gsum < 1e-9*nu[depth].sum(); continue
            w3 = max(w3, gsum/den); w3b = max(w3b, gsum/(C0*exc+(2+C0)/lam*nu[depth].sum()))
            w5 = max(w5, e5/(8*(L*np.abs(lev[depth]).mean(0).sum()+L*L/2*nu[depth].sum())))
            # Lemma 4, one jump, all cells
            for k in range(1, depth+1):
                Nm, Np = res[0][0][k], res[1][0][k]; vm, vp = res[0][1][k], res[1][1][k]; vs = np.maximum(vm, vp)
                Fex = lambda N, v: N-F(N, v)
                lhs = np.abs(Fex(Np, vp)-Fex(Nm, vm)).mean(0)
                Om = (np.abs(Np) >= M['e1']*vs) | (np.abs(Nm) >= M['e1']*vs)
                rhs = (2/lam)*np.abs(vp-vm)+3*(np.abs(Np-Nm)*Om).mean(0)
                i = rhs > 1e-12
                if i.any(): w4 = max(w4, np.max(lhs[i]/rhs[i]))
                assert np.all(lhs[~i] <= 1e-9)
        print("   Lemma 3: max LHS/RHS = %.3f (with leaf Psi), %.3f (final form);  Lemma 4 (one jump): %.3f;  Lemma 5: %.4f   (claims <= 1)" % (w3, w3b, w4, w5))
if __name__ == '__main__': main()
