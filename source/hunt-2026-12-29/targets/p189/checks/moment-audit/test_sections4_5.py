"""Numerical sanity check (not a proof) of the combinatorial parts of Sections 3-5, D = 1 and D = 2:
  (3.1), (3.2)  T changes only at active points,
  (4.1)         summation by parts, for arbitrary (also non-monotone) weights F,
  (4.4)         sum_P DeltaF(b) m_b <= q A_3 nu Y^(q-1),  A_3 = 2 e D (2R+3)^D, a = q D (R+1),
  (5.2)         the two sums for the logistic weight with eta (D(R+1)+1) <= 1.
"Good" is replaced by an arbitrary random set, because only (3.1), (3.2) are used in these steps.
u is arbitrary: core of large amplitude, random phases, support inside the box.
"""
import itertools
from collections import deque

import numpy as np

rng = np.random.default_rng(20261230)


def neighbours(p, S, D):
    for k in range(D):
        for e in (-1, 1):
            q = list(p)
            q[k] += e
            if abs(q[k]) <= S:
                yield tuple(q)


def distance_T(active, S, D):
    """0-1 breadth first search: entering an active point costs 1."""
    INF = 10**9
    T = {}
    dq = deque([((0,) * D, 0)])
    best = {(0,) * D: 0}
    while dq:
        p, d = dq.popleft()
        if p in T:
            continue
        T[p] = d
        for q in neighbours(p, S, D):
            w = 1 if active[tuple(c + S for c in q)] else 0
            if d + w < best.get(q, INF):
                best[q] = d + w
                (dq.append if w else dq.appendleft)((q, d + w))
    A = np.zeros((2 * S + 1,) * D, dtype=int)
    for p, d in T.items():
        A[tuple(c + S for c in p)] = d
    return A


def shift(a, k, e):
    """b[x] = a[x + e*unit_k], zero outside the box."""
    b = np.zeros_like(a)
    src = [slice(None)] * a.ndim
    dst = [slice(None)] * a.ndim
    if e == 1:
        src[k], dst[k] = slice(1, None), slice(None, -1)
    else:
        src[k], dst[k] = slice(None, -1), slice(1, None)
    b[tuple(dst)] = a[tuple(src)]
    return b


def local_mass(rho, W):
    """m[b] = sum over |y-b| <= W of rho[y] (zero outside the box)."""
    m = rho.copy()
    for k in range(rho.ndim):
        c = np.zeros_like(m)
        n = m.shape[k]
        for e in range(-W, W + 1):
            src = [slice(None)] * m.ndim
            dst = [slice(None)] * m.ndim
            if e >= 0:
                src[k], dst[k] = slice(e, None), slice(None, n - e)
            else:
                src[k], dst[k] = slice(None, n + e), slice(-e, None)
            c[tuple(dst)] += m[tuple(src)]
        m = c
    return m


worst = {"4.1": 0.0, "4.4": 0.0, "5.2a": 0.0, "5.2b": 0.0}
runs = 0
for D, S, R in [(1, 200, 1), (1, 200, 3), (1, 200, 7), (2, 34, 1), (2, 34, 2), (2, 34, 4)]:
    for bad_fraction, d0 in itertools.product((0.05, 0.3, 0.6), (0, 6)):
        runs += 1
        shape = (2 * S + 1,) * D
        grids = np.meshgrid(*[np.arange(-S, S + 1)] * D, indexing="ij")
        norm = np.max(np.abs(np.array(grids)), axis=0)
        good = rng.random(shape) > bad_fraction
        active = good & (norm >= d0 + R + 1)
        T = distance_T(active, S, D)

        inside = norm <= S - R - 3
        amp = np.exp(-norm / rng.uniform(3, 15)) + 0.02 * rng.random(shape)
        amp[norm <= 4] *= 50.0
        u = amp * np.exp(2j * np.pi * rng.random(shape)) * inside
        V = rng.uniform(-5, 5, shape)
        lam, p = -0.8, 1
        lap = sum(shift(u, k, e) for k in range(D) for e in (-1, 1))
        ut = -1j * (lap + V * u + lam * np.abs(u) ** (2 * p) * u)
        rho = np.abs(u) ** 2
        drho = 2 * (np.conj(u) * ut).real
        nu = rho.sum()
        m = local_mass(rho, R + 1)

        pairs = []
        for k in range(D):
            for e in (-1, 1):
                # b runs over the box, x = b + e*unit_k
                Tx = shift(T, k, e)
                xin = shift(np.ones(shape, dtype=int), k, e) == 1
                diff = np.where(xin, T - Tx, 0)
                assert np.all(diff <= 1)
                assert np.all(active[diff == 1])
                ux = shift(u, k, e)
                j = 2 * (np.conj(u) * ux).imag
                pairs.append((diff == 1, j))

        # (4.1) for an arbitrary weight on {0,1,2,...}
        F = rng.normal(size=T.max() + 2)
        lhs = (F[T] * drho).sum()
        dF = np.zeros(shape)
        dF[T >= 1] = F[T[T >= 1]] - F[T[T >= 1] - 1]
        rhs = sum((dF * j)[P].sum() for P, j in pairs)
        scale = (np.abs(F[T]) * np.abs(drho)).sum()
        worst["4.1"] = max(worst["4.1"], abs(lhs - rhs) / scale)

        # (4.4)
        A3 = 2 * np.e * D * (2 * R + 3) ** D
        for q in (1.0, 1.3, 2.0, 3.7, 10.0, 60.0):
            a = q * D * (R + 1)
            for N in (a, 1.3 * a, a + 7.5, np.inf):
                W = np.minimum(T + a, N)
                Wm = np.minimum(T - 1 + a, N)
                top = W.max()
                dFq = (W / top) ** q - (Wm / top) ** q       # divided by top^q
                left = sum((dFq * m)[P].sum() for P, _ in pairs)
                Y = (((W / top) ** q * rho).sum() / nu) ** (1 / q)
                right = q * A3 * nu * Y ** (q - 1) / top
                if right > 0:
                    worst["4.4"] = max(worst["4.4"], left / right)

        # (5.2)
        for eta in (1 / (D * (R + 1) + 1), 0.1 / (D * (R + 1) + 1)):
            for _ in range(5):
                y0 = rng.uniform(-5, T.max() + 5)
                f = lambda z: 1 / (1 + np.exp(-eta * z))
                fp = lambda z: eta * f(z) * (1 - f(z))
                Z = T - y0
                G = f(Z) - f(Z - 1)
                dG = fp(Z) - fp(Z - 1)                       # minus d/dtau, divided by v
                Psi = (fp(Z) * rho).sum()
                left1 = sum((G * m)[P].sum() for P, _ in pairs)
                left2 = sum((np.abs(dG) * m)[P].sum() for P, _ in pairs)
                worst["5.2a"] = max(worst["5.2a"], left1 / (A3 * Psi))
                worst["5.2b"] = max(worst["5.2b"], left2 / (eta * A3 * Psi))

print("runs:", runs)
print("(3.1),(3.2): hold in all runs")
print("(4.1) largest relative error: %.2e" % worst["4.1"])
print("(4.4) largest ratio left/right: %.3f (must be <= 1)" % worst["4.4"])
print("(5.2) largest ratios: %.3f, %.3f (must be <= 1)" % (worst["5.2a"], worst["5.2b"]))
assert worst["4.1"] < 1e-12
assert max(worst["4.4"], worst["5.2a"], worst["5.2b"]) <= 1
