#!/usr/bin/env python3
"""Uniformity in the number k1 of levels: all quantities of Sections 1-4 of NOTE-COTYPE-STRIPS.md on synthetic MULTISCALE data.

f : [0,1] x C -> R^n is 1-Lipschitz with slopes that change on every level (martingale increments of size k1^{-1/2}
or, option 'stop', a random walk in the ball stopped at the sphere).
T_xi = <xi,v> + H_xi is a closed current with loops on every level; v linear part (|v| = Pi by definition of the test),
H_xi = heavy tailed, nonlinear closed part (rare events with a large flux), mu_xi = -H_xi, M = E|H_xi|.
Sections 1-4 use only: |v| = Pi, f 1-Lipschitz, E|T_xi| <= Pi+M, T_xi closed, mu_xi = <xi,v>-T_xi.  (Not used there:
the optimality of f, v, mu_xi.)  So all bounds of Lemmas 1-5 and of Proposition 6 must hold here with constants that do not
grow with k1.  Expectations: Monte Carlo over xi (these are expectations for the empirical measure; nu_b is computed with
the same empirical measure, so E|N_b| <= nu_b holds exactly for it).
Horizontal mass: exact formula sum_k sum_b (r_k-r_{k+1})/2 |jump of N(.,b)| for the ultrametric transport cost."""
import numpy as np, sys, time
from lemmas_sec2 import make
from section3_test import psi0

def hmass(NN, r, k1):
    """horizontal mass of a closed current with fluxes NN[k] [..., t, b] (scalar), per sample; zero outside [0,L0]"""
    o = 0
    for k in range(1, k1+1):
        a = NN[k]; z = np.zeros_like(a[..., :1, :]); d = np.abs(np.diff(np.concatenate([z, a, z], axis=-2), axis=-2))
        o = o+(r[k]-r[k+1])/2*d.sum((-1, -2))
    return o

