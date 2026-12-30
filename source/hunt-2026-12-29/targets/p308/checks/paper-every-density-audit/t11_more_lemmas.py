"""Tests of statements that t1-t10 do not cover. Evidence only, no proof.

Lemma 7 (tests), Lemma 8 (one site), Lemma 15 (jitter along a chain), Lemma 21 ((8.7), (8.8), existence of q and a),
Lemma 22 (density), Lemma 24 (observation, small boxes), Lemma 27 (energy of the cut-off function),
(A.7) and the formula in A.4 (resolvent identity used twice), (11.1).
"""
import numpy as np
from itertools import product

rng = np.random.default_rng(20261230)


# ---------------------------------------------------------------- Lemma 7
def lemma7(trials=4000):
    viol = 0
    active = 0
    worst = np.inf
    for _ in range(trials):
        n0 = rng.integers(3, 9)
        R = rng.choice(n0, size=rng.integers(1, n0 + 1), replace=False)
        n = len(R)
        B = rng.normal(size=(n0, n0))
        D = (B + B.T) / 2
        k = rng.integers(0, 3)
        if k:
            Z = rng.normal(size=(n0, k)) * 10.0 ** rng.uniform(-4, 1)
            D = D - 1j * Z @ Z.T
        # nearly singular matrices are the interesting case
        if rng.random() < 0.7:
            w, U = np.linalg.eigh(D.real)
            j = rng.integers(n0)
            D = D - (w[j] - 10.0 ** rng.uniform(-6, 0)) * np.outer(U[:, j], U[:, j])
        N = np.linalg.norm(np.linalg.inv(D)[np.ix_(R, R)], 2)
        b = N * rng.uniform(0.3, 0.999999)
        P = np.zeros((n0, n0))
        P[R, R] = 1
        im = np.diag(np.linalg.inv(D - 1j / b * P)).imag[R]
        active += 1
        q = im.max() / (b / (4 * n))
        worst = min(worst, q)
        viol += q < 1 - 1e-9
    print(f"Lemma 7: {active} cases, violations {viol}, smallest quotient max Im/(b/4n) = {worst:.3f} (must be >= 1)")
    # the set of the v_y for which the test holds is in an interval of length 8n/b
    worst = 0
    for _ in range(300):
        n0, n = 6, 3
        B = rng.normal(size=(n0, n0))
        D = (B + B.T) / 2 - 1j * np.diag(rng.random(n0) * 10.0 ** rng.uniform(-5, 0))
        b = 10.0 ** rng.uniform(0, 3)
        P = np.zeros((n0, n0))
        P[range(n), range(n)] = 1
        D1 = D - 1j / b * P
        y = 0
        rest = [i for i in range(n0) if i != y]
        xi = -(D1[y, y] - D1[y, rest] @ np.linalg.solve(D1[np.ix_(rest, rest)], D1[rest, y]))
        # (D1^{-1})_yy = 1/(v - xi) if v is added to the diagonal entry
        v = np.linspace(xi.real - 8 * n / b, xi.real + 8 * n / b, 40001)
        ok = (1 / (v - xi)).imag >= b / (4 * n)
        if ok.any():
            worst = max(worst, (v[ok].max() - v[ok].min()) / (8 * n / b))
    print(f"Lemma 7: longest interval of v_y divided by 8n/b = {worst:.3f} (must be <= 1)")


