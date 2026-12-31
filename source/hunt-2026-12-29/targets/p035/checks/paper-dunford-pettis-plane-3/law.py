"""The law of Section 9 for a vector-valued h and random vectors xi: registers, clock, equation (9.3) for u (backward in n = log s).
Fields on the mesh of fd.py; the linear equation R = 0 is d_s v = (c v' - 2 c' v)' = (c^3 (v/c^2)')' (same scheme as alpha)."""
import numpy as np, time
from fd import *
NN = 24.0
def Psi(p, A):
    q = np.abs(p); z = np.clip((q-A)/A, 0, 1)
    P = np.where(q <= A, q, A+A*(z+np.sin(np.pi*z)/np.pi)/2); P1 = np.where(q <= A, 1, (1+np.cos(np.pi*z))/2)
    P2 = np.where((q > A) & (q < 2*A), -np.pi/(2*A)*np.sin(np.pi*z), 0)
    return np.sign(p)*P, P1, np.sign(p)*P2
def eta(u, A1):
    q = np.abs(u); z = np.clip((q-A1/2)/(A1/2), 0, 1)
    return (1+np.cos(np.pi*z))/2, -np.sign(u)*np.pi/A1*np.sin(np.pi*z), -2*np.pi**2/A1**2*np.cos(np.pi*z)*((q > A1/2) & (q < A1))

class Flow:
    """stores at every level: n, mesh, c, alpha, g (nu components), Q, Qb"""
    def __init__(self, mesh, lam0, G0, n_a, n_b, dn, per, n0):
        self.dn = dn; sol = FD(mesh, lam0, np.exp(n_a), per_unit=per); G = G0.copy(); Qb = None; self.lev = []
        for q in range(1, int(round((n_b-n_a)/dn))+1):
            n = n_a+q*dn; w0 = sol.w; m = sol.m; s0 = sol.s; al0 = sol.al.copy(); sol.step(np.exp(n)); h = sol.s-s0
            # alpha, G: implicit Euler (positive scheme), so that |G| <= alpha holds exactly for the discrete functions
            up, lo, qq = sol.al_coef(sol.w)
            both = np.column_stack([al0, G]); both = tri_periodic(-h*lo*np.roll(qq, 1), 1+h*(up+lo)*qq, -h*up*np.roll(qq, -1), both)
            sol.al = both[:, 0]; G = both[:, 1:]
            Q = np.sum(G*G, axis=1)/sol.al
            if Qb is None: Qb = Q.copy() if n >= n0-3 else None
            else: Qb = tri_periodic(-h*lo*np.roll(qq, 1), 1+h*(up+lo)*qq+h*NN/sol.s, -h*up*np.roll(qq, -1), Qb+h*NN/sol.s*Q)
            old = sol.m; lam_old = sol.w
            if sol.coarsen and sol.l0() > 6*sol.m.delta and sol.m.delta < 0.05:
                sg = G/sol.al[:, None]; qb = None if Qb is None else Qb/sol.al
                sol.maybe_coarsen(); G = lin(old, sol.m, sg)*sol.al[:, None]       # linear interpolation keeps |g| <= 1, Qb <= alpha
                if Qb is not None: Qb = lin(old, sol.m, qb)*sol.al
            if n >= n0-1e-9:
                Q = np.sum(G*G, axis=1)/sol.al
                self.lev.append((n, sol.m, 1/sol.w, sol.al.copy(), G/sol.al[:, None], Q, np.maximum(Qb, Q)))

def lin(old, new, f):
    y = np.concatenate([[old.y[-1]-1], old.y, [old.y[0]+1]]); F = np.concatenate([f[-1:], f, f[:1]])
    j = np.clip(np.searchsorted(y, new.y)-1, 0, len(y)-2); t = (new.y-y[j])/(y[j+1]-y[j])
    return (F[j].T*(1-t)+F[j+1].T*t).T

def batch_tri(lo, di, up, rhs):
    """periodic tridiagonal systems, one per column (N x samples): Sherman--Morrison on the flattened decoupled system"""
    N, K = di.shape; gam = -di[0]
    d2 = di.copy(); d2[0] -= gam; d2[-1] -= up[-1]*lo[0]/gam
    ab = np.zeros((3, N*K)); U = up.copy(); U[-1] = 0; Lw = lo.copy(); Lw[0] = 0
    ab[0, 1:] = U.T.ravel()[:-1]; ab[1] = d2.T.ravel(); ab[2, :-1] = Lw.T.ravel()[1:]
    V = np.zeros((N, K)); V[0] = gam; V[-1] = up[-1]
    Z = solve_banded((1, 1), ab, np.column_stack([rhs.T.ravel(), V.T.ravel()]), check_finite=False)
    r = Z[:, 0].reshape(K, N).T; z = Z[:, 1].reshape(K, N).T
    return r - z*((r[0]+lo[0]/gam*r[-1])/(1+z[0]+lo[0]/gam*z[-1]))

