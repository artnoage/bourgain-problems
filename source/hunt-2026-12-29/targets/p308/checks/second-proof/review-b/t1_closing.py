"""t1: Lemma 2.1, independent test.
 (a) S unitary/symmetric; Q'(v) computed directly from the closed system = Q_inf + 4 Im kappa'/(v-zeta);
 (b) (2.1) for random piecewise constant densities (exact integral of 1/(v-zeta), direct quadrature of Q'(v) as a cross-check),
     any real profile f (also outside [0,1]); (2.2);
 (c) degenerate case Im zeta = 0 (x not connected to the ports): M_x=0 and Q'(v)=Q;
 (d) several roots with EXACT Cauchy laws closed one after the other: E Q^{closed} <= Q^{open} (mu=0), exact iterated average by
     the harmonic formula for one root and Monte Carlo for three roots."""
import numpy as np
rng = np.random.default_rng(101)


def graph(n, p):
    A = np.triu((rng.random((n, n)) < p).astype(float), 1)
    return A + A.T


def Smat(L, ports, sig):
    G = np.linalg.inv(L)
    r = np.sqrt(sig)
    return np.eye(len(ports)) + 2j * r[:, None] * G[np.ix_(ports, ports)] * r[None, :], G


def Q(S, f):
    return 0.5 * np.sum(np.abs(S) ** 2 * (f[:, None] - f[None, :]) ** 2)


w = dict(unit=0, sym=0, formula=0, viol=-9, m22=0, quad=0, tight=0)
for t in range(3000):
    n = rng.integers(4, 12)
    A = graph(n, .5)
    E = rng.uniform(-3, 3)
    V = rng.normal(size=n) * 2
    k = rng.integers(2, n)
    ports = rng.choice(n, k, replace=False)
    sig = 10 ** rng.uniform(-3, 1, k)
    f = rng.normal(size=k) * 3
    c = V[ports[0]]
    s = sig[0]
    d = (V - E).astype(complex)
    d[ports] -= 1j * sig
    L = A + np.diag(d)
    S, G = Smat(L, ports, sig)
    w['unit'] = max(w['unit'], np.abs(S @ S.conj().T - np.eye(k)).max())
    w['sym'] = max(w['sym'], np.abs(S - S.T).max())
    x = ports[0]
    q = 1 / G[x, x]
    zeta = c - 1j * s - q
    if zeta.imag < 1e-9:
        continue
    Qo = Q(S, f)
    Mx = np.sum(np.abs(S[:, 0]) ** 2 * (f - f[0]) ** 2)
    M22 = np.sum(4 * sig[1:] * (f[1:] - f[0]) ** 2 * s * np.abs(G[ports[1:], x]) ** 2)
    w['m22'] = max(w['m22'], abs(Mx - M22) / (1e-300 + Mx))

    def Qp(v):
        LL = L.copy()
        LL[x, x] = v - E
        return Q(Smat(LL, ports[1:], sig[1:])[0], f[1:])
    # fit Q_inf, kappa' from three values, then test at others: Q'(v)=Qi+4 Im(k/(v-zeta))
    vs = zeta.real + zeta.imag * np.array([-1.3, .2, 2.1])
    row = np.array([[1, 4 * (1 / (v - zeta)).imag, 4 * (1 / (v - zeta)).real] for v in vs])
    Qi, kr, ki = np.linalg.solve(row, [Qp(v) for v in vs])
    for v in rng.normal(size=3) * 4:
        p = Qi + 4 * ((kr + 1j * ki) / (v - zeta)).imag
        w['formula'] = max(w['formula'], abs(p - Qp(v)) / (1 + Qo))
    # random piecewise constant density
    m = rng.integers(1, 5)
    e = np.sort(rng.normal(size=2 * m) * rng.choice([.01, .3, 3]) + rng.choice([c, zeta.real])).reshape(m, 2)
    wt = rng.dirichlet(np.ones(m))
    avg = sum(wi / (b - a) * (np.log((b - zeta) / (a - zeta))) for wi, (a, b) in zip(wt, e))
    lhs = Qi + 4 * ((kr + 1j * ki) * avg).imag
    mu = q * q / s * (avg - 1 / q)
    w['viol'] = max(w['viol'], (lhs - Qo - abs(mu) * Mx) / (1 + Qo))
    if abs(mu) * Mx > 1e-9 and lhs > Qo:
        w['tight'] = max(w['tight'], (lhs - Qo) / (abs(mu) * Mx))
    if t % 50 == 0:
        x0, ww = np.polynomial.legendre.leggauss(400)
        num = sum(wi / 2 * np.sum(ww * np.array([Qp((a + b) / 2 + (b - a) / 2 * u) for u in x0])) for wi, (a, b) in zip(wt, e))
        if zeta.imag > .05 * max(b - a for a, b in e):
            w['quad'] = max(w['quad'], abs(num - lhs) / (1 + Qo))
