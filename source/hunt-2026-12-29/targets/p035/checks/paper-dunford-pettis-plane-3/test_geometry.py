"""Lemmas 1, 2, 3 for very irregular densities: min p, min gamma, max alpha, max |m-y|/l, sup |Dp|/e, |De|/e, |DV|/V, |d_n e|/e."""
import numpy as np, sys, time
from fd import *

def run(mesh, lam0, n_a, n_b, dn, per, ecut=0.03, label=''):
    t0 = time.time()
    sol = FD(mesh, lam0, np.exp(n_a), per_unit=per); n = n_a
    out = dict(minp=9, minpe=9, ming=9, maxal=0, dev=0, Dp=0, De=0, DV=0, dne=0, mass=0, pe=0, dec=0)
    M0 = np.sum(lam0*mesh.h); eprev = None
    steps = int(round((n_b-n_a)/dn))
    for q in range(1, steps+1):
        n = n_a+q*dn; sol.step(np.exp(n))
        if sol.maybe_coarsen(): eprev = None
        G = sol.geo(); e, p = G['e'], G['p']; l = G['l']
        D = lambda f: l*sol.dyc(f)
        ok = e > ecut
        out['minp'] = min(out['minp'], p.min()); out['minpe'] = min(out['minpe'], (p[ok]/e[ok]).min()); out['pe'] = max(out['pe'], (p[ok]/e[ok]).max())
        out['ming'] = min(out['ming'], G['gam'].min()); out['maxal'] = max(out['maxal'], sol.al.max())
        z = sol.xm/l; out['dev'] = max(out['dev'], np.abs(z).max())
        out['Dp'] = max(out['Dp'], np.abs(D(p)[ok]/e[ok]).max()); out['De'] = max(out['De'], np.abs(D(e)[ok]/e[ok]).max())
        out['DV'] = max(out['DV'], np.abs(D(G['V'])[ok]/G['V'][ok]).max())
        if eprev is not None:
            r = np.abs((e-eprev)/dn); ok2 = ok & (eprev > ecut); out['dne'] = max(out['dne'], (r[ok2]/e[ok2]).max())
        eprev = e
        # number of scales over which l is almost constant somewhere (gamma small, V large)
    out['mass'] = np.sum(sol.w**2*sol.m.h)/M0-1
    print(f"{label:34s} N={mesh.N:6d} dn={dn:5.3f} | min p {out['minp']:9.2e}  min gamma {out['ming']:9.2e}  p/e in [{out['minpe']:7.1e},{out['pe']:6.3f}] | max alpha {out['maxal']:6.3f} (<=17)  max|m-y|/l {out['dev']:6.3f} (<=2) |"
          f" |Dp|/e {out['Dp']:6.3f}  |De|/e {out['De']:6.3f} (<=3.464)  |DV|/V {out['DV']:6.3f}  |d_n e|/e {out['dne']:6.3f} | mass err {out['mass']:8.1e}  [{time.time()-t0:5.0f}s]", flush=True)
    return out

if __name__ == '__main__':
    delta = 1e-10
    for per, dn in ((25, 0.04), (50, 0.02)):
        mesh = Mesh(delta, per)
        if per == 25: print(f'mesh: delta={delta}, x-length {2*mesh.X:.1f} (e-folds), error of the mesh ODE at the end {mesh.end_error:.1e}')
        n_a, n_b = np.log(delta**2)-14, 3.0
        for amp, corr, seed in ((3, 0.6, 1), (6, 0.8, 2), (10, 1.0, 3), (10, 1.0, 4)):
            run(mesh, random_density(mesh, amp, corr, seed), n_a-amp, n_b, dn, per, label=f'random amp={amp} corr={corr} seed={seed}')
        run(mesh, poles_density(mesh, 0.3, 0.10, lambda j, r: 1.0, 1e-6), n_a, n_b, dn, per, label='poles, equal masses')
        run(mesh, poles_density(mesh, 0.3, 0.10, lambda j, r: 0.1**j, 1e-14), n_a-10, n_b, dn, per, label='poles, masses 0.1^j')
        run(mesh, poles_density(mesh, 0.2, 0.10, lambda j, r: 10.0**r.uniform(-6, 0), 1e-12), n_a-8, n_b, dn, per, label='poles, random masses 10^[-6,0]')
