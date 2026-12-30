"""Exact-formula tests: Lemma 12, Lemma 13, (3.4), (3.8)/(3.9), Prop 14, (6.5), (6.6), Prop 11."""
import numpy as np
rng = np.random.default_rng(20261230)


def strip(N0, N1, W, periodic=True):
    """induced subgraph [N0,N1] x Z_W; returns adjacency, index map"""
    idx = {}
    for j in range(N0, N1 + 1):
        for i in range(W):
            idx[(j, i)] = len(idx)
    n = len(idx)
    A = np.zeros((n, n))
    for (j, i), k in idx.items():
        for (jj, ii) in ((j + 1, i), (j, (i + 1) % W if periodic else i + 1)):
            if (jj, ii) in idx and (jj, ii) != (j, i):
                l = idx[(jj, ii)]
                A[k, l] = A[l, k] = 1
    return A, idx


def random_graph(n, p):
    B = np.triu(rng.random((n, n)) < p, 1).astype(float)
    return B + B.T


def scatter(A, v, E, sites, kap):
    n = len(v)
    Up = np.zeros((n, len(sites)))
    for a, (x, k) in enumerate(zip(sites, kap)):
        Up[x, a] = np.sqrt(k)
    D = A + np.diag(v) - E * np.eye(n) - 1j * Up @ Up.T
    G = np.linalg.inv(D)
    S = np.eye(len(sites)) + 2j * Up.T @ G @ Up
    return D, G, S, Up


def energy(S, f):
    return 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)


worst = dict(unitary=0, sym=0, imG=0, Qcomm=0, closing=0, m=0, Ew=0, Ew2=0, engid=0, wZ=0, Delta=0, Xbound=-9, sumshare=0)
for trial in range(400):
    n = rng.integers(4, 12)
    A = random_graph(n, 0.4)
    v = rng.standard_cauchy(n) * rng.choice([0.1, 1, 10])
    E = rng.normal() * 3
    P = rng.integers(2, 9)
    sites = rng.integers(0, n, P)            # several ports may sit at one site
    kap = np.exp(rng.normal(size=P))
    D, G, S, Up = scatter(A, v, E, sites, kap)
    if np.linalg.cond(D) > 1e8:
        continue
    worst['unitary'] = max(worst['unitary'], np.abs(S.conj().T @ S - np.eye(P)).max())
    worst['sym'] = max(worst['sym'], np.abs(S - S.T).max())
    h = rng.normal(size=n) + 1j * rng.normal(size=n)
    worst['imG'] = max(worst['imG'], abs(np.linalg.norm(Up.T @ G @ h) ** 2 - np.imag(np.vdot(h, G @ h))) / (1 + np.linalg.norm(G @ h) ** 2))
    phi = rng.normal(size=n)
    f = phi[sites]
    C = A @ np.diag(phi) - np.diag(phi) @ A
    worst['Qcomm'] = max(worst['Qcomm'], abs(energy(S, f) - 2 * np.linalg.norm(Up.T @ G @ C @ G @ Up) ** 2))
    # Lemma 13 with general real data f (not a function of the site)
    f = rng.normal(size=P)
    a = rng.integers(0, P)
    rest = np.array([j for j in range(P) if j != a])
    b = S[a, a]
    mj = np.abs(S[rest, a]) ** 2
    m = mj.sum()
    worst['m'] = max(worst['m'], abs(m - (1 - abs(b) ** 2)))
    Ma = np.sum(mj * (f[rest] - f[a]) ** 2)
    if m < 1e-6:
        continue
    fb = np.sum(mj * f[rest]) / m
    Va = np.sum(mj * (f[rest] - fb) ** 2)
    allM = 0
    for aa in range(P):
        allM += np.sum(np.abs(S[:, aa]) ** 2 * (f - f[aa]) ** 2)
    worst['sumshare'] = max(worst['sumshare'], abs(allM - 2 * energy(S, f)))
    Q0 = energy(S, f)
    # direct closing for a few t, compare with the formula
    g = f[rest] - fb
    X = np.sum(np.outer(g * S[rest, a], g * S[a, rest]) * S[np.ix_(rest, rest)].conj())
    worst['Xbound'] = max(worst['Xbound'], abs(X) - Va)
    Z = -1 / G[sites[a], sites[a]] / kap[a] - 1j if abs(G[sites[a], sites[a]]) > 1e-9 else None
    for t in rng.standard_cauchy(3):
        v2 = v.copy()
        v2[sites[a]] += t * kap[a]
        D2, G2, S2, _ = scatter(A, v2, E, sites[rest], kap[rest])
        z = (t + 1j) / (t - 1j)
        w = z / (1 - z * b)
        St = S[np.ix_(rest, rest)] + w * np.outer(S[rest, a], S[a, rest])
        if np.linalg.cond(D2) < 1e8:
            worst['closing'] = max(worst['closing'], np.abs(St - S2).max())
        # (6.5) for general strength kappa: Z defined by kappa*G(x,x) = -1/(Z+i)
        if Z is not None:
            worst['wZ'] = max(worst['wZ'], abs(w - (t + 1j) * (Z + 1j) / (2j * (t - Z))) / (1 + abs(w)),
                              abs(m - 4 * Z.imag / abs(Z + 1j) ** 2), abs(b - (Z - 1j) / (Z + 1j)))
        Delta = energy(St, f[rest]) - Q0
        rhs = -Ma - 2 * np.real(w * (b * Va + X)) + m * abs(w) ** 2 * Va
        worst['Delta'] = max(worst['Delta'], abs(Delta - rhs) / (1 + abs(Delta)))
    # Cauchy expectation = mean over the unit circle; trapezoid rule converges geometrically if |b|<1
    if abs(b) < 0.97:
        K = 4096
        z = np.exp(2j * np.pi * (np.arange(K) + 0.5) / K)
        w = z / (1 - z * b)
        worst['Ew'] = max(worst['Ew'], abs(w.mean()))
        worst['Ew2'] = max(worst['Ew2'], abs((np.abs(w) ** 2).mean() * m - 1))
        Sr = S[np.ix_(rest, rest)]
        col = np.outer(S[rest, a], S[a, rest])
        wt = 0.5 * (f[rest][:, None] - f[rest][None, :]) ** 2
        EQ = np.mean([np.sum(wt * np.abs(Sr + ww * col) ** 2) for ww in w[::4]])
        worst['engid'] = max(worst['engid'], abs(Q0 - EQ - (Ma - Va)), abs(Ma - Va - m * (f[a] - fb) ** 2))
