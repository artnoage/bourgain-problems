"""Numerical sanity checks for Lemmas 1.1, 1.2, 1.3, 1.4, 1.9, 2.3 and 4.1 of the P413 paper.

These are tests, not proofs (floating point arithmetic).
"""
import numpy as np

rng = np.random.default_rng(413)
OMEGA = (np.sqrt(5) - 1) / 2


def h1d(sites, x, lam, v):
    n = len(sites)
    H = np.diag(lam * v(x + np.asarray(sites) * OMEGA)).astype(complex)
    for i in range(n - 1):
        H[i, i + 1] = H[i + 1, i] = 1.0
    return H


def vcos(t):
    return np.cos(2 * np.pi * t)


def vgen(t):
    return (np.cos(2 * np.pi * t) + 0.5 * np.sin(4 * np.pi * t)) / 1.4


def opnorm(A):
    return np.linalg.norm(A, 2)


# ---------------------------------------------------------------- Lemma 1.1
def test_l11(trials=300):
    worst = 0.0
    used = 0
    for _ in range(trials):
        lam = float(rng.uniform(4, 40))
        n = int(rng.integers(30, 90))
        sites = np.arange(n)
        v = [vcos, vgen][rng.integers(2)]
        x = rng.uniform()
        E = lam * rng.uniform(-1.2, 1.2)
        G = h1d(sites, x, lam, v) - E * np.eye(n)
        half = int(rng.integers(2, 6))
        S = np.zeros(n)
        M = 1.0
        for p in range(n):
            lo, hi = max(0, p - half), min(n - 1, p + half)
            B = np.arange(lo, hi + 1)
            D = np.array([q for q in B if (q > lo or lo == 0) and (q < hi or hi == n - 1)])
            A = G[np.ix_(B, B)]
            Ai = np.linalg.inv(A)
            # commutator [G,1_D] as a matrix from l2(Lambda) to l2(B)
            oneD = np.zeros(n)
            oneD[D] = 1
            comm = G * oneD[None, :] - oneD[:, None] * G
            row = Ai[list(B).index(p), :] @ comm[B, :]
            good = np.abs(row).sum() <= 0.5
            if good:
                M = max(M, opnorm(Ai))
            else:
                S[p] = rng.uniform(1, 3)
        lhs = opnorm(np.linalg.inv(G - 1j * lam * np.diag(S)))
        rhs = 50 * lam * M ** 2 * n
        used += 1
        worst = max(worst, lhs / rhs)
    print(f"Lemma 1.1: {used} random cases, max lhs/rhs = {worst:.3e} (must be <= 1)")


# ---------------------------------------------------------------- Lemma 1.2
def test_l12(trials=400):
    w1 = w2 = 0.0
    for _ in range(trials):
        n = int(rng.integers(3, 25))
        k = int(rng.integers(0, 4))
        K = float(10 ** rng.uniform(-1, 3))
        X1 = np.zeros((n, n), complex)
        if k:
            X1 = (rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k))) @ (rng.normal(size=(k, n)) + 1j * rng.normal(size=(k, n)))
            X1 *= K / opnorm(X1)
        X2 = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        X2 *= 0.5 / np.linalg.svd(X2, compute_uv=False).sum()
        A = np.eye(n) + X1 + X2
        Phi = np.e * (K + 2) ** k
        d = abs(np.linalg.det(A))
        w1 = max(w1, d / Phi)
        w2 = max(w2, opnorm(np.linalg.inv(A)) * d / Phi)
    print(f"Lemma 1.2: max |det|/Phi = {w1:.3f}, max ||inv|| |det|/Phi = {w2:.3f} (must be <= 1)")


