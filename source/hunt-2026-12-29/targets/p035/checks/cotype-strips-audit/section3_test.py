#!/usr/bin/env python3
"""The complete construction of Sections 1-4 of NOTE-COTYPE-STRIPS.md on an example with OPTIMAL data:
f, v from the SOCP (1.1), mu_xi from the LP, n = 2 or 3, Gaussian expectation by (angular) x (radial) quadrature.
The parameters A, lambda are taken small on purpose, so that clipping and truncation really act.
Every inequality of the text is evaluated with explicit constants."""
import numpy as np, sys, time
from hh import *
from lemmas_sec2 import make, g0

def psi0(s):
    a = np.abs(s); x = np.clip(a-1, 0, 1)
    gi = x-(x**6-3*x**5+2.5*x**4)
    return np.sign(s)*np.where(a <= 1, a, 1+gi)

def refine(M, Y, q):
    """same measure on a q times finer time grid"""
    M2 = Model([list(p) for p in M.parts], list(M.r[1:-1]), M.L0, M.Nt*q)
    Y2 = np.zeros((M2.nv, Y.shape[1]))
    for t in range(M.Nt+1): Y2[t*q*M.m:t*q*M.m+M.m] = Y[t*M.m:t*M.m+M.m]
    return M2, Y2

def run(M, Y, A, lam, nang=32, nrad=16, verbose=True):
    n = Y.shape[1]; assert n in (2, 3)
    k1, m, Nt, r, tau = M.k1, M.m, M.Nt, M.r, M.tau
    assert tau < r[k1]/16+1e-15
    P, _ = M.Pi_dual(Y); 
    Y = Y/P
    Pi, v = M.Pi_dual(Y); P2, f = M.Pi(Y)
    f = f.reshape(Nt+1, m, n)
    phi = v[:M.nvert].reshape(Nt, m, n)                        # flow on vertical edges = phi (cost tau per unit)
    j = v[M.nvert:].reshape(Nt+1, len(M.edges), n)
    # quadrature nodes: xi = rho*theta, rho^2/2 ~ Gamma(n/2); theta: symmetric rule on the sphere
    from scipy.special import roots_genlaguerre, gamma as Gam
    x, wx = roots_genlaguerre(nrad, n/2-1); wx = wx/Gam(n/2); rho = np.sqrt(2*x)
    if n == 2:
        th = (np.arange(nang)+.5)*2*np.pi/nang
        dirs = np.stack([np.cos(th), np.sin(th)], 1); wd = np.full(nang, 1/nang)
    else:
        nz = nang//4; zz, wz = np.polynomial.legendre.leggauss(nz); th = (np.arange(nang//2)+.5)*4*np.pi/nang
        dirs = np.array([[np.sqrt(1-a*a)*np.cos(b), np.sqrt(1-a*a)*np.sin(b), a] for a in zz for b in th]); wd = np.array([a/2/len(th) for a in wz for b in th])
        o = [i for i in range(len(dirs)) if dirs[i, 2] > 0]          # antipodal pairs: first half z>0, second half the antipodes
        dirs = np.vstack([dirs[o], -dirs[o]]); wd = np.concatenate([wd[o], wd[o]])
    nd = len(dirs); half = nd//2
    mus = []
    for a in range(half):
        val, fl = M.norm(Y @ dirs[a], want_flow=True); mus.append((val, fl))
    mus = mus+[(val, -fl) for val, fl in mus]
    XI = []; WT = []; NN = []; MU = []
    for a in range(nd):
        for b in range(nrad):
            XI.append(rho[b]*dirs[a]); WT.append(wx[b]*wd[a]); MU.append((a, rho[b]))
    XI = np.array(XI); WT = np.array(WT); Q = len(WT)
    E = lambda arr: np.tensordot(WT, arr, axes=(0, 0))
    phimu = np.stack([s*mus[a][1][:M.nvert].reshape(Nt, m) for a, s in MU]); jmu = np.stack([s*mus[a][1][M.nvert:].reshape(Nt+1, -1) for a, s in MU])
    phixi = np.einsum('tcn,qn->qtc', phi, XI)-phimu; jxi = np.einsum('ten,qn->qte', j, XI)-jmu
    elen = np.array([r[k0] for _, _, k0 in M.edges])
    MM = E(np.array([s*mus[a][0] for a, s in MU]))
    ET = E(tau*np.abs(phixi).sum((1, 2))+(np.abs(jxi)*elen).sum((1, 2)))
    out = dict(Pi=Pi, M=MM, ratio=Pi/MM, ET=ET); out['quadrature check: E 1, E|xi|^2/n'] = (WT.sum(), E((XI**2).sum(1))/n)
    Nf = []
    for k in range(k1+1):
        a = np.zeros((Q, Nt, M.ncell[k])); 
        for c in range(m): a[:, :, M.parts[k][c]] += phixi[:, :, c]
        Nf.append(a)
    out['max|N(t,C)|'] = np.abs(Nf[0]).max()
    size = [np.bincount(M.parts[k]) for k in range(k1+1)]
    eps0 = Pi/(m*M.L0)*1e-3        # any small number is allowed
    nu = [E(np.abs(Nf[k]))+eps0*size[k] for k in range(k1+1)]          # [t, b]
    par = [None]+[np.array([M.parts[k-1][np.argmax(M.parts[k] == b)] for b in range(M.ncell[k])]) for k in range(1, k1+1)]
    def agg(k, a):      # sum over the children: a[..., b in Q_{k+1}] -> [..., b in Q_k]
        o = np.zeros(a.shape[:-1]+(M.ncell[k],)); 
        for bb in range(M.ncell[k+1]): o[..., par[k+1][bb]] += a[..., bb]
        return o
    S = [agg(k, nu[k+1]) for k in range(k1)]
    beta = [S[k]-nu[k] for k in range(k1)]
    out['(1.2) int sum nu_c /Pi (<=3)'] = tau*nu[k1].sum()/Pi
    var = lambda a: np.abs(np.diff(a, axis=0)).sum(0)
    out['(1.3)/Pi (<=8)'] = sum(r[k]*var(nu[k]).sum() for k in range(1, k1+1))/Pi
    mk = [None]+[int(round(r[k]/4/tau)) for k in range(1, k1+1)]+[1]; tk = [None]+[mk[k]*tau for k in range(1, k1+2)]
    nD = [None]+[Nt//mk[k] for k in range(1, k1+2)]
    Iint = lambda a, k: tau*a.reshape((nD[k], mk[k])+a.shape[1:]).sum(1)
    w = [None]+[Iint(nu[k], k)/Iint(S[k-1], k)[:, par[k]] for k in range(1, k1+1)]
    W = [None]
    for k in range(1, k1+1):
        a = Iint(nu[k], k); s = Iint(S[k-1], k); a = np.vstack([a[:1], a, a[-1:]]); s = np.vstack([s[:1], s, s[-1:]])
        W.append((a[:-1]+a[1:])/(s[:-1]+s[1:])[:, par[k]])
    Delta = [agg(k, np.abs(W[k+1][1:]-w[k+1])+np.abs(W[k+1][:-1]-w[k+1])) for k in range(k1)]
    out['(1.6)/Pi (<=24)'] = sum((Iint(S[k], k+1)*Delta[k]).sum() for k in range(k1))/Pi
    fb = [None]*(k1+1); fb[k1] = f.copy()               # [t, b, n], on G_{k+1}
    for k in range(k1-1, -1, -1):
        rt = mk[k+1]//mk[k+2]
        fb[k] = np.moveaxis(agg(k, np.moveaxis(W[k+1][:, :, None]*fb[k+1][::rt], 1, 2)), 2, 1)
    yp = [np.diff(fb[k], axis=0)/tk[k+1] for k in range(k1+1)]
    rt = [None]+[mk[k]//mk[k+1] for k in range(1, k1+1)]
    y = [None]+[np.diff(fb[k][::rt[k]], axis=0)/tk[k] for k in range(1, k1+1)]
    out['max|y_b| (<=5)'] = max(np.linalg.norm(a, axis=-1).max() for a in yp+y[1:])
    u = [None]+[fb[k][::rt[k]]-fb[k-1][:, par[k]] for k in range(1, k1+1)]
    def interp(a, q, axis=0):     # from grid with step q to the fine grid (next index), along axis 0: returns a at all grid times of step 1
        a = np.moveaxis(a, axis, 0); la = (np.arange(q)/q).reshape((1, q)+(1,)*(a.ndim-1))
        o = (a[:-1, None]*(1-la)+a[1:, None]*la).reshape((-1,)+a.shape[1:]); return np.moveaxis(np.concatenate([o, a[-1:]]), 0, axis)
    z = [None]+[fb[k]-interp(fb[k][::rt[k]], rt[k]) for k in range(1, k1+1)]
    # (1.5)
    rec = interp(fb[0], mk[1])[:, M.parts[0]]
    for k in range(1, k1+1): rec = rec+interp(u[k], mk[k])[:, M.parts[k]]+interp(z[k], mk[k+1])[:, M.parts[k]]
    out['(1.5) error'] = np.abs(rec-f).max()
    nuI = [None]+[Iint(nu[k], k) for k in range(1, k1+1)]; nuIp = [Iint(nu[k], k+1) for k in range(k1+1)]
    Dy = [None]+[y[k]-yp[k-1][:, par[k]] for k in range(1, k1+1)]
    Dt = [None]+[yp[k]-np.repeat(y[k], rt[k], axis=0) for k in range(1, k1+1)]
    E1s = sum((nuI[k]*(Dy[k]**2).sum(-1)).sum() for k in range(1, k1+1)); E1t = sum((nuIp[k]*(Dt[k]**2).sum(-1)).sum() for k in range(1, k1+1))
    out['Lemma 1: space, time /Pi'] = (E1s/Pi, E1t/Pi)
    # truncation
    MK = make(lam); g = MK['g']; fl = MK['fl']
    lg = lambda a: np.where(a == 0, -1e300, np.log(np.abs(np.where(a == 0, 1, a))))
    chi = [g(lg(Nf[k]/nu[k])) for k in range(k1+1)]; F = [chi[k]*Nf[k] for k in range(k1+1)]
    gam = [F[k]-agg(k, F[k+1]) for k in range(k1)]
    out['Lemma 2 (E int exc)/M (<=7+)'] = tau*E((np.abs(phixi)*(np.abs(phixi) >= MK['e1']*nu[k1])).sum((1, 2)))/MM
    out['Lemma 3: E int sum|gamma| /Pi'] = tau*E(sum(np.abs(a).sum((1, 2)) for a in gam))/Pi
    ex = [Nf[k]-F[k] for k in range(k1+1)]
    varR = lambda a: np.abs(np.diff(np.concatenate([np.zeros_like(a[:, :1]), a, np.zeros_like(a[:, :1])], axis=1), axis=1)).sum((1, 2))
    L4 = sum(r[k]*E(varR(ex[k])) for k in range(1, k1+1)); out['Lemma 4 /Pi'] = L4/Pi
    L5 = tau*sum(E((nu[k+1]*(fl(Nf[k+1]/nu[k+1])-fl(Nf[k]/S[k])[:, :, par[k+1]])**2).sum((1, 2))) for k in range(k1))
    out['Lemma 5 /(e^{4lam} Pi)'] = L5/np.exp(4*lam)/Pi
    # Section 3
    psi = lambda s: A*psi0(s/A)
    kap = lambda s: s-psi(s)
    ip = lambda a: np.einsum('tbn,qn->qtb', a, XI)
    X = [None]+[ip(u[k]) for k in range(1, k1+1)]; ze = [None]+[ip(z[k]) for k in range(1, k1+1)]
    Yp = [ip(yp[k]) for k in range(k1+1)]; YY = [None]+[ip(y[k]) for k in range(1, k1+1)]
    R = [None]; zh = [None]
    for k in range(1, k1+1):
        px = r[k]*psi(X[k]/r[k]); R.append(px-agg(k-1, W[k]*px)[:, :, par[k]]); zh.append(r[k]*psi(ze[k]/r[k]))
    U = 0
    for k in range(1, k1+1): U = U+interp(R[k], mk[k], 1)[:, :, M.parts[k]]+interp(zh[k], mk[k+1], 1)[:, :, M.parts[k]]
    incr = np.stack([U[:, :, cc]-U[:, :, c] for c, cc, _ in M.edges], -1)
    out['(3.1) max |[U](e)|/(A len e) (<=24)'] = (np.abs(incr)/elen).max()/A
    dU = np.diff(U, axis=1)/tau
    out['max |d_t U|/A (no claim)'] = np.abs(dU).max()/A
    closed = tau*(dU*phixi).sum((1, 2))+(incr*jxi).sum((1, 2)); out['max|<U,T>|'] = np.abs(closed).max()
    Zc = psi(Yp[k1])
    main = tau*E(((Zc-dU)*phixi).sum((1, 2)))
    mupart = E(tau*(Zc*phimu).sum((1, 2))+(incr*jmu).sum((1, 2)))
    xiv = np.einsum('tcn,qn->qtc', phi, XI); xij = np.einsum('ten,qn->qte', j, XI)
    fxi = np.einsum('tcn,qn->qtc', f, XI); dfx = np.diff(fxi, axis=1)/tau; ifx = np.stack([fxi[:, :, cc]-fxi[:, :, c] for c, cc, _ in M.edges], -1)
    err = E(tau*((dfx-Zc)*xiv).sum((1, 2))+((ifx-incr)*xij).sum((1, 2)))
    out['Pi = main + mu-part + clipping error'] = (Pi, main+mupart+err, main, mupart, err)
    # (3.3)
    Zp = [psi(a) for a in Yp]; Z = [None]+[psi(a) for a in YY[1:]]
    ex_t = lambda a, k: np.repeat(a, mk[k], axis=1)
    dR = [None]+[np.diff(R[k], axis=1)/tk[k] for k in range(1, k1+1)]; dz = [None]+[np.diff(zh[k], axis=1)/tk[k+1] for k in range(1, k1+1)]
    de = [None]+[dR[k]-(Z[k]-Zp[k-1][:, :, par[k]]) for k in range(1, k1+1)]
    dep = [None]+[dz[k]-(Zp[k]-np.repeat(Z[k], rt[k], axis=1)) for k in range(1, k1+1)]
    t1 = tau*E((Zc*(1-chi[k1])*phixi).sum((1, 2)))
    t2 = -tau*sum(E((ex_t(Zp[k], k+1)*gam[k]).sum((1, 2))) for k in range(k1))
    t3 = -tau*sum(E(((ex_t(dR[k], k)+ex_t(dz[k], k+1))*ex[k]).sum((1, 2))) for k in range(1, k1+1))
    t4s = -tau*sum(E((ex_t(de[k], k)*F[k]).sum((1, 2))) for k in range(1, k1+1))
    t4t = -tau*sum(E((ex_t(dep[k], k+1)*F[k]).sum((1, 2))) for k in range(1, k1+1))
    out['(3.3): main, sum of terms'] = (main, t1+t2+t3+t4s+t4t); out['terms 1,2,3, 4 space, 4 time'] = (t1, t2, t3, t4s, t4t)
    out['third term bound 6A*Lemma4'] = 6*A*L4
    # (4.2), (4.3)
    L42 = sum((nuI[k]*E(de[k]**2)).sum() for k in range(1, k1+1)); L43 = sum(E(np.abs(agg(k-1, nuI[k]*de[k])).sum((1, 2))) for k in range(1, k1+1))
    out['(4.2)/Pi, (4.3)/Pi'] = (L42/Pi, L43/Pi)
    out['C-S bound for the space part'] = np.sqrt(L42*L5)+np.exp(2*lam)*(L43+sum((E(np.abs(de[k])).repeat(mk[k], 0)[1:]*np.abs(np.diff(nu[k], axis=0))).sum()*tk[k] for k in range(1, k1+1)))
    # summary: exact identities (rounding errors) and all inequalities with explicit constants
    L2 = out['Lemma 2 (E int exc)/M (<=7+)']*MM; L3 = out['Lemma 3: E int sum|gamma| /Pi']*Pi; C0 = float(MK['C0'])
    out['largest error in an identity'] = max(np.abs(Nf[0]).max(), np.abs(rec-f).max(), np.abs(closed).max(), abs(Pi-main-mupart-err), abs(main-(t1+t2+t3+t4s+t4t)))
    ineq = dict(e12=out['(1.2) int sum nu_c /Pi (<=3)'] <= 3, e13=out['(1.3)/Pi (<=8)'] <= 8, e16=out['(1.6)/Pi (<=24)'] <= 24, yb=out['max|y_b| (<=5)'] <= 5, L1=E1s+E1t <= 3783*Pi,
        L2=L2 <= 7*MM+8*np.exp(-lam)*Pi, L3=L3 <= C0*(7*MM+8*np.exp(-lam)*Pi)+3*(2+C0)/lam*Pi, L4=L4 <= 12*MM+(16/lam+12*2**.5*np.exp(-lam/2))*Pi, L5=L5 <= 80*np.exp(4*lam)*Pi,
        e31=(np.abs(incr)/elen).max() <= 24*A, t1=abs(t1) <= 2*A*L2+1e-12, t2=abs(t2) <= 2*A*L3+1e-12, t3=abs(t3) <= 6*A*L4+1e-12, t4s=abs(t4s) <= out['C-S bound for the space part']+1e-12, mu=abs(mupart) <= 24*A*MM)
    out['inequalities that fail'] = [a for a, b in ineq.items() if not b] or ['none of %d' % len(ineq)]
    if verbose:
        for a, b in out.items(): print("  %-42s %s" % (a, np.array2string(np.array(b), precision=5)))
    return out

if __name__ == '__main__':
    fn = sys.argv[1]; q = int(sys.argv[2]); A = float(sys.argv[3]); lam = float(sys.argv[4])
    d = np.load(fn); Y = d['Y']; k1 = int(fn.split('_k')[1][0]); base = float(fn.split('_b')[1].split('_')[0]); Nt = int(fn.split('_N')[1].split('_')[0])
    M = Model(binary(k1), [base**-(k) for k in range(1, k1+1)], 1., Nt)
    M2, Y2 = refine(M, Y, q)
    print(fn, "n", Y.shape[1], "levels", k1, "Nt", M2.Nt, "A", A, "lambda", lam); t0 = time.time()
    run(M2, Y2, A, lam); print("  [%.0fs]" % (time.time()-t0))
