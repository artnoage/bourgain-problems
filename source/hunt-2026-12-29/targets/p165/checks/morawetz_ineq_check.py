"""Numerical test (not a proof) of the inequality behind Lemma 4, at one fixed time.

By scaling one may take ell = 1.  With the identity for dM/dt (checked in morawetz_check.py) Lemma 4 is the bound
   int zeta^2 (3/2 rho_x^2 + kappa |v|^{p+3})  -  dM/dt   <=  C * RHS,
   RHS = M E + M^2 + (M E^{1/2} + M^{3/2}) ||F||,      M, E, ||F|| over c^* = (0,3), c = (1,2).
We print the largest quotient over many random v, F of different frequency and size.
Every quantity is computed from the formula for dM/dt in the text; the quotient must stay bounded.
"""
import numpy as np

rng = np.random.default_rng(1)
n = 6000
x = np.linspace(0, 3, n + 1)
h = x[1] - x[0]
w = np.full(n + 1, h); w[0] = w[-1] = h / 2


def smoothstep(s):
    s = np.clip(s, 0, 1)
    f = lambda r: np.where(r > 0, np.exp(-1 / np.maximum(r, 1e-12)), 0.0)
    return f(s) / (f(s) + f(1 - s))


zeta = smoothstep((x - 0.05) / 0.9) * smoothstep((2.95 - x) / 0.9)
dz = np.gradient(zeta, h, edge_order=2)


def integ(f):
    return np.sum(f * w)


def signed(f):
    """S f(x) = int sgn(y-x) f(y) dy"""
    c = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) * h / 2)])
    return c[-1] - 2 * c


def quotient(v, vx, vxx, F, Fx, p):
    kappa = 2 * (p - 1) / (p + 1)
    rho = np.abs(v) ** 2
    j = np.imag(np.conj(v) * vx)
    rx = 2 * np.real(np.conj(v) * vx)
    rxx = 2 * np.real(np.conj(v) * vxx) + 2 * np.abs(vx) ** 2
    T = 2 * np.abs(vx) ** 2 - rxx / 2 + (p - 1) / (p + 1) * np.abs(v) ** (p + 1)
    G = 2 * np.real(np.conj(vx) * F) - np.real(np.conj(vx) * F + np.conj(v) * Fx)
    imF = np.imag(np.conj(v) * F)
    dM = (integ(zeta ** 2 * (2 * rho * T - 4 * j ** 2))
          + 2 * integ(dz * j * signed(zeta * j))
          + integ(zeta * rho * signed(dz * T))
          + 2 * integ(zeta * imF * signed(zeta * j))
          + integ(zeta * rho * signed(zeta * G)))
    main = integ(zeta ** 2 * (1.5 * rx ** 2 + kappa * np.abs(v) ** (p + 3)))
    M = integ(rho); E = integ(np.abs(vx) ** 2 + np.abs(v) ** (p + 1)); f = np.sqrt(integ(np.abs(F) ** 2))
    rhs = M * E + M ** 2 + (M * np.sqrt(E) + M ** 1.5) * f
    return (main - dM) / rhs, main / rhs


def rand_fun(kmax, conc):
    k = rng.uniform(-kmax, kmax, 6)
    a = rng.normal(size=6) + 1j * rng.normal(size=6)
    f = sum(ai * np.exp(1j * ki * x) for ai, ki in zip(a, k))
    fx = sum(1j * ki * ai * np.exp(1j * ki * x) for ai, ki in zip(a, k))
    fxx = sum(-ki ** 2 * ai * np.exp(1j * ki * x) for ai, ki in zip(a, k))
    if conc > 0:                       # Gaussian concentration around a random point
        x0 = rng.uniform(0, 3)
        g = np.exp(-conc * (x - x0) ** 2); gx = -2 * conc * (x - x0) * g
        gxx = (-2 * conc + 4 * conc ** 2 * (x - x0) ** 2) * g
        fxx = fxx * g + 2 * fx * gx + f * gxx
        fx = fx * g + f * gx
        f = f * g
    return f, fx, fxx


for p in (5.0, 5.25, 2.0):
    best = -np.inf; big_main = 0
    for kmax in (0.1, 1, 5, 20, 60):
        for conc in (0, 1, 30, 400):
            for amp in (1e-2, 1, 10):
                for fa in (0, 1, 1e2, 1e4):
                    for _ in range(12):
                        v, vx, vxx = rand_fun(kmax, conc)
                        F, Fx, _u = rand_fun(rng.choice([1, 20, 60]), rng.choice([0, 30, 400]))
                        q, m = quotient(amp * v, amp * vx, amp * vxx, fa * amp * F, fa * amp * Fx, p)
                        best = max(best, q); big_main = max(big_main, m)
    print(f"p={p}: max (main - dM/dt)/RHS = {best:.3f};   for comparison max main/RHS = {big_main:.3g}")
