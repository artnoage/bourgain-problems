"""Numerical checks of formulas in Sections 3-6, 8 and Appendix B (audit, not a proof)."""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(1)


def form(g, gp):
    a, b, e = g
    ap, bp, ep = gp
    return b @ bp - 0.5 * (a * ep + ap * e)


def ev(g, z):
    a, b, e = g
    return a * (z @ z) + 2 * b @ z + e


# --- Lemma 3.1 -------------------------------------------------------------
def test_spheres(trials=300):
    worst = 0
    for _ in range(trials):
        d = rng.integers(2, 6)
        p = rng.integers(1, d)
        z0 = rng.normal(size=d)
        r = np.exp(rng.normal())
        Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
        P, N = Q[:, : p + 1], Q[:, p + 1:]
        y = z0 + rng.normal(size=d) * np.exp(rng.normal())
        # basis of V_S, orthonormal with respect to [.,.]
        basis = []
        # g = a(|z-z0|^2-r^2) , [g,g]=a^2 r^2
        a = 1 / r
        basis.append((a, -a * z0, a * (z0 @ z0 - r * r)))
        for k in range(N.shape[1]):
            n = N[:, k]
            basis.append((0.0, n, -2 * n @ z0))
        G = np.array([[form(g, h) for h in basis] for g in basis])
        assert np.allclose(G, np.eye(len(basis)))
        D = np.sqrt(sum(ev(g, y) ** 2 for g in basis))
        yP = P @ (P.T @ (y - z0))
        yN = (y - z0) - yP
        dist = np.hypot(np.linalg.norm(yP) - r, np.linalg.norm(yN))
        mdist = np.hypot(np.linalg.norm(yP) + r, np.linalg.norm(yN))
        worst = max(worst, abs(D - dist * mdist / r) / D)
        assert dist <= D * (1 + 1e-9) <= dist * (2 + dist / r) * (1 + 2e-9)
        # (a): g -> n_g(x) isometry onto N_x S ; (d)
        u = P @ rng.normal(size=p + 1)
        x = z0 + r * u / np.linalg.norm(u)
        ns = np.array([g[0] * x + g[1] for g in basis])
        assert np.allclose(ns @ ns.T, np.eye(len(basis)))
        v = P @ rng.normal(size=p + 1)
        x1 = z0 + r * v / np.linalg.norm(v)
        c = rng.normal(size=len(basis))
        c /= np.linalg.norm(c)
        nu = c @ ns
        assert abs((x1 - x) @ nu) <= np.sum((x1 - x) ** 2) / (2 * r) * (1 + 1e-9)
        # rescaling keeps the form
        rho = np.exp(rng.normal())
        z = rng.normal(size=d)
        g = (rng.normal(), rng.normal(size=d), rng.normal())
        g2 = (rho * g[0], g[0] * z + g[1], ev(g, z) / rho)
        assert np.isclose(form(g, g), form(g2, g2))
    print("Lemma 3.1 ok, max rel. error D_S =", worst)


# --- Lemma 6.5, bounds for F_S ---------------------------------------------
def test_FS(trials=20000):
    worst1 = worst2 = 0
    for _ in range(trials):
        d = 3
        k0 = rng.uniform(0.01, 0.99)
        mu = rng.uniform(0, k0 / 32)
        e = rng.choice([-1, 1]) * k0 * np.exp(abs(rng.normal()) * rng.uniform(0, 3))
        a = rng.uniform(-1, 1)
        if 1 + a * e < 0:
            continue
        b = rng.normal(size=d)
        b *= np.sqrt(1 + a * e) / np.linalg.norm(b)
        z = rng.normal(size=d) * np.exp(2 * rng.normal())
        gt = lambda w: a * (w @ w) + 2 * b @ w + e
        damp = (1 + 5 * (z @ z) / k0 ** 2) ** (-2)
        val = abs(gt(z) * gt(-z)) / e ** 2 * damp
        worst1 = max(worst1, val)
        if abs(gt(z)) <= 8 * mu:
            worst2 = max(worst2, val / (16 * mu / k0))
        # force |g(z)| <= 8 mu : move z on the ray to a root if possible
        u = z / np.linalg.norm(z)
        A, B, Cc = a, 2 * b @ u, e
        disc = B * B - 4 * A * Cc
        if disc > 0 and abs(A) > 1e-9:
            for t in ((-B + np.sqrt(disc)) / (2 * A), (-B - np.sqrt(disc)) / (2 * A)):
                for s in np.linspace(-1, 1, 9):
                    w = (t + s * 4 * mu) * u
                    if abs(gt(w)) <= 8 * mu:
                        dd = (1 + 5 * (w @ w) / k0 ** 2) ** (-2)
                        worst2 = max(worst2, abs(gt(w) * gt(-w)) / e ** 2 * dd / (16 * mu / k0))
    print("F_S: max |F_S| =", worst1, " max |F_S|/(16 mu/kappa0) near the sphere =", worst2)


