"""Check of the constants in the second derivation (A) of the report (random Whitney squares).

Plane with the l_1 norm (= the norm |y| + theta_0 |t| in the coordinates (theta_0 t, y)).
d(x) = min_z max(|x - z|_1, D_z) for a random finite set of (z, D_z).
For a random dyadic grid Q(x) is the maximal grid square with side <= d/20 on it.
Claims tested:
  (1) l(Q) <= d(x)/20 <= 2.2 l(Q);
  (2) P(Q(x) != Q(x')) <= 88 |x-x'|_1 / d(x);
  (3) for the net {x_a} of Lemma S2 (in the plane): for x in Q the first a with |x_a - c_Q| <= d(x_a)/8 has
      d(x_a) <= 1.2 d(x), |x - x_a| <= 0.2 d(x), and the reference point is within 2 d(x);
  (4) at most 42 indices a are possible for given x.
Numerical evidence only.
"""
import numpy as np

rng = np.random.default_rng(7)


def make_d(n, scale_min):
    z = rng.uniform(-1, 1, size=(n, 2))
    D = np.where(rng.random(n) < 0.5, 0.0, 10 ** rng.uniform(np.log10(scale_min), -0.5, size=n))

    def d(x):
        x = np.atleast_2d(x)
        r = np.abs(x[:, None, :] - z[None, :, :]).sum(-1)
        return np.maximum(r, D[None, :]).min(1)

    return z, D, d


def min_on_square(z, D, corner, side):
    """exact minimum of d on the closed square corner + [0, side]^2"""
    lo, hi = corner, corner + side
    gap = np.maximum(0, np.maximum(lo[None, :] - z, z - hi[None, :])).sum(1)
    return np.maximum(gap, D).min()


def whitney(z, D, d, x, g, r0):
    dx = d(x)[0]
    r = int(np.floor(np.log2(dx / 20)))
    r = min(r, r0)
    while True:
        side = 2.0 ** r
        corner = g + side * np.floor((x - g) / side)
        if min_on_square(z, D, corner, side) >= 20 * side:
            break
        r -= 1
        if r < -60:
            raise RuntimeError
    # maximality: larger sides are impossible because side <= d(x)/20; the first success from above is maximal
    return r, corner, side


worst1 = 0.0
worst2 = 0.0
worst3 = np.zeros(3)
worst4 = 0
pairs = 0
for trial in range(40):
    z, D, d = make_d(rng.integers(1, 25), 1e-3)
    r0 = 1
    # net for (3), (4) in a window around random points
    for _ in range(12):
        x = rng.uniform(-1.2, 1.2, 2)
        dx = d(x)[0]
        if dx <= 1e-6:
            continue
        # partner at a random relative distance
        u = rng.normal(size=2)
        u /= np.abs(u).sum()
        rel = 10 ** rng.uniform(-3, -1.9)
        xp = x + rel * dx * u
        n = 4000
        bad = 0
        for _g in range(n):
            g = rng.uniform(0, 2.0 ** r0, 2) - 2.0 ** (r0 + 1)
            r, c, s = whitney(z, D, d, x, g, r0)
            rp, cp, sp = whitney(z, D, d, xp, g, r0)
            worst1 = max(worst1, dx / 20 / s)
            assert s <= dx / 20 + 1e-15
            if r != rp or np.abs(c - cp).max() > s / 4:
                bad += 1
        worst2 = max(worst2, bad / n / rel)
        pairs += 1
        # greedy maximal family of disjoint balls B(x_a, d(x_a)/20) near x
        pts = x + rng.uniform(-0.6, 0.6, size=(4000, 2)) * dx
        dp = d(pts)
        keep = []
        for i in range(len(pts)):
            if dp[i] <= 0:
                continue
            ok = True
            for j in keep:
                if np.abs(pts[i] - pts[j]).sum() < (dp[i] + dp[j]) / 20:
                    ok = False
                    break
            if ok:
                keep.append(i)
        xa = pts[keep]
        da = dp[keep]
        cand = np.abs(xa - x).sum(1)
        poss = (cand <= 0.2 * dx) & (da >= 0.8 * dx)
        worst4 = max(worst4, int(poss.sum()))
        for _g in range(200):
            g = rng.uniform(0, 2.0 ** r0, 2) - 2.0 ** (r0 + 1)
            r, c, s = whitney(z, D, d, x, g, r0)
            cq = c + s / 2
            ok = np.abs(xa - cq).sum(1) <= da / 8
            if not ok.any():
                continue  # the greedy family is only maximal up to the sampling
            a = np.argmax(ok)
            ref = np.maximum(np.abs(xa[a] - z).sum(1), D)
            iz = np.where(ref < 1.5 * da[a])[0][0]
            worst3 = np.maximum(
                worst3,
                [da[a] / dx, np.abs(x - xa[a]).sum() / dx, max(np.abs(x - z[iz]).sum(), D[iz]) / dx],
            )
print("pairs", pairs)
print("(1) max d(x)/(20 l(Q))          %.3f   (claim 2.2)" % worst1)
print("(2) max P(Q!=Q') d(x)/|x-x'|    %.1f   (claim 88)" % worst2)
print("(3) d(x_a)/d, |x-x_a|/d, ref/d  %.3f %.3f %.3f   (claims 1.2, 0.2, 2)" % tuple(worst3))
print("(4) number of possible a        %d   (claim 42)" % worst4)