# ---------------------------------------------------------------- Lemma 1.3
def test_l13(trials=300):
    worst = -np.inf
    for _ in range(trials):
        rho = 1.0
        # random polynomial with zeros near the real interval, so that it is small on part of it
        deg = int(rng.integers(1, 40))
        zeros = rng.uniform(-1, 1, deg) * rng.uniform(0.05, 1) + 1j * rng.normal(size=deg) * rng.uniform(0, 0.3)
        th = np.linspace(0, 2 * np.pi, 4001)
        circ = 8 * rho * np.exp(1j * th)
        logF = lambda z: np.sum(np.log(np.abs(z[:, None] - zeros[None, :]) + 1e-300), axis=1)
        U = logF(circ).max()
        xs = np.linspace(-1, 1, 20001)
        lf = logF(xs + 0j)
        # G = sublevel set of prescribed measure
        frac = rng.uniform(0.001, 1)
        thr = np.quantile(lf, frac)
        ell = 2 * rho * np.mean(lf <= thr)
        q = U - thr
        if q < 0 or ell <= 0:
            continue
        zz = 2 * rho * np.sqrt(rng.uniform(0, 1, 4000)) * np.exp(2j * np.pi * rng.uniform(0, 1, 4000))
        zz = np.concatenate([zz, 2 * rho * np.exp(1j * th)])
        lhs = logF(zz).max()
        rhs = U - q / (2 * np.log(80 * rho / ell))
        worst = max(worst, lhs - rhs)
    print(f"Lemma 1.3: max(lhs-rhs) = {worst:.3f} (must be <= 0)")


# ---------------------------------------------------------------- Lemma 1.9
def test_l19(trials=300):
    bad = 0
    for _ in range(trials):
        N = int(rng.integers(5, 40))
        n = int(rng.integers(1, min(N, 6) + 1))
        A = rng.normal(size=(N, N))
        A = (A + A.T) / 2
        w, V = np.linalg.eigh(A)
        idx = np.sort(rng.choice(N, n, replace=False))
        kap = 10 ** rng.uniform(-8, -1.5) / n
        U = V[:, idx] + kap * 0.1 * rng.normal(size=(N, n)) / np.sqrt(N)
        Es = w[idx] + kap * 0.1 * rng.uniform(-1, 1, n)
        k1 = np.abs(U.T @ U - np.eye(n)).max()
        k2 = max(np.linalg.norm(A @ U[:, i] - Es[i] * U[:, i]) for i in range(n))
        k = max(k1, k2)
        if k > 1 / (10 * n):
            continue
        t1, t2 = Es.min(), Es.max()
        kp = 4 * n * k * (1 + t2 - t1)
        cnt = np.sum((w >= t1 - kp) & (w <= t2 + kp))
        bad += cnt < n
    print(f"Lemma 1.9: violations = {bad}")


# ---------------------------------------------------------------- Lemma 4.1
def lemma41(m, lam, x1, x2, E, v1=vcos, v2=None):
    v2 = v2 or v1
    sites = np.arange(-m, m + 1)
    n = len(sites)
    w = np.diag((np.abs(sites) >= 0.9 * m).astype(float))
    T1 = h1d(sites, x1, lam, v1) - 1j * lam * w
    T2 = h1d(sites, x2, lam, v2) - 1j * lam * w
    A = np.kron(T1, np.eye(n)) + np.kron(np.eye(n), T2) - E * np.eye(n * n)
    return sites, T1, T2, A


def smin(A):
    return np.linalg.svd(A, compute_uv=False)[-1]


def joint_resonance(T1, T2, E, grid):
    """min over zeta of max(smin(T1-zeta), smin(T2-E+zeta)): non-resonance at level 1/R means this is >= 1/R."""
    n = len(T1)
    best = np.inf
    I = np.eye(n)
    a = np.array([smin(T1 - z * I) for z in grid])
    b = np.array([smin(T2 - (E - z) * I) for z in grid])
    f = np.maximum(a, b)
    i = np.argsort(f)[:8]
    for j in i:
        lo, hi = grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]
        for z in np.linspace(lo, hi, 60):
            best = min(best, max(smin(T1 - z * I), smin(T2 - (E - z) * I)))
    return best


