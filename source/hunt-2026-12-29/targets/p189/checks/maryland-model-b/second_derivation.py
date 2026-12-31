"""Numerical test of the second derivation (Section 5 of AUDIT-MARYLAND-MODEL-B.md): D = 1, p = 1, current through one cut.

N_b(t) = sum_{y >= b} |a_y|^2,  N_b' = Im G_1 + F_b,
Im G_j = -U_j' + Im G_{j+1} + E_j,  G_j with REAL coefficients, U_j = -sum (g/f) Re(monomial).
Hence (N_b + U_1 + ... + U_K)' = Im G_{K+1} + F_b + E_1 + ... + E_K.

The identity is tested in integrated form along a numerical solution of the nonlinear equation on a finite box
(the eigenvector matrix of the box is orthogonal, so the identity is exact in the box), for a generic phase and for
the resonant phase theta = 0, where E_{-y} = -E_y.  Runs with amp = 0.35 have w > 1/2, so they test the identity,
the supports, the divisors and the norm recursion.  Runs with a small amplitude have w <= 1/2 with the constants
A_1 = C_1 sum_z e^{-g_1|z|/2} of Section 5; there all bounds of Section 5.4 are tested, too.
"""
import sys
import itertools
from collections import defaultdict
import numpy as np
from scipy.integrate import solve_ivp

G0, EPS, OM = 2.0, 0.25, (np.sqrt(5) - 1) / 2
n = 40
xs = np.arange(-n, n + 1)
N = len(xs)
lam = 1.0


def operator(theta):
    V = G0 * np.tan(np.pi * (theta + xs * OM))
    H = np.diag(V) + EPS * (np.eye(N, k=1) + np.eye(N, k=-1))
    ev, U = np.linalg.eigh(H)
    v = np.pi * (theta + 0.5 + xs * OM)
    h = -np.cos(v) / np.sin(v) * np.sqrt(G0 ** 2 + 4 * EPS ** 2 * np.sin(v) ** 2)
    lab = np.empty(N, int)
    lab[np.argsort(h)] = np.arange(N)
    return ev[lab], U[:, lab], h