# ---------------------------------------------------------------- Lemma 8
def lemma8(trials=300):
    m1 = m2 = 0
    for _ in range(trials):
        n0 = 7
        B = rng.normal(size=(n0, n0))
        Z = rng.normal(size=(n0, 2)) * 10.0 ** rng.uniform(-3, 1)
        sigma = 10.0 ** rng.uniform(-6, 0)
        D = (B + B.T) / 2 - 1j * Z @ Z.T
        D[0, 0] -= 1j * sigma
        x = 1 + rng.integers(n0 - 1)
        rest = [i for i in range(n0) if i != x]
        wr = -np.linalg.solve(D[np.ix_(rest, rest)], D[rest, x])
        xi = -(D[x, x] + D[x, rest] @ wr)
        w0 = wr[rest.index(0)]
        # u_x as a function of v (added at x): exact formula against a direct solution
        v = rng.normal()
        E = D.copy()
        E[x, x] += v
        e0 = np.zeros(n0)
        e0[0] = np.sqrt(sigma)
        u = np.linalg.solve(E, e0)
        assert abs(u[x] - np.sqrt(sigma) * w0 / (v - xi)) < 1e-7 * (1 + abs(u[x])) * (1 + 1 / abs(v - xi))
        integral = np.pi * sigma * abs(w0) ** 2 / xi.imag
        m1 = max(m1, integral / np.pi)
        t = xi.real + xi.imag * np.linspace(-5, 5, 2001)
        m2 = max(m2, (sigma * abs(w0) ** 2 / abs(t - xi) ** 2).max() * xi.imag)
    print(f"Lemma 8: max of (integral |u_x|^2 dv_x)/pi = {m1:.4f}, max of |u_x|^2 Im xi_x = {m2:.4f} (both must be <= 1)")


# ---------------------------------------------------------------- Lemma 15
def lemma15(cases=60, samples=20000):
    worst = 0
    for _ in range(cases):
        nV = rng.integers(4, 8)
        m = rng.integers(1, min(4, nV))
        B = rng.normal(size=(nV, nV))
        D0 = (B + B.T) / 2 + np.diag(rng.normal(size=nV))
        G0 = np.linalg.inv(D0)
        b = max(1.0, 1.3 * np.linalg.norm(G0, 2))
        J = 1 / (8 * b) * 0.9 * 10.0 ** (-rng.uniform(0, 2, size=nV))
        chain = list(range(m + 1))
        eta = rng.uniform(0.05, 1)
        # F_i: random unions of small pieces of J_i with the relative measure about eta
        pieces = 64
        F = []
        for i in chain:
            keep = rng.random(pieces) < eta
            keep[rng.integers(pieces)] = True
            F.append(np.flatnonzero(keep))
        etas = min(len(f) / pieces for f in F)

        def draw(k):
            v = np.zeros((k, nV))
            for i in chain:
                p = rng.choice(F[i], size=k)
                v[:, i] = (-0.5 + (p + rng.random(k)) / pieces) * J[i]
            return v

        e = rng.normal(size=nV) + 1j * rng.normal(size=nV)
        # adversarial choice of f: f^T z = 0 at a point of the product of the sets F_i
        v0 = draw(1)[0]
        z0 = -np.linalg.solve(D0 + np.diag(v0), e)
        f = rng.normal(size=nV) + 1j * rng.normal(size=nV)
        f = f - (f @ z0) / (z0.conj() @ z0) * z0.conj()
        v = draw(samples)
        M = D0[None] + np.einsum("ij,jk->ijk", v, np.eye(nV))
        G = np.linalg.inv(M)
        z = -np.einsum("ijk,k->ij", G, e)
        lam = min(min(abs(G[:, chain[i - 1], chain[i]]).min() for i in range(1, m + 1)), abs(np.einsum("j,ijk->ik", f, G)[:, chain[m]]).min()) * 0.9
        n0 = abs(z[:, 0]).min() * 0.9
        b1 = max(1.0, np.linalg.norm(G, 2, axis=(1, 2)).max() * 1.05)
        if (J[chain] > 1 / (8 * b1)).any() or lam <= 0:
            continue
        Jmin = J[chain].min()
        val = abs(z @ f)
        for delta in etas * np.array([0.02, 0.05, 0.1, 0.2, 0.5]) / (m + 1):
            p = np.mean(val < (delta * lam * Jmin / 5) ** (m + 1) * n0)
            worst = max(worst, p / ((m + 1) * delta / etas))
    print(f"Lemma 15: largest (frequency of failure)/((m+1) delta/eta) = {worst:.4f} (must be <= 1)")


