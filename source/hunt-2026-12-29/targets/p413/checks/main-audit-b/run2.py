import numpy as np, time, sys
from cross import *
np.set_printoptions(precision=4, linewidth=170)

def winding(fun, rad, m=240):
    th = np.linspace(0, 2 * np.pi, m, endpoint=False)
    ph = np.array([np.angle(fun(rad * np.exp(1j * t))) for t in th])
    d = np.diff(np.concatenate([ph, ph[:1]]))
    d = (d + np.pi) % (2 * np.pi) - np.pi
    return d.sum() / (2 * np.pi), np.abs(d).max()

def test(lam, phi, p, w, L, K0, eta0, E, verbose=True):
    c = Crossing(lam, phi, p, L, w, K0)
    r = c.split(eta0)
    gmin = np.abs(c.g).min()
    nf = len(c.idx_f)
    ustar = np.sqrt(eta0 * abs(E) / (52 * 20.0))      # C13 taken as 20 (||V'||^2-size), a sample value
    # largest radius for the zero-free argument
    out = {}
    B0 = c.Q2.T @ c.T(0.0) @ c.Q2 - E * np.eye(c.Q2.shape[1])
    nB = (eigvalsh((B0 + B0.T) / 2) < 0).sum()
    def Sh_sym(c, Tm):
        D = c.Qf.T @ Tm @ c.Qf; X = c.Qf.T @ Tm @ c.Q2; Bm = c.Q2.T @ Tm @ c.Q2
        S = D - X @ np.linalg.solve(Bm, X.T); return (S + S.T) / 2
    # real grid, denser near the expected zeros E/g
    ex = np.abs(E / c.g)
    lo = min(1e-3 * ex.min(), ustar * 1e-3); hi = ustar
    grid = np.unique(np.concatenate([np.geomspace(lo, hi, 90), np.clip((ex[:, None] * np.linspace(0.9, 1.11, 8)).ravel(), lo, hi)]))
    nTh, nT, mono_ok, minrate = {}, {}, True, np.inf
    for sg in (1, -1):
        prev = None; a, b = [], []
        us = sg * (grid if sg == 1 else grid)
        us = np.sort(us)
        for u in us:
            Sh = c.S_hat(u, E)
            M = Sh / u
            ev = eigvalsh((M + M.T) / 2) * np.sign(E)
            if prev is not None:
                du = u - prev[0]
                lowbound = abs(E) / 2 * abs(1 / prev[0] - 1 / u)
                inc = (ev - prev[1]).min()
                rate = inc / (abs(E) * abs(1 / prev[0] - 1 / u))
                minrate = min(minrate, rate)
                if inc < lowbound * (1 - 1e-6) - 1e-9: mono_ok = False
            prev = (u, ev)
            Tm = c.T(u) - E * np.eye(c.N1**2)
            Tm = (Tm + Tm.T) / 2
            Th = c.Qh.T @ Tm @ c.Qh
            nh = (eigvalsh(Sh_sym(c, Tm)) < 0).sum() + nB
            a.append(nh)
            if c.r:
                Y = c.Q1.T @ Tm @ c.Qh
                S1 = c.Q1.T @ Tm @ c.Q1 - Y @ np.linalg.solve(Th, Y.T)
                b.append(nh + (eigvalsh((S1 + S1.T) / 2) < 0).sum())
            else: b.append(nh)
        nTh[sg] = (us, np.array(a)); nT[sg] = (us, np.array(b))
    zg = sum(np.abs(np.diff(nTh[s][1])).sum() for s in (1, -1))
    zf = sum(np.abs(np.diff(nT[s][1])).sum() for s in (1, -1))
    # monotone direction of n_That
    dirs = {s: set(np.sign(np.diff(nTh[s][1])[np.diff(nTh[s][1]) != 0])) for s in (1, -1)}
    # interlacing defect in n
    defect = max((nT[s][1] - nTh[s][1]).max() for s in (1, -1)), min((nT[s][1] - nTh[s][1]).min() for s in (1, -1))
    # (8.1) for all intervals [i,j] on each side: zeros f >= zeros g - 2r (test with r)
    worst = np.inf
    for s in (1, -1):
        A = np.concatenate([[0], np.cumsum(np.abs(np.diff(nT[s][1])))])   # f sign-change count (<= true count)
        B = np.concatenate([[0], np.cumsum(np.abs(np.diff(nTh[s][1])))])
        D = A - B
        # min over i<j of (D[j]-D[i]) = -max drawdown
        m = np.maximum.accumulate(D); worst = min(worst, (D - m).min())
    wg, mg = winding(lambda u: slogdet(c.S_hat(u, E))[0], ustar)
    wT, mT = winding(lambda u: slogdet(c.T(u) - E * np.eye(c.N1**2))[0], ustar)
    # non-real u: smallest singular value of M
    rng = np.random.default_rng(1)
    zz = ustar * np.sqrt(rng.random(60)) * np.exp(1j * 2 * np.pi * rng.random(60))
    sm = [svd(c.S_hat(z, E) / z, compute_uv=False)[-1] * abs(z)**2 / (abs(E) * abs(z.imag)) for z in zz]
    print(f'E={E:.1e} r={r} far={nf} g_min={gmin:.3f} q={c.q:.1e} eta0={eta0:.0e} u*={ustar:.2e} |E|/g_min={abs(E)/gmin:.1e}'
          f' | mono ok={mono_ok} min rate/(|E|/u^2)={minrate:.3f} | zeros g real={zg} winding={wg:.2f} (step {mg:.2f}) | zeros f real>={zf} winding={wT:.2f} (step {mT:.2f})'
          f' | dirs {dirs} | n_T-n_That in [{defect[1]},{defect[0]}] | worst (f-g) in J = {worst} (allowed >= {-2*r}) | min sigma(M)|z|^2/(|E||Im z|)={min(sm):.3f}')
    return c

if __name__ == '__main__':
    t0 = time.time()
    for (lam, phi, p, w) in [(10, 0.2137, 0, {0: 0.9}), (10, 0.2137, 1, {0: 0.9, 1: -0.5, -1: 0.4}),
                             (10, 0.0, 0, {0: 0.9}), (20, 0.377, 0, {0: 1.5, 1: 0.7, -1: 0.7, 2: -0.3, -2: -0.3})]:
        print('=== lam', lam, 'phi', phi, 'p', p, 'w', w)
        for E in (1e-8, -1e-8, 1e-10):
            test(lam, phi, p, w, 9, 6, 1e-2, E)
    print('time', time.time() - t0)
