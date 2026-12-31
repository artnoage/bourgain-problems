"""Direct test of Lemma 28.3 at an irrational frequency: Dirichlet box 0<=n<N, |n-m|<=W of H'_{omega,t};
#eigenvalues in [s1,s2] against 2 N (rho(s1)-rho(s2)), rho computed along the orbit from the exact cocycle.
Expected error O(1) in the count (boundary)."""
import numpy as np
from math import pi
from exact_cocycle import *
from test_count import make, v1, f1, f2, v3, f3, golden
import scipy.linalg as sl_

def box_eigs(mod, t, N, W):
    lam = mod.lam; om = mod.om
    b = 2 * W + 1
    ind = lambda n, d: n * b + d + W
    H = np.zeros((b + 1 + 1, N * b))        # lower banded storage, bandwidth b+1
    for n in range(N):
        for d in range(-W, W + 1):
            i = ind(n, d)
            H[0, i] = mod.V(n, n - d, t, om)
            # neighbours with larger index: (n+1,m): d+1 -> index + b+1 ; (n,m-1): d+1 -> index+1 (sign -1); (n,m+1): d-1 smaller
            if n + 1 < N and d + 1 <= W: H[b + 1, i] = 1.0
            if d + 1 <= W: H[1, i] = -1.0
    ev = sl_.eigvals_banded(H, lower=True, select='v', select_range=(lam * mod.f(0) - 0.5, lam * mod.f(0) + 0.5))
    return lam * (ev - lam * mod.f(0))

def rho(mod, s, t, N, W=3, J=2, y0=0.123):
    om = mod.om
    xs = [t + i * om for i in range(-5, N + 5)]
    Nj = N_rows(mod, s, xs, om, J, W=W, pad=2)
    u, w, X, it = fixed_point(mod, s, xs, om, Nj)
    y = y0
    for i in range(5, N + 5):
        y = rot_lift_step(np.array([[1, 0], [u[i], 1 + w[i]]]), y)
        y = rot_lift_step(np.array([[1, mod.s_lam(s, xs[i] + om)], [0, 1]]), y)
    return (y - y0) / N

if __name__ == "__main__":
    N = 1500
    for name, mod, grid in (("general v, eta=.4/lam^2", make(v1, f1, golden, 80., 0.4), [-0.6, 0.2, 0.7, 1.1, 1.6, 2.2, 3.0]),
                            ("general v, other sign of p", make(v1, f2, golden, 80., 0.4), [-3.0, -2.2, -1.6, -1.1, -.7, -.2, .6]),
                            ("cos, u=2.5, eta=0", make(v3, f3, golden, 80., 0.0), [-0.5, 0.4, 1.2, 2.0, 3.0, 5.0, 8.0])):
        for t in (0.2137, 0.71):
            ev = box_eigs(mod, t, N, 3)
            r = [rho(mod, s, t, N) for s in grid]
            line = []
            for i in range(1, len(grid)):
                cnt = np.sum((ev > grid[0]) & (ev <= grid[i]))
                line.append("%d/%.2f" % (cnt, 2 * N * (r[0] - r[i])))
            print("%-28s t=%.4f  count / 2N(rho(s0)-rho(s)):" % (name, t), "  ".join(line))
