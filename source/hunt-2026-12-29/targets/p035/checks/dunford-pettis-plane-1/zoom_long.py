"""Long runs for the law of NOTE-LAW-FOR-RARE-LABELS.md in zoom coordinates (test, no proof).  Same solver as zoom_test.py and zoom_two_b.py, but
the fields are recomputed only where the rare label is active, and one run with R windows gives the values for all R' <= R:
the r-th window lies at the same place for every R', and M(R') = sup of E^o|u| over n' >= -(R' w + 14) + 3 with the windows r < R'.
Truncation A = 1 (NOT the A of [G]: with that A the law is trivial for so few labels), K_1 = 10.
Output: M(R')/bar-eta^2 for the law with Q_J ('new') and with Q ('old'), and the geometric series M(1) (1-q^R')/(1-q),
q = exp(-kappa w mean(Delta^o)), which belongs to the mean of the deterministic clock."""
import sys, time
import numpy as np
from zoom_law import *
T0 = np.array(R0); T1 = np.array(R1)
def smooth_window(l0, l1, ed=0.35):
    return lambda L, s: 0.5 * (np.tanh((L - l0) / ed) - np.tanh((L - l1) / ed))

def long_run(name, gam, oms, amp, R, w, kap, s, K1=10.0, A=1.0, pi=1e-4, etac=1e-4, p1=1e-14, dn=0.05, X=8.0, Nx=321, show=None, old=True, phases=((.3, 1.4), (2.1, .2))):
    t00 = time.time(); c = len(oms); tot = R * w + 14.0
    Zm = Zoom(gam, X=X, Nx=Nx, nmin=-tot, nmax=0.0, dn=dn); x = Zm.x; ns = Zm.ns; al = Zm.al; b = Zm.b
    G = [Zm.slope(lambda L, sg, o=o, ph=ph: amp * np.cos(o * L + np.where(sg > 0, ph[0], ph[1]))) for o, ph in zip(oms, phases)]; DG = [Zm.D(g) for g in G]
    val = lambda r: Zm.slope(smooth_window(b * (-(r + 1) * w - 7), b * (-r * w - 7)))
    eta_ = np.array([etac] * c + [pi]); eb = np.sqrt(eta_).sum(); beta = 1 / (eb * np.sqrt(eta_)); t = np.sqrt(eta_) / (16 * eb); t0 = min(eb ** 2, 0.5 * RHO11 * t.min() ** 2)
    Q = 0.5 * al * beta[0] * p1 * sum(g ** 2 for g in G); Zold = al * beta[0] * p1 * sum(d ** 2 for d in DG)
    for r in range(R):
        v = val(r); Q += 0.5 * al * beta[-1] * pi * v ** 2; Zold += al * beta[-1] * pi * Zm.D(v) ** 2
    Qb = Zm.bar(Q); Dold = 0.5 * (Zold + Zm.N * (Qb - Q)); Dal = Zm.D(al); bb = 1 / (4 * s + 2)
    z0 = np.zeros_like(al)
    def field(gs, ds):
        return phi_field(np.array(gs), np.array(ds), t, t0, s, T0, T1)
    P0, H0 = field(G + [z0], DG + [z0])
    def regs(P, H):
        QJ = .5 * Q + bb * al * P; ZJ = .5 * Zold + bb * al * H; QbJ = Zm.bar(QJ); return QJ, QbJ, ZJ, .5 * (ZJ + Zm.N * (QbJ - QJ))
    _, _, Zc, Dc = regs(P0, H0)
    mid = np.abs(x) <= 2; f = pi / eb ** 2; En = np.zeros_like(al); Eo = np.zeros_like(al); rows = []; mxn = mxo = 0.0
    psum = sum(G); dsum = sum(DG); cut = int(3 / dn); rZ = rD = 0.0; EZ = np.zeros_like(al); ED = np.zeros_like(al)
    for r in range(R):
        v = val(r); dv = Zm.D(v); on = np.where((np.abs(v).max(1) > 1e-9) | (np.abs(dv).max(1) > 1e-9))[0]; a, e = on[0], on[-1] + 1
        P = P0.copy(); H = H0.copy(); P[a:e], H[a:e] = field([g[a:e] for g in G] + [v[a:e]], [d[a:e] for d in DG] + [dv[a:e]])
        QJ, QbJ, ZJ, DJ = regs(P, H); top = min(e + 2, len(ns)); sl = slice(0, top)
        EZ += np.abs(ZJ - Zc); ED += np.abs(DJ - Dc)
        S_ = QJ + QbJ; u = law_down(Zm.C, x, b, ns[sl], al[sl], Dal[sl], (psum + v)[sl], (dsum + dv)[sl], S_[sl], Zm.D(S_)[sl], DJ[sl], A, K1, kap, 8)
        En[sl] += np.abs(u); mxn = max(mxn, np.abs(u[cut:]).max())
        if old:
            S_ = Q + Qb; u = law_down(Zm.C, x, b, ns[sl], al[sl], Dal[sl], (psum + v)[sl], (dsum + dv)[sl], S_[sl], Zm.D(S_)[sl], Dold[sl], A, K1, kap, 8)
            Eo[sl] += np.abs(u); mxo = max(mxo, np.abs(u[cut:]).max())
        lo = int(round((tot - ((r + 1) * w + 14.0)) / dn)) + cut
        rows.append((r + 1, f * En[lo:, mid].max(), f * Eo[lo:, mid].max()))
    mD = Dc[cut:][:, mid].mean(); q = np.exp(-kap * w * mD)
    rZ = (f * EZ[cut:][:, mid] / Zc[cut:][:, mid]).max(); rD = (f * ED[cut:][:, mid] / Dc[cut:][:, mid]).max()
    show = show or [2 ** k for k in range(12) if 2 ** k <= R]
    print('%s: gam=%.1f s=%d om=%s amp=%.2f windows of %d e-folds, kap=%.2f K1=%g A=%g eta=%s | mean Delta^o %.5f, damping length %.0f e-folds, max|u|/A1 new %.2f old %.2f, G7(i) %.2f, G7(ii) %.2f | %.0f s'
          % (name, gam, s, oms, amp, w, kap, K1, A, eta_, mD, 1 / (kap * mD), mxn / (K1 * A), mxo / (K1 * A), rZ, rD, time.time() - t00))
    print('   R        ' + ' '.join('%7d' % r for r in show)); d = {r: (n, o) for r, n, o in rows}
    print('   new      ' + ' '.join('%7.3f' % d[r][0] for r in show))
    print('   geometric' + ' '.join('%7.3f' % (d[1][0] * (1 - q ** r) / (1 - q)) for r in show))
    if old: print('   old      ' + ' '.join('%7.3f' % d[r][1] for r in show))
    sys.stdout.flush()

if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'check':                                                       # must reproduce zoom_runs2 (0.148 .178 .184 / .174 .331 .609) and zoom_two_b
        long_run('check1', 0.0, (1.2,), 1.0, 4, 100, 1.0, 1)
        long_run('check2', 2.0, (1.2, 1.9), 0.5, 4, 60, 0.5, 2)
    if what == 'two':
        long_run('two, density 1', 0.0, (1.2, 1.9), 0.5, 32, 60, 1.0, 2)
        long_run('two, density y^2', 2.0, (1.2, 1.9), 0.5, 32, 60, 0.5, 2)
    if what == 'weak':
        long_run('weak damping, density 1', 0.0, (3.0,), 1.0, 64, 25, 0.3, 1, show=[1, 2, 3, 6, 12, 24, 48, 64])
        long_run('weak damping, density y^2', 2.0, (3.0,), 1.0, 64, 25, 0.15, 1, show=[1, 2, 3, 6, 12, 24, 48, 64])
        long_run('density |y|^-0.6', -0.6, (1.2,), 1.0, 12, 100, 0.5, 1, show=[1, 2, 4, 8, 12], X=12.0)
