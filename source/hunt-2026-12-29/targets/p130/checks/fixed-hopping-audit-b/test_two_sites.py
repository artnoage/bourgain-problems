"""Two-site example for Lemma 10(3), without Monte Carlo noise from tiny windows.
P(|f-c| < 2 nu) <= 4 nu * sup(density of f), f = l.(S h + B xi), restricted to property (1).  The claim P <= 16 nu/t for every c follows from sup density <= 4/t.
Reported: R = t * sup density / 4 (must be <= 1).  The density is resolved with bins of relative width 1/200, 1/400, 1/800 of the range; R must be stable under refinement.
For B l = 0 the density is known: f = 0.577 (h_1 - h_2), so R = P((1)) * a^kappa/(4*0.577)."""
import numpy as np
rng = np.random.default_rng(21); kap = 1 / 32; l = np.array([1, -1]); M = 20; mm = 2000000
for p, name in ((0.5, "S^T l = 0"), ((1 + np.sqrt(1 / 3)) / 2, "B l = 0  "), (0.9, "generic  ")):
    c, s = np.sqrt(p), np.sqrt(1 - p); U = np.array([[c, -s], [s, c]]); S = (U ** 2).T; B = 2 * S @ S.T; B[0, 0] /= 2; B[1, 1] /= 2
    for e in (8, 16, 32, 64, 128):
        a = 10.0 ** -e; bins = (200, 400, 800); lo = -1.5; hi = 1.5
        scale = a if np.abs(B @ l).max() > 1e-9 else a ** (1 + kap)          # f in this unit is of order one
        H = [np.zeros(k) for k in bins]; good = 0
        for _ in range(M):
            h = (rng.uniform(0, 1, (mm, 2)) - .4) * a ** kap                  # in units of a
            q = np.sqrt(rng.uniform(.3, 1, (mm, 2))) * np.exp(2j * np.pi * rng.uniform(size=(mm, 2)))
            xi = abs(q @ U) ** 2; g = (xi >= a ** kap).all(1); good += g.sum()
            f = ((h @ S.T + xi @ B) @ l)[g] * (a / scale)
            for i, k in enumerate(bins): H[i] += np.histogram(f, k, (lo, hi))[0]
        dens = [H[i].max() / (M * mm) / ((hi - lo) / k) / scale for i, k in enumerate(bins)]
        t = a ** (1 + 2 * kap); R = [t * D / 4 for D in dens]
        ex = f"  exact {good/(M*mm)*a**kap/(4*np.abs(S.T@l).max()):.5f}" if scale != a else ""
        print(f"{name} A=1e-{e:<4d} P((1))={good/(M*mm):.3f}  R = " + " ".join(f"{r:.5f}" for r in R) + ex, flush=True)
