"""(E4) the structure of Lemma 25.5 in the model (small-scale version, 26.5): flat modes Phi_a = chi_a (x) R chi_a, r(a) > r0, core block
P_c T(0) P_c, its near kernel (dimension r), the comparison matrix T^ ; directions of the crossings of T^ and the defect (8.1)."""
import numpy as np, sys, time
from multiprocessing import Pool
from model import *


def setup(c3, lam, eta, p, br, f, E, L, r0, etastar):
    v = V(c3)
    cr = Crossing(v, lam, GOLD, eta, p, br, f, E, L)
    I = cr.I; m = cr.m; rI = np.abs(I - p / 2)
    ts = cr.ts
    chi = {}
    for side in (1, -1):
        idx = np.where(side * (I - p / 2) > r0 / 2)[0]
        h = np.diag(v(ts + I[idx] * GOLD)) + (np.eye(len(idx), k=1) + np.eye(len(idx), k=-1)) / lam
        e, X = np.linalg.eigh(h)
        for j in range(len(idx)):
            full = np.zeros(m); full[idx] = X[:, j]
            a = I[np.argmax(np.abs(full))]
            if abs(a - p / 2) > r0: chi[int(a)] = full
    sg = (-1.0) ** np.abs(I)
    Phi = []
    for a in sorted(chi):
        x = chi[a]; Phi.append(np.outer(x, sg * x[::-1]).ravel())
    Phi = np.array(Phi).T
    T0 = cr.T(0.0).toarray()
    g = np.array([Phi[:, j] @ (cr.dpot(0.0) * Phi[:, j]) for j in range(Phi.shape[1])])
    # orthonormal basis of F_c
    Q, _ = np.linalg.qr(np.hstack([Phi, np.random.default_rng(0).normal(size=(m * m, 1))]))
    P = np.eye(m * m) - Phi @ Phi.T
    A = P @ T0 @ P + 50.0 * Phi @ Phi.T
    e, X = np.linalg.eigh(A)
    near = np.abs(e) <= etastar
    F1 = X[:, near]
    comp = X[:, (~near) & (e < 40)]
    return cr, Phi, g, e[near], F1, comp


def counts(cr, Phi, comp, s):
    T = cr.T(s).toarray()
    B = np.hstack([Phi, comp])
    That = B.T @ T @ B
    return np.linalg.eigvalsh(T), np.linalg.eigvalsh(That)


def job(par):
    c3, lam, eta, p, br, f, E, L, r0, etastar, smax, ng = par
    cr, Phi, g, en, F1, comp = setup(c3, lam, eta, p, br, f, E, L, r0, etastar)
    r = F1.shape[1]
    s = np.concatenate([-np.logspace(np.log10(smax), -9, ng), np.logspace(-9, np.log10(smax), ng)])
    nT, nTh = [], []
    for si in s:
        a, b = counts(cr, Phi, comp, si)
        nT.append(int(np.sum(a < 0))); nTh.append(int(np.sum(b < 0)))
    nT = np.array(nT); nTh = np.array(nTh)
    xi = nT - nTh
    neg = np.diff(nTh[:ng]); pos = np.diff(nTh[ng:])
    return par, r, en, len(g), np.abs(g).min(), xi.min(), xi.max(), (neg.min(), neg.max(), np.abs(neg).sum()), (pos.min(), pos.max(), np.abs(pos).sum()), np.abs(np.diff(nT)).sum()


if __name__ == '__main__':
    pars = []
    for c3 in (0.3, 0.6):
        for eta in (0.0, 1e-6, 0.02):
            for p in (0, 1):
                for f, E in (({0: 0.02, 1: 0.3, -1: -0.2}, 1e-5), ({0: 0.02, 1: 0.3, -1: -0.2}, -1e-5), ({0: -0.3}, 1e-6)):
                    for L in (6, 9, 12):
                        pars.append((c3, 20.0, eta, p, 0, f, E, L, 3, 0.02, 3e-4, 40))
    t0 = time.time()
    with Pool(8) as pool:
        for r in pool.imap(job, pars):
            par, rr, en, nf, gm, x0, x1, neg, pos, nz = r
            print('c3=%.1f eta=%.0e p=%d f=%s E=%+.0e L=%2d: flat modes %d, min|g|=%.2f, r=%d, xi in [%d,%d]; steps of n_T^ on s<0: min %d max %d total %d; on s>0: min %d max %d total %d; steps of n_T total %d' % (
                par[0], par[2], par[3], par[5], par[6], par[7], nf, gm, rr, x0, x1, *neg, *pos, nz), flush=True)
    print('time', time.time() - t0)
