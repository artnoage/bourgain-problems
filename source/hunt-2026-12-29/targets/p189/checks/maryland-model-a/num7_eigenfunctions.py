"""Audit A of NOTE-MARYLAND-MODEL.md: direct test of the eigenfunctions of Prop. 1 (c), of completeness (e),
and of the limit |E|->infinity used in 7.1 (ii).  Floating point; a test, not a proof."""
import math
import numpy as np

def setup(D, M):
    xi = np.arange(M) / M
    grids = np.meshgrid(*([xi] * D), indexing='ij')
    n1 = np.fft.fftfreq(M, 1.0 / M)
    ns = np.meshgrid(*([n1] * D), indexing='ij')
    return grids, ns

def v_E(E, D, M, g, eps, om, grids, ns):
    c = 2 * eps * sum(np.cos(2 * np.pi * x) for x in grids)
    a = np.arctan((E - c) / g) / np.pi
    beta = a - a.mean()
    bh = np.fft.fftn(beta) / beta.size            # Fourier coefficients with e^{+2 pi i n xi}
    nw = sum(n * o for n, o in zip(ns, om))
    den = 1 - np.exp(-2j * np.pi * nw); den.flat[0] = 1
    ph = -bh / den; ph.flat[0] = 0
    psi = np.fft.ifftn(ph) * beta.size
    vh = np.exp(2j * np.pi * psi) / (E - c + 1j * g)
    vh /= math.sqrt(np.mean(np.abs(vh) ** 2))
    v = np.fft.ifftn(vh)                           # v(x) = int vh e^{2 pi i x xi}
    return v, np.abs(psi.imag).max()

def N(E, D, M, g, eps, grids):
    c = 2 * eps * sum(np.cos(2 * np.pi * x) for x in grids)
    return .5 + np.mean(np.arctan((E - c) / g)) / np.pi

def h(t, D, M, g, eps, grids):
    t = t - math.floor(t)
    lo, hi = -1.0, 1.0
    while N(lo, D, M, g, eps, grids) > t: lo *= 2
    while N(hi, D, M, g, eps, grids) < t: hi *= 2
    for _ in range(200):
        mid = .5 * (lo + hi)
        if mid in (lo, hi): break
        if N(mid, D, M, g, eps, grids) < t: lo = mid
        else: hi = mid
    return .5 * (lo + hi)

for D, M, g, eps, om, Y in ((1, 512, 1.0, 1.0, ((math.sqrt(5) - 1) / 2,), 12), (1, 512, 0.7, -1.5, (math.sqrt(2) - 1,), 12),
                            (2, 128, 1.0, 0.8, (math.sqrt(2) - 1, math.sqrt(3) - 1), 3)):
    grids, ns = setup(D, M)
    for theta in (0.0, 0.1234):
        vt = theta + .5
        # V on the grid of points x (periodic indexing, |x| < M/2)
        xs = ns
        V = -g / np.tan(np.pi * (vt + sum(x * o for x, o in zip(xs, om))))
        worst = 0; orth = 0; S0 = 0.0
        ys = [(y,) for y in range(-Y, Y + 1)] if D == 1 else [(a, b) for a in range(-Y, Y + 1) for b in range(-Y, Y + 1)]
        for y in ys:
            E = h(vt + sum(a * o for a, o in zip(y, om)), D, M, g, eps, grids)
            v, im = v_E(E, D, M, g, eps, om, grids, ns)
            u = np.roll(v, y, axis=tuple(range(D)))
            Hu = V * u + eps * sum(np.roll(u, s, axis=j) for j in range(D) for s in (1, -1))
            core = np.ones(u.shape, bool)
            for x in xs: core &= np.abs(x) <= M // 4
            res = np.linalg.norm(((Hu - E * u))[core]) / (1 + abs(E))
            worst = max(worst, res); S0 += abs(u.flat[0]) ** 2
            orth = max(orth, im)
        print(f"D={D} g={g} eps={eps} theta={theta}:  max relative residual of H u = E_y u: {worst:.1e},  max|Im psi_E| {orth:.1e},  sum_y |phi_y(0)|^2 over |y|<={Y}: {S0:.10f}")
    for E in (10., 1e2, 1e3, 1e4, -1e4):
        v, _ = v_E(E, D, M, g, eps, om, grids, ns)
        print(f"     E={E:9.1f}: v_E(0)={v.flat[0]:.6f}  max_(x!=0)|v_E(x)|={np.sort(np.abs(v).ravel())[-2]:.2e}")

print("completeness, D=2, g=1, eps=0.8: sum over |y|<=Y of |phi_y(0)|^2")
D, M, g, eps, om = 2, 128, 1.0, 0.8, (math.sqrt(2) - 1, math.sqrt(3) - 1)
grids, ns = setup(D, M)
for theta in (0.0, 0.1234):
    acc = {}
    for a in range(-24, 25):
        for b in range(-24, 25):
            E = h(theta + .5 + a * om[0] + b * om[1], D, M, g, eps, grids)
            v, _ = v_E(E, D, M, g, eps, om, grids, ns)
            r = max(abs(a), abs(b)); acc[r] = acc.get(r, 0) + abs(v[-a, -b]) ** 2
    print("  theta", theta, [(Y, round(sum(acc[r] for r in range(Y + 1)), 9)) for Y in (3, 6, 12, 18, 24)])