# ---------------------------------------------------------------- Lemma 21, 22
def fat_cantor(lo, hi, depth=9):
    I = [(lo, hi)]
    for j in range(depth):
        I = [K for a, b in I for K in ((a, a + (b - a) * (1 - 0.5 / (j + 2) ** 1.5) / 2), (b - (b - a) * (1 - 0.5 / (j + 2) ** 1.5) / 2, b))]
    I = np.array(I)
    return I


def inside(I, y):
    k = np.searchsorted(I[:, 0], y, side="right") - 1
    k = np.clip(k, 0, len(I) - 1)
    return (y >= I[k, 0]) & (y <= I[k, 1])


def lemma21():
    E = 0.7
    I = fat_cantor(E - 2.5, E + 2.5)
    meas = (I[:, 1] - I[:, 0]).sum()
    a = rng.uniform(E - 2.5, E + 2.5, 2000000)
    theta = np.arccos((E - a) / 4)
    m0 = np.abs(1 / np.tan(theta)).max()
    qmin = 4 * (1 + m0)
    worst = 0
    for q in [int(2 * np.ceil(qmin / 2) + 1), 31, 101]:
        R = a - 4 * np.sin(theta) * np.tan(q * theta / 2)
        for _ in range(20):
            c, r = rng.uniform(-15, 15), 10.0 ** rng.uniform(-2, 1)
            frac = np.mean(np.abs(R - c) < r) * 5
            worst = max(worst, frac / (4 * 2 * r))
    print(f"Lemma 21: (8.7) largest quotient = {worst:.3f} (must be <= 1), q >= {qmin:.1f}")
    # (8.8) for f = indicator of the fat Cantor type set D
    inD = inside(I, a)
    alpha = rng.uniform(-np.pi / 2, np.pi / 2, len(a))
    right = np.mean(inD & inside(I, a - 4 * np.sin(theta) * np.tan(alpha))) * 5
    print(f"Lemma 21: |D| = {meas:.3f}, right side of (8.8) for f = 1_D: {right:.4f}")
    for q in (3, 5, 7, 15, 51, 201):
        R = a - 4 * np.sin(theta) * np.tan(q * theta / 2)
        good = inD & inside(I, R)
        print(f"    q = {q:3d}: |{{a in D: R_q(a) in D}}| = {np.mean(good) * 5:.4f}")


def lemma22():
    I = fat_cantor(-1, 1, depth=14)
    # a density point: an end point of the construction is not one, so take a random point of the set and check its density
    pts = rng.uniform(-1, 1, 4000)
    pts = pts[inside(I, pts)]
    dens = []
    for p in pts[:200]:
        dens.append(min(np.mean(inside(I, p + r * rng.uniform(-1, 1, 4000))) for r in (1e-1, 1e-2, 1e-3)))
    p = pts[int(np.argmax(dens))]
    fs = {
        "nu + kappa": lambda n, k: n + k,
        "nu kappa": lambda n, k: n * k,
        "(nu - kappa)^2": lambda n, k: (n - k) ** 2,
        "nu^2 + kappa^3 + 2 nu kappa": lambda n, k: n ** 2 + k ** 3 + 2 * n * k,
    }
    print("Lemma 22: fraction of (nu, kappa) in [0,t]x[-t,t] with V outside the set")
    for name, V in fs.items():
        row = []
        for t in (0.5, 0.2, 0.1, 0.05, 0.02):
            n, k = t * rng.random(400000), t * rng.uniform(-1, 1, 400000)
            row.append(np.mean(~inside(I, p + V(n, k))))
        print(f"    V = V(0,0) + {name:30s}", " ".join(f"{r:.3f}" for r in row))


