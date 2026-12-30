"""Independent numerical test of Section 1 (closing of a port) and of 6.1 (bounded Cauchy transform).
Random graphs, random ports, F = finite union of intervals (levels of a fat Cantor set); mpmath for the integrals."""
import numpy as np, mpmath as mp
rng = np.random.default_rng(12345)
mp.mp.dps = 30

def fat_cantor(a, b, level, lam):
    """remove from the middle of every interval of generation n a gap of relative length lam*4^-n"""
    ints = [(mp.mpf(a), mp.mpf(b))]
    for n in range(level):
        new = []
        for (x, y) in ints:
            g = (y - x) * lam * mp.mpf(4) ** (-n)
            m = (x + y) / 2
            new += [(x, m - g / 2), (m + g / 2, y)]
        ints = new
    return ints

def make_h(ints):
    def G1(z):
        return sum(mp.log((b - z) / (a - z)) for a, b in ints) / 2
    def h(z):
        w = mp.exp(G1(z))
        return mp.pi * (w - 1) / (w + 1)
    def Phi(x):   # on F: Im h*/pi = 1/cosh(R)
        inside = any(a < x < b for a, b in ints)
        if not inside:
            return mp.mpf(0)
        R = sum(mp.log(abs((b - x) / (a - x))) for a, b in ints) / 2
        return 1 / mp.cosh(R)
    return h, Phi

ints = fat_cantor(-1, 1, 3, 0.3)
h, Phi = make_h(ints)

# 6.1: h = Cauchy transform of Phi, |h|<pi
def cauchy(z):
    s = mp.mpc(0)
    for a, b in ints:
        # substitution to handle square-root behaviour at the end points
        f = lambda th: Phi((a + b) / 2 + (b - a) / 2 * mp.sin(th)) / ((a + b) / 2 + (b - a) / 2 * mp.sin(th) - z) * (b - a) / 2 * mp.cos(th)
        s += mp.quad(f, mp.linspace(-mp.pi / 2, mp.pi / 2, 5))
    return s
for z in [mp.mpc(0.1, 0.2), mp.mpc(-0.7, 0.05), mp.mpc(3, 1), mp.mpc(0.0, 0.5)]:
    print('6.1: z', mp.nstr(z, 4), ' |h-h_Phi| =', mp.nstr(abs(h(z) - cauchy(z)), 5), ' |h|/pi =', mp.nstr(abs(h(z)) / mp.pi, 5))

# Section 1
def rand_system(n=9, nports=4):
    A = np.zeros((n, n))
    for i in range(n):
        for k in range(i):
            if rng.random() < 0.45:
                A[i, k] = A[k, i] = 1
    for i in range(1, n):
        A[i, i - 1] = A[i - 1, i] = 1
    v = rng.uniform(-3, 3, n)
    sites = rng.choice(n, nports, replace=False)
    st = rng.uniform(0.05, 1.0, nports)
    return A, v, sites, st

def S_of(A, v, sites, st, E):
    n = len(v)
    Y = np.zeros((n, len(sites)))
    for a, (x, s) in enumerate(zip(sites, st)):
        Y[x, a] = np.sqrt(s)
    D = A + np.diag(v - E) - 1j * Y @ Y.T
    G = np.linalg.inv(D)
    return np.eye(len(sites)) + 2j * Y.T @ G @ Y, G

def Q(S, f):
    return 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)

worst_id = 0; worst_ineq = -1e9
for trial in range(400):
    A, v, sites, st = rand_system()
    E = 0.3
    S, G = S_of(A, v, sites, st, E)
    assert np.linalg.norm(S.conj().T @ S - np.eye(len(sites))) < 1e-9
    f = rng.uniform(0, 1, len(sites))
    a = 0; x = sites[a]; sig = st[a]
    X = -1 / (sig * G[x, x]) - 1j
    assert X.imag > -1e-10
    Ma = np.sum(np.abs(S[1:, a]) ** 2 * (f[1:] - f[a]) ** 2)
    p = np.abs(S[1:, a]) ** 2
    fm = np.sum(p * f[1:]) / np.sum(p)
    hh = f[1:] - fm
    Va = np.sum(p * hh ** 2)
    R = np.einsum('j,j,jk,k,k->', hh, S[1:, a], S[1:, 1:].conj(), hh, S[a, 1:])
    for t in rng.standard_cauchy(3):
        v2 = v.copy(); v2[x] += sig * t
        S2, _ = S_of(A, v2, sites[1:], st[1:], E)
        w = (X + 1j) * (t + 1j) / (2j * (t - X))
        worst_id = max(worst_id, np.linalg.norm(S2 - (S[1:, 1:] + w * np.outer(S[1:, a], S[a, 1:]))))
        lhs = Q(S2, f[1:]) - Q(S, f)
        rhs = -(Ma - Va) - 2 * (w * R).real
        worst_id = max(worst_id, abs(lhs - rhs))
print('closing identities, worst error:', worst_id)

# (1.8) and the integrated inequality with the cut-off law
def test18(c, sig, X):
    N = mp.im(h(mp.mpc(c, sig))) / mp.pi
    mu_formula = (X + 1j) / (X - 1j) * (h(c + sig * X) - h(mp.mpc(c, sig))) / (2j * mp.pi * N)
    # direct quadrature of int w(t) kappa(t) dt
    s = mp.mpc(0); tot = mp.mpf(0)
    for a, b in ints:
        def g(th, weight):
            y = (a + b) / 2 + (b - a) / 2 * mp.sin(th)
            t = (y - c) / sig
            q = Phi(y) * sig / (mp.pi * N * ((y - c) ** 2 + sig ** 2)) * (b - a) / 2 * mp.cos(th)
            return q * ((X + 1j) * (t + 1j) / (2j * (t - X)) if weight else 1)
        pts = [-mp.pi / 2, mp.pi / 2]
        for y0 in (c, c + sig, c - sig, c + 5 * sig, c - 5 * sig, c + sig * mp.re(X)):
            if a < y0 < b:
                pts.append(mp.asin((y0 - (a + b) / 2) / ((b - a) / 2)))
        pts = sorted(set(pts))
        s += mp.quad(lambda th: g(th, True), pts); tot += mp.quad(lambda th: g(th, False), pts)
    return abs(mu_formula - s), abs(tot - 1), abs(mu_formula), 2 * mp.pi / N
for (c, sig, X) in [(0.3, 0.05, mp.mpc(0.4, 0.7)), (0.3, 0.02, mp.mpc(-1.4, 0.3)), (-0.52, 0.1, mp.mpc(0.05, 1.1)), (0.61, 0.03, mp.mpc(5, 2))]:
    print('(1.8): err, |norm-1|, |mu|, bound 2H0/N:', [mp.nstr(q, 5) for q in test18(mp.mpf(c), mp.mpf(sig), X)])
