"""Test of (5.6): vol K(g_0..g_3) <= vol K_0 for |A_1| = 1, 2 on small cyclic groups Z_m (floating point, exact polytopes via qhull).
K(g) = { h in C_{A_1} : Re(i^j h(x)) <= t + Re g_j(x) for all x, j }, t = 3 c_*.
0 not in S is needed: control with g_j = const > 0.
"""
import numpy as np, itertools
from scipy.spatial import HalfspaceIntersection, ConvexHull, QhullError
from scipy.optimize import linprog
rng = np.random.default_rng(3)
t = 3*np.exp(-2)/(3*np.sqrt(2))
def vol(m, A1, g):
    """g: array (4,m) of real functions Re g_j(x)."""
    n = len(A1); x = np.arange(m)
    rows = []; rhs = []
    for j in range(4):
        for xx in x:
            r = []
            for a in A1:
                w = (1j**j)*np.exp(2j*np.pi*a*xx/m)
                r += [w.real, -w.imag]
            rows.append(r); rhs.append(t+g[j, xx])
    H = np.array(rows); b = np.array(rhs)
    # Chebyshev centre
    nr = np.linalg.norm(H, axis=1)
    c = np.zeros(2*n+1); c[-1] = -1
    res = linprog(c, A_ub=np.hstack([H, nr[:, None]]), b_ub=b, bounds=[(None, None)]*(2*n)+[(0, None)], method='highs')
    if res.status != 0 or res.x[-1] < 1e-9:
        return 0.0
    ctr = res.x[:-1]
    hs = HalfspaceIntersection(np.hstack([H, -b[:, None]]), ctr, qhull_options='QJ')
    return ConvexHull(hs.intersections, qhull_options='QJ').volume
worst = 0; cnt = 0; nonempty = 0
for m, A1 in [(5, [1]), (7, [1]), (8, [3]), (12, [1]), (5, [1, 2]), (7, [1, 3]), (8, [1, 4]), (9, [1, 2])]:
    v0 = vol(m, A1, np.zeros((4, m)))
    w = 0
    for trial in range(60 if len(A1) == 1 else 25):
        S = rng.choice(np.arange(1, m), size=rng.integers(1, m), replace=False)
        size = rng.choice([0.02, 0.05, 0.1, 0.3])
        g = np.zeros((4, m))
        for j in range(4):
            a = rng.normal(size=len(S))+1j*rng.normal(size=len(S)); a *= size/np.abs(a).sum()
            g[j] = np.real(sum(ai*np.exp(-2j*np.pi*s*np.arange(m)/m) for ai, s in zip(a, S)))
        v = vol(m, A1, g); cnt += 1; nonempty += v > 0
        w = max(w, v/v0)
    # translate of K_0: g_j = Re(i^j h0), h0 in C_{A_1}: ratio must be 1
    h0 = sum((0.03+0.02j)*np.exp(2j*np.pi*a*np.arange(m)/m) for a in A1)
    gt = np.array([np.real((1j**j)*h0) for j in range(4)])
    vt = vol(m, A1, gt)/v0
    vc = vol(m, A1, np.full((4, m), 0.02))/v0
    worst = max(worst, w)
    print("m=%2d A_1=%s: max vol K(g)/vol K_0 = %.6f (random g, 0 not in S); translate: %.6f; control 0 in S: %.4f" % (m, A1, w, vt, vc))
print("tests", cnt, "nonempty", nonempty, "worst ratio", worst)
assert worst <= 1+1e-6
