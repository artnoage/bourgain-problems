"""Driver for zoom_law.py: conditional mean of |u| divided by bar-eta^2, for the law with the registers Q_J ('new', (G.13)) and for
the law with the register Q of the vector function ('old'), under a condition i_1 = i of tiny probability.
Label 1: slope cos(om*log|y|+phase) (active at all scales).  Label 2: R values, value r is active only in the r-th window of scales
(slope 1 there, 0 elsewhere), each with probability pi; value 0 (x=0) with the rest.  All numbers are per bar-eta^2."""
import sys, time
import numpy as np
from zoom_law import *

T0 = np.array(R0); T1 = np.array(R1)

def smooth_window(l0, l1, ed=0.35):
    return lambda L, s: 0.5 * (np.tanh((L - l0) / ed) - np.tanh((L - l1) / ed))

def run(gam, om, nwin, w, K1, kap, A, s=1, pi=1e-4, pi1=1e-14, dn=0.05, X=8.0, Nx=321, verbose=True, sgn=1.0, stats=True, eta1=None, laws=('new', 'old')):
    tot = nwin * w + 14.0                                    # number of e-folds of n
    Zm = Zoom(gam, X=X, Nx=Nx, nmin=-tot, nmax=0.0, dn=dn); x = Zm.x; ns = Zm.ns; al = Zm.al; b = Zm.b
    ph = (0.3, 1.4)
    g1 = Zm.slope(lambda L, sg: np.cos(om * L + np.where(sg > 0, ph[0], ph[1]))); Dg1 = Zm.D(g1)
    # windows in n: [-(r+1)w-7, -r w-7]; in L = log|y| ~ b n
    vals = [sgn * Zm.slope(smooth_window(b * (-(r + 1) * w - 7), b * (-r * w - 7))) for r in range(nwin)]
    Dv = [Zm.D(v) for v in vals]
    eta = np.array([pi if eta1 is None else eta1, pi]); eb = np.sqrt(eta).sum(); beta = 1 / (eb * np.sqrt(eta)); t = np.sqrt(eta) / (16 * eb)
    t0 = min(eb ** 2, 0.5 * RHO11 * t.min() ** 2); bb = 1.0 / (4 * s + 2)
    Q = 0.5 * al * (beta[0] * pi1 * g1 ** 2 + beta[1] * pi * sum(v ** 2 for v in vals))
    Zold = al * (beta[0] * pi1 * Dg1 ** 2 + beta[1] * pi * sum(v ** 2 for v in Dv))
    Qb = Zm.bar(Q); Dold = 0.5 * (Zold + Zm.N * (Qb - Q)); Dal = Zm.D(al)
    def regs(g2, Dg2):
        P, H = phi_field(np.array([g1, g2]), np.array([Dg1, Dg2]), t, t0, s, T0, T1)
        QJ = 0.5 * Q + bb * al * P; ZJ = 0.5 * Zold + bb * al * H
        QbJ = Zm.bar(QJ); return QJ, QbJ, ZJ, 0.5 * (ZJ + Zm.N * (QbJ - QJ))
    Qc, Qbc, Zc, Dc = regs(0 * g1, 0 * g1)                      # the deterministic clock
    mid = np.abs(x) <= 2.0; sel = slice(int(3 / dn), None)       # n >= n_1 + 3
    EuN = np.zeros_like(al); EuO = np.zeros_like(al); EZ = np.zeros_like(al); ED = np.zeros_like(al); EX = np.zeros_like(al)
    mxN = mxO = 0; mnD = 9
    for v, dv in zip(vals, Dv):
        QJ, QbJ, ZJ, DJ = regs(v, dv); p = g1 + v; Dp = Dg1 + dv
        EZ += np.abs(ZJ - Zc); ED += np.abs(DJ - Dc); mnD = min(mnD, DJ[sel].min(), (QbJ - QJ)[sel].min())
        EX += al * Dp ** 2 * (np.abs(p) > A)
        assert (QJ <= al + 1e-12).all() and (QbJ[sel] <= al[sel] + 1e-9).all()
        if 'new' in laws:
            u = law_down(Zm.C, x, b, ns, al, Dal, p, Dp, QJ + QbJ, Zm.D(QJ + QbJ), DJ, A, K1, kap, 8); EuN += np.abs(u); mxN = max(mxN, np.abs(u[sel]).max())
        if 'old' in laws:
            uo = law_down(Zm.C, x, b, ns, al, Dal, p, Dp, Q + Qb, Zm.D(Q + Qb), Dold, A, K1, kap, 8); EuO += np.abs(uo); mxO = max(mxO, np.abs(uo[sel]).max())
    f = pi / eb ** 2
    r = dict(M_new=f * EuN[sel][:, mid].max(), M_old=f * EuO[sel][:, mid].max(), mx_new=mxN, mx_old=mxO, mean_old=f * EuO[sel][:, mid].mean(0).max(),
             rZ=(f * EZ[sel][:, mid] / Zc[sel][:, mid]).max(), rD=(f * ED[sel][:, mid] / Dc[sel][:, mid]).max(), rX=(f * EX[sel][:, mid] / Zc[sel][:, mid]).max(),
             Dc=Dc[sel][:, mid].mean(), Do=Dold[sel][:, mid].mean(), mnD=mnD, amax=np.abs(Zm.D(Zm.C)[mid] / Zm.C[mid]).max(), almax=al.max(), Zcmin=Zc[sel][:, mid].min())
    if verbose:
        print('gam=%5.2f om=%.1f windows %2d x %4.0f e-folds K1=%g kap=%.2f A=%.1f | E|u|/eb^2: new %.3f  old %.3f | max|u|/A1 new %.2f old %.2f | E|Z_J-Zo|/(eb^2 Zo) %.2f, E|D_J-Do|/(eb^2 Do) %.2f, EX/(eb^2 Zo) %.2f | mean clock Do %.4f old %.5f | max alpha %.2f, max|a| %.2f, min D_J %.1e' % (
            gam, om, nwin, w, K1, kap, A, r['M_new'], r['M_old'], mxN / (K1 * A), mxO / (K1 * A), r['rZ'], r['rD'], r['rX'], r['Dc'], r['Do'], r['almax'], r['amax'], mnD), flush=True)
    return r

if __name__ == '__main__':
    t00 = time.time()
    if len(sys.argv) > 1 and sys.argv[1] == 'quick':
        run(0.0, 2.0, 2, 20, 10.0, 0.1, 1.0)
        run(0.0, 2.0, 4, 20, 10.0, 0.1, 1.0)
        run(2.0, 2.0, 2, 20, 10.0, 0.05, 1.0, X=5.0)
        run(-0.6, 2.0, 2, 20, 10.0, 0.05, 1.0, X=12.0)
        print('time %.0f' % (time.time() - t00)); sys.exit()
