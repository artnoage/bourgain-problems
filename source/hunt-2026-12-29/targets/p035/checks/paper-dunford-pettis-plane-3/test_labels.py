"""Test 5. The law for labels (10.1, Lemma 15): N functions h^i, J = random set of nJ labels, xi_J = N^{1/2} 1_J, h = N^{-1/2}(h^1,...,h^N).
(h^i)' = 1 on the shells |y| ~ 0.25 e^{-1.5 j} for which i belongs to a random set of M labels (chosen for every shell j), so every place sees M labels.
Quantities: sup over the places of E_J|u| (all n >= n_0), P_J(|phat_J| > A), E_J|T_J'| at n_0 (T = U - f_J smoothed), Lipschitz constant of U_J."""
import numpy as np, time, sys
from law import *
def solve_batch(flow, idx, NL, A, K1, kap, rec_every=2.0, iters=2):
    """idx: K x nJ (labels). only the sums over J are needed: phat = sum_{i in J} g^i, g^i = N^{1/2} g_i"""
    A1 = K1*A; lev = flow.lev; dn = flow.dn; K = idx.shape[0]; xi = np.zeros((NL, K)); xi[idx.T, np.arange(K)] = np.sqrt(NL)
    n, m, *_ = lev[-1]; u = np.zeros((m.N, K)); out = {}; nxt = lev[-1][0]-rec_every; mxU = 0; mxu = 0
    for j in range(len(lev)-2, -1, -1):
        n, m1, c, al, g, Q, Qb = lev[j]; s = np.exp(n)
        if m1 is not m: u = np.clip(transfer(m, m1, u, False), -A1, A1); m = m1
        l = np.sqrt(s*c); D = lambda f: ((np.roll(f, -1, 0)-np.roll(f, 1, 0)).T*(l/(m.g+m.glo))).T
        a = D(np.log(c)); cf = np.sqrt(c*np.roll(c, -1)); up = s*cf/m.g/m.h; lo = s*np.roll(cf/m.g, 1)/m.h
        ph = g@xi; Dg = D(g); xDg = Dg@xi; Z = 2*al*np.sum(Dg*Dg, axis=1); Del = 0.5*(Z+NN*(Qb-Q)); S = Q+Qb
        P0, P1, P2 = Psi(ph, A); DP = (D(al)*P0.T).T+(al*(P1*xDg).T).T; DS = D(S); us = u; e_ = l/(m.g+m.glo)
        for it in range(iters):
            et, e1, e2 = eta(us, A1); Th = e1*(al*P0.T).T+(0.5*kap*S)[:, None]; Thu = e2*(al*P0.T).T
            DyT = e1*DP+(0.5*kap*DS)[:, None]; b = -2*(DyT-a[:, None]*Th)-Thu*D(us)
            dif_u = (1-Th)*up[:, None]; dif_l = (1-Th)*lo[:, None]; bu = b*e_[:, None]
            cen = (np.abs(bu) < dif_u) & (np.abs(bu) < dif_l)
            upc = np.where(cen, dif_u+bu, dif_u+2*np.maximum(bu, 0)); loc = np.where(cen, dif_l-bu, dif_l+2*np.maximum(-bu, 0))
            src = -et*(al*(P2*xDg**2).T).T
            us = batch_tri(-dn*loc, (1+Th)+dn*(upc+loc+kap*Del[:, None]), -dn*upc, (1+Th)*u+dn*src)
        u = us
        if n <= nxt+1e-9 or j == 0:
            F = eta(u, A1)[0]*(al*P0.T).T+(0.5*kap*S)[:, None]*u; Up = F+u; Tp = Up-(al*ph.T).T
            mxU = max(mxU, np.abs(Up).max()); mxu = max(mxu, np.abs(u).max()/A1)
            out[round(n, 3)] = (m.y, m.h, np.abs(u).sum(1), (np.abs(ph) > A+1e-12).sum(1), np.abs(Tp).sum(1), (np.abs(Tp) > 1e-3).sum(1)); nxt -= rec_every
    return out, mxU, mxu, np.abs((Up.T*m.h).sum(1)).max()
def labels(mesh, width, NL, M, rng, nsh):
    sets = [rng.choice(NL, M, replace=False) for _ in range(nsh)]
    r = np.abs(mesh.y); i = np.clip(np.floor(-np.log(r/0.25)/width), 0, nsh-1).astype(int); H = np.zeros((mesh.N, NL)); inn = r < 0.25
    for q in np.nonzero(inn)[0]: H[q, sets[i[q]]] = 1
    w = (H.T*mesh.h).sum(1); H[~inn] = -w/mesh.h[~inn].sum(); return H/np.sqrt(NL)
def run(name, dens, ext, NLs, nJ, M, As, kap, tot, K=96, K1=10.0, delta=1e-5, per=20, dn=0.05):
    mesh = Mesh(delta, per); n0 = np.log(delta**2)+2; nsh = int(-np.log(4*delta)/1.5)
    for NL in NLs:
        rng = np.random.default_rng(100+NL); H = labels(mesh, 1.5, NL, M, rng, nsh); fl = Flow(mesh, dens(mesh), H, n0-10-ext, 3.0, dn, per, n0)
        for A in As:
            t0 = time.time(); acc = None; mU = mu = mi = 0; done = 0
            while done < tot:
                idx = np.array([rng.choice(NL, nJ, replace=False) for _ in range(K)]); out, a1, a2, a3 = solve_batch(fl, idx, NL, A, K1, kap)
                mU = max(mU, a1); mu = max(mu, a2); mi = max(mi, a3); done += K
                acc = out if acc is None else {k: tuple(list(acc[k][:2])+[acc[k][q]+out[k][q] for q in range(2, 6)]) for k in out}
            supu = {k: (v[2].max()/done) for k, v in acc.items()}; kf = min(acc); y, h, su, sp, sT, sB = acc[kf]
            lg = h/np.maximum(np.abs(y), 1e-5); lg = lg*(np.abs(y) < 0.25); lg /= lg.sum()        # weight d log|y|
            P = max((v[3].max()/done) for v in acc.values())
            print(f"{name} N={NL:3d} nJ={nJ} M={M} A={A:3.1f} kappa={kap} samples {done}: sup_P E_J|u| {max(supu.values()):.2e}, mean over log|y| at n_0: E_J|u| {(su/done*lg).sum():.2e}, E_J|T'| {(sT/done*lg).sum():.2e}; "
                  f"sup P(|phat|>A) {P:.2e}, mean {(sp/done*lg).sum():.2e}; max|U_J'| {mU:.2f}, max|u|/A_1 {mu:.3f}, |int U'| {mi:.1e} [{time.time()-t0:.0f}s]", flush=True)
if __name__ == '__main__':
    uni = lambda m: np.ones(m.N); ran = lambda m: random_density(m, 6, 1.0, 2)
    run('uniform', uni, 0, (12, 24, 48, 96), 6, 4, (2.0,), 0.1, 960)
    run('uniform', uni, 0, (24, 48), 6, 4, (1.0, 1.5, 2.0, 3.0, 4.0), 0.1, 960)
    run('random6', ran, 6, (12, 24, 48, 96), 6, 4, (2.0,), 0.1, 960)
