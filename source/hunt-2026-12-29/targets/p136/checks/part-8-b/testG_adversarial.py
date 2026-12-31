"""Test G: try to break (44.15): maximise +-S.dV3 over the box (44.14).
Coordinate ascent on the third order Taylor polynomial (a quadratic function of I), then evaluation of the full
frequencies (w-plane solver) at the maximiser.  p = 2, chain nu = 0, m = 40 blocks reduced to the relevant modes."""
import numpy as np, time
from numba import njit
import comb
from testC_4415 import setup, rho
PI = np.pi

@njit(cache=True)
def ascent(n, s, ub, I, sweeps):
    Np = n.shape[0]; p3 = PI ** 3
    idx = np.nonzero(s)[0]
    # A_l = sum_{n in S} s_n I_n d_{nl},  Bl = sum_{n in S} s_n n d_{nl},  C_n = sum_k k I_k d_{nk} (n in S)
    B = np.zeros(Np); A = np.zeros(Np); C = np.zeros(Np)
    for l in range(Np):
        for i in idx:
            if i != l:
                d = 1.0 / (n[l] ** 2 - n[i] ** 2) ** 2
                B[l] += s[i] * n[i] * d; A[l] += s[i] * I[i] * d; C[i] += n[l] * I[l] * d
    for sw in range(sweeps):
        change = 0.0
        for l in range(Np):
            # f as a function of x = I_l:  a x^2 + b x
            a = -3.0 / p3 * B[l]; b = -6.0 / p3 * n[l] * A[l]
            if s[l] != 0:
                a += s[l] * 9.0 / (16 * p3 * n[l] ** 3); b += -6.0 / p3 * s[l] * C[l]
            best = I[l]; fb = a * best * best + b * best
            cands = (1e-12 * ub[l], ub[l], (-b / (2 * a)) if a < 0 else ub[l])
            for x in cands:
                if x < 1e-12 * ub[l] or x > ub[l]: continue
                f = a * x * x + b * x
                if f > fb + 1e-18 * abs(fb): fb = f; best = x
            if best != I[l]:
                dx = best - I[l]; change += abs(dx) / ub[l]; I[l] = best
                if s[l] != 0:
                    for k in range(Np):
                        if k != l: A[k] += s[l] * dx / (n[l] ** 2 - n[k] ** 2) ** 2
                for i in idx:
                    if i != l: C[i] += n[l] * dx / (n[l] ** 2 - n[i] ** 2) ** 2
        if change == 0.0: return sw + 1
    return sweeps

if __name__ == "__main__":
    rng = np.random.default_rng(2)
    m = 40; kappa = 0.03
    n, blk, D, Y, tau, M = setup(m)
    ub = 9 * kappa * rho(blk.astype(float), M)
    print("p=2, m=%d, |E|=%d, kappa=%g" % (m, len(n), kappa))
    for name, SS in (("D", D), ("Y", Y)):
        for j in (0, 1, 2, 3, 4, 6, 10, 20, 30, 37, 40):
            t0 = time.time(); best = (0, None)
            for sign in (1, -1):
                s = np.zeros(len(n)); s[SS[j]] = 2 * tau * sign
                for start in range(3):
                    I = ub * (np.ones(len(n)) if start == 0 else rng.uniform(0, 1, len(n)))
                    ascent(n, s, ub, I, 60)
                    dv = comb.solve(n, I, Q=4)['dV3']; val = float(s @ dv)
                    if val > best[0]: best = (val, I.copy())
            r = rho(float(j), M)
            print("  %s_%-2d  max S.dV3 = %.3e   /(kappa^1.5 rho_j) = %.3e   *(j+1)/(kappa^2 rho_j) = %.3e  [%.0fs]" % (
                name, j, best[0], best[0] / kappa ** 1.5 / r, best[0] * (j + 1) / kappa ** 2 / r, time.time() - t0), flush=True)
