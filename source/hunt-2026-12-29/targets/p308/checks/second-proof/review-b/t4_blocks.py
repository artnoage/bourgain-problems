"""t4: identities and constants of Sections 9-11 on small random systems.
 (a) (10.1) sign, product formula of 11.8 with open roots and end ports, |S_jk|<=1, sum_k|S_jk|^2=1;
 (b) 10.3: the two identities and the pathwise norm inequality behind (10.2);
 (c) (11.1), (11.3), the flux identity of 11.7 for arbitrary sets D containing column 1 and missing column M;
 (d) Lemma 10.1: sup over (a,b,e) and s of s*P(|G_xy|>=s)/||rho||_inf for the uniform law (exact in V_x, grid in V_y); paper: 8;
 (e) Lemma 9.1: graph {|G0_bb'|>=c_1} connects I u Y_1 for random passive Sigma; transfer step gives u_0 != 0;
 (f) invertibility: with ports F (Im<0) L is singular only if L_{Lambda\\F} is singular (null set independent of the port entries)."""
import numpy as np
rng = np.random.default_rng(11)


def strip(M, W):
    n = M * W
    A = np.zeros((n, n))
    idx = lambda c, r: (c - 1) * W + r % W
    for c in range(1, M + 1):
        for r in range(W):
            A[idx(c, r), idx(c, r + 1)] = A[idx(c, r + 1), idx(c, r)] = 1
            if c < M:
                A[idx(c, r), idx(c + 1, r)] = A[idx(c + 1, r), idx(c, r)] = 1
    return A, idx


err = dict(prod=0, uni=0, id1=0, id2=0, ident11=0, flux=0, abs113=-9, S=0)
for t in range(200):
    W = int(rng.integers(3, 6))
    M = int(rng.integers(8, 15))
    A, idx = strip(M, W)
    n = M * W
    E = rng.uniform(-3, 3)
    V = rng.uniform(-3, 3, n)
    sg = np.zeros(n)
    cuts = sorted(rng.choice(np.arange(3, M - 1), 2, replace=False))
    if cuts[1] - cuts[0] < 2:
        continue
    col = np.arange(n) // W + 1
    roots = rng.random(n) < .1
    roots &= ~np.isin(col, [1, M] + cuts)
    sg[roots] = rng.uniform(.01, .3)
    endp = np.isin(col, [1, M])
    so = sg + endp
    L = A + np.diag(V - E - 1j * so)
    G = np.linalg.inv(L)
    P = np.flatnonzero(so > 0)
    S = np.eye(len(P)) + 2j * np.sqrt(so[P])[:, None] * G[np.ix_(P, P)] * np.sqrt(so[P])
    err['uni'] = max(err['uni'], abs(S @ S.conj().T - np.eye(len(P))).max())
    s1, s2 = cuts
    part = lambda lo, hi: np.flatnonzero((col >= lo) & (col <= hi))

    def Gsub(lo, hi):
        I = part(lo, hi)
        g = np.zeros((n, n), complex)
        g[np.ix_(I, I)] = np.linalg.inv(L[np.ix_(I, I)])
        return g
    Gl, Gm, Gr, Gg = Gsub(1, s1 - 1), Gsub(s1 + 1, s2 - 1), Gsub(s2 + 1, M), Gsub(s1 + 1, M)
    c = lambda k: part(k, k)
    J = np.flatnonzero((so > 0) & (col < s1))
    Kp = np.flatnonzero((so > 0) & (col > s2))
    rhs = Gl[np.ix_(J, c(s1 - 1))] @ G[np.ix_(c(s1), c(s1))] @ Gm[np.ix_(c(s1 + 1), c(s2 - 1))] @ Gg[np.ix_(c(s2), c(s2))] @ Gr[np.ix_(c(s2 + 1), Kp)]
    err['prod'] = max(err['prod'], abs(rhs - G[np.ix_(J, Kp)]).max() / abs(G[np.ix_(J, Kp)]).max())
    # end ports
    Lcc = A + np.diag(V - E - 1j * sg)
    e1 = (col == 1) * 1.
    eM = (col == M) * 1.
    Gcc, Gco = np.linalg.inv(Lcc), np.linalg.inv(Lcc - 1j * np.diag(eM))
    b = lambda X, i, k: X[np.ix_(c(i), c(k))]
    err['id1'] = max(err['id1'], abs(b(Gco, 1, M) - (np.eye(W) - 1j * b(Gco, 1, 1)) @ b(G, 1, M)).max() / abs(b(Gco, 1, M)).max())
    err['id2'] = max(err['id2'], abs(b(Gcc, 1, M) - b(Gco, 1, M) @ (np.eye(W) - 1j * b(Gcc, M, M))).max() / abs(b(Gcc, 1, M)).max())
    # (11.1) with no roots
    G0 = np.linalg.inv(A + np.diag(V - E - 1j * endp))
    Pe = np.flatnonzero(endp)
    S0 = np.eye(len(Pe)) + 2j * G0[np.ix_(Pe, Pe)]
    f = (col[Pe] == M) * 1.
    Q0 = .5 * np.sum(abs(S0) ** 2 * (f[:, None] - f[None]) ** 2)
    err['ident11'] = max(err['ident11'], abs(Q0 - 4 * np.sum(abs(b(G0, 1, M)) ** 2)))
    # (11.3), flux
    j = rng.integers(W)
    u = G[:, j]
    err['abs113'] = max(err['abs113'], np.sum(so * abs(u) ** 2) - 1)
    err['S'] = max(err['S'], abs(np.sum(so * abs(u) ** 2) - u[j].imag))
    D = (rng.random(n) < .5) | (col == 1)
    D[col == M] = False
    lhs = np.sum((so * abs(u) ** 2)[~D])
    B = A * np.outer(~D, D)
    fl = np.imag(u.conj() @ B @ u)
    err['flux'] = max(err['flux'], abs(lhs - fl))
