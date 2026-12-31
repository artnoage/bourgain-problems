# Sanity check (not part of the proof) of inequality (4.12) for an even potential with many open gaps:
#   -d^2H(I)[h,h] >= 48 sum_n m_n dotDelta(c_n)^2/(Delta(c_n)^2-4) >= 0.
# q = sum_{k<=K} a_k cos(2 pi k x).  The actions I_n(q), n<=K, are prescribed by Newton's method, the actions
# with n>K are negligible.  Everything is floating point.
import numpy as np
from numpy.polynomial.legendre import leggauss

K = 12
NX = 600
xg, wg = leggauss(3)
rng = np.random.default_rng(5)


def q_of(a, x):
    k = np.arange(1, K + 1)
    return np.tensordot(a, np.cos(2 * np.pi * np.outer(k, x.ravel())), axes=1).reshape(x.shape)


def disc(a, lam):
    """Delta(lambda) by a sixth order Magnus integrator (exact 2x2 exponentials)."""
    lam = np.atleast_1d(lam).astype(float)
    h = 1.0 / NX
    x0 = np.arange(NX) * h
    c = np.array([0.5 - np.sqrt(15) / 10, 0.5, 0.5 + np.sqrt(15) / 10])
    qs = q_of(a, x0[:, None] + h * c[None, :])
    M = np.zeros((lam.size, 2, 2))
    M[:, 0, 0] = M[:, 1, 1] = 1.0
    for j in range(NX):
        A = np.zeros((3, lam.size, 2, 2))
        for i in range(3):
            A[i, :, 0, 1] = 1.0
            A[i, :, 1, 0] = qs[j, i] - lam
        B1 = h * A[1]
        B2 = h * np.sqrt(15) / 3 * (A[2] - A[0])
        B3 = h * 10 / 3 * (A[2] - 2 * A[1] + A[0])
        com = lambda X, Y: X @ Y - Y @ X
        C1 = com(B1, B2)
        C2 = -com(B1, 2 * B3 + C1) / 60
        Om = B1 + B3 / 12 + com(-20 * B1 - B3 + C1, B2 + C2) / 240
        d2 = -(Om[:, 0, 0] * Om[:, 1, 1] - Om[:, 0, 1] * Om[:, 1, 0])
        s = np.sqrt(d2.astype(complex))
        ch = np.cosh(s).real
        sh = np.where(np.abs(s) > 1e-9, np.sinh(s) / np.where(np.abs(s) > 1e-9, s, 1), 1).real
        E = sh[:, None, None] * Om
        E[:, 0, 0] += ch
        E[:, 1, 1] += ch
        M = E @ M
    return M[:, 0, 0] + M[:, 1, 1]


def edges(a):
    """periodic and antiperiodic eigenvalues from Hill matrices (even/odd parts together)"""
    J = 60
    per = np.arange(-J, J + 1)
    out = []
    for shift in (0.0, 0.5):
        n = per + shift
        T = np.diag((2 * np.pi * n) ** 2)
        for k in range(1, K + 1):
            T = T + a[k - 1] / 2 * (np.eye(2 * J + 1, k=k) + np.eye(2 * J + 1, k=-k))
        out.append(np.linalg.eigvalsh(T))
    P, AP = out
    lo, hi = np.zeros(K), np.zeros(K)
    for m in range(1, K + 1):
        src = P if m % 2 == 0 else AP
        i = m - 1 if m % 2 == 0 else m - 1
        lo[m - 1], hi[m - 1] = src[i], src[i + 1]
    return P[0], lo, hi


NG = 24
phi = (np.arange(NG) + 0.5) * np.pi / NG  # midpoint rule in phi: spectrally accurate