# ---------------------------------------------------------------- Lemma 24
def lemma24():
    print("Lemma 24 (small boxes): kernel of u -> ((A+v-E)u on B_3l, u on O) and its size on B_l")
    for l, step in ((3, 2), (4, 3), (5, 3), (6, 4)):
        r1 = 3 * l + 1
        idx = {p: i for i, p in enumerate(product(range(-r1, r1 + 1), repeat=2))}
        rows, cols, vals = [], [], []
        O = [(x, y) for x in range(-3 * l, 3 * l + 1, step) for y in range(-3 * l, 3 * l + 1, step)]
        k = 0
        for p in product(range(-3 * l, 3 * l + 1), repeat=2):
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                rows.append(k), cols.append(idx[(p[0] + d[0], p[1] + d[1])]), vals.append(1.0)
            rows.append(k), cols.append(idx[p]), vals.append(rng.uniform(-3, 3))
            k += 1
        for p in O:
            rows.append(k), cols.append(idx[p]), vals.append(1.0)
            k += 1
        A = np.zeros((k, len(idx)))
        A[rows, cols] = vals
        U, s, Vt = np.linalg.svd(A, full_matrices=True)
        rank = int((s > 1e-10).sum())
        ker = Vt[rank:]
        inner = [idx[p] for p in product(range(-l, l + 1), repeat=2)]
        size = np.linalg.norm(ker[:, inner], 2) if len(ker) else 0.0
        kappa = None
        if size < 1e-6:
            # smallest constant in (9.3)
            Pinv = np.linalg.pinv(A, rcond=1e-12)
            kappa = np.linalg.norm(Pinv[inner], 2)
        print(f"    l={l} net with the step {step}: unknowns {len(idx)}, equations {k}, kernel dimension {len(ker)}, norm of the kernel on B_l {size:.1e}, constant {kappa}")