def solve_law(flow, xi, A, K1, kap, clock=True, record=5.0, iters=2):
    """xi: nu x samples. returns the records (n, sup_y E|u|, max|u|, max|U'|, |int(F+u)|, P(u != 0))"""
    A1 = K1*A; lev = flow.lev; dn = flow.dn; K = xi.shape[1]; n, m, *_ = lev[-1]; u = np.zeros((m.N, K)); rec = []; nxt = lev[-1][0]-record
    big = [0, 0, 0]
    for j in range(len(lev)-2, -1, -1):
        n, m1, c, al, g, Q, Qb = lev[j]; s = np.exp(n)
        if m1 is not m: u = np.clip(transfer(m, m1, u, False), -A1, A1); m = m1
        l = np.sqrt(s*c); D = lambda f: ((np.roll(f, -1, 0)-np.roll(f, 1, 0)).T*(l/(m.g+m.glo))).T
        a = D(np.log(c)); cf = np.sqrt(c*np.roll(c, -1)); up = s*cf/m.g/m.h; lo = s*np.roll(cf/m.g, 1)/m.h
        ph = g@xi; Dg = D(g); xDg = Dg@xi; Z = 2*al*np.sum(Dg*Dg, axis=1); Del = 0.5*(Z+NN*(Qb-Q)); S = Q+Qb
        P0, P1, P2 = Psi(ph, A); DP = (D(al)*P0.T).T+(al*(P1*xDg).T).T; DS = D(S)
        us = u; e_ = l/(m.g+m.glo)
        for it in range(iters):
            et, e1, e2 = eta(us, A1); Th = e1*(al*P0.T).T+(0.5*kap*S)[:, None]; Thu = e2*(al*P0.T).T
            DyT = e1*DP+(0.5*kap*DS)[:, None]
            b = -2*(DyT-a[:, None]*Th)-Thu*D(us)                   # coefficient of Du
            dif_u = (1-Th)*up[:, None]; dif_l = (1-Th)*lo[:, None]; bu = b*e_[:, None]
            cen = (np.abs(bu) < dif_u) & (np.abs(bu) < dif_l)
            upc = np.where(cen, dif_u+bu, dif_u+2*np.maximum(bu, 0)); loc = np.where(cen, dif_l-bu, dif_l+2*np.maximum(-bu, 0))
            rate = kap*Del[:, None] if clock else 0.0
            src = -et*(al*(P2*xDg**2).T).T
            us = batch_tri(-dn*loc, (1+Th)+dn*(upc+loc+rate), -dn*upc, (1+Th)*u+dn*src)
        u = us
        F = eta(u, A1)[0]*(al*P0.T).T+(0.5*kap*S)[:, None]*u; Up = F+u
        big = [max(big[0], np.abs(u).max()), max(big[1], np.abs(Up).max()), max(big[2], np.abs((Up.T*m.h).sum(1)).max())]
        if n <= nxt+1e-9 or j == 0:
            Eu = np.abs(u).mean(1); i = int(np.argmax(Eu))
            rec.append((n, Eu.max(), Eu.max()/max(1e-300, np.std(np.abs(u[i]))/np.sqrt(K)), m.y[i], (Eu*m.h).sum(), (np.abs(u[i]) > 1e-6).mean())); nxt -= record
    return rec, big

def shells_even(mesh, width, nu):
    """h' = e_i on the shell number i in |y| < 1/4 (every scale has its own label), constant vector on |y| > 1/4 such that int h' = 0"""
    r = np.abs(mesh.y); i = np.clip(np.floor(-np.log(r/0.25)/width), 0, nu-1).astype(int); H = np.zeros((mesh.N, nu)); inn = r < 0.25
    H[np.arange(mesh.N)[inn], i[inn]] = 1; w = (H.T*mesh.h).sum(1); H[~inn] = -w/mesh.h[~inn].sum(); return H

def shells(mesh, width, nu):
    """h' = e_i(r) on the shells |y| ~ e^{-width i} (each scale has its own label), int h' = 0 by antisymmetry"""
    r = np.abs(mesh.y); i = np.clip(np.floor(-np.log(r/0.5)/width), 0, None).astype(int); H = np.zeros((mesh.N, nu))
    H[np.arange(mesh.N), i % nu] = np.sign(mesh.y); return H
