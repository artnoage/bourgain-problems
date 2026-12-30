#!/usr/bin/env python3
"""Lemmas 3 and 5 of NOTE-COTYPE-STRIPS.md with up to 1000 levels: multiplicative cascades (binary tree, nu equal on the two children).
b in Q_k -> children with fluxes N_b (1 +- h_k)/2, random sign; h_k<=1: no births, h_k>1: S_b = h_k nu_b.
E|N_b| = nu_b exactly.  All sums are computed under the size-biased path law (weight |rho|), by Monte Carlo.
Bounds from the proofs (explicit): Lemma 3: E Sum Psi(leaves) + (2 (1+C0)/lam... ) Sum beta <= C0 exc + (2(2+C0)/lam) Sum beta ;
Lemma 5: 8 (Lam E Sum|phi_c| + (Lam^2/2) Sum beta), Lam = 2 exp(2 lam)."""
import numpy as np, sys
from lemmas_sec2 import make
rng = np.random.default_rng(5)
def run(h, lam, npath=40000, marks=(10, 30, 100, 300, 1000)):
    MK = make(lam); fl = MK['fl']; C0 = MK['C0'] if 'C0' in MK else None
    rho = np.ones(npath); V = 1.; L3 = L5 = 0.; En = 0.; out = []
    sgn = np.ones(npath)
    beta = 0.
    for k, hk in enumerate(h, 1):
        H = max(hk, 1.)                                   # S_b = H nu_b
        a = np.abs(rho)
        up, dn = rho*(1+hk)/H, rho*(1-hk)/H
        g = fl(rho)-0.5*H*(fl(up)+fl(dn)); L3 += V*np.mean(np.abs(g)/a)
        e = 0.5*H*((fl(up)-fl(rho/H))**2+(fl(dn)-fl(rho/H))**2); L5 += V*np.mean(e/a)
        En += V*np.mean(0.5*H*((up-rho/H)**2+(dn-rho/H)**2)/a)
        beta += V*(H-1)
        p = (1+hk)/((1+hk)+abs(1-hk)); choose = rng.random(npath) < p
        rho = np.where(choose, up, dn); rho = np.where(rho == 0, 1e-300, rho); V *= H
        rho = np.clip(np.abs(rho), 1e-280, 1e280)*np.sign(rho)
        if k in marks:
            exc = V*np.mean(np.abs(rho) >= np.exp(lam)); out.append((k, V, beta, exc, L3, C0*exc+2*(2+C0)/lam*beta, L5/np.exp(4*lam), 8*(2*np.exp(2*lam)*V+2*np.exp(4*lam)*beta)/np.exp(4*lam), En))
    return out
if __name__ == '__main__':
    import lemmas_sec2, inspect
    K = 1000
    for lam in (2., 4.):
        for name, h in (('h=0.1', np.full(K, .1)), ('h=0.5', np.full(K, .5)), ('h=1+1/k^2', 1+1/np.arange(1, K+1)**2.), ('random h in (0,1)', rng.random(K)), ('h=1/sqrt(k)', 1/np.sqrt(np.arange(1, K+1)))):
            print('lambda %g, %s' % (lam, name)); print('   levels  Sum nu   Sum beta   exc.(leaves)   Lemma 3: LHS   bound     Lemma 5/e^{4lam}: LHS   bound     energy without truncation')
            for r in run(h, lam): print('   %5d  %7.3f  %8.3f  %10.4f  %12.4f  %9.3f  %16.5f  %14.4f   %12.3e' % r)
