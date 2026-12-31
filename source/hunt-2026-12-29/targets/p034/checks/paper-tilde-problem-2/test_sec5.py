"""Proposition 5.1.
(1) Step 1 (duality) on small finite groups: max { int f dsigma : sigma probability, |sigma^| <= delta on S } is equal to
    min_a { max(f - Re g_a) + delta |a|_1 },  f = Re p_kappa (second order cone programs, cvxpy).
(2) Step 3: vol K(g) <= vol K(0) (5.9), and concavity of g -> vol K(g)^(1/2n), for exact polytopes (qhull), 2n = 2, 4, 6;
    groups with elements of order 2, S with chi and -chi, S and A_1 not disjoint. Control: 0 in S.
(3) Step 2: the counting (5.4) by brute force, and 6 beta eta < c_*."""
import itertools
import math

import cvxpy as cp
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, HalfspaceIntersection, QhullError

rng = np.random.default_rng(51)
cs = math.exp(-2) / (3 * math.sqrt(2))


def group(Ns):
    pts = np.array(list(itertools.product(*[range(n) for n in Ns])), dtype=np.int64)
    X = np.exp(2j * np.pi * ((pts / np.array(Ns)) @ pts.T))            # X[x, gamma]
    return pts, X


print("(1) duality")
worst = 0
cnt = 0
for trial in range(120):
    Ns = [(7,), (12,), (2, 2, 2), (2, 4), (3, 3), (2, 6), (16,)][trial % 7]
    pts, X = group(Ns)
    G = len(pts)
    n = int(rng.integers(1, min(5, G - 1)))
    A1 = rng.choice(np.arange(1, G), size=n, replace=False)
    S = rng.choice(np.arange(1, G), size=int(rng.integers(0, G)), replace=False)
    delta = float(rng.choice([.05, .2, .5]))
    kappa = rng.dirichlet(np.ones(G) * rng.choice([.1, 1.]))
    khat_minus = X.T @ kappa                                            # kappa^(-gamma) = int gamma dkappa
    c = rng.normal(size=n) + 1j * rng.normal(size=n)
    p = X[:, A1] @ c
    c /= np.abs(p).max()
    f = (X[:, A1] @ (c * khat_minus[A1])).real
    sig = cp.Variable(G, nonneg=True)
    cons = [cp.sum(sig) == 1]
    for s in S:
        cons.append(cp.norm(cp.hstack([X[:, s].real @ sig, X[:, s].imag @ sig])) <= delta)
    P = cp.Problem(cp.Maximize(f @ sig), cons).solve(solver=cp.CLARABEL)
    if len(S):
        a = cp.Variable((len(S), 2))
        rega = X[:, S].real @ a[:, 0] + X[:, S].imag @ a[:, 1]          # Re(a conj(chi)) = Re a Re chi + Im a Im chi
        obj = cp.max(f - rega) + delta * cp.sum(cp.norm(a, axis=1))
    else:
        obj = cp.max(cp.Constant(f))
    D = cp.Problem(cp.Minimize(obj)).solve(solver=cp.CLARABEL)
    worst = max(worst, abs(P - D))
    assert abs(P - D) < 1e-6 and P >= -1e-9                             # P >= 0: sigma = Haar measure
    cnt += 1
print("   cases", cnt, " largest |primal - dual| =", worst)