print('Lemma 12/13, (3.4), (6.5), (6.6): largest errors')
for k, val in worst.items():
    print(f'   {k:10s} {val:.2e}')

# --- (3.8) energy of hard ports, 4 T_N <= W, block identity and norm bound of Prop 14
e1 = e2 = e3 = 0
ratio = 0
for trial in range(200):
    W = rng.integers(3, 6)
    N = rng.integers(1, 5)
    A, idx = strip(-N, N, W)
    n = len(idx)
    v = rng.standard_cauchy(n) * rng.choice([0.3, 1, 3])
    E = rng.normal() * 2
    s0 = [idx[(0, i)] for i in range(W)]
    s1 = [idx[(-N, i)] for i in range(W)] + [idx[(N, i)] for i in range(W)]
    sites = np.array(s0 + s1)
    D, Gabs, S, Up = scatter(A, v, E, sites, np.ones(3 * W))
    G = np.linalg.inv(A + np.diag(v) - E * np.eye(n))
    f = np.array([0] * W + [1] * (2 * W), float)
    TN = np.sum(np.abs(Gabs[np.ix_(s0, s1)]) ** 2)
    e1 = max(e1, abs(4 * TN - energy(S, f)))
    e2 = max(e2, 4 * TN - W)
    g00, g01, g10, g11 = G[np.ix_(s0, s0)], G[np.ix_(s0, s1)], G[np.ix_(s1, s0)], G[np.ix_(s1, s1)]
    a01 = Gabs[np.ix_(s0, s1)]
    I0, I1 = np.eye(W), np.eye(2 * W)
    rhs = (I0 - 1j * g00 + g01 @ np.linalg.inv(I1 - 1j * g11) @ g10) @ a01 @ (I1 - 1j * g11)
    e3 = max(e3, np.abs(rhs - g01).max() / (1 + np.abs(g01).max()) / (1 + np.linalg.norm(g11, 2) * np.linalg.norm(g00, 2)))
    nn = lambda M: np.linalg.norm(M, 2)
    ratio = max(ratio, nn(g01) / ((1 + nn(g00) + nn(g01) ** 2) * (1 + nn(g11)) * nn(a01)))
print(f'(3.8): |4T_N - Q| max {e1:.1e};  max(4T_N - W) = {e2:.2f} (<= 0 required);  Prop 14 identity error {e3:.1e};  (3.10) lhs/rhs max {ratio:.3f}')

# --- Proposition 11, Step 2
err = 0
rmax = 0
for trial in range(100):
    W = rng.integers(3, 6)
    n = rng.integers(2, 7)
    A, idx = strip(1, n, W)
    v = rng.normal(size=n * W) * 2
    E = rng.normal() * 2
    G = np.linalg.inv(A + np.diag(v) - E * np.eye(n * W))
    J = np.zeros((W, W))
    for i in range(W):
        J[i, (i + 1) % W] = J[(i + 1) % W, i] = 1
    T = np.eye(2 * W)
    for j in range(1, n + 1):
        Vj = np.diag([v[idx[(j, i)]] for i in range(W)])
        T = np.block([[E * np.eye(W) - Vj - J, -np.eye(W)], [np.eye(W), np.zeros((W, W))]]) @ T
    a, b, c, d = T[:W, :W], T[:W, W:], T[W:, :W], T[W:, W:]
    S1 = [idx[(1, i)] for i in range(W)]
    Sn = [idx[(n, i)] for i in range(W)]
    G11, G1n, Gn1, Gnn = G[np.ix_(S1, S1)], G[np.ix_(S1, Sn)], G[np.ix_(Sn, S1)], G[np.ix_(Sn, Sn)]
    ai = np.linalg.inv(a)
    sc = 1 + max(np.abs(M).max() for M in (G11, G1n, Gnn, a, b, c, d))
    err = max(err, np.abs(ai + G1n).max() / sc, np.abs(c @ ai + Gnn).max() / sc, np.abs(G11 - ai @ b).max() / sc, np.abs(d - c @ ai @ b + Gn1).max() / sc ** 2)
    sv = np.linalg.svd(T, compute_uv=False)
    nn = lambda M: np.linalg.norm(M, 2)
    rmax = max(rmax, sv[W - 1] / ((1 + nn(Gnn)) * (1 + nn(G11)) / nn(G1n) + nn(G1n)))
print(f'Prop 11 Step 2: block formulas, relative error {err:.1e};  s_W / bracket, max {rmax:.3f} (<= 1 required)')
