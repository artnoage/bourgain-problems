# Tests of the formulas used in Section 7 (additions A1-A4) and in finding 6 of AUDIT.md, and of identity (3.2) of the note.
# D1, D2, D6 are exact (integers and fractions); D3, D4, D5, D7, D8, D9 are floating point observations and prove nothing.
from fractions import Fraction as F
import random
import numpy as np

random.seed(5)
rng = np.random.default_rng(3)


def d1_gap():
    for n in range(3, 200):
        for p in (F(2 * n, n - 1), F(2 * n, n - 1) + F(1, 4 * n * n)):
            q = p / 2
            assert 1 < q < 2
            for r in range(1, n):
                assert 1 - F(r - 1, r) * q >= F(7, 8 * (n - 1) ** 2)
                assert p / (r + 1) <= 2 and (r - 1) * p / (r + 1) <= 2
    print("D1 ok: gap conditions at both ends of [p_*, p_*+1/(4n^2)], 3<=n<200, all r<n (exact)")


def d2_grids():
    assert all(sorted((2 ** k * j) % 5 for j in range(5)) == [0, 1, 2, 3, 4] for k in range(200))
    print("D2 ok: 2^k j mod 5 is a permutation of 0..4, k<200 (exact)")


def d3_growth_constants():
    e1 = e2 = -np.inf
    c1 = c2 = 0
    for _ in range(40000):
        n, r, a = int(rng.integers(1, 5)), int(rng.integers(1, 5)), rng.uniform(0.2, 1.5)
        fam = []
        for _ in range(r):
            m = int(rng.integers(1, 4))
            fam.append((rng.normal(size=(m, n)) * 10 ** rng.uniform(-1, 1.5, size=(m, 1)), 10 ** rng.uniform(-8, 2, size=m)))

        def logf(t):
            return np.array([np.logaddexp.reduce(np.log(w) - 0.5 * n * np.log(4 * np.pi * t) - np.sum(z ** 2, axis=1) / (4 * t))
                             for z, w in fam])

        t = 10 ** rng.uniform(-1, 1.5)
        l0, l4 = logf(t), logf(4 * t)
        if a * (l4 - l0).sum() <= np.log(4):
            c1 += 1
            e1 = max(e1, (l4 - l0).max() - (np.log(4) / a + n * (r - 1) * np.log(2)))
        k = int(rng.integers(1, 9))
        lk = logf(2.0 ** k * t)
        g = 1 / a + n * (r - 1) / 2
        logc = (lk - l0).max() - g * k * np.log(2)
        if logc > 0:
            c2 += 1
            e2 = max(e2, a * logc + k * np.log(2) - a * (lk - l0).sum())
    assert e1 < 1e-9 and e2 < 1e-9
    print("D3 ok: constants 4^{1/a} 2^{n(r-1)} and G=1/a+n(r-1)/2 of A1;", c1, "and", c2, "cases")


def d4_lower_bound():
    m = np.inf
    for _ in range(100000):
        x = rng.normal(size=int(rng.integers(1, 7))) * 10 ** rng.uniform(-3, 2)
        b = rng.normal() * 10 ** rng.uniform(-4, 1)
        s = np.where(np.abs(x) < 1e-3, x ** 2 / 6, 1 - np.sinc(x / np.pi))
        val = (np.exp(b) - 1) ** 2 + np.sum((np.exp(b) - 1) ** 2 + 2 * np.exp(b) * s)
        m = min(m, val / min(1, np.sum(x ** 2)))
    assert m > 0.2
    print("D4 ok: lower bound in A1, Step 4; smallest quotient seen %.3f" % m)


def d5_kernel_and_phi():
    w1 = w2 = -np.inf
    for _ in range(100000):
        n = int(rng.integers(1, 7))
        t = 10 ** rng.uniform(-3, 3)
        y = rng.normal(size=n) * 10 ** rng.uniform(-2, 2)
        w = rng.normal(size=n) * np.sqrt(t) * 10 ** rng.uniform(-2, 3)
        if rng.random() < 0.5:
            w = -np.sqrt(t) * y * (1 + rng.normal(size=n) * 10 ** rng.uniform(-3, 0))
        k = max(1, int(np.ceil(np.log2(1 + np.dot(y, y)))))
        lhs = -0.5 * n * np.log(2 * np.pi * t) - np.sum((w + np.sqrt(t) * y) ** 2) / (2 * t)
        rhs = 1 + 0.5 * n * (k + 1) * np.log(2) - 0.5 * n * np.log(4 * np.pi * 2.0 ** k * t) - np.dot(w, w) / (4 * 2.0 ** k * t)
        w1 = max(w1, lhs - rhs)
        r, a = int(rng.integers(1, 6)), rng.uniform(0.1, 1.9)
        g = rng.uniform(0.01, 0.99) * min(a, 1)
        f = 10 ** rng.uniform(-6, 3, size=r)
        s = f.sum()
        nu = min(1.0, f.min() / s * (1 + rng.random()))
        w2 = max(w2, (a * np.log(f).sum() - (a - g) * np.log(nu) - r * a * np.log(s) - g * np.log(f / s)).max())
    assert w1 < 1e-9 and w2 < 1e-9
    print("D5 ok: kernel comparison with C = e 2^{n/2}, and the bound for Phi on {f_l < nu S} for every i")


