"""Numerical sanity checks (not part of the proof).
1. Exact increment formula (6.2)/(6.3): N'(E) = 1/2 sum_v (F_E*F_E)(E - lam v), compared with Sturm counting.
2. Inequality (5.7) for random matrices.
"""
import numpy as np

rng = np.random.default_rng(1)


def stationary_hist(E, lam, n=2**21, burn=200, bins=4000):
    """Monte Carlo sample of tan(x), x ~ nu_E, by iterating t -> 1/(E - lam v - t)."""
    t = np.tan(rng.uniform(0, np.pi, n))
    for _ in range(burn):
        v = rng.choice([-1.0, 1.0], n)
        t = 1.0 / (E - lam * v - t)
    return t


def derivative_formula(E, lam, h, n=2**22):
    a = stationary_hist(E + h, lam, n)
    b = stationary_hist(E, lam, n)
    v = rng.choice([-1.0, 1.0], n)
    s = lam * v - E + a + b
    return np.mean((s >= 0) & (s < h)) / h


def sturm_count(E, V):
    """number of eigenvalues below E of the Dirichlet matrices, one per column of V"""
    L, m = V.shape
    q = V[0] - E
    cnt = (q < 0).astype(int)
    for j in range(1, L):
        q = V[j] - E - 1.0 / q
        cnt += q < 0
    return cnt


def ids_increment(E, lam, h, L=2000, m=4000):
    V = lam * rng.choice([-1.0, 1.0], (L, m))
    d = sturm_count(E + h, V) - sturm_count(E, V)
    return d.mean() / (L * h), d.std() / np.sqrt(m) / (L * h)


def check_57(n=20000):
    worst = 0.0
    for _ in range(n):
        a, b = rng.uniform(0, 6, 2)
        if rng.random() < 0.2:
            a = rng.uniform(0, 0.2)
        th = rng.uniform(0, np.pi, 4)
        if rng.random() < 0.7:
            th[2] = th[1] + rng.normal() * np.exp(-rng.uniform(0, 12))
        R = lambda x: np.array([[np.cos(x), -np.sin(x)], [np.sin(x), np.cos(x)]])
        g = R(th[0]) @ np.diag([np.exp(a), np.exp(-a)]) @ R(-th[1])      # w(g) = direction th[1]
        ht = R(th[2]) @ np.diag([np.exp(b), np.exp(-b)]) @ R(-th[3])     # y_{h^t} = direction th[2]
        h = ht.T
        ug, uh = 2 * a, 2 * b
        delta = abs(np.sin(th[1] - th[2]))
        lhs = np.linalg.norm(g @ np.linalg.inv(h), 2) ** (-2)
        rhs = np.exp(-ug - uh) / (delta**2 + np.exp(-2 * ug) + np.exp(-2 * uh))
        worst = max(worst, lhs / rhs)
    return worst


if __name__ == "__main__":
    print("worst ratio lhs/rhs in (5.7):", check_57())
    for lam, E in [(0.3, 0.7), (0.3, 1.9), (0.2, 0.0), (0.2, 2.1)]:
        h = 0.01
        f = derivative_formula(E, lam, h)
        s, err = ids_increment(E, lam, h)
        print(f"lam={lam} E={E}: formula {f:.4f}   Sturm counting {s:.4f} +- {err:.4f}")
