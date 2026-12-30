"""Lemma 19 (one port, truncated law) and Lemma 20 (block of four ports): sizes of the constants."""
import numpy as np
rng = np.random.default_rng(7)


def chi(t):
    """smooth even cut-off, 1 on [-1,1], 0 outside [-2,2]"""
    a = np.abs(t)
    x = np.clip(a - 1, 1e-12, 1 - 1e-12)
    g = lambda y: np.exp(-1 / y)
    r = g(1 - x) / (g(1 - x) + g(x))
    return np.where(a <= 1, 1.0, np.where(a >= 2, 0.0, r))


# Gauss-Legendre in alpha, t = tan(alpha): exact Cauchy law
def cauchy_nodes(K):
    x, w = np.polynomial.legendre.leggauss(K)
    al = x * np.pi / 2
    return np.tan(al), w / 2


# (i) sup |E^C[chi_d w]| over Z in the upper half plane and d >= 1.  Formula with h avoids quadrature problems near the real axis
t0, w0 = np.polynomial.legendre.leggauss(4000)
T, WT = 2 * t0, 2 * w0
CHT = chi(T)


def h(z):   # int chi(t)/(t-z) dt, stable near the axis through subtraction
    c = chi(np.array([np.clip(z.real, -2, 2)]))[0] if abs(z.real) < 2 else 0.0
    lg = np.log((2 - z) / (-2 - z)) if z.imag > 0 else 0
    return np.sum(WT * (CHT - c) / (T - z)) + c * lg


best = 0
for d in (1, 1.5, 2, 5, 20, 100, 1000):
    for _ in range(600):
        r = np.exp(rng.uniform(-4, 9))
        th = np.pi * rng.beta(0.4, 0.4)
        Z = r * np.exp(1j * th)
        if Z.imag < 1e-3 * abs(Z) or abs(Z - 1j) < 1e-3:
            continue
        val = abs((Z + 1j) / (Z - 1j) * (h(Z / d) - h(1j / d)) / (2 * np.pi))
        if val > best:
            best, arg = val, (d, Z)
print(f'Lemma 19 (i): sup |E[chi_d w]| found: {best:.3f} at d={arg[0]}, Z={arg[1]:.3g}')

# (ii)
worst = 0
tn, wn = cauchy_nodes(2000)
for _ in range(1500):
    d = np.exp(rng.uniform(0, 5))
    eps = rng.uniform(0.0, 0.5)
    Z = eps * d * rng.uniform() ** 0.5 * np.exp(1j * np.pi * rng.uniform(0.001, 0.999))
    bchi = 1 - chi(tn / d)
    w = (tn + 1j) * (Z + 1j) / (2j * (tn - Z))
    mw2 = Z.imag * abs(tn + 1j) ** 2 / abs(tn - Z) ** 2
    lhs = np.sum(wn * bchi * (1 + 4 * np.abs(w) + 2 * mw2))       # majorant with V_a = M_a = 1, |X| = 1
    worst = max(worst, lhs / (eps + 1 / d))
print(f'Lemma 19 (ii): sup of (majorant)/(eps+1/d) found: {worst:.2f}')

# --- Lemma 20 on random systems: E_{q_d} by a product rule in alpha restricted to the support of chi_d
from itertools import product


def strip(N0, N1, W):
    idx = {}
    for j in range(N0, N1 + 1):
        for i in range(W):
            idx[(j, i)] = len(idx)
    n = len(idx)
    A = np.zeros((n, n))
    for (j, i), k in idx.items():
        for nb in ((j + 1, i), (j, (i + 1) % W)):
            if nb in idx:
                A[k, idx[nb]] = A[idx[nb], k] = 1
    return A, idx


def block_ratio(d, eps, K=26, special=None):
    W = 8
    A, idx = strip(0, 5, W)
    n = len(idx)
    U = [idx[(2, 3)], idx[(3, 3)], idx[(2, 4)], idx[(3, 4)]]
    v = rng.standard_cauchy(n) * rng.choice([0.2, 1, 5])
    if special == 'free':
        v = rng.normal(size=n) * 0.1
    v[U] = 0
    E = rng.uniform(-1, 1)
    others = [x for x in range(n) if x not in U]
    P = rng.integers(2, 14)
    s2 = list(rng.choice(others, P, replace=False))
    sites = np.array(U + s2)
    Up = np.zeros((n, len(sites)))
    Up[sites, np.arange(len(sites))] = 1
    D = A + np.diag(v) - E * np.eye(n) - 1j * Up @ Up.T
    G = np.linalg.inv(D)
    S = np.eye(len(sites)) + 2j * Up.T @ G @ Up
    f = np.concatenate([np.zeros(4), rng.normal(size=P) + rng.normal()])
    Q0 = 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)
    MU = np.sum(np.abs(S[:4, 4:]) ** 2 * f[4:] ** 2)
    if MU < 1e-9 * max(Q0, 1e-9):
        return None
    Zx = np.array([-1 / G[x, x] - 1j for x in U])
    # nodes for q_d: t=tan(alpha), |t|<=2d
    amax = np.arctan(2 * d)
    x, wq = np.polynomial.legendre.leggauss(K)
    al = x * amax
    t = np.tan(al)
    wq = wq * amax / np.pi * chi(t / d)
    wq = wq / wq.sum()
    # close the four ports at once: S(t) = S_RR + S_RU (zeta^{-1} - S_UU)^{-1} S_UR
    zinv = (t - 1j) / (t + 1j)
    SUU, SRU, SUR, SRR = S[:4, :4], S[4:, :4], S[:4, 4:], S[4:, 4:]
    fr = f[4:]
    wt = 0.5 * (fr[:, None] - fr[None, :]) ** 2
    tot = 0.0
    # quasi Monte Carlo (Sobol) in the four variables, inverse distribution function of q_d
    from scipy.stats import qmc
    m = 14
    u4 = qmc.Sobol(4, seed=rng.integers(1 << 30)).random_base2(m)
    tg = np.tan(np.linspace(-amax, amax, 20001))
    dens = chi(tg / d)
    cdf = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2)])
    cdf /= cdf[-1]
    ts = np.interp(u4, cdf, np.linspace(-amax, amax, 20001))
    zi4 = (np.tan(ts) - 1j) / (np.tan(ts) + 1j)
    W4 = np.full(len(u4), 1 / len(u4))
    for s in range(0, len(zi4), 40000):
        gr, ww = zi4[s:s + 40000], W4[s:s + 40000]
        M = np.zeros((len(gr), 4, 4), complex) - SUU
        for q in range(4):
            M[:, q, q] += gr[:, q]
        X = np.linalg.solve(M, np.broadcast_to(SUR, (len(gr),) + SUR.shape))
        St = SRR + SRU @ X
        tot += np.sum(ww * np.einsum('kij,ij->k', np.abs(St) ** 2, wt))
    rhs = (eps + 1 / d + np.sum(np.abs(Zx) > eps * d)) * MU
    return (tot - Q0) / rhs, (tot - Q0) / MU, np.max(np.abs(Zx)), (tot - Q0) / MU / (np.max(np.abs(Zx)) / d + 1 / d)


for d in (2.0, 10.0, 50.0):
    out = [block_ratio(d, 0.3, K=20, special=sp) for sp in (None, 'free') for _ in range(40)]
    out = [o for o in out if o]
    print(f'Lemma 20, d={d}: max (E Q - Q_S)/(rhs without C_5) = {max(o[0] for o in out):.3f};  max (E Q - Q_S)/M_U = {max(o[1] for o in out):.3f} (random systems, {len(out)} samples)')