print("(a)-(c) max errors:", {k: float('%.2g' % v) for k, v in err.items()})

# (d)
best = 0
for t in range(4000):
    a, e = rng.normal(size=2) * 10 ** rng.uniform(-2, 1, 2) - 1j * 0 + 1j * rng.choice([0, 1], 2) * 10 ** rng.uniform(-4, 1, 2)
    bb = 10 ** rng.uniform(-3, 2) * np.exp(1j * rng.choice([0, np.pi / 2, rng.uniform(0, np.pi)]))
    s = 10 ** rng.uniform(-2, 4)
    Y = (np.arange(4000) + .5) / 4000 - .5 - e       # uniform law on [-1/2,1/2], ||rho||=1
    # |X - b^2/Y| <= |b|/(s|Y|), X = V_x - a
    cen = a + bb ** 2 / Y
    rad = abs(bb) / (s * abs(Y))
    half = np.sqrt(np.clip(rad ** 2 - cen.imag ** 2, 0, None))
    lo, hi = np.clip(cen.real - half, -.5, .5), np.clip(cen.real + half, -.5, .5)
    best = max(best, s * np.mean(hi - lo))
print("(d) sup s*P(|G_xy|>=s) = %.3f  (paper: 8)" % best)

# (e)
l = 1
I = [(x, y) for x in range(-l, l + 1) for y in range(-l, l + 1)]
nb = lambda p: [(p[0] + 1, p[1]), (p[0] - 1, p[1]), (p[0], p[1] + 1), (p[0], p[1] - 1)]
Y1 = sorted({q for p in I for q in nb(p)} - set(I))
Y2 = sorted({q for p in Y1 for q in nb(p)} - set(I) - set(Y1))
R = I + Y1 + Y2
pos = {p: k for k, p in enumerate(R)}
AR = np.zeros((len(R),) * 2)
for p in R:
    for q in nb(p):
        if q in pos:
            AR[pos[p], pos[q]] = 1
n1 = len(I) + len(Y1)
worst = 9
bad = 0
for t in range(3000):
    E = rng.uniform(-6, 6)
    k = len(Y2)
    Re = rng.normal(size=(k, k))
    B = rng.normal(size=(k, rng.integers(1, k + 1)))
    Sig = np.zeros((len(R),) * 2, complex)
    Sig[n1:, n1:] = (Re + Re.T) * 10 ** rng.uniform(-3, 3) + 1j * (B @ B.T) * 10 ** rng.uniform(-3, 3)
    z0 = -1j * rng.integers(1, 3, len(R))
    G0 = np.linalg.inv(AR + np.diag(z0 - E) - Sig)
    # largest threshold for which I u Y_1 is in one component: maximal spanning tree bottleneck
    w = abs(G0)
    comp = np.zeros(len(R), bool)
    comp[0] = True
    thr = 9.
    while not comp[:n1].all():
        ww = np.where(comp[:, None] & ~comp[None], w, -1)
        i, jx = np.unravel_index(ww.argmax(), ww.shape)
        thr = min(thr, ww[i, jx])
        comp[jx] = True
    c1 = 1 / (2 * (abs(E) + 6) ** 2)
    worst = min(worst, thr / c1)
    bad += thr < c1
print("(e) connectivity threshold / c_1: min = %.2f (must be >=1), failures %d" % (worst, bad))

# (f) an exact example: ports F, kernel of L_{Lambda\F} vanishing at the neighbours of F
#     path of 3 sites 1-2-3 with port at 2: L_{Lambda\F}=diag(V1-E,V3-E); singular iff V1=E or V3=E; L singular iff V1=V3=E
for V1, V3 in ((0., 0.), (0., .3), (.2, .3)):
    d = [np.linalg.det(np.array([[V1, 1, 0], [1, c0 - .1j, 1], [0, 1, V3]])) for c0 in (-1, .4, 2.)]
    print("(f) V1-E=%.1f V3-E=%.1f |det L| for three port entries:" % (V1, V3), np.round(np.abs(d), 4))
