"""
Theorem 7(a) on one long stationary front (numerical evidence only), with alpha in place of phi_M (on the exact front phi_M = alpha for M >= 4/sqrt3):
   ratio = int int w alpha J / int w(nbar) psi,   w killed at the rate kappa*alpha,  J with the killing rate delta*V,  all starts (y,n_0) at once.
Exact front: the ratio stays bounded for T -> infinity iff  lam_w(kappa) < lam_J(delta)  (bottoms of the spectra of -L+kappa alpha, -L+delta V;
lam_J <= 1/12 = bottom of the continuous spectrum).  So kappa_0 in Theorem 7 has to be smaller than about delta_0/2.

usage: test_long_front_7a.py log10B eps width
"""
import sys
src = open('test_long_front.py').read().split("modes = [")[0]
exec(src)


def back7a(jbar, lj, dl, kap):
    yc = R.y0[R.idx[jbar]]
    J = np.exp(lj - lj.max()); st = [J, J.copy(), 0 * J, 0 * J, J.copy(), J.copy()]
    best = (0, 0, 0)
    for j in range(jbar - 1, 5, -1):
        yf = R.y0[R.idx[j]]
        if yf.size != yc.size:
            lg = lambda f: np.exp(prolong(yc, np.log(np.maximum(f, 1e-300)), yf))
            st = [lg(st[0]), lg(st[1]), np.maximum(prolong(yc, st[2], yf), 0), np.maximum(prolong(yc, st[3], yf), 0), lg(st[4]), lg(st[5])]
            yc = yf
        yy, l, a, k, e, p = R.geom(j)
        V = np.maximum(0.5 * (e + p), 0.0); al = R.al[j]; Lam = R.Lam[j]
        first = (j == jbar - 1)
        J, Jo, A, Ao, Bb, Bo = st
        Jn = step_back(yy, Lam, dl * V, 0 * V, J, Jo, dn, first)
        An = step_back(yy, Lam, kap * al, al * Jn, A, Ao, dn, first)
        Bn = step_back(yy, Lam, kap * al, 0 * V, Bb, Bo, dn, first)
        rat = np.where(Bn > 1e-250, An / np.maximum(Bn, 1e-300), 0.0)
        i = int(np.nanargmax(rat))
        if rat[i] > best[0]:
            best = (rat[i], R.n[j], yy[i])
        sc = Bn.max(); f = 1.0 / sc if sc < 1e-60 or sc > 1e60 else 1.0
        st = [Jn * f, J * f, An * f, A * f, Bn * f, Bb * f]
    return best


for dl in (0.3, 0.1):
    for kap in (0.003, 0.01, 0.03, 0.1):
        b = (0,)
        for nb in (nm - 0.5, 0.5 * (nform + nm)):
            jb = int(round((nb - nmin) / dn))
            for R0, cen in ((0.0, 0.0), (0.577, 0.0), (-0.577, 0.0), (3.0, 0.0), (-3.0, 0.0)):
                r = back7a(jb, slope(jb, R0, cen), dl, kap)
                if r[0] > b[0]:
                    b = r + (nb, R0)
        print(f'  delta={dl} kappa={kap}: largest ratio {b[0]:.3f} at n0={b[1]:.1f} y={b[2]:+.3f} (nbar={b[3]:.1f}, R0={b[4]:+.2f})  [{time.time() - t0:.0f}s]')
        sys.stdout.flush()
