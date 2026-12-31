"""Tests for Section 3: (3.1)-(3.4), the limit eps -> 0 and the size of normalized resultants (floating point / mpmath, not a proof)."""
import numpy as np
import mpmath as mp

rng = np.random.default_rng(36)
OMEGA = (np.sqrt(5) - 1) / 2


def vcos(t):
    return np.cos(2 * np.pi * t)


def dvcos(t):
    return -2 * np.pi * np.sin(2 * np.pi * t)


def h(J, x, lam):
    a, b = J
    s = np.arange(a, b + 1)
    n = len(s)
    return np.diag(lam * vcos(x + s * OMEGA)) + np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


SYM = {1: [(1, 0.5), (-1, 0.5)], -1: [(1, 0.0), (-1, 0.0)]}  # v(s0 x+c0) = -tau v(x) for v=cos


def test_32():
    """h_J(sx+c) ~ -tau h_{s0 J}(Tx)."""
    err = 0
    for _ in range(200):
        tau = int(rng.choice([1, -1]))
        s0, c0 = SYM[tau][rng.integers(2)]
        eps = 10 ** rng.uniform(-6, -1)
        sp, cp = rng.uniform(-1, 1, 2)
        x = rng.uniform(-1, 2)
        a = int(rng.integers(-20, 5))
        J = (a, a + int(rng.integers(5, 25)))
        s0J = J if s0 == 1 else (-J[1], -J[0])
        s, c = s0 + eps * sp, c0 + eps * cp
        Tx = x + eps * s0 * (sp * x + cp)
        e1 = np.linalg.eigvalsh(h(J, s * x + c, 7.0))
        e2 = np.sort(-tau * np.linalg.eigvalsh(h(s0J, Tx, 7.0)))
        err = max(err, np.abs(e1 - e2).max())
    print(f"(3.2): max error {err:.2e}")


def eig_and_deriv(J, x, lam):
    a, b = J
    s = np.arange(a, b + 1)
    w, V = np.linalg.eigh(h(J, x, lam))
    d = (V ** 2 * (lam * dvcos(x + s * OMEGA))[:, None]).sum(axis=0)
    return w, d


def find_window(J, x0, lam, center, lo, hi):
    w = np.linalg.eigvalsh(h(J, x0, lam))
    best = None
    for rho in np.linspace(lo, hi, 60):
        g = np.abs(np.abs(w - center) - rho).min()
        if best is None or g > best[1]:
            best = (rho, g)
    return best


def Reps(J, x, lam, center, rho, s0, eps, sp, cp, ep):
    w, d = eig_and_deriv(J, x, lam)
    i = np.abs(w - center) < rho
    E = w[i]
    if eps == 0:
        diag = -s0 * (sp * x + cp) * d[i] - lam * ep
        P = np.sum(np.log(np.abs(diag) + 1e-300))
        for a in range(len(E)):
            for b in range(len(E)):
                if a != b:
                    P += np.log(abs(E[a] - E[b]) + 1e-300)
        return P, len(E)
    Tx = x + eps * s0 * (sp * x + cp)
    w2 = np.linalg.eigvalsh(h(J, Tx, lam))
    E2 = w2[np.abs(w2 - center) < rho]
    assert len(E2) == len(E)
    M = E[:, None] - E2[None, :] - lam * eps * ep
    return np.sum(np.log(np.abs(M) + 1e-300)) - len(E) * np.log(eps), len(E)


def test_limit():
    print("eps -> 0 of log|R_eps[p]| (generic x; the case eps=0 is the formula of the paper)")
    for t in range(6):
        lam = 6.0
        s0 = int(rng.choice([1, -1]))
        sp, cp, ep = rng.uniform(-1, 1, 3)
        J = (0, 40)
        x0 = rng.uniform()
        center = rng.uniform(-3, 3)
        rho, gap = find_window(J, x0, lam, center, 0.8, 1.6)
        row = []
        for eps in [1e-2, 1e-3, 1e-4, 1e-5, 0]:
            try:
                row.append("%9.5f" % Reps(J, x0, lam, center, rho, s0, eps, sp, cp, ep)[0])
            except AssertionError:
                row.append("   (gap) ")
        nu = Reps(J, x0, lam, center, rho, s0, 0, sp, cp, ep)[1]
        print(f"  nu={nu}, gap={gap:.3f}: ", *row)


