"""Test H: the frequencies by direct integration of u_t + u_xxx - 6 u u_x = 0 (no spectral theory, no Hamiltonian formalism).
Fourier-Galerkin truncation, integrating factor + RK4 (Lawson), direct convolution.  The mean rotation of the phase of a Fourier
coefficient that dominates its modulation is omega_n; compared with omega_n = k^3 - 6 I_n + dV3/dI_n = 8 e_n,
where the I_n come from Hill's equation (testA_hill.py) and dV3 from the w-plane solver (comb.py)."""
import numpy as np, sys
from numba import njit
from mpmath import mpf
import testA_hill as A, comb

def actions(coef, nmax):
    H = A.Hill(coef); ev = A.eigenvalues(coef, nmax); out = []
    for n in range(1, nmax + 1):
        lm, lp = ev[2 * n - 1], ev[2 * n]; tau = (lm + lp) / 2; h = (lp - lm) / 2; nq = 24; s = mpf(0)
        for j in range(nq):
            th = (j + mpf(1) / 2) * A.pi / nq
            D = H.Delta(tau + h * A.cos(th)) * (-1) ** n / 2
            s += (A.acosh(D) if D > 1 else 0) * A.sin(th)
        out.append(float(2 / A.pi * s * h * A.pi / nq))
    return np.array(out)

@njit(cache=True)
def nl(c, k, out):
    # out_n = 3 i k_n (u^2)_n,  c[0..N] coefficients of e^{2 pi i n x}, c[-n] = conj, c[0] = 0
    N = len(c) - 1
    out[0] = 0
    for n in range(1, N + 1):
        s = 0j
        for j in range(1, n): s += c[j] * c[n - j]
        for j in range(n + 1, N + 1): s += 2 * c[j] * np.conj(c[j - n])
        out[n] = 3j * k[n] * s

@njit(cache=True)
def run(c, k, dt, steps, modes):
    E = np.exp(1j * k ** 3 * dt / 2); E2 = E * E; m = len(c)
    a = np.zeros(m, np.complex128); b = a.copy(); d = a.copy(); e = a.copy()
    ph = np.zeros((steps + 1, len(modes))); prev = np.array([np.angle(c[q]) for q in modes]); ph[0] = prev; tot = prev.copy()
    for i in range(steps):
        nl(c, k, a); nl(E * (c + dt / 2 * a), k, b); nl(E * c + dt / 2 * b, k, d); nl(E2 * c + dt * E * d, k, e)
        c = E2 * c + dt / 6 * (E2 * a + 2 * E * (b + d) + e)
        for q in range(len(modes)):
            p = np.angle(c[modes[q]]); dp = p - prev[q]
            dp -= 2 * np.pi * np.round(dp / (2 * np.pi)); tot[q] += dp; prev[q] = p
        ph[i + 1] = tot
    return ph, c

def flow_frequency(coef, modes, T, dt, N):
    k = 2 * np.pi * np.arange(N + 1.0); c = np.zeros(N + 1, complex)
    for q, (a, b) in coef.items(): c[q] = (float(a) - 1j * float(b)) / 2
    steps = int(round(T / dt)); ph, _ = run(c, k, dt, steps, np.array(modes))
    s = np.linspace(-1, 1, steps + 1)[1:-1]; w = np.exp(-1 / (1 - s ** 2)); w /= w.sum()
    return (w[:, None] * (ph[2:] - ph[:-2]) / (2 * dt)).sum(axis=0)

for coef, nmax, modes, N, T, dts in (
        ({1: (mpf(3), mpf(0))}, 4, [1], 10, 4.0, (1e-5, 5e-6)),
        ({1: (mpf(5), mpf(1)), 2: (mpf(-2), mpf(3)), 3: (mpf(1), mpf(-4))}, 7, [1, 2, 3], 18, 6.0, (4e-6, 2e-6)),
        ({1: (mpf(-5), mpf(-1)), 2: (mpf(2), mpf(-3)), 3: (mpf(-1), mpf(4))}, 7, [1, 2, 3], 18, 6.0, (4e-6, 2e-6))):
    I = actions(coef, nmax); n = np.arange(1, nmax + 1)
    s = comb.solve(n, I, Q=16)
    om = (2 * np.pi * n) ** 3 - 6 * I + s['dV3']
    res = [flow_frequency(coef, modes, T, dt, N) for dt in dts]
    print("potential", {k: (float(a), float(b)) for k, (a, b) in coef.items()}, " I =", np.array2string(I, precision=5))
    for q, md in enumerate(modes):
        lin = (2 * np.pi * md) ** 3
        print("   n=%d  omega-k^3 from the flow: %.9f (dt=%g)  %.9f (dt=%g);   8 e_n - k^3 = %.9f;   -6I_n = %.9f   (dV3 = %.3e)" % (
            md, res[0][q] - lin, dts[0], res[1][q] - lin, dts[1], om[md - 1] - lin, -6 * I[md - 1], s['dV3'][md - 1]), flush=True)
