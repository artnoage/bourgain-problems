# (a) Lemma 3.1 by direct quadrature (own formula for the boundary values), (b) Lemma 3.2: the removal procedure on nasty sets,
# (c) Lemma 3.3 in the omega-dominated regime, with explicit extremisers: d = +-1 on a small set near xi, chosen by a bang-bang rule.
import numpy as np
rng = np.random.default_rng(2024)

# (a)
worst = 0; dev = 0
for t in range(60):
    k = rng.integers(1, 7); e = np.sort(rng.uniform(-1, 1, 2 * k)); I = e.reshape(k, 2)
    if (I[:, 1] - I[:, 0]).min() < 1e-3: continue
    def L(z): return sum(np.log((b - z) / (a - z)) for a, b in I)               # int_A dv/(v-z)
    def Lre(v): return sum(np.log(np.abs((b - v) / (a - v))) for a, b in I)      # principal value
    xs = []; ws = []
    x, wt = np.polynomial.legendre.leggauss(40)
    for a, b in I:        # substitution v = m + r tanh-like, graded to the end points
        s = np.linspace(-1, 1, 41) * 18
        for s0, s1 in zip(s[:-1], s[1:]):
            u = (s0 + s1) / 2 + (s1 - s0) / 2 * x; th = np.tanh(u); xs.append((a + b) / 2 + (b - a) / 2 * th); ws.append((s1 - s0) / 2 * wt * (b - a) / 2 / np.cosh(u) ** 2)
    xs = np.concatenate(xs); ws = np.concatenate(ws)
    ok = np.ones(len(xs), bool)
    for a, b in I: ok &= (np.abs(xs - a) > 1e-15) & (np.abs(xs - b) > 1e-15)
    xs, ws = xs[ok], ws[ok]
    # boundary value of h = (1/(pi i)) L(v+i0) = 1_A - (i/pi) Lre ;  w=exp(i pi h/2) = i exp(Lre/2) on A
    tau = np.exp(Lre(xs) / 2); a_ = 2 * tau / (1 + tau ** 2)
    z = rng.uniform(-1.5, 1.5, 300) + 1j * 10 ** rng.uniform(-1.5, 1, 300)
    calA = (ws * a_ / (xs - z[:, None])).sum(1)
    w = np.exp(L(z) / 2); B = (w - 1) / (w + 1)
    dev = max(dev, np.abs(calA - np.pi * B).max()); worst = max(worst, np.abs(calA).max() / np.pi)
print("(a) max |calA - pi B| = %.1e (quadrature), sup |calA|/pi = %.4f" % (dev, worst))

# (b) sets on the grid of dyadic intervals of length 2^-n0; Cantor-like sets with small islands at all scales
def lemma32(ind, n, L, om1):
    # ind: indicator on cells of length 2^-n in [-L,L); returns A_n
    A = ind.astype(float).copy(); mA = A.sum() * 2. ** -n
    S = sum(1 / (k + 1) ** 2 for k in range(2000)); th0 = min(1, om1 * mA / 2 / ((2 * L + 2) * S))
    for k in range(n, -1, -1):
        q = 2 ** (n - k); M = A.reshape(-1, q); m = M.sum(1) / q
        M[m < th0 / (k + 1) ** 2] = 0
    return A, th0, mA
mn = 9.; lossmax = 0
for t in range(40):
    n = 16; L = 2; N = 2 * L * 2 ** n; ind = np.zeros(N, bool)
    if t % 2:
        for j in range(rng.integers(3, 60)):
            c = rng.integers(N); s = int(2 ** rng.uniform(0, n)); ind[max(0, c - s):c + s] = True
            hole = rng.random(max(0, min(N, c + s) - max(0, c - s))) < rng.random(); ind[max(0, c - s):c + s] &= ~hole
    else:
        ind[:] = True
        for k in range(1, n):
            q = 2 ** (n - k); M = ind.reshape(-1, q); M[rng.random(len(M)) < rng.uniform(0, 3) / (k + 1) ** 1.5] = False
        ind |= rng.random(N) < 1e-3
    if ind.sum() == 0: continue
    om1 = rng.uniform(.05, .5); A, th0, mA = lemma32(ind, n, L, om1); assert (A <= ind).all()
    lossmax = max(lossmax, (ind.sum() - A.sum()) * 2. ** -n / (om1 * mA / 2))
    for k in range(n + 1):
        q = 2 ** (n - k); m = A.reshape(-1, q).sum(1) / q; pos = m > 0
        if pos.any(): mn = min(mn, (m[pos] * (k + 1) ** 2 / th0).min())