def actions(a):
    l0, lo, hi = edges(a)
    lam = (lo + hi)[:, None] / 2 + (hi - lo)[:, None] / 2 * np.cos(phi)[None, :]
    D = disc(a, lam.ravel()).reshape(lam.shape)
    v = np.arccosh(np.maximum(np.abs(D) / 2, 1.0))
    w = (hi - lo)[:, None] / 2 * np.sin(phi)[None, :] * np.pi / NG
    return 2 / np.pi * np.sum(v * w, axis=1)


def ham(a):
    x = np.arange(256) / 256
    k = np.arange(1, K + 1)
    q = q_of(a, x)
    qx = -np.tensordot(a * 2 * np.pi * k, np.sin(2 * np.pi * np.outer(k, x)), axes=1)
    return np.mean(0.5 * qx ** 2 + q ** 3)


def solve(a, target):
    for it in range(12):
        r = actions(a) - target
        if np.max(np.abs(r)) < 1e-12:
            break
        J = np.zeros((K, K))
        for k in range(K):
            e = np.zeros(K)
            e[k] = 1e-5 * max(1.0, abs(a[k]))
            J[:, k] = (actions(a + e) - actions(a - e)) / (2 * e[k])
        a = a - np.linalg.solve(J, r)
    return a, np.max(np.abs(actions(a) - target))


def lower_bound(a, ap, am, t):
    """48 sum m_n dotDelta(c_n)^2/(Delta(c_n)^2-4)"""
    l0, lo, hi = edges(a)
    total, terms = 0.0, []
    for n in range(K):
        L, U = lo[n], hi[n]
        lam = (L + U) / 2 + (U - L) / 2 * np.cos(phi)
        D = disc(a, lam)
        v = np.arccosh(np.maximum(np.abs(D) / 2, 1.0))
        # v = sin(phi)*smooth: sine series, v' dlambda and c_n from the derivative in phi
        js = np.arange(1, NG)
        co = 2 / NG * (np.sin(np.outer(js, phi)) @ v)
        dv = lambda p: np.sum(js * co * np.cos(js * p))
        x0, x1 = 1e-6, np.pi - 1e-6
        f0 = dv(x0)
        for _ in range(80):
            xm = (x0 + x1) / 2
            if dv(xm) * f0 > 0:
                x0 = xm
            else:
                x1 = xm
        pc = (x0 + x1) / 2
        c = (L + U) / 2 + (U - L) / 2 * np.cos(pc)
        dvp = np.array([dv(p) for p in phi])
        num = np.sum(np.abs(dvp) * np.abs(lam - c))
        den = np.sum(np.abs(dvp) / np.abs(lam - c))
        m = num / den
        Dc = disc(a, [c])[0]
        dD = (disc(ap, [c])[0] - disc(am, [c])[0]) / (2 * t)
        terms.append(48 * m * dD ** 2 / (Dc ** 2 - 4))
    return np.sum(terms), terms


if __name__ == "__main__":
    # sine/cosine with a few large and quickly decaying coefficients
    a0 = np.array([14.0, -9.0, 6.0, 2.5, -1.2, 0.5, 0.2, -0.08, 0.03, 0.01, 0.004, -0.002])
    I0 = actions(a0)
    print("actions:", np.array2string(I0, precision=5))
    for trial in range(4):
        h = rng.normal(size=K) * I0
        if trial == 1:
            h = np.zeros(K); h[0] = I0[0]; h[1] = -I0[1]
        t = 0.02
        res = []
        for tt in (t, t / 2):
            ap, ep = solve(a0.copy(), I0 + tt * h)
            am, em = solve(a0.copy(), I0 - tt * h)
            d2 = (ham(ap) - 2 * ham(a0) + ham(am)) / tt ** 2
            res.append((d2, lower_bound(a0, ap, am, tt)[0], max(ep, em)))
        ex = lambda j: (4 * res[1][j] - res[0][j]) / 3
        print(f"trial {trial}: -d2H = {-ex(0):.6e}   lower bound (4.12) = {ex(1):.6e}   ratio {-ex(0)/ex(1):.4f}   Newton residual {res[1][2]:.1e}")
