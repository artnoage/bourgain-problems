"""Search for flat resonances / D-states with ADVERSARIAL data (v=cos, floating point; not a proof).

Claim of Prop. 3.6 in the form of the second derivation: sup_X |R_eps[p_J]| >= exp(-C nu^2 log(1/r)), independently of |J|.
The windows contain at most NUMAX eigenvalues, as in the paper (nu <= nu_l).
"""
import numpy as np
from check_resultants import h, eig_and_deriv, Reps, OMEGA, vcos

rng = np.random.default_rng(37)
NUMAX = 5


def data(J, x0, lam, center):
    w = np.sort(np.abs(np.linalg.eigvalsh(h(J, x0, lam)) - center))
    best = None
    for k in range(1, min(NUMAX, len(w) - 1) + 1):
        rho = 0.5 * (w[k - 1] + w[k])
        gap = 0.5 * (w[k] - w[k - 1])
        if best is None or gap / rho > best[2]:
            best = (rho, gap, gap / rho, k)
    return best


def run(lam, kind, L, trials):
    worst = (0, None)
    flat = np.inf
    for t in range(trials):
        J = (-L // 2, L // 2)
        s0 = int(rng.choice([1, -1]))
        eps = float(rng.choice([0, 1e-7, 1e-5]))
        if kind == "random":
            x0 = rng.uniform()
        else:  # reflection-symmetric phase x0 = -(j+k) omega/2 + {0,1/2}, or a critical point of v at a site
            x0 = (-int(rng.integers(-L // 3, L // 3)) * OMEGA / 2 + 0.5 * int(rng.integers(2))) % 1.0
        w, d = eig_and_deriv(J, x0, lam)
        a = int(rng.integers(len(w)))
        center = w[a] + 1e-3 * rng.normal()
        rho, gap, _, k = data(J, x0, lam, center)
        # tune the direction such that the diagonal factor of the eigenvalue a vanishes at x0
        u = rng.uniform(-1, 1, 2)
        sp, cp = u
        ep = -s0 * (sp * x0 + cp) * d[a] / lam
        if rng.integers(3) == 0:  # tune the slope as well: sp*x+cp vanishes at x0
            cp, ep = -sp * x0, 0.0
        m = max(abs(sp), abs(cp), abs(ep))
        sp, cp, ep = sp / m, cp / m, ep / m
        r = min(gap / (8 * np.pi * lam), 0.02)
        vals = []
        for x in np.linspace(x0 - r / 2, x0 + r / 2, 31):
            try:
                val, nu = Reps(J, x, lam, center, rho, s0, eps, sp, cp, ep)
                vals.append(val)
            except AssertionError:
                pass
        if not vals or nu == 0:
            continue
        q = max(vals) / (nu ** 2 * np.log(1 / r))
        if q < worst[0]:
            worst = (q, (nu, r, max(vals)))
        flat = min(flat, max(vals))
    return worst, flat


if __name__ == "__main__":
    for lam in [3.0, 6.0]:
        for kind in ["random", "symmetric"]:
            for L in [20, 60, 180]:
                worst, flat = run(lam, kind, L, 400 if L < 100 else 150)
                print(f"lam={lam} {kind:9s} |J|={L+1:4d}: min sup log|R| = {flat:8.2f};  min of sup log|R|/(nu^2 log 1/r) = {worst[0]:6.2f}  at (nu,r,log)={worst[1]}")
