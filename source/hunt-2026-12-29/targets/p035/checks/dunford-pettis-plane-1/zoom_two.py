"""Two conditioned labels (S={1,2}, probabilities 1e-14 each, slopes oscillating at all scales with different frequencies) and a rare third
label (active in windows of scales, probability pi per window).  Law (G.13) with s=2 and with s=1, and the law with the old register Q.
A = 2, so the two conditioned labels alone never activate the truncation."""
import time
import numpy as np
from zoom_law import *
T0 = np.array(R0); T1 = np.array(R1)
def smooth_window(l0, l1, ed=0.35):
    return lambda L, s: 0.5 * (np.tanh((L - l0) / ed) - np.tanh((L - l1) / ed))
def run(gam, om, nwin, w, K1, kap, A, pi=1e-4, p12=1e-14, dn=0.05, X=8.0, Nx=321):
    tot = nwin * w + 14.0; Zm = Zoom(gam, X=X, Nx=Nx, nmin=-tot, nmax=0.0, dn=dn); x = Zm.x; ns = Zm.ns; al = Zm.al; b = Zm.b
    g1 = Zm.slope(lambda L, sg: np.cos(om[0] * L + np.where(sg > 0, .3, 1.4))); g2 = Zm.slope(lambda L, sg: np.cos(om[1] * L + np.where(sg > 0, 2.1, .2)))
    D1, D2 = Zm.D(g1), Zm.D(g2)
    vals = [Zm.slope(smooth_window(b * (-(r + 1) * w - 7), b * (-r * w - 7))) for r in range(nwin)]; Dv = [Zm.D(v) for v in vals]
    eta = np.array([pi, pi, pi]); eb = np.sqrt(eta).sum(); beta = 1 / (eb * np.sqrt(eta)); t = np.sqrt(eta) / (16 * eb); t0 = min(eb ** 2, 0.5 * RHO11 * t.min() ** 2)
    Q = 0.5 * al * (beta[0] * p12 * (g1 ** 2 + g2 ** 2) + beta[2] * pi * sum(v ** 2 for v in vals))
    Zold = al * (beta[0] * p12 * (D1 ** 2 + D2 ** 2) + beta[2] * pi * sum(v ** 2 for v in Dv))
    Qb = Zm.bar(Q); Dold = 0.5 * (Zold + Zm.N * (Qb - Q)); Dal = Zm.D(al); mid = np.abs(x) <= 2; sel = slice(int(3 / dn), None); out = []
    for s in (2, 1, 0):
        E = np.zeros_like(al); EZ = 0; ED = 0; mx = 0
        if s:
            bb = 1 / (4 * s + 2)
            def regs(v, dv):
                P, H = phi_field(np.array([g1, g2, v]), np.array([D1, D2, dv]), t, t0, s, T0, T1)
                QJ = .5 * Q + bb * al * P; ZJ = .5 * Zold + bb * al * H; QbJ = Zm.bar(QJ); return QJ, QbJ, ZJ, .5 * (ZJ + Zm.N * (QbJ - QJ))
            _, _, Zc, Dc = regs(0 * g1, 0 * g1)
            low = (Zc[sel][:, mid] / (bb * al * (D1 ** 2 + D2 ** 2) + 1e-300)[sel][:, mid]).min()
        for v, dv in zip(vals, Dv):
            QJ, QbJ, ZJ, DJ = regs(v, dv) if s else (Q, Qb, Zold, Dold)
            if s: EZ = EZ + np.abs(ZJ - Zc); ED = ED + np.abs(DJ - Dc)
            u = law_down(Zm.C, x, b, ns, al, Dal, g1 + g2 + v, D1 + D2 + dv, QJ + QbJ, Zm.D(QJ + QbJ), DJ, A, K1, kap, 8); E += np.abs(u); mx = max(mx, np.abs(u[sel]).max())
        f = pi / eb ** 2; r = '%s: E|u|/eb^2 %.3f, max|u|/A1 %.2f' % ('s=%d' % s if s else 'old', f * E[sel][:, mid].max(), mx / (K1 * A))
        if s: r += ', E|Z_J-Zo|/(eb^2 Zo) %.1f, E|D_J-Do|/(eb^2 Do) %.1f, min Zo/(b al sum_S|Dg|^2) %.2f' % ((f * EZ[sel][:, mid] / Zc[sel][:, mid]).max(), (f * ED[sel][:, mid] / Dc[sel][:, mid]).max(), low)
        out.append(r)
    print('gam=%.1f windows %d x %d e-folds kap=%.1f K1=%g A=%g | ' % (gam, nwin, w, kap, K1, A) + ' | '.join(out), flush=True)
if __name__ == '__main__':
    t00 = time.time()
    for nwin in (1, 2, 4, 8): run(0.0, (1.2, 1.9), nwin, 60, 10.0, 1.0, 2.0)
    for nwin in (1, 2, 4): run(2.0, (1.2, 1.9), nwin, 60, 10.0, 0.5, 2.0)
    print('time %.0f' % (time.time() - t00))