def solve(a, b):
    n = len(a)
    m = [row[:] + [v] for row, v in zip(a, b)]
    for i in range(n):
        p = next((k for k in range(i, n) if m[k][i] != 0), None)
        if p is None:
            return None
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for k in range(n):
            if k != i and m[k][i] != 0:
                m[k] = [x - m[k][i] * y for x, y in zip(m[k], m[i])]
    return [row[-1] for row in m]


def d6_coordinates():
    def rnd(k=9):
        return F(random.randint(-k, k), random.randint(1, k))

    def mv(a, x):
        return [sum(u * v for u, v in zip(row, x)) for row in a]

    def dot(a, b):
        return sum(u * v for u, v in zip(a, b))

    done = 0
    while done < 200:
        n = random.randint(3, 6)
        b0 = [[rnd() for _ in range(n)] for _ in range(n)]
        bb = [[(b0[i][j] + b0[j][i]) / 2 for j in range(n)] for i in range(n)]
        c = [F(random.randint(1, 9), 10) for _ in range(n)]
        g0 = [[rnd() / 40 for _ in range(n)] for _ in range(n)]
        h = [[(1 if i == k else 0) + 2 * c[i] * g0[i][k] for k in range(n)] for i in range(n)]
        ht = [list(col) for col in zip(*h)]
        x = [rnd() for _ in range(n)]
        y = solve(ht, x)
        if y is None:
            continue
        z, z2 = [rnd() for _ in range(n)], [rnd() for _ in range(n)]
        assert dot(z, x) == dot(mv(h, z), y)
        dz = [u - v for u, v in zip(z, z2)]
        du = mv(h, dz)
        for j in range(n):
            gam, c0 = [rnd() for _ in range(n)], rnd()
            lab = lambda t: [u + v for u, v in zip(mv(bb, t), gam)]
            w = lambda t: t[j] / c[j] + 2 * dot(gam, t) + dot(t, mv(bb, t)) + c0
            b1 = solve(ht, [u - v for u, v in zip(lab(z), g0[j])])
            b2 = solve(ht, [u - v for u, v in zip(lab(z2), g0[j])])
            assert dot(b1, du) == dot([u - v for u, v in zip(lab(z), g0[j])], dz)
            assert du[j] == -c[j] * dot([u + v for u, v in zip(b1, b2)], du) + c[j] * (w(z) - w(z2))
        done += 1
    print("D6 ok: identities of A4 on 200 random systems, all indices (exact)")


def d7_cutoff_identity():
    q, g, big, rad = 1.4, 0.35, 30.0, 12.0
    x = np.linspace(-25, 25, 20001)
    dx = x[1] - x[0]
    src = [((-3.0, 1.0, 4.0), (1.0, 0.2, 2.0)), ((0.0, 2.5), (0.7, 1.3))]

    def der(u):
        return np.gradient(u, dx, edge_order=2)

    def gq(t):
        f1, f2 = [sum(b * np.exp(-(x - a) ** 2 / (4 * t + 1)) / np.sqrt(4 * t + 1) for a, b in zip(*s)) for s in src]
        s = f1 + f2
        a, b = der(f1), der(s)
        hess = big * q * (q - 1) * s ** (q - 2) * b ** 2 - (
            g * (g - 1) * f1 ** (g - 2) * s ** (q - g) * a ** 2 + 2 * g * (q - g) * f1 ** (g - 1) * s ** (q - g - 1) * a * b
            + (q - g) * (q - g - 1) * f1 ** g * s ** (q - g - 2) * b ** 2)
        return big * s ** q - f1 ** g * s ** (q - g), hess

    z = np.clip(np.abs(x) / rad - 1, 0, 1)
    chi = 1 - (10 * z ** 3 - 15 * z ** 4 + 6 * z ** 5)
    lap = der(der(chi))
    ts = np.linspace(0.2, 8, 2001)
    i1 = i2 = 0.0
    for k, t in enumerate(ts):
        w = (ts[1] - ts[0]) * (0.5 if k in (0, len(ts) - 1) else 1)
        gg, qq = gq(t)
        assert qq.min() >= 0
        i1 += w * np.sum(chi * qq) * dx
        i2 += w * np.sum(gg * lap) * dx
    left = np.sum(chi * gq(ts[-1])[0]) * dx + i1
    right = np.sum(chi * gq(ts[0])[0]) * dx + i2
    assert abs(left - right) < 1e-3
    print("D7 ok: cutoff identity of A2 in dimension 1: %.3f = %.3f" % (left, right))


