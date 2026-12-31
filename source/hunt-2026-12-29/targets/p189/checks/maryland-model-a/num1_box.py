"""Finite-box tests of Proposition 1, formula (7.1), and the excluded phases.
Everything here is an independent implementation from the formulas of the note.
"""
import numpy as np
from numpy.linalg import eigh
from scipy.optimize import brentq

rng = np.random.default_rng(1)


def h_explicit(v, g, eps):
    return -np.cos(np.pi * v) / np.sin(np.pi * v) * np.sqrt(g * g + 4 * eps * eps * np.sin(np.pi * v) ** 2)


def N_quad(E, g, eps, D, n=256):
    xi = np.arange(n) / n
    c1 = 2 * eps * np.cos(2 * np.pi * xi)
    c = c1
    for _ in range(D - 1):
        c = np.add.outer(c, c1)
    return 0.5 + np.mean(np.arctan((E - c) / g)) / np.pi


def h_num(v, g, eps, D, n=256):
    v = v % 1.0
    lo, hi = -10.0, 10.0
    while N_quad(lo, g, eps, D, n) > v:
        lo *= 2
    while N_quad(hi, g, eps, D, n) < v:
        hi *= 2
    return brentq(lambda E: N_quad(E, g, eps, D, n) - v, lo, hi, xtol=1e-13, rtol=1e-15, maxiter=500)


def box(D, Lb, om, theta, g, eps):
    r = np.arange(-Lb, Lb + 1)
    pts = np.array(np.meshgrid(*([r] * D), indexing="ij")).reshape(D, -1).T
    V = g * np.tan(np.pi * (theta + pts @ om))
    n = len(pts)
    H = np.diag(V)
    idx = {tuple(p): i for i, p in enumerate(pts)}
    for i, p in enumerate(pts):
        for j in range(D):
            q = list(p)
            q[j] += 1
            k = idx.get(tuple(q))
            if k is not None:
                H[i, k] = H[k, i] = eps
    return pts, H


def compare(D, Lb, om, theta, g, eps, inner, label):
    om = np.atleast_1d(om)
    pts, H = box(D, Lb, om, theta, g, eps)
    w, U = eigh(H)
    worst = 0.0
    worst_center = 0.0
    maxE = 0
    rate = np.inf
    for i, p in enumerate(pts):
        if np.max(np.abs(p)) > inner:
            continue
        v = (theta + 0.5 + p @ om) % 1.0
        E = h_num(v, g, eps, D)
        if D == 1:
            worst_ex = abs(E - h_explicit(v, g, eps)) / (1 + abs(E))
            assert worst_ex < 1e-9, (worst_ex, E, h_explicit(v, g, eps))
        j = np.argmin(np.abs(w - E))
        worst = max(worst, abs(w[j] - E) / (1 + abs(E)))
        maxE = max(maxE, abs(E))
        dist = np.max(np.abs(pts - p), axis=1)
        u = np.abs(U[:, j])
        far = dist >= inner // 2 if inner > 4 else dist >= 3
        worst_center = max(worst_center, u[far].max())
    print(f"{label}: D={D} box={2*Lb+1}^{D} eps={eps} g={g} theta={theta}: max rel. eigenvalue error {worst:.2e}; "
          f"largest |phi_y(x)| for |x-y|>={max(3, inner//2)}: {worst_center:.2e}; max|E_y| {maxE:.3g}")


gold = (np.sqrt(5) - 1) / 2
compare(1, 300, gold, 0.1234, 1.0, 1.0, 60, "D1 eps=1")
compare(1, 600, gold, 0.377, 0.7, 3.0, 60, "D1 eps=3 (large hopping)")
compare(1, 300, gold, 0.0, 1.0, 1.0, 60, "D1 theta=0")
compare(1, 300, gold, 0.1234, 1.0, -1.0, 60, "D1 eps=-1")
compare(1, 300, gold, 0.5 + 1e-7, 1.0, 1.0, 60, "D1 near pole at x=0")
compare(2, 20, np.array([np.sqrt(2) - 1, np.sqrt(3) - 1]), 0.21, 1.0, 0.4, 6, "D2 eps=0.4")
compare(2, 22, np.array([np.sqrt(2) - 1, np.sqrt(3) - 1]), 0.0, 1.5, 0.8, 5, "D2 eps=0.8 theta=0")

# excluded phase: theta + x0*omega = 1/2 mod 1, Dirichlet condition at x0
print("\nexcluded phase, Dirichlet at x0")
for (g, eps, x0) in [(1.0, 1.0, 0), (0.7, 2.0, 5)]:
    Lb = 400
    theta = 0.5 - x0 * gold
    r = np.arange(-Lb, Lb + 1)
    keep = r != x0
    V = np.zeros(len(r))
    V[keep] = g * np.tan(np.pi * (theta + r[keep] * gold))
    H = np.diag(V) + eps * (np.eye(len(r), k=1) + np.eye(len(r), k=-1))
    H = H[np.ix_(keep, keep)]
    w = np.linalg.eigvalsh(H)
    err = 0
    for y in range(-60, 61):
        if y == x0:
            continue
        v = (theta + 0.5 + y * gold) % 1.0
        E = h_explicit(v, g, eps)
        err = max(err, np.min(np.abs(w - E)) / (1 + abs(E)))
    print(f"g={g} eps={eps} x0={x0}: max rel. error over y != x0, |y|<=60: {err:.2e}")