def volume(A1, X, gs):
    """{h = sum_{A1} (a + ib) gamma : Re(i^j h) <= 3 c_* + Re g_j on G, j = 0..3}, volume in R^(2n)"""
    n = len(A1)
    rows, rhs = [], []
    for j in range(4):
        Z = (1j ** j) * X[:, A1]
        rows.append(np.hstack([Z.real, -Z.imag]))
        rhs.append(3 * cs + gs[j].real)
    A = np.vstack(rows)
    b = np.concatenate(rhs)
    nr = np.linalg.norm(A, axis=1)
    keep = nr > 1e-9
    if (b[~keep] < 0).any():
        return 0.
    A, b, nr = A[keep], b[keep], nr[keep]
    r = linprog(c=[0] * (2 * n) + [-1], A_ub=np.hstack([A, nr[:, None]]), b_ub=b, bounds=[(None, None)] * (2 * n + 1), method="highs")
    if r.status != 0 or r.x[-1] <= 1e-9:
        return 0.
    # scale to size 1 for qhull
    c0, rad = r.x[:-1], r.x[-1]
    hs = HalfspaceIntersection(np.hstack([A * rad, (A @ c0 - b)[:, None]]), np.zeros(2 * n))
    P = hs.intersections
    try:
        v = ConvexHull(P).volume
    except QhullError:
        v = ConvexHull(P, qhull_options="QJ").volume                    # joggled input, relative error far below 1e-6
    return v * rad ** (2 * n)


print("(2) volumes")
worst = {1: 0, 2: 0, 3: 0}
conc = 9.
cnt = {1: 0, 2: 0, 3: 0}
for trial in range(900):
    Ns = [(5,), (8,), (12,), (2, 2, 2), (2, 4), (3, 3), (2, 6), (13,)][trial % 8]
    pts, X = group(Ns)
    G = len(pts)
    n = 1 + trial % 2 if trial < 840 else 3
    if n == 3 and G > 9:
        continue
    A1 = rng.choice(np.arange(1, G), size=n, replace=False)
    S = rng.choice(np.arange(1, G), size=int(rng.integers(1, G)), replace=False)
    v0 = volume(A1, X, [np.zeros(G, complex)] * 4)
    scale = cs * 10 ** rng.uniform(-1, .7) / math.sqrt(len(S))

    def rand_g():
        return [np.conj(X[:, S]) @ ((rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))) * scale) for _ in range(4)]
    g1, g2 = rand_g(), rand_g()
    v1, v2 = volume(A1, X, g1), volume(A1, X, g2)
    worst[n] = max(worst[n], v1 / v0, v2 / v0)
    cnt[n] += 2
    if v1 > 0 and v2 > 0:
        s = rng.random()
        vm = volume(A1, X, [(1 - s) * a + s * b for a, b in zip(g1, g2)])
        e = 1 / (2 * n)
        conc = min(conc, vm ** e / ((1 - s) * v1 ** e + s * v2 ** e))
print("   cases", cnt, " largest vol K(g)/vol K(0) by n:", {k: round(v, 5) for k, v in worst.items()}, " (must be <= 1)")
print("   smallest ratio in the concavity inequality:", round(conc, 6), " (must be >= 1)")
assert max(worst.values()) <= 1 + 1e-6 and conc >= 1 - 1e-6
pts, X = group((5,))
print("   control, constant term in g (0 in S):", volume(np.array([1]), X, [np.full(5, .1 + 0j)] * 4) / volume(np.array([1]), X, [np.zeros(5, complex)] * 4))

print("(3) counting")
for s, k in [(0, 3), (1, 2), (1, 4), (2, 3), (3, 2)]:
    Z = [0] + [(chi, j) for chi in range(s) for j in range(4)]
    sums = set()
    for z in itertools.combinations_with_replacement(range(4 * s + 1), k):
        v = [0] * (2 * s)
        for i in z:
            if i:
                chi, j = Z[i]
                w = 1j ** j
                v[2 * chi] += int(round(w.real))
                v[2 * chi + 1] += int(round(w.imag))
        sums.add(tuple(v))
    b = math.comb(4 * s + k, k)
    assert len(sums) <= b <= (math.e * (4 * s + k) / k) ** k
    print("   |S|=%d k=%d  |G|=%d <= %d <= %.1f" % (s, k, len(sums), b, (math.e * (4 * s + k) / k) ** k))
print("   6 beta eta / c_* =", 6 * 2 * math.sqrt(2) / 18)