# --- group elements in the hyperboloid model --------------------------------
def lift(d):
    """isotropic vector of xi in R^d: (xi, (1-|xi|^2)/2, (1+|xi|^2)/2); infinity=(0,-1,1)."""
    J = np.diag([1.0] * (d + 1) + [-1.0])

    def iso(xi):
        s = xi @ xi
        return np.concatenate([xi, [(1 - s) / 2, (1 + s) / 2]])

    return J, iso


def nmat(b):
    d = len(b)
    J, iso = lift(d)
    # solve for the linear map with iso(xi) -> iso(xi+b)
    pts = [np.zeros(d)] + [v for i in range(d) for v in (np.eye(d)[i], -np.eye(d)[i])]
    A = np.array([iso(p) for p in pts]).T
    B = np.array([iso(p + b) for p in pts]).T
    return B @ np.linalg.pinv(A)


def amat(s, d):
    J, iso = lift(d)
    pts = [np.zeros(d)] + [v for i in range(d) for v in (np.eye(d)[i], -np.eye(d)[i])]
    A = np.array([iso(p) for p in pts]).T
    B = np.array([np.exp(-s) * iso(np.exp(s) * p) for p in pts]).T
    return B @ np.linalg.pinv(A)


def test_group():
    for d in (2, 3, 4, 5):
        J, iso = lift(d)
        b = rng.normal(size=d)
        s = rng.normal()
        n, a = nmat(b), amat(s, d)
        for m in (n, a):
            assert np.allclose(m.T @ J @ m, J) and np.isclose(np.linalg.det(m), 1) and m[-1, -1] > 0
        assert np.allclose(a @ n @ np.linalg.inv(a), nmat(np.exp(s) * b))
        e1 = np.eye(d)[0]
        u = nmat(e1)
        I = np.eye(d + 2)
        assert np.allclose(np.linalg.matrix_power(u - I, 3), 0) and not np.allclose(np.linalg.matrix_power(u - I, 2), 0)
        # u_t and a_s act trivially on W_1^perp (span of e_2..e_d)
        for k in range(1, d):
            v = np.zeros(d + 2)
            v[k] = 1
            assert np.allclose(u @ v, v) and np.allclose(a @ v, v)
        # (sinh): distance to a totally geodesic subspace; check with hull(Sigma_1): dist((z,t),plane)
        # point (z,t) in upper half space -> hyperboloid vector
        z, t = rng.normal(size=d), np.exp(rng.normal())
        q = z @ z + t * t
        v = np.concatenate([z, [(1 - q) / 2, (1 + q) / 2]]) / t
        assert np.isclose(v @ J @ v, -1)
        proj = np.linalg.norm(v[1:d])  # orthogonal to W_1
        # distance of (z,t) to hull(R e_1): sinh dist = |z'|/t', where minimal distance = arcsinh(|z'|/t)
        rr = np.linalg.norm(z[1:])
        assert np.isclose(proj, rr / t)
        # Lie algebra: [w^f, w^f'] = - f^f'
        def wedge(p, q):
            return np.outer(p, J @ q) - np.outer(q, J @ p)
        if d >= 3:
            w = np.zeros(d + 2); w[0] = 1
            f = np.zeros(d + 2); f[1:d] = rng.normal(size=d - 1)
            fp = np.zeros(d + 2); fp[1:d] = rng.normal(size=d - 1)
            A, B = wedge(w, f), wedge(w, fp)
            assert np.allclose(A @ B - B @ A, -wedge(f, fp))
            eta = wedge(f, fp)
            C = wedge(w, f)
            assert np.allclose(eta @ C - C @ eta, wedge(w, eta @ f))
    print("group identities ok")


