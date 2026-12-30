"""Runs of c3_kam_point.py with richer perturbations (always terms of degree 0, 1, 2, 3 in y), with near resonances
(postponed terms) and with the negative control (centre switched off = scheme of [B], Theorem 2)."""
import sys, time
import numpy as np
from c3_kam_point import *

def rich_V(kam, eps, rng, per_degree, lmax, decay=0.0):
    n = kam.n; th = np.meshgrid(*([2*np.pi*np.arange(kam.G)/kam.G]*n), indexing='ij')
    V = np.zeros((len(kam.M),)+kam.grid)
    for d in range(kam.dy+1):
        ms = [m for m in kam.M if sum(m) == d]
        for q in range(per_degree):
            while True:
                l = rng.integers(-lmax, lmax+1, n)
                if 0 < np.abs(l).sum() <= lmax+1: break
            m = ms[rng.integers(0, len(ms))]
            S = [j for j in range(n) if l[j] or m[j]]
            V[kam.ix[m]] += eps*min(kam.I[j] for j in S)*rng.uniform(0.3, 1)*np.cos(sum(l[j]*th[j] for j in range(n))+rng.uniform(0, 2*np.pi))
        if d >= 1:
            m = ms[rng.integers(0, len(ms))]
            V[kam.ix[m]] += eps*min(kam.I[j] for j in range(n) if m[j])*rng.uniform(-1, 1)
    return V

def full_test(name, n, G, dy, I, omega, eps, seed, per_degree, lmax, T, chi0, chifac, nmax=10, control=False, verbose=True, decay=0):
    rng = np.random.default_rng(seed)
    kam = KAM(n, G, dy, I)
    V = rich_V(kam, eps, rng, per_degree, lmax)
    thstar = rng.uniform(0, 2*np.pi, n)
    t0 = time.time()
    print(name)
    res = run(kam, omega, V, thstar, chi0=chi0, chifac=chifac, nmax=nmax, verbose=verbose)
    th, y = Kmap(kam, res, res['x'][None, :])
    e1 = np.abs(th[0]-thstar).max(); e2 = np.abs(y[0]).max()
    ts, TH, Y = direct(kam, omega, V, thstar, np.zeros(n), T, 101)
    KT, KY = Kmap(kam, res, res['x'][None, :]+ts[:, None]*res['omega'][None, :])
    eth = np.abs(KT-TH).max(); ey = np.abs(KY-Y).max()
    Np = 48; act = []
    base = rng.uniform(0, 2*np.pi, n)
    for j in range(n):
        s = 2*np.pi*np.arange(Np)/Np
        pts = np.repeat(base[None, :], Np, axis=0); pts[:, j] += s
        a, b = Kmap(kam, res, pts)
        k = np.fft.fftfreq(Np, 1.0/Np)
        d = np.fft.ifft(1j*k[:, None]*np.fft.fft(a-pts, axis=0), axis=0).real
        d[:, j] += 1
        act.append((kam.I*b*d).sum(axis=1).mean()/kam.I[j]-res['z'][j])
    print("  => K(x*)-(theta*,0): %.1e %.1e | sup_{t<=%g}|K(x*+t om)-solution|: theta %.1e, y %.1e (sup|y| on the orbit %.1e)\n     |z|=%.3e |x*-th*|=%.2e |om-om0|=%.1e | max_j |int_{gamma_j}/(2 pi I_j) - z_j| = %.1e | %.0fs"
          % (e1, e2, T, eth, ey, np.abs(Y).max(), np.abs(res['z']).max(), np.abs(res['x']-thstar).max(), np.abs(res['omega']-omega).max(), np.abs(act).max(), time.time()-t0), flush=True)
    if control:
        r0 = run(kam, omega, V, thstar, chi0=chi0, chifac=chifac, nmax=nmax, verbose=False, centre=False)
        # distance of the point (theta*,0) from the torus with the prescribed actions: minimise over theta by Newton on the angles
        x = thstar.copy()
        for _ in range(30):
            a, b = Kmap(kam, r0, x[None, :]); x = x-(a[0]-thstar)
        a, b = Kmap(kam, r0, x[None, :])
        print("  control (no shift of the centre, scheme of [B]): the torus over theta* has y = %s, i.e. it misses the point by %.2e" % (np.array2string(b[0], precision=3), np.abs(b[0]).max()), flush=True)
    return res

if __name__ == "__main__":
    w = sys.argv[1]
    if w == "a":
        for seed in range(3):
            rng = np.random.default_rng(100+seed)
            full_test("three sites, degree 3, seed %d" % seed, 3, 24, 3, [1.0, 0.4, 0.15], rng.uniform(0, 1, 3), 1e-3, seed, 4, 2, 2000., 0.02, 0.3, control=True)
    if w == "b":   # near resonance: omega_1-omega_2 = 0.004, omega_1-2 omega_2+omega_3 etc generic
        om = np.array([0.6180339887, 0.6140339887, 0.2360679775*1.3])
        for seed in (11, 12):
            full_test("three sites, near resonance omega_1-omega_2=0.004, seed %d" % seed, 3, 24, 3, [1.0, 0.7, 0.3], om, 1e-5, seed, 5, 2, 4000., 0.02, 0.5, control=True)
    if w == "c":
        for seed in range(2):
            rng = np.random.default_rng(200+seed)
            full_test("four sites, degree 2, seed %d" % seed, 4, 14, 2, [1.0, 0.5, 0.2, 0.1], rng.uniform(0, 1, 4), 2e-4, seed, 6, 2, 2000., 0.01, 0.3, control=True)
    if w == "d":
        rng = np.random.default_rng(303)
        full_test("six sites, degree 1..2", 6, 8, 2, [1.0, 0.5, 0.3, 0.2, 0.1, 0.05], rng.uniform(0, 1, 6), 1e-5, 5, 8, 1, 1000., 0.005, 0.3, control=False)
