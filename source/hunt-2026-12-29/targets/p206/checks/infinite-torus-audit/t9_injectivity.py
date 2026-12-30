"""Check of the principle used in finding 2: if n -> n.M is injective on spec(q), then int_0^1 |q(x+Mt)|^2 dt = ||q||_2^2 for EVERY x.
So a non-zero q which vanishes on one translate of the closed geodesic {Mt} has two different frequencies n, n' in spec(q) with n.M = n'.M.
(a) random trigonometric polynomials on T^2 with injective spectrum: the mean square on all translates is ||q||^2;
(b) q supported in two discs of radius r in T^2 (z and z+(0,1/2)): the translates that miss both discs exist iff the two arcs
    do not cover T; test of the arc length 2 r |M|/gcd and explicit collisions n.M = n'.M in spec(q)."""
import numpy as np
from math import gcd, pi
rng = np.random.default_rng(3)
worst = 0
for _ in range(200):
    M = rng.integers(-9, 10, 2)
    if not M.any(): continue
    seen, spec = set(), []
    for n in rng.integers(-12, 13, (60, 2)):
        l = int(n @ M)
        if l not in seen: seen.add(l); spec.append(n)
    spec = np.array(spec); c = rng.normal(size=len(spec)) + 1j * rng.normal(size=len(spec)); T = np.arange(1024) / 1024
    for x in rng.random((5, 2)):
        q = np.exp(2j * pi * ((spec @ x)[None, :] + T[:, None] * (spec @ M)[None, :])) @ c
        worst = max(worst, abs((np.abs(q) ** 2).mean() / (np.abs(c) ** 2).sum() - 1))
print("(a) mean square on translates versus norm: largest relative deviation %.1e" % worst)
bad = 0; tot = 0; missfound = 0
for _ in range(300):
    M = rng.integers(-6, 7, 2)
    if not M.any(): continue
    g0 = gcd(int(M[0]), int(M[1])); L = np.hypot(*M) / g0; r = rng.uniform(.005, .12); z = rng.random(2); tot += 1
    T = np.arange(20000) / 20000; ch = lambda p: ((M[1] * p[..., 0] - M[0] * p[..., 1]) / g0) % 1
    c1, c2 = ch(z), ch(z + np.array([0, .5])); v = rng.random(400); d = lambda a, b: np.abs((a - b + .5) % 1 - .5)
    for w in v[:40]:
        # a point x with character value w
        a, b = M[1] / g0, -M[0] / g0; x = np.array([a, b]) * w / (a * a + b * b)
        P = x[None, :] + T[:, None] * M[None, :]
        dist = min(np.sqrt((((P - zz + .5) % 1 - .5) ** 2).sum(1)).min() for zz in (z, z + np.array([0, .5])))
        pred = min(d(w, c1), d(w, c2)) / L                       # distance of the translate to the nearer centre
        if min(d(w, c1), d(w, c2)) / L < .24 and abs(dist - pred) > 2e-3: bad += 1
    if 4 * r * L < 1: missfound += int((np.minimum(d(v, c1), d(v, c2)) > r * L).any())
print("(b) distance of a translate to a disc centre = |chi-value difference| gcd/|M|: %d deviations in %d x 40 tests; translates missing both discs found in %d cases with 4 r |M|/gcd < 1" % (bad, tot, missfound))