def run(k1, n, Q, A, lam, mode, heavy, seed, casc=0.):
    rng = np.random.default_rng(seed)
    m = 2**k1; r = [None]+[2.**-k for k in range(1, k1+1)]+[0.]; Nt = 2**(k1+5); tau = 1/Nt
    ncell = [2**k for k in range(k1+1)]
    # f: slopes at level k constant on cells b in Q_k and on intervals of length tau_k/2^? : increments with mean zero in time
    sl = np.zeros((Nt, m, n))
    def unit(shape):
        g = rng.standard_normal(shape+(n,)); return g/np.linalg.norm(g, axis=-1, keepdims=True)
    for k in range(1, k1+1):
        L = Nt//2**(k+1)                      # half period r_k/2 = 2 tau_k
        D = unit((2**k, ncell[k])); D = np.stack([D, -D], 1).reshape(2**(k+1), ncell[k], n)     # +,- on the two halves
        D = np.repeat(np.repeat(D, L, 0), m//ncell[k], 1)
        if mode == 'walk': sl += D/np.sqrt(k1)
        else:                                 # stopped: add the increment only where the walk is still inside
            inc = D*0.4; new = sl+inc; ok = np.linalg.norm(new, axis=-1, keepdims=True) <= 1; sl = np.where(ok, new, sl)
    f = np.concatenate([np.zeros((1, m, n)), np.cumsum(sl, 0)*tau])
    # make it 1-Lipschitz also horizontally: divide by the largest quotient (>=1 only if necessary)
    lip = max(1., np.linalg.norm(sl, axis=-1).max())
    for k in range(1, k1+1):
        for s in range(1, m//ncell[k]+1, max(1, m//ncell[k]//4)):
            pass
    dmax = 0
    idx = np.arange(m)
    for h in range(1, m):
        c = idx[:-h]; cc = c+h; x = np.array([a ^ b for a, b in zip(c, cc)]); lev = k1-np.floor(np.log2(x)).astype(int)     # first level that separates
        d = np.array([r[l] for l in lev]); dmax = max(dmax, (np.linalg.norm(f[::4, cc]-f[::4, c], axis=-1)/d).max())
    lip = max(lip, dmax); f = f/lip; sl = sl/lip
    par = [None]+[np.arange(ncell[k])//2 for k in range(1, k1+1)]
    anc = [np.arange(m)//(m//ncell[k]) for k in range(k1+1)]
    # v: loops on every level
    phi = np.zeros((Nt, m, n))
    amp = rng.dirichlet(np.ones(k1)*3)*1.0
    for k in range(0, k1):
        L = Nt//2**(k+1)                      # loops of length r_{k+1} between the two children of b in Q_k
        a = unit((2**(k+1), ncell[k]))*rng.exponential(size=(2**(k+1), ncell[k], 1))
        on = rng.random((2**(k+1), ncell[k], 1)) < 0.5
        a = np.repeat(a*on, L, 0)             # [t,b,n]
        wgt = rng.dirichlet(np.ones(m//ncell[k]//2)*0.7, size=(2, ncell[k])).transpose(1, 0, 2).reshape(ncell[k], -1)     # distribution over the leaves of each child
        sg = np.concatenate([np.ones(m//ncell[k]//2), -np.ones(m//ncell[k]//2)])
        phi += amp[k]*np.einsum('tbn,bl->tbln', a, wgt*sg).reshape(Nt, m, n)*ncell[k]**-1.*2
    XI = rng.standard_normal((Q//2, n)); XI = np.concatenate([XI, -XI]); E = lambda arr: arr.mean(0)
    fl_v = [phi.reshape(Nt, ncell[k], -1, n).sum(2) for k in range(k1+1)]
    # |v| for vector currents: vertical part exactly, horizontal part: upper bound by coordinates along the tree edges
    vv = tau*np.linalg.norm(phi, axis=-1).sum(); vh = 0
    for k in range(1, k1+1):
        a = fl_v[k]; z = np.zeros((1,)+a.shape[1:]); vh += (r[k]-r[k+1])/2*np.linalg.norm(np.diff(np.concatenate([z, a, z]), axis=0), axis=-1).sum()
    Pi = vv+vh                                 # (tree version of the norm; >= half of the graph version, <= graph version)
    phi /= Pi; Pi = 1.
    phixi = np.einsum('tcn,qn->qtc', phi, XI)
    # heavy nonlinear part
    H = np.zeros_like(phixi)
    if casc > 0:
        # multiplicative cascade over the tree, independent signs for every cell; loops through the two halves of C;
        # the signs of a cell are redrawn at a sparse random set of times (probability 1/k1 at multiples of 4 r_k)
        den = np.ones((Q, Nt, 1))*(1. if True else 0)
        for k in range(1, k1):
            L = max(1, min(Nt, Nt//2**k*4)); nb = Nt//L
            eps = np.empty((Q, nb, ncell[k])); cur = rng.choice([-1., 1.], size=(Q, ncell[k]))
            for i in range(nb):
                ch = rng.random(ncell[k]) < 1/k1
                if i > 0 and ch.any(): cur = np.where(ch, rng.choice([-1., 1.], size=(Q, ncell[k])), cur)
                eps[:, i] = cur
            eps = np.repeat(eps, L, axis=1)
            if k == 1: den = np.repeat(den, 2, axis=-1)*0.5
            den = np.stack([den*(1+casc*eps)/2, den*(1-casc*eps)/2], -1).reshape(Q, Nt, -1)
        sgn = np.concatenate([np.ones(m//2), -np.ones(m//2)]); 
        # both halves carry the same total flux (sum over each half of den is constant 1/2), so the current is closed
        H = H+2*den*sgn*rng.choice([-1., 1.], size=(Q, 1, 1))
    if heavy > 0:
        for k in range(0, k1):
            for rep in range(3):
                L = Nt//2**(k+1); b = rng.integers(ncell[k]); i = rng.integers(2**(k+1)); w = unit(()); thr = np.quantile(XI @ w, 1-4/Q)
                ev = (XI @ w) > thr; p = ev.mean(); c1 = rng.integers(m//ncell[k]//2)+b*(m//ncell[k]); c2 = c1+m//ncell[k]//2
                a = 1/p*2.**(k+1)                                      # mass a*2L*tau*p = 2
                H[ev, i*L:(i+1)*L, c1] += a; H[ev, i*L:(i+1)*L, c2] -= a
    def flux(ph): return [ph.reshape(ph.shape[0], Nt, ncell[k], -1).sum(-1) for k in range(k1+1)]
    M = 0.
    if heavy > 0 or casc > 0:
        MH = E(tau*np.abs(H).sum((1, 2))+hmass(flux(H), r, k1)); tot = heavy if heavy > 0 else 1.; H *= tot/MH; M = tot; phixi = phixi+H
    N = flux(phixi)
    ET = E(tau*np.abs(phixi).sum((1, 2))+hmass(N, r, k1))
    eps0 = Pi/m
    nu = [E(np.abs(N[k]))+eps0*(m//ncell[k])*1e-3 for k in range(k1+1)]
    agg = lambda k, a: a.reshape(a.shape[:-1]+(ncell[k], 2)).sum(-1)
    S = [agg(k, nu[k+1]) for k in range(k1)]
    var = lambda a: np.abs(np.diff(a, axis=0)).sum(0)
    out = dict(k1=k1, lip=lip, ET=ET, nuL=tau*nu[k1].sum(), v13=sum(r[k]*var(nu[k]).sum() for k in range(1, k1+1)))
    mk = [None]+[Nt//2**(k+2) for k in range(1, k1+1)]+[1]; tk = [None]+[mk[k]*tau for k in range(1, k1+2)]
    Iint = lambda a, k: tau*a.reshape((-1, mk[k])+a.shape[1:]).sum(1)
    w = [None]+[Iint(nu[k], k)/Iint(S[k-1], k)[:, par[k]] for k in range(1, k1+1)]
    W = [None]
    for k in range(1, k1+1):
        a = Iint(nu[k], k); s = Iint(S[k-1], k); a = np.vstack([a[:1], a, a[-1:]]); s = np.vstack([s[:1], s, s[-1:]]); W.append((a[:-1]+a[1:])/(s[:-1]+s[1:])[:, par[k]])
    Delta = [agg(k, np.abs(W[k+1][1:]-w[k+1])+np.abs(W[k+1][:-1]-w[k+1])) for k in range(k1)]
    out['v16'] = sum((Iint(S[k], k+1)*Delta[k]).sum() for k in range(k1))
    fb = [None]*(k1+1); fb[k1] = f
    for k in range(k1-1, -1, -1):
        rt = mk[k+1]//mk[k+2]; a = W[k+1][:, :, None]*fb[k+1][::rt]; fb[k] = a.reshape(a.shape[0], ncell[k], 2, n).sum(2)
    yp = [np.diff(fb[k], axis=0)/tk[k+1] for k in range(k1+1)]; rt = [None]+[mk[k]//mk[k+1] for k in range(1, k1+1)]
    y = [None]+[np.diff(fb[k][::rt[k]], axis=0)/tk[k] for k in range(1, k1+1)]
    u = [None]+[fb[k][::rt[k]]-fb[k-1][:, par[k]] for k in range(1, k1+1)]
    def interp(a, q, axis=0):
        a = np.moveaxis(a, axis, 0); la = (np.arange(q)/q).reshape((1, q)+(1,)*(a.ndim-1))
        o = (a[:-1, None]*(1-la)+a[1:, None]*la).reshape((-1,)+a.shape[1:]); return np.moveaxis(np.concatenate([o, a[-1:]]), 0, axis)
    z = [None]+[fb[k]-interp(fb[k][::rt[k]], rt[k]) for k in range(1, k1+1)]
    nuI = [None]+[Iint(nu[k], k) for k in range(1, k1+1)]; nuIp = [Iint(nu[k], k+1) for k in range(k1+1)]
    Dy = [None]+[y[k]-yp[k-1][:, par[k]] for k in range(1, k1+1)]; Dt = [None]+[yp[k]-np.repeat(y[k], rt[k], axis=0) for k in range(1, k1+1)]
    out['E1'] = sum((nuI[k]*(Dy[k]**2).sum(-1)).sum() for k in range(1, k1+1))+sum((nuIp[k]*(Dt[k]**2).sum(-1)).sum() for k in range(1, k1+1))
    MK = make(lam); g = MK['g']; fl = MK['fl']; lg = lambda a: np.log(np.maximum(np.abs(a), 1e-300))
    chi = [g(lg(N[k]/nu[k])) for k in range(k1+1)]; F = [chi[k]*N[k] for k in range(k1+1)]; gam = [F[k]-agg(k, F[k+1]) for k in range(k1)]
    out['L2'] = tau*E((np.abs(phixi)*(np.abs(phixi) >= MK['e1']*nu[k1])).sum((1, 2)))
    out['L3'] = tau*E(sum(np.abs(a).sum((1, 2)) for a in gam))
    varR = lambda a: np.abs(np.diff(np.concatenate([np.zeros_like(a[:, :1]), a, np.zeros_like(a[:, :1])], axis=1), axis=1)).sum((1, 2))
    out['L4'] = sum(r[k]*E(varR(N[k]-F[k])) for k in range(1, k1+1))
    out['L5'] = tau*sum(E((nu[k+1]*(fl(N[k+1]/nu[k+1])-fl(N[k]/S[k])[:, :, par[k+1]])**2).sum((1, 2))) for k in range(k1))
    # comparison: the same energy without truncation (not bounded by the text; shows why the truncation is needed)
    out['L5notrunc'] = tau*sum(E((nu[k+1]*(N[k+1]/nu[k+1]-(N[k]/S[k])[:, :, par[k+1]])**2).sum((1, 2))) for k in range(k1))
    psi = lambda s: A*psi0(s/A); ip = lambda a: np.einsum('tbn,qn->qtb', a, XI)
    Yp = [ip(yp[k]) for k in range(k1+1)]; YY = [None]+[ip(y[k]) for k in range(1, k1+1)]
    Zp = [psi(a) for a in Yp]; Z = [None]+[psi(a) for a in YY[1:]]
    t2 = t3 = t4s = t4t = L42 = L43 = mt = 0; dU = np.zeros_like(phixi)
    t1 = tau*E((Zp[k1]*(1-chi[k1])*phixi).sum((1, 2)))
    for k in range(k1): t2 = t2-tau*E((np.repeat(Zp[k], mk[k+1], axis=1)*gam[k]).sum((1, 2)))
    nc = 0.
    for k in range(1, k1+1):
        X = ip(u[k]); px = r[k]*psi(X/r[k]); R = px-np.repeat(agg(k-1, W[k]*px), 2, axis=-1); zh = r[k]*psi(ip(z[k])/r[k])
        dR = np.diff(R, axis=1)/tk[k]; dz = np.diff(zh, axis=1)/tk[k+1]
        de = dR-(Z[k]-Zp[k-1][:, :, par[k]]); dep = dz-(Zp[k]-np.repeat(Z[k], rt[k], axis=1))
        t3 = t3-tau*E(((np.repeat(dR, mk[k], axis=1)+np.repeat(dz, mk[k+1], axis=1))*(N[k]-F[k])).sum((1, 2)))
        t4s = t4s-tau*E((np.repeat(de, mk[k], axis=1)*F[k]).sum((1, 2))); t4t = t4t-tau*E((np.repeat(dep, mk[k+1], axis=1)*F[k]).sum((1, 2)))
        L42 += (nuI[k]*E(de**2)).sum(); L43 += E(np.abs(agg(k-1, nuI[k]*de)).sum((1, 2)))
        nc += (nuI[k]*E(np.abs(de))).sum()
        dU += np.repeat(np.repeat(dR, mk[k], axis=1)+np.repeat(dz, mk[k+1], axis=1), m//ncell[k], axis=-1)
    main = tau*E(((Zp[k1]-dU)*phixi).sum((1, 2)))
    out.update(M=M, main=main, summ=t1+t2+t3+t4s+t4t, t1=t1, t2=t2, t3=t3, t4s=t4s, t4t=t4t, L42=L42, L43=L43, absdelta=nc, maxdU=np.abs(dU).max()/A)
    return out

if __name__ == '__main__':
    A = float(sys.argv[1]); lam = float(sys.argv[2]); mode = sys.argv[3]; heavy = float(sys.argv[4]); n = int(sys.argv[5]); seed = int(sys.argv[6]); kmax = int(sys.argv[7]); casc = float(sys.argv[8]) if len(sys.argv) > 8 else 0.
    print("A %g lambda %g mode %s heavy %g cascade %g n %d seed %d" % (A, lam, mode, heavy, casc, n, seed))
    keys = None
    for k1 in range(1, kmax+1):
        Q = 400 if k1 <= 5 else (200 if k1 == 6 else 60); t0 = time.time()
        o = run(k1, n, Q, A, lam, mode, heavy, seed+100*k1, casc)
        if keys is None:
            keys = ['k1', 'lip', 'ET', 'nuL', 'v13', 'v16', 'E1', 'L2', 'L3', 'L4', 'L5', 'L5notrunc', 'L42', 'L43', 'absdelta', 'main', 'summ', 't1', 't2', 't3', 't4s', 't4t', 'maxdU']
            print(' '.join('%9s' % s for s in keys))
        print(' '.join('%9.4g' % o[s] for s in keys), ' [%.0fs]' % (time.time()-t0), flush=True)