def d8_partition():
    def step(v):
        a = np.where(v > 0, np.exp(-1 / np.maximum(v, 1e-300)), 0.0)
        b = np.where(v < 1, np.exp(-1 / np.maximum(1 - v, 1e-300)), 0.0)
        return a / (a + b)

    def chi(v):
        return np.where(v < 0, step(2 * v + 1), 1 - step(2 * v))

    for delta in list(rng.uniform(1e-4, 1, 100)) + [1.0, 0.25, 0.01, 0.0001]:
        rho = np.sqrt(delta)
        m = int(np.floor(1 / rho + 1e-12))
        c = np.arange(-m, m + 1) * rho / 2
        lo, hi = c[0] - rho / 2, c[-1] + rho / 2
        assert lo <= -0.5 + 1e-12 and hi >= 0.5 - 1e-12
        xi = np.linspace(lo, hi, 4001)
        psi = [chi((xi - a) / rho) for a in c]
        psi[0] = sum(chi((xi - c[0] + k * rho / 2) / rho) for k in range(4))
        psi[-1] = sum(chi((xi - c[-1] - k * rho / 2) / rho) for k in range(4))
        assert np.allclose(sum(psi), 1)
        for a, p in zip(c, psi):
            assert np.all(p[np.abs(xi - a) > rho / 2 * (1 + 1e-9)] < 1e-12)
    print("D8 ok: partition of unity of A3 in one variable, outer cubes included, 104 values of delta")


def d9_flow_identity():
    n, i, ci, mu, es2, big = 3, 0, 0.7, 0.5, 0.3, 4
    r = np.random.default_rng(11)
    a = r.normal(size=(2, 2)) * 0.05
    b0 = np.zeros((3, 3))
    b0[:2, :2] = (a + a.T) / 2
    b0[2, 2] = 0.8
    gam = r.normal(size=3) * 0.03
    z = r.normal(size=(6, 3)) * 0.08
    co = r.normal(size=6) + 1j * r.normal(size=6)
    lab = z.dot(b0) + gam
    w = z[:, i] / ci + 2 * z.dot(gam) + np.einsum("ij,jk,ik->i", z, b0, z) + 0.01
    words = 1 / (1 - lab.dot(lab.T) / mu ** 2)              # sum over all finite words J
    v, wt = np.polynomial.legendre.leggauss(400)
    v, wt = 60 * v, 60 * wt
    beta = (1 + v ** 2) ** (-big - 1)
    beta /= np.sum(beta * wt)
    dw = (w[:, None] - w[None, :]) / es2
    osc = np.exp(2j * np.pi * dw[..., None] * v)
    b = np.sum(osc * beta * wt, -1)
    bd = np.sum(2j * np.pi * dw[..., None] * osc * beta * wt, -1)
    cc = co[:, None] * co.conj()[None, :]

    def field(sym, x):
        return np.sum(cc * sym * np.exp(2j * np.pi * (z[:, None, :] - z[None, :, :]).dot(x)))

    u = lambda x: field(words * b, x).real
    hh = lambda l, x: -2 * ci * field((lab[:, None, l] / mu) * words * b, x).real
    jj = lambda x: field(words * bd, x).real
    err, e = 0.0, 1e-5 * np.eye(n)
    for _ in range(20):
        x = r.normal(size=3) * 3
        lhs = (u(x + e[i]) - u(x - e[i])) / 2e-5
        rhs = mu * sum((hh(l, x + e[l]) - hh(l, x - e[l])) / 2e-5 for l in range(n)) + ci * es2 * jj(x)
        err = max(err, abs(lhs - rhs) / (1 + abs(lhs)))
        assert all(abs(hh(l, x)) <= 2 * u(x) + 1e-9 for l in range(n))
    assert err < 1e-6
    print("D9 ok: flow identity (3.2) of the note on one component, relative error %.0e, and |H| <= 2u" % err)


for test in (d1_gap, d2_grids, d3_growth_constants, d4_lower_bound, d5_kernel_and_phi, d6_coordinates, d7_cutoff_identity, d8_partition,
             d9_flow_identity):
    test()
print("ALL CHECKS OF THE ADDITIONS PASSED")
