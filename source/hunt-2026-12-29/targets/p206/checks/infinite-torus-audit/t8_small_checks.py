"""Break tests for Lemma 8.1 (brute force), Lemma 8.2, Lemma 9.1/9.2, the degree bound (finding 4), and the static cone (duality argument)."""
import numpy as np, itertools
from math import pi, gcd
from scipy.optimize import linprog
rng = np.random.default_rng(8)
# ---- Lemma 8.1: all S on (Z/2)^D that factor through ell(n)=n.M
def lemma81(M):
    D = len(M); box = list(itertools.product(range(-3, 4), repeat=D)); par = list(itertools.product((0, 1), repeat=D)); idx = {p: i for i, p in enumerate(par)}
    cls = {}
    for n in itertools.product(range(-6, 7), repeat=D): cls.setdefault(sum(a * b for a, b in zip(n, M)), set()).add(idx[tuple(x % 2 for x in n)])
    root = list(range(len(par)))
    def f(i):
        while root[i] != i: i = root[i]
        return i
    for s in cls.values():
        s = list(s)
        for j in s[1:]: root[f(j)] = f(s[0])
    comps = len({f(i) for i in range(len(par))})      # admissible S <-> functions on components
    m = 0
    for x in M: m = gcd(m, x)
    ok = True
    if m:                                             # expected components: parity classes of ell/m
        for n in par:
            for k in par:
                same = (sum(a * b for a, b in zip(n, M)) // m - sum(a * b for a, b in zip(k, M)) // m) % 2 == 0
                if same != (f(idx[n]) == f(idx[k])): ok = False
    return comps, ok
bad = 0; cnt = 0
for D in (2, 3):
    for M in itertools.product(range(-3, 4), repeat=D):
        c, ok = lemma81(M); cnt += 1
        if not ok or c != (2 if any(M) else 1): bad += 1
print("Lemma 8.1: vectors M tested", cnt, " violations", bad)
# ---- Lemma 8.2 and degree bound on T: random members of V(T): F = c+is, disjoint spectra
worst = 0; tested = 0; minR = 9e9
Nx = 4096; x = np.arange(Nx) / Nx; k = np.fft.fftfreq(Nx, 1 / Nx)
for tr in range(4000):
    R = 12; S = rng.choice([-1, 1], R + 1); a = (rng.normal(size=R + 1) + 1j * rng.normal(size=R + 1)) * .35 / (1 + np.arange(R + 1)) ** .7
    F = np.full(Nx, 1. + 0j) * rng.uniform(.3, 1.2)
    for n in range(1, R + 1): F += (1 if S[n] > 0 else 1j) * 2 * (a[n] * np.exp(2j * pi * n * x)).real
    if np.abs(F).min() < .05: continue
    dF = np.fft.ifft(2j * pi * k * np.fft.fft(F)); thp = (np.conj(F) * dF).imag / np.abs(F) ** 2; w = thp.mean() / (2 * pi); tested += 1
    worst = max(worst, abs((np.abs(F) ** 2 * thp).mean()))
    if abs(w) > .5:
        d = np.abs(1 - np.abs(F) ** 2).max(); assert 2 * pi * abs(w) <= d * np.abs(thp).mean() * (1 + 1e-9)
print("Lemma 8.2: zero-free members of V(T) tested", tested, " max |int |F|^2 theta'| =", worst)
# ---- Lemma 9.1/9.2
res = []
for tr in range(20):
    K = int(rng.choice([5, 11, 31, 101])); th = rng.normal(size=(K - 1) // 2 + 1) * 2; th[0] = pi * rng.integers(0, 2)
    v = np.empty(K, complex)
    for j in range((K + 1) // 2): v[j] = np.exp(1j * th[j]); v[-j % K] = np.exp(-1j * th[j])
    W = np.fft.fft(np.eye(K), axis=0) / np.sqrt(K); V = (W @ np.diag(v) @ np.conj(W.T)); assert np.abs(V.imag).max() < 1e-12; V = V.real; assert np.abs(V @ V.T - np.eye(K)).max() < 1e-12
    e = rng.choice([-1., 1.], K); p = rng.uniform(.1, 1, K); p0 = p.copy(); nn = []
    for it in range(200000):
        q = np.abs(V @ (e * p)); r = np.linalg.norm(q - p)
        if r < 1e-12: break
        p = (p + q) / 2
    res.append((K, it, r, np.linalg.norm(p) / np.linalg.norm(p0), p.min()))
print("Lemma 9.2: runs", len(res), " max residual %.1e" % max(r[2] for r in res), " min |p|/|p_0| = %.3f" % min(r[3] for r in res), " min coordinate %.1e" % min(r[4] for r in res), " max iterations", max(r[1] for r in res))
# ---- static cone in the continuum: grid xi = j*h (cot) and tan; g = 1 + kappa*G, G random, int G sin2psi = 0.
# exact resonances on the lattice h Z for cot-clusters inside |xi|<=3 and tan-clusters inside |zeta|<=3; bins of psi are matched with hat functions
L = 96; psi_nodes = (np.arange(L) - L // 2) * pi / L                       # nodes in R/pi Z, symmetric under psi->-psi
def hat_weights(psi):                                                     # partition of unity on the nodes
    s = np.mod((psi + pi / 2) / pi, 1) * L; i = np.floor(s).astype(int); f = s - i; return i % L, 1 - f, (i + 1) % L, f
cols = []
for j in range(L):
    col = np.zeros(L); i = j; r = (L - (j - L // 2)) % L; r = (-(j - L // 2) + L // 2) % L; col[i] += 1; col[r] += 1; cols.append(col)
for typ in (0, 1):
    for tr in range(9000):
        z = rng.uniform(-3, 3, 3); z4 = -z.sum()
        if abs(z4) > 4.5: continue
        z = np.append(z, z4); ps = np.arctan2(1, z) if typ == 0 else np.arctan(z); E = 1 + z * z; col = np.zeros(L)
        i, a, k2, b = hat_weights(ps); np.add.at(col, i, a * E); np.add.at(col, k2, b * E); cols.append(col)
A = np.array(cols).T; s2 = np.sin(2 * psi_nodes)
for kap in (.1, .3, .5, .7, .9):
    worst = 0
    for tr in range(6):
        G = rng.uniform(-1, 1, L); G -= (G @ s2) / (s2 @ s2) * s2; G /= np.abs(G).max(); g = 1 + kap * G
        r = linprog(np.concatenate([np.zeros(A.shape[1]), np.ones(2 * L)]), A_eq=np.hstack([A, np.eye(L), -np.eye(L)]), b_eq=g, bounds=(0, None), method='highs')
        worst = max(worst, r.fun / L)
    g = 1 + kap * s2; r = linprog(np.concatenate([np.zeros(A.shape[1]), np.ones(2 * L)]), A_eq=np.hstack([A, np.eye(L), -np.eye(L)]), b_eq=g, bounds=(0, None), method='highs')
    print(f"static cone, kappa={kap}: mean |residual| for 6 random targets orthogonal to sin2psi <= {worst:.1e};  for the target 1+kappa*sin2psi: {r.fun/L:.3f}")
