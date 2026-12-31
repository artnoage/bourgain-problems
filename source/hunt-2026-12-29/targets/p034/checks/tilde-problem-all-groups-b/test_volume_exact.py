"""Exact rational test of (5.6): vol K(g_0..g_3) <= vol K(0,0,0,0), g_j with spectrum in -S, 0 not in S.

Only groups whose characters take values in {1, i, -1, -i} (products of Z_2 and Z_4) and g_j with coefficients in Q(i):
then K(g) is a polytope in R^{2n} with rational data, and its volume is computed exactly by Lasserre's recursion
    vol_d(P) = (1/d) sum_i (b_i / |a_{i,j}|) vol_{d-1}(facet i with the coordinate x_j eliminated).
Also checked exactly: invariance of the volume if all g_j are translated by the same y.
This is a sanity check, not a proof.
"""
import itertools
import random
import sys
import time

try:
    from gmpy2 import mpq as Q
except ImportError:
    from fractions import Fraction as Q

random.seed(20261231)
I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # powers of i as (re, im)


def merge(rows):
    """rows (a_1..a_d, b): a.x <= b. Scale to first nonzero |a| = 1, keep the tightest of parallel rows.
    Returns None if a row 0 <= b with b < 0 occurs (empty polytope)."""
    best = {}
    for r in rows:
        a, b = r[:-1], r[-1]
        p = next((x for x in a if x != 0), None)
        if p is None:
            if b < 0:
                return None
            continue
        s = abs(p)
        key = tuple(x / s for x in a)
        v = b / s
        if key not in best or v < best[key]:
            best[key] = v
    return [k + (v,) for k, v in best.items()]


def vol(rows, d):
    rows = merge(rows)
    if rows is None:
        return Q(0)
    if d == 1:
        up = min(r[1] / r[0] for r in rows if r[0] > 0)
        lo = max(r[1] / r[0] for r in rows if r[0] < 0)
        return max(Q(0), up - lo)
    total = Q(0)
    for i, r in enumerate(rows):
        j = next(t for t in range(d) if r[t] != 0)
        if r[-1] == 0:
            continue
        sub = []
        for l, s in enumerate(rows):
            if l == i:
                continue
            f = s[j] / r[j]
            sub.append(tuple(s[t] - f * r[t] for t in range(d + 1) if t != j))
        total += r[-1] / abs(r[j]) * vol(sub, d - 1)
    return total / d


def power(mods, g, x):
    """k with g(x) = i^k"""
    return sum(gi * xi * (4 // m) for gi, xi, m in zip(g, x, mods)) % 4


def polytope(mods, A1, pts, gs, r=Q(1)):
    rows = []
    for j in range(4):
        for x in pts:
            row = []
            for g in A1:
                re, im = I4[(j + power(mods, g, x)) % 4]
                row += [Q(re), Q(-im)]          # Re(i^j c gamma(x)), c = u + iv
            rows.append(tuple(row) + (r + gs[j][x],))
    return rows


def random_coeffs(S, size):
    D = 60
    c = {s: (Q(random.randint(-D, D)), Q(random.randint(-D, D))) for s in S}
    t = sum(abs(a) + abs(b) for a, b in c.values()) or Q(1)
    return {s: (a * size / t, b * size / t) for s, (a, b) in c.items()}


def real_part(mods, coeffs, pts, y=None):
    """Re sum c_chi conj(chi)(x - y) as a dict x -> rational"""
    out = {}
    for x in pts:
        z = tuple((xi - (yi if y else 0)) % m for xi, yi, m in zip(x, y or x, mods))
        v = Q(0)
        for s, (a, b) in coeffs.items():
            re, im = I4[(-power(mods, s, z)) % 4]
            v += a * re - b * im
        out[x] = v
    return out


def run(mods, A1, trials, translate=2):
    pts = list(itertools.product(*[range(m) for m in mods]))
    S = [g for g in pts if any(g)]
    d = 2 * len(A1)
    zero = [{x: Q(0) for x in pts}] * 4
    t0 = time.time()
    v0 = vol(polytope(mods, A1, pts, zero), d)
    best, nonempty, checked = Q(0), 0, 0
    for t in range(trials):
        size = random.choice([Q(1, 10), Q(1, 3), Q(1), Q(2), Q(3)])
        cs = [random_coeffs(S, size) for _ in range(4)]
        if t % 3 == 1:
            cs = [cs[0]] * 4
        gs = [real_part(mods, c, pts) for c in cs]
        v = vol(polytope(mods, A1, pts, gs), d)
        assert v <= v0, ("VIOLATION", mods, A1, cs)
        if v > 0:
            nonempty += 1
        best = max(best, v / v0)
        if t < translate:
            y = random.choice(pts)
            hs = [real_part(mods, c, pts, y) for c in cs]
            assert vol(polytope(mods, A1, pts, hs), d) == v
            checked += 1
    print(f"G=Z{list(mods)} A1={A1} real dim {d}: vol K_0 = {v0} (exact), {nonempty}/{trials} of positive volume, "
          f"max ratio = {float(best):.6f} <= 1 exactly; translation invariance exact in {checked} cases; {time.time()-t0:.0f}s")
    sys.stdout.flush()
    return nonempty


if __name__ == "__main__":
    total = 0
    total += run((4,), [(1,)], 300)
    total += run((4, 4), [(1, 2)], 100)
    total += run((4,), [(1,), (2,)], 100)
    total += run((4,), [(1,), (3,)], 100)
    total += run((2, 2), [(1, 0), (1, 1)], 100)
    total += run((2, 2, 2), [(1, 0, 0), (0, 1, 1)], 60)
    total += run((2, 4), [(1, 1), (0, 2)], 60)
    total += run((2, 4), [(0, 1), (1, 3)], 60)
    total += run((4,), [(1,), (2,), (3,)], 12, translate=1)
    print("bodies of positive volume:", total, "- no violation of (5.6)")
