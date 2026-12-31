"""Sanity check for part (f) of the audit; floating point, evidence only.

i q' = V q + (hopping) q + |q|^2 q on a chain of n sites with Dirichlet ends, V uniform on [0, W].
Data q_x(0) = sqrt(A a_x) z_x with z_x uniform on the unit disc (profiles 'exp', 'pow'),
or one excited site ('one').  Strang splitting with the exact linear propagator (banded, bandwidth 12).
For every pair (V, z): the largest relative change of an action |<psi_j, q(t)>|^2 over t <= T and over
the eigenfunctions psi_j whose centre is not one of the 8 outermost sites.
"""
import sys, time
import numpy as np
import numba as nb

n, W, dt, T = 81, 4.0, 0.2, float(sys.argv[1]) if len(sys.argv) > 1 else 2e4
half, BW, REAL = n // 2, 12, int(sys.argv[2]) if len(sys.argv) > 2 else 32
AMPL = [1e-1, 1e-2, 1e-3, 1e-4, 1e-5]


@nb.njit(parallel=True, fastmath=True, cache=True)
def run(Pre, Pim, U, q0, steps, dt, every):
    R, n, bw2 = Pre.shape
    bw = bw2 // 2
    amax = np.zeros((R, n)); amin = np.full((R, n), 1e300); a0 = np.zeros((R, n))
    norm_err = np.zeros(R); prof = np.zeros((R, n))
    for r in nb.prange(R):
        x = q0[r].real.copy(); y = q0[r].imag.copy()
        X = np.zeros(n + 2 * bw); Y = np.zeros(n + 2 * bw)
        N0 = (x * x + y * y).sum()
        for s in range(steps + 1):
            if s % every == 0:
                for j in range(n):
                    u = 0.0; v = 0.0
                    for i in range(n):
                        u += U[r, i, j] * x[i]; v += U[r, i, j] * y[i]
                    a = u * u + v * v
                    if s == 0:
                        a0[r, j] = a
                    if a > amax[r, j]: amax[r, j] = a
                    if a < amin[r, j]: amin[r, j] = a
            for i in range(n):
                p = x[i] * x[i] + y[i] * y[i]
                if p > prof[r, i]: prof[r, i] = p
                c = np.cos(0.5 * dt * p); d = -np.sin(0.5 * dt * p)
                X[i + bw] = c * x[i] - d * y[i]; Y[i + bw] = c * y[i] + d * x[i]
            for i in range(n):
                sx = 0.0; sy = 0.0
                for k in range(bw2):
                    pr = Pre[r, i, k]; pi = Pim[r, i, k]
                    sx += pr * X[i + k] - pi * Y[i + k]
                    sy += pr * Y[i + k] + pi * X[i + k]
                x[i] = sx; y[i] = sy
            for i in range(n):
                p = x[i] * x[i] + y[i] * y[i]
                c = np.cos(0.5 * dt * p); d = -np.sin(0.5 * dt * p)
                xx = c * x[i] - d * y[i]; y[i] = c * y[i] + d * x[i]; x[i] = xx
        norm_err[r] = abs((x * x + y * y).sum() / N0 - 1.0)
    return a0, amin, amax, norm_err, prof


rng = np.random.default_rng(20261231)
site = np.arange(n) - half
Us, Pre, Pim, cen = [], np.zeros((REAL, n, 2 * BW + 1)), np.zeros((REAL, n, 2 * BW + 1)), []
for r in range(REAL):
    V = rng.uniform(0, W, n)
    E, U = np.linalg.eigh(np.diag(V) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1))
    P = (U * np.exp(-1j * E * dt)) @ U.T
    for k in range(-BW, BW + 1):
        for i in range(max(0, -k), min(n, n - k)):
            Pre[r, i, k + BW] = P[i, i + k].real; Pim[r, i, k + BW] = P[i, i + k].imag
    Us.append(U); cen.append(np.abs(U).argmax(axis=0))
Us, cen = np.array(Us), np.array(cen)
z = np.sqrt(rng.uniform(0, 1, (REAL, n))) * np.exp(2j * np.pi * rng.uniform(0, 1, (REAL, n)))
inner = (cen >= 8) & (cen < n - 8)
profiles = {'exp': np.exp(-0.1 * np.abs(site)), 'pow': np.maximum(1, np.abs(site)) ** -4.0, 'one': (site == 0) * 1.0}
steps = int(T / dt)
print(f"n={n} W={W} dt={dt} T={T:g} pairs={REAL}")
print("profile  A        share of pairs with all rel. changes < 1/2 | mean number of sites with change > 1/2 | median of max change | norm error")
for name, a in profiles.items():
    for A in AMPL:
        t0 = time.time()
        q0 = np.sqrt(A * a) * (z if name != 'one' else np.ones_like(z))
        a0, amin, amax, err, prof = run(Pre, Pim, Us, q0.astype(np.complex128), steps, dt, 25)
        rel = np.maximum(amax - a0, a0 - amin) / a0
        rel = np.where(inner, rel, 0)
        print(f"{name:5s} {A:8.0e}   {(rel.max(axis=1) < .5).mean():6.3f}   {(rel > .5).sum(axis=1).mean():8.3f}   "
              f"{np.median(rel.max(axis=1)):10.3g}   {err.max():.1e}   ({time.time()-t0:.0f}s)", flush=True)
