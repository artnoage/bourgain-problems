"""Test of (5.6): vol K(g_0..g_3) <= vol K(0,0,0,0) for g_j with spectrum in -S, 0 not in S.

G = finite abelian group (product of cyclic groups).  C_{A_1} is identified with R^{2n}.
K(g) = {h : Re(i^j h(x)) <= r + Re g_j(x) for all x in G, j = 0..3}: a polytope with 4|G| facets.
Volumes with qhull (floating point); the deficit is reported relative to vol K_0.
"""
import itertools, sys
import numpy as np
from scipy.spatial import HalfspaceIntersection, ConvexHull
from scipy.optimize import linprog

rng = np.random.default_rng(20261231)


def group(mods):
    pts = np.array(list(itertools.product(*[range(m) for m in mods])))
    return pts


def char(mods, g, pts):
    ph = sum(g[i] * pts[:, i] / mods[i] for i in range(len(mods)))
    return np.exp(2j * np.pi * ph)


def halfspaces(mods, A1, pts, r, gs):
    """rows (a, b) with a.x + b <= 0, x = (Re c_1, Im c_1, ...)"""
    n = len(A1)
    chars = [char(mods, g, pts) for g in A1]
    rows = []
    for j in range(4):
        w = 1j ** j
        for ix in range(len(pts)):
            a = np.zeros(2 * n)
            for t in range(n):
                z = w * chars[t][ix]
                a[2 * t] = z.real       # coefficient of Re c_t
                a[2 * t + 1] = -z.imag  # coefficient of Im c_t
            rows.append(np.append(a, -(r + gs[j][ix].real)))
    return np.array(rows)


def volume(H):
    d = H.shape[1] - 1
    A, b = H[:, :-1], -H[:, -1]
    nrm = np.linalg.norm(A, axis=1)
    # Chebyshev centre
    res = linprog(np.append(np.zeros(d), -1.0), A_ub=np.hstack([A, nrm[:, None]]), b_ub=b,
                  bounds=[(None, None)] * d + [(None, None)], method="highs")
    if not res.success or res.x[-1] < 1e-7:
        return 0.0
    hs = HalfspaceIntersection(H, res.x[:-1], qhull_options="QJ")
    return ConvexHull(hs.intersections, qhull_options="QJ").volume


def random_g(mods, S, pts, size):
    g = np.zeros(len(pts), complex)
    c = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
    c *= size / np.sum(np.abs(c))
    for t, s in enumerate(S):
        g += c[t] * np.conj(char(mods, s, pts))
    return g


def run(mods, A1, S, trials, r=1.0, climb=0):
    pts = group(mods)
    zero = [np.zeros(len(pts), complex)] * 4
    v0 = volume(halfspaces(mods, A1, pts, r, zero))
    best = 0
    nonempty = 0
    for _ in range(trials):
        size = rng.choice([0.05, 0.2, 0.5, 1.0, 2.0, 4.0])
        mode = rng.integers(3)
        if mode == 0:
            gs = [random_g(mods, S, pts, size) for _ in range(4)]
        elif mode == 1:                      # near a translate g_j = i^j g
            g = random_g(mods, S, pts, size)
            gs = [1j ** j * g + random_g(mods, S, pts, 0.1 * size) for j in range(4)]
        else:                                # all g_j equal
            g = random_g(mods, S, pts, size)
            gs = [g] * 4
        v = volume(halfspaces(mods, A1, pts, r, gs))
        if v > 0:
            nonempty += 1
        best = max(best, v / v0)
    # hill climbing from random points
    cbest = 0
    for _ in range(climb):
        gs = [random_g(mods, S, pts, 1.0) for _ in range(4)]
        v = volume(halfspaces(mods, A1, pts, r, gs))
        step = 0.5
        for it in range(120):
            hs = [gs[j] + random_g(mods, S, pts, step) for j in range(4)]
            w = volume(halfspaces(mods, A1, pts, r, hs))
            if w > v:
                gs, v = hs, w
            else:
                step = max(step * 0.93, 1e-3)
        cbest = max(cbest, v / v0)
    print(f"G=Z{mods} A1={A1} S={S}: vol K0={v0:.6f}, max ratio random={best:.6f} ({nonempty}/{trials} nonempty)"
          + (f", hill climb={cbest:.6f}" if climb else ""))
    sys.stdout.flush()
    return best, cbest


if __name__ == "__main__":
    # n = 1 (real dimension 2)
    run([7], [(1,)], [(s,) for s in range(1, 7)], 400, climb=6)
    run([8], [(1,)], [(s,) for s in range(1, 8)], 400, climb=6)
    run([12], [(1,)], [(2,), (5,), (7,), (11,)], 400, climb=6)
    # n = 2 (real dimension 4)
    run([5], [(1,), (2,)], [(s,) for s in range(1, 5)], 200, climb=3)
    run([7], [(1,), (3,)], [(s,) for s in range(1, 7)], 200, climb=3)
    run([2, 2], [(1, 0), (1, 1)], [(1, 0), (0, 1), (1, 1)], 200, climb=3)
    run([2, 4], [(1, 1), (0, 2)], [(1, 0), (0, 1), (1, 1), (0, 3), (1, 3), (0, 2), (1, 2)], 100, climb=2)
    # A_1 containing gamma and -gamma
    run([7], [(1,), (6,)], [(s,) for s in range(1, 7)], 200, climb=3)
    # n = 3 (real dimension 6)
    run([4], [(1,), (2,), (3,)], [(1,), (2,), (3,)], 60, climb=1)
    run([5], [(1,), (2,), (3,)], [(1,), (2,), (3,), (4,)], 40, climb=1)