# --- balls (strip), (caps); Remez; inversion ---------------------------------
def test_balls(trials=200000):
    for _ in range(trials // 100):
        d = rng.integers(1, 5)
        r = np.exp(rng.normal())
        dl = rng.uniform(1e-4, 1 / 16)
        th = rng.normal(size=d); th /= np.linalg.norm(th)
        X = rng.normal(size=(100, d)); X /= np.linalg.norm(X, axis=1)[:, None]
        r1, r2 = (0.5 + 2 * dl) * r, (0.5 + dl) * r
        P = 0.5 * r * th + r1 * X * rng.uniform(0, 1, size=(100, 1)) ** (1 / d)
        out = np.linalg.norm(P, axis=1) >= r
        t = P[out] @ th
        assert np.all(t > (1 - 2 * dl - 4 * dl ** 2) * r - 1e-12) and np.all(t < (1 + 2 * dl) * r + 1e-12)
        rad = r * (1 + 0.5 * dl * rng.uniform(0, 1, size=100))
        Y = X * rad[:, None]
        close = np.linalg.norm(X - th, axis=1) <= dl
        assert np.all(np.linalg.norm(Y[close] - 0.5 * r * th, axis=1) < r2 + 1e-12)
    print("strip and caps ok")


def test_remez(trials=3000):
    worst = 0
    for _ in range(trials):
        c = rng.normal(size=5)
        roots = rng.uniform(-0.2, 1.2, size=4)
        p = np.poly(roots) if rng.random() < 0.7 else c
        x = np.linspace(0, 1, 4001)
        f = np.abs(np.polyval(p, x))
        lev = np.quantile(f, rng.uniform(0.01, 0.9))
        F = f <= lev
        worst = max(worst, f.max() / (lev * (4 / F.mean()) ** 4))
    print("Remez: max sup_J|f| / ((4|J|/|F|)^4 sup_F|f|) =", worst, "(must be <= 1)")


def test_inversion():
    for _ in range(200):
        d = rng.integers(2, 6)
        x0, z, zp = rng.normal(size=(3, d))
        i = lambda w: (w - x0) / np.sum((w - x0) ** 2)
        assert np.isclose(np.linalg.norm(i(z) - i(zp)), np.linalg.norm(z - zp) / np.linalg.norm(z - x0) / np.linalg.norm(zp - x0))
        # gradient of log|x-y|
        g = (z - zp) / np.sum((z - zp) ** 2)
        eps = 1e-6
        num = np.array([(np.log(np.linalg.norm(z + eps * e - zp)) - np.log(np.linalg.norm(z - eps * e - zp))) / (2 * eps) for e in np.eye(d)])
        assert np.allclose(g, num, atol=1e-5)
        # stereographic projection
        P = lambda w: np.concatenate([2 * w, [w @ w - 1]]) / (1 + w @ w)
        assert np.isclose(np.linalg.norm(P(z) - P(zp)), 2 * np.linalg.norm(z - zp) / np.sqrt((1 + z @ z) * (1 + zp @ zp)))
        # extension of the inversion is an isometry and formula (eq:extend)
        t = np.exp(rng.normal())
        q = np.sum((z - x0) ** 2) + t * t
        tp = np.exp(rng.normal())
        qp = np.sum((zp - x0) ** 2) + tp * tp
        ch = lambda a, s, b, u: 1 + (np.sum((a - b) ** 2) + (s - u) ** 2) / (2 * s * u)
        assert np.isclose(ch(z, t, zp, tp), ch((z - x0) / q, t / q, (zp - x0) / qp, tp / qp))
    print("inversion, gradient, stereographic projection, extension ok")


test_spheres(); test_FS(); test_group(); test_balls(); test_remez(); test_inversion()
