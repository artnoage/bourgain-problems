"""Test of 9.4 with ALL its hypotheses checked (run2 did not check them in every model).
Box L=12, K0=8, so that q = ||W P_f|| is tiny.  C13 is measured: C13 := max eta0 ||R(u)|| / (q+|u|^2) over sampled complex u
(times a safety factor 1.5).  Then |E| is chosen as large as the hypothesis |E|/u_* <= g_min/4 allows, and
q <= eta0 |E|/C14 (used in (9.13)) is verified.  Grid without near-duplicate points."""
import numpy as np, time
from numpy.linalg import eigvalsh, norm, svd, slogdet
from cross import Crossing
rng = np.random.default_rng(3)

def dedup(x, rel=1e-6):
    x = np.sort(x); keep = [x[0]]
    for y in x[1:]:
        if y - keep[-1] > rel * abs(y): keep.append(y)
    return np.array(keep)

def winding(fun, rad, m=240):
    th = np.linspace(0, 2 * np.pi, m, endpoint=False)
    ph = np.array([np.angle(fun(rad * np.exp(1j * t))) for t in th])
    d = np.diff(np.concatenate([ph, ph[:1]])); d = (d + np.pi) % (2 * np.pi) - np.pi
    return d.sum() / (2 * np.pi), np.abs(d).max()

for lam, phi, p, w in [(10, 0.2137, 0, {0: 0.9}), (10, 0.2137, 1, {0: 0.9, 1: -0.5, -1: 0.4}),
                       (10, 0.0, 0, {0: 0.9}), (20, 0.377, 0, {0: 1.5, 1: 0.7, -1: 0.7, 2: -0.3, -2: -0.3})]:
    t0 = time.time(); eta0 = 1e-2
    c = Crossing(lam, phi, p, 12, w, 8); r = c.split(eta0)
    g = c.g[c.far_a]; gmin = np.abs(c.g).min(); nf = len(g)
    G = np.diag(g)
    def R(u, E): return c.S_hat(u, E) - u * G + E * np.eye(nf)
    umax = eta0 / 50   # the expansion (9.8)-(9.11) needs |u| << eta0; C13 is measured on the whole disc |u| <= umax
    smp = [umax * x * np.exp(1j * t) for x in (0.01, 0.03, 0.1, 0.3, 0.6, 1.0) for t in np.linspace(0, np.pi, 9)]
    C13 = 1.5 * max(eta0 * norm(R(u, 0.0), 2) / (c.q + abs(u)**2) for u in smp)
    C14 = 52 * C13
    for sg in (1, -1):
        E = sg * 0.98 * min(eta0 * gmin**2 / (16 * C14), umax**2 * C14 / eta0)
        us = np.sqrt(eta0 * abs(E) / C14)
        h1 = abs(E) / us <= gmin / 4; h2 = c.q <= eta0 * abs(E) / C14; h3 = C13 / eta0 * c.q <= us * gmin / 8
        ex = np.abs(E / g)
        grid = dedup(np.concatenate([np.geomspace(1e-3 * ex.min(), us, 140), np.clip((ex[:, None] * np.linspace(0.8, 1.21, 14)).ravel(), 1e-3 * ex.min(), us)]))
        rate = np.inf; zeros = 0; dirs = {}; wd = []
        for side in (1, -1):
            uu = np.sort(side * grid); prev = None; ns = []
            for u in uu:
                S = c.S_hat(u, E); S = (S + S.T) / 2
                ev = np.sign(E) * eigvalsh(S / u); ns.append(int((eigvalsh(S) < 0).sum()))
                if prev is not None: rate = min(rate, (ev - prev[1]).min() / (abs(E) * abs(1 / prev[0] - 1 / u)))
                prev = (u, ev)
            d = np.diff(ns); zeros += np.abs(d).sum(); dirs[side] = sorted(set(np.sign(d[d != 0]).tolist()))
        wd = winding(lambda u: slogdet(c.S_hat(u, E))[0], us)
        zz = us * np.sqrt(rng.random(80)) * np.exp(2j * np.pi * rng.random(80))
        sm = min(svd(c.S_hat(z, E) / z, compute_uv=False)[-1] * abs(z)**2 / (abs(E) * abs(z.imag)) for z in zz)
        # (9.13) by a central difference at complex points
        dq = 0.0
        for z in zz[:40]:
            hh = 1e-3 * abs(z); D = (R(z + hh, E) / (z + hh) - R(z - hh, E) / (z - hh)) / (2 * hh)
            dq = max(dq, norm(D, 2) * abs(z)**2 / abs(E))
        zf = max(2 / (abs(z) * gmin) * 0 + norm(np.linalg.inv(c.S_hat(z, E)), 2) * abs(z) * gmin for z in (us * 10**(3 * rng.random(40)) * np.exp(2j * np.pi * rng.random(40))))
        print(f'lam {lam} phi {phi} p {p}: E={E:+.1e} r={r} far={nf} gmin={gmin:.3f} q={c.q:.1e} C13={C13:.3f} u*={us:.1e} hyp {h1, h2, h3} | '
              f'min rate/(|E|/u^2)={rate:.4f} (lemma >= .5) | ||(R/u)\'|| u^2/|E| <= {dq:.3f} (.25) | zeros of g: real {zeros}, winding {wd[0]:.2f} (step {wd[1]:.2f}), dim F_f {nf} | '
              f'directions {dirs} | non-real: {sm:.3f} (>= .5) | zero-free: ||S^-1|| |u| gmin <= {zf:.2f} (2)', flush=True)
    print('   time %.0f' % (time.time() - t0), flush=True)