def test_34():
    """product formula (3.4) for two sub-clusters, in high precision."""
    mp.mp.dps = 50
    worst = mp.mpf(0)
    for _ in range(50):
        n1, n2 = int(rng.integers(1, 4)), int(rng.integers(1, 4))
        E = [mp.mpf(float(t)) for t in rng.normal(size=n1 + n2)]
        F = [mp.mpf(float(t)) for t in rng.normal(size=n1 + n2)]
        eps, ep, lam = mp.mpf("1e-7"), mp.mpf(float(rng.uniform(-1, 1))), mp.mpf(9)
        R = lambda A, B: mp.fprod(a - b - lam * eps * ep for a in A for b in B) / eps ** len(A)
        full = R(E, F)
        i1, i2 = slice(0, n1), slice(n1, None)
        mixed = mp.fprod(a - b - lam * eps * ep for a in E[i1] for b in F[i2]) * mp.fprod(a - b - lam * eps * ep for a in E[i2] for b in F[i1])
        worst = max(worst, abs(full / (R(E[i1], F[i1]) * R(E[i2], F[i2]) * mixed) - 1))
    print("(3.4): max relative error", mp.nstr(worst, 3))


def test_nonflat():
    """sup over X of log|R_eps[p_J]| for moderately long boxes: is there any sign of a D-state?  (l^0.9 is listed for comparison)"""
    print("No D-states: min over random data of sup_{x in X} log|R_eps[p_J](x)|, v=cos, lambda=3")
    lam = 3.0
    for L in [20, 40, 80, 160]:
        low = np.inf
        num = 0
        for t in range(120):
            s0 = int(rng.choice([1, -1]))
            v = rng.uniform(-1, 1, 3)
            sp, cp, ep = v / np.abs(v).max()
            eps = rng.choice([0, 1e-6, 1e-4])
            J = (0, L)
            x0, center = rng.uniform(), rng.uniform(-3, 3)
            rho, gap = find_window(J, x0, lam, center, 0.10, 0.4)
            r = min(gap / (4 * 2 * np.pi * lam), 0.02)
            vals = []
            for x in np.linspace(x0 - r / 2, x0 + r / 2, 41):
                try:
                    vals.append(Reps(J, x, lam, center, rho, s0, eps, sp, cp, ep)[0])
                except AssertionError:
                    pass
            if vals:
                num += 1
                low = min(low, max(vals))
        print(f"  |J|={L+1:4d}: {low:8.2f}   (number of data {num};  -|J|^0.9 = {-(L+1)**0.9:.1f})")


def test_symmetric_resonance():
    """the worst case for off-diagonal factors: a phase x0 with v(x0+j w)=v(x0+k w) exactly (reflection symmetric box),
    where two eigenvalues are exponentially close at x0; sup over an interval of x of length r must be much larger."""
    print("exact reflection resonance: gap at x0 and sup over |x-x0|<r of the gap; the slope of the average of the pair")
    lam = 4.0
    for d in [5, 13, 21, 34]:
        J = (-10, d + 10)
        x0 = (-d * OMEGA / 2) % 1.0  # v(x0) = v(x0+d w)
        w, V = np.linalg.eigh(h(J, x0, lam))
        s = np.arange(J[0], J[1] + 1)
        i0, id_ = list(s).index(0), list(s).index(d)
        weight = V[i0] ** 2 + V[id_] ** 2
        a = np.argsort(-weight)[:2]
        gap0 = abs(w[a[0]] - w[a[1]])
        for r in [1e-2]:
            g = []
            for x in np.linspace(x0 - r, x0 + r, 81):
                ww, VV = np.linalg.eigh(h(J, x, lam))
                ov = [np.argmax(VV[i0] ** 2), np.argmax(VV[id_] ** 2)]
                g.append(abs(ww[ov[0]] - ww[ov[1]]))
            print(f"  distance {d:3d}: gap at x0 {gap0:.2e}, max gap for |x-x0|<{r}: {max(g):.2e}")


if __name__ == "__main__":
    test_32()
    test_limit()
    test_34()
    test_nonflat()
    test_symmetric_resonance()