def min_divisor(E, b, m, R):
    """min |sum k_y E_y| over 0 < |k|_1 <= m, supp k in |y-b| <= R (m even), by differences of half sums."""
    S = [i for i in range(N) if abs(xs[i] - b) <= R]
    el = [(E[i], i, 1) for i in S] + [(-E[i], i, -1) for i in S]
    sums = {(): 0.0}
    for q in range(1, m // 2 + 1):
        for c in itertools.combinations_with_replacement(range(len(el)), q):
            k = defaultdict(int)
            for e in c:
                k[el[e][1]] += el[e][2]
            key = tuple(sorted((a, v) for a, v in k.items() if v))
            sums.setdefault(key, sum(E[a] * v for a, v in key))
    return np.min(np.diff(np.sort(np.array(list(sums.values())))))


def decay(phi):
    """measured C_1, g_1 with |phi_y(x)| <= C_1 e^{-g_1|x-y|} (entries above 1e-13), and A_1 of Section 5"""
    ph = np.abs(phi)
    dist = np.abs(xs[:, None] - xs[None, :])
    big = (ph > 1e-13) & (dist > 0)
    g1 = 0.9 * np.min(-np.log(ph[big]) / dist[big])
    C1 = max(1.0, np.max(ph[ph > 1e-13] * np.exp(g1 * dist[ph > 1e-13])))
    return g1, C1, C1 * np.sum(np.exp(-g1 * np.abs(np.arange(-400, 401)) / 2))


class Poly:
    """homogeneous polynomial of bidegree (q,q) with real coefficients"""

    def __init__(self, d):
        self.keys = list(d.keys())
        self.c = np.array([d[k] for k in self.keys], float)
        self.A = np.array([k[0] for k in self.keys], int)
        self.B = np.array([k[1] for k in self.keys], int)

    def value(self, a, coef):
        out = np.zeros(a.shape[0], complex)
        for s in range(0, len(self.c), 1500):
            A, B = self.A[s:s + 1500], self.B[s:s + 1500]
            out += (np.prod(a[:, A], axis=2) * np.prod(np.conj(a)[:, B], axis=2)) @ coef[s:s + 1500]
        return out

    def replaced(self, a, coef, P):
        """sum coef [ sum_{factors a_y} (product without it) P_y - sum_{factors conj a_y} (...) conj P_y ]"""
        out = np.zeros(a.shape[0], complex)
        q = self.A.shape[1]
        ca, cP = np.conj(a), np.conj(P)
        for s in range(0, len(self.c), 1500):
            A, B, c = self.A[s:s + 1500], self.B[s:s + 1500], coef[s:s + 1500]
            fa, fb = a[:, A], ca[:, B]
            pa, pb = np.prod(fa, axis=2), np.prod(fb, axis=2)
            for i in range(q):
                rest = [j for j in range(q) if j != i]
                out += (np.prod(fa[:, :, rest], axis=2) * P[:, A[:, i]] * pb) @ c
                out -= (np.prod(fb[:, :, rest], axis=2) * cP[:, B[:, i]] * pa) @ c
        return out


def run(theta, K, r, seed, T, amp=0.35):
    E, phi, h = operator(theta)
    m, R = 2 * K + 2, (2 * K + 2) * r
    Rs = K * r                       # radius that is really used by the derivation
    cand = [b for b in range(-n + R + 2, n - R - 1)]
    md = np.array([min_divisor(E, b, m, Rs) for b in cand])
    nz = md[md > 1e-10]
    kappa = np.quantile(nz, 0.5) * 0.999999
    print("theta=%.7f K=%d r=%d: divisors near b (|k|<=%d, radius %d): exact resonances (<1e-10) at b in %s; median of the others %.2e"
          % (theta, K, r, m, Rs, [b for b, v in zip(cand, md) if v <= 1e-10], np.median(nz)))
    good = [b for b, v in zip(cand, md) if v > kappa]
    b = min(good, key=lambda q: abs(q - 3))
    ib = b + n
    # c(y0,y1,y2,y3)
    def cc(i, j, k, l):
        return float(np.sum(phi[:, i] * phi[:, j] * phi[:, k] * phi[:, l]))
    chi = (xs >= b).astype(int)
    near = [i for i in range(N) if abs(xs[i] - b) < r]
    D = defaultdict(float)
    for q4 in itertools.product(near, repeat=4):
        if max(q4) - min(q4) >= r:
            continue
        s = chi[q4[0]] + chi[q4[3]] - chi[q4[1]] - chi[q4[2]]
        if s:
            D[(tuple(sorted((q4[1], q4[2]))), tuple(sorted((q4[0], q4[3]))))] += 0.5 * lam * s * cc(*q4)
    Pb = {}

    def Pbul(y):
        if y not in Pb:
            d = defaultdict(float)
            rng_ = range(max(0, y - r + 1), min(N, y + r))
            for q3 in itertools.product(rng_, repeat=3):
                if max(q3 + (y,)) - min(q3 + (y,)) < r:
                    d[(tuple(sorted((q3[0], q3[1]))), (q3[2],))] += cc(y, *q3)
            Pb[y] = dict(d)
        return Pb[y]
    # solution of the equation for the modes, interaction picture
    rng = np.random.default_rng(seed)
    a0 = np.exp(-np.abs(xs - b) / 6.0) * np.exp(2j * np.pi * rng.random(N)) * (0.5 + rng.random(N))
    if amp is None:                      # choose the amplitude such that w = 0.4 with the constants of Section 5
        g1_, C1_, A1_ = decay(phi)
        amp = np.sqrt(0.4 * kappa / (2 * (K + 1) * lam * A1_ ** 4))
    a0 *= amp / np.max(np.abs(a0))

    def P_of(a):
        u = a @ phi.T
        return (np.abs(u) ** 2 * u) @ phi

    def rhs(t, z):
        zc = z[:N] + 1j * z[N:]
        a = np.exp(-1j * E * t) * zc
        dz = -1j * lam * np.exp(1j * E * t) * P_of(a[None, :])[0]
        return np.concatenate([dz.real, dz.imag])
    # Gauss-Legendre nodes on panels
    panels = int(np.ceil(T * 12))
    gx, gw = np.polynomial.legendre.leggauss(10)
    edges = np.linspace(0, T, panels + 1)
    tq = np.concatenate([(edges[i] + edges[i + 1]) / 2 + (edges[i + 1] - edges[i]) / 2 * gx for i in range(panels)])
    wq = np.concatenate([(edges[i + 1] - edges[i]) / 2 * gw for i in range(panels)])
    ts = np.concatenate([[0.0], tq, [T]])
    sol = solve_ivp(rhs, (0, T), np.concatenate([a0.real, a0.imag]), method="DOP853", t_eval=ts, rtol=1e-13, atol=1e-15)
    z = (sol.y[:N] + 1j * sol.y[N:]).T
    a = np.exp(-1j * np.outer(ts, E)) * z
    P = P_of(a)
    Pbu = np.zeros_like(P)
    for y in range(N):
        d = Pbul(y)
        for (al, be), c in d.items():
            Pbu[:, y] += c * a[:, al[0]] * a[:, al[1]] * np.conj(a[:, be[0]])
    Nb = np.sum(np.abs(a[:, chi == 1]) ** 2, axis=1)
    dNb = 2 * lam * np.sum(np.imag(np.conj(a) * P)[:, chi == 1], axis=1)
    G = {k: v for k, v in D.items() if v != 0.0}
    Utot = np.zeros(len(ts))
    Err = np.zeros(len(ts))
    amax = np.max(np.abs(a))
    A4 = np.max([np.sum(np.abs(phi) @ np.ones(N)) for _ in (0,)])
    # sum of |c| over three indices, the constant that plays the role of A^4
    absphi = np.abs(phi)
    row = np.sum(absphi, axis=1)
    c2 = np.max(absphi.T @ row ** 3)
    norms, perj = [], []
    first = None
    g1, C1, A1 = decay(phi)
    for j in range(1, K + 1):
        res = sum(1 for (al, be) in G if al == be)
        Gn = {k: v for k, v in G.items() if k[0] != k[1]}
        po = Poly(Gn)
        assert np.max(np.abs(xs[np.unique(po.A)] - b)) < j * r
        f = np.sum(E[po.A], axis=1) - np.sum(E[po.B], axis=1)
        assert np.min(np.abs(f)) > kappa, "small divisor"
        if j == 1:
            full = Poly(G)
            first = np.imag(full.value(a, full.c))
        coef = po.c / f
        norms.append((np.sum(np.abs(po.c)), np.min(np.abs(f)), len(Gn), res))
        Uj = -np.real(po.value(a, coef))
        assert np.max(np.abs(Uj)) <= np.sum(np.abs(coef)) * amax ** (2 * j + 2) * (1 + 1e-12)
        Utot += Uj
        Ej = -lam * np.imag(po.replaced(a, coef, P - Pbu))
        Err += Ej
        perj.append((np.max(np.abs(Uj)), np.max(np.abs(Ej))))
        last = -lam * np.imag(po.replaced(a, coef, Pbu))
        if j < K:
            Dn = defaultdict(float)
            for (al, be), c in zip(po.keys, coef):
                for i in range(len(al)):
                    rest = al[:i] + al[i + 1:]
                    for (al2, be2), c3 in Pbul(al[i]).items():
                        Dn[(tuple(sorted(rest + al2)), tuple(sorted(be + be2)))] += -lam * c * c3
                for i in range(len(be)):
                    rest = be[:i] + be[i + 1:]
                    for (al2, be2), c3 in Pbul(be[i]).items():
                        Dn[(tuple(sorted(al + be2)), tuple(sorted(rest + al2)))] -= -lam * c * c3
            G = dict(Dn)
            assert sum(abs(v) for v in G.values()) <= 2 * (j + 1) * lam * c2 * np.sum(np.abs(coef)) * (1 + 1e-12)
    F = dNb - first
    lhs = (Nb + Utot)[-1] - (Nb + Utot)[0]
    rhs_ = np.sum(wq * (last + F + Err)[1:-1])
    chk = np.sum(wq * dNb[1:-1]) - (Nb[-1] - Nb[0])
    w = 2 * (K + 1) * lam * c2 * amax ** 2 / kappa
    print("  good cut b=%d, kappa=%.2e, max|a|=%.3f, w=%.2e, monomials (norm, min|f|, number, resonant): %s"
          % (b, kappa, amax, w, "; ".join("%.2e %.2e %d %d" % q for q in norms)))
    print("  N_b(T)-N_b(0) = %+.6e;  change of N_b+U = %+.9e;  integral of the right-hand side = %+.9e;  difference %.1e (quadrature check %.1e)"
          % (Nb[-1] - Nb[0], lhs, rhs_, abs(lhs - rhs_), abs(chk)))
    print("  max |Im G_1| = %.2e, max |Im G_%d| = %.2e, max |F_b| = %.2e, max |sum E_j| = %.2e, max |sum U_j| = %.2e"
          % (np.max(np.abs(first)), K + 1, np.max(np.abs(last)), np.max(np.abs(F)), np.max(np.abs(Err)), np.max(np.abs(Utot))))
    w1 = 2 * (K + 1) * lam * A1 ** 4 * amax ** 2 / kappa
    if w1 > 0.5:
        print("  (w = %.1e with the constants of Section 5: only the identity is tested here)" % w1)
    else:
        n0 = 2 * r - 1                       # number of the y_0 that occur in quadruples cut at b
        gam0 = n0 * amax ** 2 / (2 * (K + 1))
        nu = np.max(np.sum(np.abs(a) ** 2, axis=1))
        rat = [q[0] / (gam0 * w1 ** (j + 1)) for j, q in enumerate(perj)]
        rat += [q[1] / (kappa * gam0 * w1 ** (j + 2) * np.exp(-g1 * r / 4)) for j, q in enumerate(perj)]
        rat += [np.max(np.abs(last)) / (kappa * gam0 * w1 ** (K + 1))]
        rat += [np.max(np.abs(F)) / (lam * amax ** 2 * np.exp(-g1 * r / 4) * A1 ** 4 * nu)]
        print("  small amplitude: g1=%.3f C1=%.3f A1=%.3f w=%.3f; ratios (left side)/(bound of 5.4) for U_j, E_j, Im G_{K+1}, F: %s"
              % (g1, C1, A1, w1, " ".join("%.1e" % q for q in rat)))
        assert max(rat) <= 1, "a bound of 5.4 is violated"
    assert abs(lhs - rhs_) < 1e-10, "identity violated"


for theta in (0.1234567, 0.0):
    for K, r in ((1, 2), (1, 3), (2, 2)):
        run(theta, K, r, seed=7 + K + r, T=30.0)
        sys.stdout.flush()
for theta in (0.1234567, 0.0):
    for K, r in ((1, 2), (1, 3), (2, 2)):
        run(theta, K, r, seed=11 + K, T=30.0, amp=None)
        sys.stdout.flush()
if len(sys.argv) > 1:
    run(0.1234567, 2, 3, seed=5, T=8.0)
    run(0.1234567, 3, 2, seed=5, T=4.0)
