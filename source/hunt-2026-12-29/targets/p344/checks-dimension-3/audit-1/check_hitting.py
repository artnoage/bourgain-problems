"""Numerical illustration of the hitting lemma (Lemma 3.2): removed mass Q against sum |B_l|, in dimensions 1 and 2.
In dimension d the proof gives sum|B_l| <= (1 + (4/3)^{d/2}) Q.  Balls disjoint, radii rho_l = 2^k, removal times tau_l = 8 rho_l^2, t decreasing.
Periodic domain, heat flow by FFT.  Configurations: random disjoint balls of all sizes (big first / small first), clusters around a big ball."""
import numpy as np
rng = np.random.default_rng(0)


def run(d, n, balls):
    k = np.fft.fftfreq(n) * 2 * np.pi
    k2 = k ** 2 if d == 1 else k[:, None] ** 2 + k[None] ** 2
    w = np.ones((n,) * d); occ = np.zeros((n,) * d, bool); masks = {}; tot = 0
    for c, r in balls:
        o = np.arange(-r, r + 1)
        if d == 1:
            idx = ((c[0] + o[np.abs(o) < r]) % n,)
        else:
            X, Y = np.meshgrid(o, o, indexing='ij'); s = X ** 2 + Y ** 2 < r * r
            idx = ((c[0] + X[s]) % n, (c[1] + Y[s]) % n)
        if occ[idx].any(): continue
        occ[idx] = True; tot += len(idx[0])
        if r not in masks: masks[r] = np.zeros((n,) * d, bool)
        masks[r][idx] = True
    Q = 0; t = None
    for r in sorted(masks, reverse=True):
        tau = 8 * r * r
        if t is not None:
            w = np.fft.ifftn(np.fft.fftn(w) * np.exp(-(t - tau) * k2)).real
        Q += w[masks[r]].sum(); w[masks[r]] = 0; t = tau
    return tot / Q, tot / n ** d


for d, n in ((1, 2 ** 15), (2, 1024)):
    worst = {}
    for trial in range(30 if d == 1 else 8):
        R = [2 ** k for k in range(8 if d == 1 else 5, 0, -1)]
        for name, order in (('random, big first', R), ('random, small first', R[::-1])):
            balls = [(rng.integers(0, n, d), r) for r in order for _ in range(int((n / r) ** d / 6))]
            v = run(d, n, balls); worst[name] = max(worst.get(name, (0, 0)), v)
        c = np.full(d, n // 2); balls = [(c, R[0])]
        for r in R[1:]:
            balls += [(c + rng.integers(-3 * R[0], 3 * R[0], d), r) for _ in range(int(20 * (R[0] / r) ** d))]
        v = run(d, n, balls); worst['cluster around a big ball'] = max(worst.get('cluster around a big ball', (0, 0)), v)
    print(f'd={d}: bound 1+(4/3)^(d/2) = {1 + (4 / 3) ** (d / 2):.3f};  largest sum|B_l|/Q (and the covered fraction there):',
          {k: (round(float(v[0]), 3), round(float(v[1]), 3)) for k, v in worst.items()}, flush=True)