print("(b) Lemma 3.2: min over dyadic I with |A_n n I|>0 of |A_n n I|/(theta_k|I|) = %.3f (>=1);  max loss/(omega_1|A|/2) = %.3f (<=1)" % (mn, lossmax))

# (c) greedy extremisers for sup |E_f F-F(z)|^2/E_f|F-F(z)|^2 in the regime omega >> (w/h)^(1/2)
def cell(a, b, zeta, w):
    F = lambda p: np.log((b - p) / (a - p)); xi, eta = zeta.real, zeta.imag
    return (F(zeta) - F(1j * w)) / (zeta - 1j * w), (np.arctan((b - xi) / eta) - np.arctan((a - xi) / eta)) / eta, (np.arctan(b / w) - np.arctan(a / w)) / np.pi
best = {}
for t in range(30000):
    w = 10 ** rng.uniform(-9, -4); om = 10 ** rng.uniform(-4, -2)
    m0 = 10 ** rng.uniform(np.log10(w), -.7); xi = m0 * rng.choice([-1, 1]); m = abs(xi) + w; r2 = om * m
    eta = r2 * 10 ** rng.uniform(-3, 2.5)
    s1, s2 = 10 ** rng.uniform(-3, 2, 2) * r2                  # d=+1 on [xi-?,xi], d=-1 on the other side: maximises Re or Im part
    typ = rng.integers(4)
    zeta = xi + 1j * eta
    g = [-1, 2., 0]
    segs = []
    if typ == 0: segs = [(xi - s1, xi, 1.), (xi, xi + s2, -1.)]
    if typ == 1: segs = [(xi - s1, xi + s1, 1.)]
    if typ == 2: segs = [(xi - s1, xi + s1, -1.)]
    if typ == 3: segs = [(xi - s1, xi - s1 / 2, 1.), (xi + s2 / 2, xi + s2, -1.)]
    # rescale lengths to respect int_{|v|<=r}|d|<=2 om r  (all mass sits at distance about |xi|)
    lo = min(abs(s[0]) if s[0] * xi > 0 else 0 for s in segs); lo = min([lo] + [abs(s[1]) for s in segs]); tot = sum(s[1] - s[0] for s in segs)
    if lo <= 0 or max(abs(s[1]) for s in segs) > 1 or max(abs(s[0]) for s in segs) > 1: continue
    omh = tot / (2 * lo)                                  # upper bound for omega(h)
    if omh > .01: continue
    a0, b0, z0 = cell(np.array([-1., 0.]), np.array([0., 2.]), zeta, w)
    Phi, D, Z = a0.sum(), b0.sum(), z0.sum()
    for (a, b, dv) in segs:
        a1, b1, z1 = cell(a, b, zeta, w); Phi -= dv * a1; D -= dv * b1; Z -= dv * z1
    ratio = w / (np.pi * Z) * abs(Phi) ** 2 / D; c = ratio / (omh + np.sqrt(w))
    if c > best.get(typ, (0,))[0]: best[typ] = (c, ratio / omh, w, omh, xi, eta)
for k_ in sorted(best): print("(c) type %d: sup ratio/(omega+sqrt(w/h)) = %.3f, ratio/omega=%.3f at w=%.1e omega=%.1e xi=%.1e eta=%.1e" % ((k_,) + best[k_]))