def contour_inverse(T1, T2, E, M, lam, m):
    """formula (4.2) with the contour of the proof (HS norm level M)."""
    n = len(T1)
    I = np.eye(n)
    Ls = 6 * lam
    # eigenvalues of T1 near the axis give the components of Z; Z computed on a fine adaptive grid
    ev = np.linalg.eigvals(T1)
    pts = [np.linspace(-Ls, Ls, 2001)]
    for e in ev:
        if abs(e.imag) < 20 / M + 1e-9:
            pts.append(e.real + np.concatenate([-np.logspace(-14, 0, 400)[::-1], np.logspace(-14, 0, 400)]))
    g = np.unique(np.concatenate(pts))
    g = g[(g >= -Ls) & (g <= Ls)]
    inZ = np.array([np.linalg.norm(np.linalg.inv(T1 - z * I)) > M for z in g])
    # refine the end points by bisection
    comps = []
    i = 0
    while i < len(g):
        if inZ[i]:
            j = i
            while j + 1 < len(g) and inZ[j + 1]:
                j += 1
            a, b = g[i], g[j]
            lo, hi = (g[i - 1], a)
            for _ in range(80):
                mid = (lo + hi) / 2
                if np.linalg.norm(np.linalg.inv(T1 - mid * I)) > M:
                    hi = mid
                else:
                    lo = mid
            a = hi
            lo, hi = (b, g[j + 1])
            for _ in range(80):
                mid = (lo + hi) / 2
                if np.linalg.norm(np.linalg.inv(T1 - mid * I)) > M:
                    lo = mid
                else:
                    hi = mid
            b = lo
            comps.append((a, b))
            i = j + 1
        else:
            i += 1
    return comps


def test_l41(trials=24):
    print("Lemma 4.1: m, lam, level R=1/(joint resonance), ||A^-1||, 278 n^3 lam^3 (2R)^4 [second derivation], max over |p-q|>=m/4 of |A^-1(p,q)| e^{1.8 gamma |p-q|}")
    worst = 0
    for t in range(trials):
        m = 10
        lam = float(rng.choice([200.0, 1000.0, 5000.0]))
        gam = 0.25 * np.log(lam)
        x1, x2 = rng.uniform(size=2)
        # force resonances of BOTH particles: put E = E_a(x1)+E_b(x2)+small
        sites = np.arange(-m, m + 1)
        e1 = np.linalg.eigvalsh(h1d(sites, x1, lam, vcos))
        e2 = np.linalg.eigvalsh(h1d(sites, x2, lam, vcos))
        E = e1[rng.integers(len(e1))] + e2[rng.integers(len(e2))] + rng.choice([1e-1, 1e-3, 1e-5]) * rng.uniform(0.5, 1)
        sites, T1, T2, A = lemma41(m, lam, x1, x2, E)
        n = len(sites)
        grid = np.unique(np.concatenate([np.linspace(-3 * lam, 3 * lam, 1501), e1, E - e2]))
        s = joint_resonance(T1, T2, E, grid)
        R = 1 / s
        Ai = np.linalg.inv(A)
        nrm = opnorm(Ai)
        bound = 4445 * n ** 3 * lam ** 3 * (R * 1.0001) ** 4
        P = np.array([(a, b) for a in sites for b in sites])
        dist = np.abs(P[:, None, :] - P[None, :, :]).max(axis=2)
        mask = dist >= m / 4
        dec = (np.log(np.abs(Ai[mask]) + 1e-300) + 1.8 * gam * dist[mask]).max()
        worst = max(worst, nrm / bound)
        if True:
            print(f"  {m} {lam:7.0f}  R={R:9.3e}  ||A^-1||={nrm:9.3e}  ratio to R: {nrm/R:8.3e}  bound={bound:9.3e}  log(max weighted)={dec:7.2f}")
    print(f"  max ||A^-1||/bound = {worst:.3e} (must be <= 1)")