# ---------------------------------------------------------------- Lemma 27
def lemma27():
    print("Lemma 27: energy of the linear function on a strip with a net of ports (strength 0.3), times N/W")
    for W, N in ((6, 30), (6, 60), (6, 120), (12, 60), (12, 120)):
        n = (N + 1) * W
        ix = lambda j, i: j * W + i % W
        A = np.zeros((n, n))
        for j in range(N + 1):
            for i in range(W):
                A[ix(j, i), ix(j, i + 1)] = A[ix(j, i + 1), ix(j, i)] = 1
                if j < N:
                    A[ix(j, i), ix(j + 1, i)] = A[ix(j + 1, i), ix(j, i)] = 1
        res = []
        for _ in range(4):
            v = rng.uniform(-2, 2, n)
            ports = [(ix(0, i), 1.0) for i in range(W)] + [(ix(N, i), 1.0) for i in range(W)]
            ports += [(ix(j, i), 0.3) for j in range(2, N - 1, 3) for i in range(0, W, 3)]
            Ups = np.zeros((n, len(ports)))
            for a, (x, s) in enumerate(ports):
                Ups[x, a] = np.sqrt(s)
            D = A + np.diag(v - 0.4) - 1j * Ups @ Ups.T
            S = np.eye(len(ports)) + 2j * Ups.T @ np.linalg.solve(D, Ups)
            assert np.linalg.norm(S.conj().T @ S - np.eye(len(ports))) < 1e-8
            f = np.array([(x // W) / N for x, _ in ports])
            res.append(0.5 * (abs(S) ** 2 * (f[:, None] - f[None]) ** 2).sum() * N / W)
        print(f"    W={W:3d} N={N:4d}: " + " ".join(f"{r:.3f}" for r in res))


# ---------------------------------------------------------------- (A.7), A.4
def twice():
    err1 = err2 = 0
    for _ in range(30):
        W, n = 9, 12
        sites = [(j, i) for j in range(n) for i in range(W) if rng.random() < 0.9]
        S = set(sites)
        idx = {p: k for k, p in enumerate(sites)}
        nb = lambda p: [q for q in ((p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], (p[1] + 1) % W), (p[0], (p[1] - 1) % W)) if q in S]
        H = np.zeros((len(sites),) * 2)
        for p in sites:
            for q in nb(p):
                H[idx[p], idx[q]] = 1
        H += np.diag(rng.normal(size=len(sites)) * 2)
        G = np.linalg.inv(H - 0.3 * np.eye(len(sites)))
        x = sites[rng.integers(len(sites))]
        ell = 1
        d = lambda p, q: max(abs(p[0] - q[0]), min((p[1] - q[1]) % W, (q[1] - p[1]) % W))
        B = [p for p in sites if d(p, x) <= ell]
        Bp = [p for p in sites if d(p, x) <= ell + 1]
        far = [p for p in sites if p not in set(Bp)]
        y = far[rng.integers(len(far))]
        sub = lambda T: {p: k for k, p in enumerate(T)}
        GB = np.linalg.inv((H - 0.3 * np.eye(len(sites)))[np.ix_([idx[p] for p in B], [idx[p] for p in B])])
        GF = np.linalg.inv((H - 0.3 * np.eye(len(sites)))[np.ix_([idx[p] for p in far], [idx[p] for p in far])])
        iB, iF = sub(B), sub(far)
        tot = sum(GB[iB[x], iB[u]] * G[idx[u1], idx[v]] * GF[iF[v1], iF[y]]
                  for u in B for u1 in nb(u) if u1 not in iB for v in Bp for v1 in nb(v) if v1 in iF)
        err1 = max(err1, abs(tot - G[idx[x], idx[y]]) / (1e-3 + abs(G[idx[x], idx[y]])))
        N1 = nb(x)
        Bq = [x] + N1
        far = [p for p in sites if p not in set(Bq)]
        GF = np.linalg.inv((H - 0.3 * np.eye(len(sites)))[np.ix_([idx[p] for p in far], [idx[p] for p in far])])
        iF = sub(far)
        y = far[rng.integers(len(far))]
        bonds = [(v, v1) for v in Bq for v1 in nb(v) if v1 in iF]
        assert len(bonds) <= 12 and all(v != x for v, _ in bonds)
        tot = sum(G[idx[u1], idx[v]] * GF[iF[v1], iF[y]] for u1 in N1 for v, v1 in bonds) / (H[idx[x], idx[x]] - 0.3)
        err2 = max(err2, abs(tot - G[idx[x], idx[y]]) / (1e-3 + abs(G[idx[x], idx[y]])))
    print(f"(A.7): largest relative error {err1:.1e};  formula in A.4: largest relative error {err2:.1e}")


# ---------------------------------------------------------------- (11.1)
def far_energy():
    print("(11.1): mean of the norm of G(1,n) divided by the bound W n zeta^n/(1-zeta)^2, uniform law on [-1,1], E = 5.3")
    E = 5.3
    zeta = 2 * np.log((E + 1) / (E - 1))
    for W, n in ((3, 3), (3, 6), (5, 5), (5, 10), (8, 8)):
        N = W * n
        A = np.zeros((N, N))
        for j in range(n):
            for i in range(W):
                A[j * W + i, j * W + (i + 1) % W] = A[j * W + (i + 1) % W, j * W + i] = 1
                if j < n - 1:
                    A[j * W + i, (j + 1) * W + i] = A[(j + 1) * W + i, j * W + i] = 1
        r = []
        for _ in range(400):
            G = np.linalg.inv(A + np.diag(rng.uniform(-1, 1, N) - E))
            r.append(np.linalg.norm(G[:W, -W:], 2))
        print(f"    W={W} n={n:2d}: {np.mean(r) / (W * n * zeta ** n / (1 - zeta) ** 2):.2e}   (zeta = {zeta:.4f})")


if __name__ == "__main__":
    lemma7()
    lemma8()
    lemma15()
    lemma21()
    lemma22()
    lemma24()
    lemma27()
    twice()
    far_energy()