print("(a,b)", {k: float('%.3g' % v) for k, v in w.items()}, " (viol must be <=0 up to rounding)")

# (c) x isolated from all other ports
bad = 0
for t in range(200):
    n = 8
    A = graph(n, .6)
    A[0, 3:] = A[3:, 0] = 0
    A[1:3, 3:] = 0
    A[3:, 1:3] = 0  # component {0,1,2} contains only the port 0
    V = rng.normal(size=n)
    ports = np.array([0, 4, 5, 6])
    sig = rng.random(4) + .1
    f = rng.random(4)
    d = V.astype(complex)
    d[ports] -= 1j * sig
    S, G = Smat(A + np.diag(d), ports, sig)
    d2 = d.copy()
    d2[0] = rng.normal()
    S2, _ = Smat(A + np.diag(d2), ports[1:], sig[1:])
    bad = max(bad, abs(Q(S, f) - Q(S2, f[1:])), np.sum(np.abs(S[1:, 0]) ** 2))
print("(c) degenerate case error %.1e" % bad)

# (d) three exact Cauchy roots on a strip, end ports on first/last column, linear profile
W, M = 4, 12
n = W * M
ix = lambda a, b: a * W + b % W
A = np.zeros((n, n))
for a in range(M):
    for b in range(W):
        for j in ([ix(a, b + 1)] + ([ix(a + 1, b)] if a + 1 < M else [])):
            A[ix(a, b), j] = A[j, ix(a, b)] = 1
res = []
for t in range(6):
    V = rng.uniform(-2, 2, n)
    roots = np.array([ix(3, 1), ix(6, 2), ix(9, 0)])
    sg = np.array([.3, .5, .2])
    ends = np.r_[0:W, n - W:n]
    f_ends = np.r_[np.zeros(W), np.ones(W)]
    L0 = A + np.diag(V).astype(complex)
    L0[ends, ends] -= 1j
    Lo = L0.copy()
    Lo[roots, roots] -= 1j * sg
    So, _ = Smat(Lo, np.r_[ends, roots], np.r_[np.ones(2 * W), sg])
    Qo = Q(So, np.r_[f_ends, (roots // W + 1) / (M + 1)])
    # closed: average over Cauchy potentials with Woodbury (3x3)
    G0 = np.linalg.inv(L0)
    X = sg * np.tan(np.pi * (rng.random((200000, 3)) - .5))
    Grr = G0[np.ix_(roots, roots)]
    Glr = G0[np.ix_(np.arange(W), roots)]
    Grm = G0[np.ix_(roots, np.arange(n - W, n))]
    inv = np.linalg.inv(np.einsum('ti,ij->tij', 1 / X, np.eye(3)) + Grr[None])
    T = G0[:W, n - W:][None] - np.einsum('ai,tij,jb->tab', Glr, inv, Grm)
    q = 4 * (np.abs(T) ** 2).sum((1, 2))
    res.append((q.mean(), q.std() / np.sqrt(len(q)), Qo))
print("(d) E Q^closed (MC, +-), Q^open:", " ".join("%.4f(%.4f)<=%.4f" % r for r in res))
