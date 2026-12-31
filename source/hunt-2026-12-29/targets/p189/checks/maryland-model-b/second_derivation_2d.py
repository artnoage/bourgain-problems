"""Numerical test of the second derivation (Section 5 of AUDIT-MARYLAND-MODEL-B.md) in dimension D = 2, p = 1, K = 1, r = 2.

A = {y : d_z(y) <= k0} with the distance d_z of Section 3.2 of the note (good points computed from (3.1)).
For every quadruple (y0,y1,y2,y3) of diameter < r that is cut by A there must be a good point b with |b - y_i| < r.
The identity  (N_A + U_1)' = Im G_2 + F + E_1  is tested in integrated form along a numerical solution.
"""
import itertools
from collections import defaultdict, deque
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linear_sum_assignment

G0, EPS = 2.0, 0.12
OM = np.array([np.sqrt(2) - 1, np.sqrt(3) - 1])
n, r, K, lam = 6, 2, 1, 1.0
pts = [(i, j) for i in range(-n, n + 1) for j in range(-n, n + 1)]
ix = {q: i for i, q in enumerate(pts)}
X = np.array(pts)
N = len(pts)


def sup(p, q):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


def run(theta, seed, T, k0):
    V = G0 * np.tan(np.pi * (theta + X @ OM))
    H = np.diag(V)
    for i, q in enumerate(pts):
        for d in ((1, 0), (0, 1)):
            j = ix.get((q[0] + d[0], q[1] + d[1]))
            if j is not None:
                H[i, j] = H[j, i] = EPS
    ev, U = np.linalg.eigh(H)
    row, col = linear_sum_assignment(-np.abs(U))
    lab = np.empty(N, int)
    lab[row] = col
    E, phi = ev[lab], U[:, lab]
    print("theta=%.6f: min_y |phi_y(y)| = %.3f" % (theta, np.min(np.abs(np.diag(phi)))))
    m, Rs = 2 * K + 2, K * r
    md = {}
    for b in pts:
        S = [i for i in range(N) if sup(pts[i], b) <= Rs]
        el = [(E[i], i, 1) for i in S] + [(-E[i], i, -1) for i in S]
        sums = {(): 0.0}
        for q in range(1, m // 2 + 1):
            for c in itertools.combinations_with_replacement(range(len(el)), q):
                k = defaultdict(int)
                for e in c:
                    k[el[e][1]] += el[e][2]
                key = tuple(sorted((a, v) for a, v in k.items() if v))
                sums.setdefault(key, sum(E[a] * v for a, v in key))
        md[b] = np.min(np.diff(np.sort(np.array(list(sums.values())))))
    vals = np.array([v for v in md.values() if v > 1e-10])
    kappa = np.quantile(vals, 0.35) * 0.999999
    good = {b: md[b] > kappa for b in pts}
    z = (0, 0)
    dist = {z: 0}
    dq = deque([z])
    while dq:                                   # 0-1 breadth first search
        q = dq.popleft()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                y = (q[0] + dx, q[1] + dy)
                if y in ix and y != q:
                    nd = dist[q] + (1 if good[y] else 0)
                    if nd < dist.get(y, 10 ** 9):
                        dist[y] = nd
                        (dq.append if good[y] else dq.appendleft)(y)
    inA = np.array([dist[q] <= k0 for q in pts])
    chi = inA.astype(int)
    print("  bad points: %d of %d (exact resonances: %d), kappa=%.2e, |A|=%d" % (sum(1 for b in pts if not good[b]), N, sum(1 for v in md.values() if v <= 1e-10), kappa, inA.sum()))
    # clusters of diameter < r = 2: subsets of 2x2 blocks
    def quads(y):
        cand = [i for i in range(N) if sup(pts[i], pts[y]) < r]
        for t in itertools.product(cand, repeat=3):
            if all(sup(pts[t[i]], pts[t[j]]) < r for i in range(3) for j in range(i)):
                yield t

    def cc(*t):
        return float(np.sum(np.prod(phi[:, list(t)], axis=1)))
    terms = []                                  # (key, coefficient) of G_1, one monomial for every quadruple
    Pb = []
    cut = 0
    for y0 in range(N):
        d = defaultdict(float)
        for t in quads(y0):
            c = cc(y0, *t)
            y1, y2, y3 = t
            d[(tuple(sorted((y1, y2))), (y3,))] += c
            s = chi[y0] + chi[y3] - chi[y1] - chi[y2]
            if s:
                cut += 1
                four = [pts[i] for i in (y0, y1, y2, y3)]
                assert any(good[b] and all(sup(b, q) < r for q in four) for b in pts if sup(b, four[0]) < r), "no good point near a quadruple"
                terms.append(((tuple(sorted((y1, y2))), tuple(sorted((y0, y3)))), 0.5 * lam * s * c))
        Pb.append(d)
    G = defaultdict(float)
    for k, c in terms:
        G[k] += c
    G = {k: v for k, v in G.items() if abs(v) > 0}
    fs = {k: sum(E[i] for i in k[0]) - sum(E[i] for i in k[1]) for k in G if k[0] != k[1]}
    assert min(abs(f) for f in fs.values()) > kappa
    rng = np.random.default_rng(seed)
    a0 = 0.4 * np.exp(-np.max(np.abs(X), axis=1) / 4.0) * np.exp(2j * np.pi * rng.random(N))

    def P_of(a):
        u = a @ phi.T
        return (np.abs(u) ** 2 * u) @ phi

    def rhs(t, v):
        a = np.exp(-1j * E * t) * (v[:N] + 1j * v[N:])
        d = -1j * lam * np.exp(1j * E * t) * P_of(a[None, :])[0]
        return np.concatenate([d.real, d.imag])
    panels = int(np.ceil(T * 14))
    gx, gw = np.polynomial.legendre.leggauss(10)
    ed = np.linspace(0, T, panels + 1)
    tq = np.concatenate([(ed[i] + ed[i + 1]) / 2 + (ed[i + 1] - ed[i]) / 2 * gx for i in range(panels)])
    wq = np.concatenate([(ed[i + 1] - ed[i]) / 2 * gw for i in range(panels)])
    ts = np.concatenate([[0.0], tq, [T]])
    sol = solve_ivp(rhs, (0, T), np.concatenate([a0.real, a0.imag]), method="DOP853", t_eval=ts, rtol=1e-13, atol=1e-15)
    a = np.exp(-1j * np.outer(ts, E)) * (sol.y[:N] + 1j * sol.y[N:]).T
    P = P_of(a)
    ca = np.conj(a)
    Pbu = np.zeros_like(P)
    for y in range(N):
        for (al, be), c in Pb[y].items():
            Pbu[:, y] += c * a[:, al[0]] * a[:, al[1]] * ca[:, be[0]]
    NA = np.sum(np.abs(a[:, inA]) ** 2, axis=1)
    dNA = 2 * lam * np.sum(np.imag(ca * P)[:, inA], axis=1)
    ImG1 = np.zeros(len(ts)); U1 = np.zeros(len(ts)); ImG2 = np.zeros(len(ts)); E1 = np.zeros(len(ts))
    dP = P - Pbu
    for (al, be), c in G.items():
        mon = a[:, al[0]] * a[:, al[1]] * ca[:, be[0]] * ca[:, be[1]]
        ImG1 += c * np.imag(mon)
        if al == be:
            continue
        g = c / fs[(al, be)]
        U1 -= g * np.real(mon)
        for Q, tgt in ((Pbu, ImG2), (dP, E1)):
            z1 = (Q[:, al[0]] * a[:, al[1]] + a[:, al[0]] * Q[:, al[1]]) * ca[:, be[0]] * ca[:, be[1]]
            z2 = (np.conj(Q[:, be[0]]) * ca[:, be[1]] + ca[:, be[0]] * np.conj(Q[:, be[1]])) * a[:, al[0]] * a[:, al[1]]
            tgt -= lam * g * np.imag(z1 - z2)
    F = dNA - ImG1
    lhs = (NA + U1)[-1] - (NA + U1)[0]
    integral = np.sum(wq * (ImG2 + F + E1)[1:-1])
    print("  quadruples cut by A: %d, monomials: %d, min |f| = %.2e" % (cut, len(G), min(abs(f) for f in fs.values())))
    print("  N_A(T)-N_A(0) = %+.6e; change of N_A+U = %+.9e; integral of the right-hand side = %+.9e; difference %.1e"
          % (NA[-1] - NA[0], lhs, integral, abs(lhs - integral)))
    print("  max|Im G_1| = %.2e, max|U_1| = %.2e, max|Im G_2| = %.2e, max|F| = %.2e, max|E_1| = %.2e"
          % tuple(np.max(np.abs(q)) for q in (ImG1, U1, ImG2, F, E1)))
    assert abs(lhs - integral) < 1e-10


run(0.1234567, 3, 12.0, 2)
run(0.0, 4, 12.0, 2)