def test_contour(trials=6):
    """verify (4.2) by quadrature with the contour that depends on Z (small m, moderate M)."""
    print("Formula (4.2) with the contour of the proof:")
    for t in range(trials):
        m, lam = 5, 30.0
        x1, x2 = rng.uniform(size=2)
        sites = np.arange(-m, m + 1)
        e1 = np.linalg.eigvalsh(h1d(sites, x1, lam, vcos))
        e2 = np.linalg.eigvalsh(h1d(sites, x2, lam, vcos))
        a, b = rng.integers(1, len(e1) - 1), rng.integers(1, len(e2) - 1)
        E = e1[a] + e2[b] + 0.3
        sites, T1, T2, A = lemma41(m, lam, x1, x2, E)
        n = len(sites)
        I = np.eye(n)
        M = 40.0
        comps = contour_inverse(T1, T2, E, M, lam, m)
        # is the second inverse <= M/... on Z ?
        ok = all(opnorm(np.linalg.inv(T2 - (E - z) * I)) <= M for (p, q) in comps for z in np.linspace(p, q, 21))
        Ls = 6 * lam
        h = 1 / (2 * M)
        # polygon, counterclockwise: along the top from right to left
        poly = [Ls - 1j * h]
        for (p, q) in sorted(comps, reverse=True):
            poly += [q - 1j * h, q + 1j * h, p + 1j * h, p - 1j * h]
        poly += [-Ls - 1j * h, -Ls - 1j * Ls, Ls - 1j * Ls, Ls - 1j * h]
        nodes, weights = np.polynomial.legendre.leggauss(20)
        total = np.zeros((n * n, n * n), complex)
        for z0, z1 in zip(poly[:-1], poly[1:]):
            L = abs(z1 - z0)
            pieces = max(1, int(np.ceil(L / (2 * h)))) if L < 2.1 * Ls and abs((z1 - z0).imag) < 1 else 200
            ts = np.linspace(0, 1, pieces + 1)
            for u0, u1 in zip(ts[:-1], ts[1:]):
                for xk, wk in zip(nodes, weights):
                    u = (u0 + u1) / 2 + (u1 - u0) / 2 * xk
                    z = z0 + (z1 - z0) * u
                    dz = (z1 - z0) * (u1 - u0) / 2 * wk
                    total += np.kron(np.linalg.inv(z * I - T1), np.linalg.inv(T2 - E * I + z * I)) * dz
        err = opnorm(total / (2j * np.pi) - np.linalg.inv(A)) / opnorm(np.linalg.inv(A))
        print(f"  components of Z: {len(comps)}, hypothesis on Z holds: {ok}, relative error of (4.2): {err:.2e}")


# ---------------------------------------------------------------- Lemma 2.3 (l=0)
def test_l23(trials=200):
    """l=0: shells of good sites.  The constant C in the lemma is not explicit; we measure the C which is needed."""
    needed = 0.0
    for _ in range(trials):
        lam = float(10 ** rng.uniform(3, 8))
        n = 60
        sites = np.arange(n)
        x, z = rng.uniform(), lam * rng.uniform(-1, 1)
        S = np.zeros(n)
        a = int(rng.integers(0, 10))
        if a:
            S[-a:] = 1
        T = h1d(sites, x, lam, vcos) - z * np.eye(n) - 1j * lam * np.diag(S)
        Ti = np.linalg.inv(T)
        M = max(1.0, opnorm(Ti))
        bad = [p for p in range(n) if S[p] == 0 and abs(lam * vcos(x + p * OMEGA) - z) < lam ** (1 - 1 / 128)]
        k = len(bad)
        g = 0.9 * np.log(lam)
        d = np.abs(sites[:, None] - sites[None, :])
        # |Ti| <= M exp(-g (d - C (k+1)(1+log(8M)/g)))
        with np.errstate(divide="ignore"):
            deficit = d + (np.log(np.abs(Ti) + 1e-300) - np.log(M)) / g
        needed = max(needed, deficit.max() / ((k + 1) * (1 + np.log(8 * M) / g)))
    print(f"Lemma 2.3 (l=0, c'=1/128): constant C needed in the tests: {needed:.2f}")


if __name__ == "__main__":
    test_l11()
    test_l12()
    test_l13()
    test_l19()
    test_l23()
    test_contour()
    test_l41()
