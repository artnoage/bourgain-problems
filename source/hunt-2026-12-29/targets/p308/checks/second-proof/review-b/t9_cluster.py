"""t9_cluster: Section 6 on a true lattice cell (R=3, l=5, cylinder of width 19), all errors relative.
 (a) Im Xi = sum sigma_a conj(kappa_a) kappa_a^T;  Xi_{e.}=0, kappa_{j,e}=0
 (b) (6.1): q, X^{-1}, G_{jb}, G_{jy}
 (c) (6.2), (6.3), |u_y|^2 = |dg/dv|
 (d) Lemma 6.2: Xi_* = r^T G0 r - r^T psi with supp r in Z, and ||1_Z G0 1_Z|| <= 1/w, for random and for nearly resonant exteriors
 (e) T = sigma K(phit)/|q|^2 <= 1;  q_1, K(phi), Xi phi constant along e-lines;  c = const - phi_e
 (f) resolvent identity of Step 3 and G_{j0}(v)-G_{*j0} = -(v-z) G_{*jy} G_{y0}(v) of Step 4"""
import numpy as np
rng = np.random.default_rng(8)
R, l, E, w, v2 = 3, 5, .3, .05, .4
z = v2 - 1j * w
C = [y for y in np.ndindex(2 * R + 1, 2 * R + 1) if not (y[0] in (0, 2 * R) and y[1] in (0, 2 * R))]
C = sorted([(a - R, b - R) for a, b in C], key=lambda y: y != (0, 0))
I = [(a, b) for a in range(-l, l + 1) for b in range(-l, l + 1)]
nb = lambda y: [(y[0] + 1, y[1]), (y[0] - 1, y[1]), (y[0], y[1] + 1), (y[0], y[1] - 1)]
Iset, Cset = set(I), set(C)
Y1 = sorted({q for y in I for q in nb(y)} - Iset)
Y2 = sorted({q for y in Y1 for q in nb(y)} - Iset - set(Y1))
Z = Y1 + Y2
assert len(Z) == 16 * l + 12
W, X0, X1 = 19, -12, 13                              # cylinder: columns X0..X1, rows mod W; cell centred at (0,0)
can = lambda y: (y[0], (y[1] + 9) % W - 9)
Lam = [(a, b) for a in range(X0, X1 + 1) for b in range(-9, 10)]
box = [(a, b) for a in range(-13, 14) for b in range(-13, 14)]


def adjacency(sites, canon):
    ix = {y: i for i, y in enumerate(sites)}
    A = np.zeros((len(sites), len(sites)))
    for y in sites:
        for q in nb(y):
            q = canon(q)
            if q in ix:
                A[ix[y], ix[q]] = 1
    return A, ix


AL, iL = adjacency(Lam, can)
AB, iB = adjacency(box, lambda y: y)
Cl, Cb = [iL[y] for y in C], [iB[y] for y in C]
Dl, Db = [i for i in range(len(Lam)) if i not in set(Cl)], [i for i in range(len(box)) if i not in set(Cb)]
pos = {i: k for k, i in enumerate(Dl)}
Zl = [pos[iL[y]] for y in Z]
core = [y for y in I + Y1 if y not in Cset]
e = C.index((1, 0))
nC = len(C)
err = {}


def rec(name, a, b, scale=None):
    s = np.max(np.abs(b)) if scale is None else scale
    err[name] = max(err.get(name, 0), float(np.max(np.abs(np.asarray(a) - np.asarray(b))) / max(s, 1e-300)))


def schur(V):                                        # G0 on Lam\C and Z_C
    L = AL + np.diag(V - E)
    G0 = np.linalg.inv(L[np.ix_(Dl, Dl)])
    B = AL[np.ix_(Dl, Cl)]
    return G0, B, E * np.eye(nC) - AL[np.ix_(Cl, Cl)] + B.T @ G0 @ B


big, bound62 = 0, 0
for trial in range(30):
    V0 = rng.uniform(-6, -3, len(box)) if trial % 2 else rng.uniform(-3, 3, len(box))
    Hs = AB + np.diag(V0)
    Rs = np.linalg.inv(Hs[np.ix_(Db, Db)] - E * np.eye(len(Db)))
    Bb = AB[np.ix_(Db, Cb)]
    Zs = E * np.eye(nC) - AB[np.ix_(Cb, Cb)] + Bb.T @ Rs @ Bb
    V = rng.uniform(-3, 3, len(Lam)).astype(complex)
    for y in I:
        V[iL[y]] = V0[iB[y]]
    cell = set(iL[y] for y in I + Z)
    ext = [i for i in range(len(Lam)) if i not in cell]
    if trial % 3:
        for i in rng.choice(ext, 25, replace=False):
            V[i] -= 1j * 10 ** rng.uniform(-4, 0)
    else:                                            # real exterior, strongly disordered, shifted so that E is an eigenvalue up to 1e-7
        V[ext] *= 4
        ev = np.linalg.eigvalsh(AL[np.ix_(ext, ext)] + np.diag(V[ext].real))
        V[ext] -= ev[np.argmin(abs(ev - E))] - E - 1e-7
    for y in Z:
        V[iL[y]] = z
    G0, B, ZC = schur(V)
    Xs = ZC - Zs
    # (d)
    psi = np.zeros((len(Dl), nC))
    full = -Rs @ Bb
    pb = {i: k for k, i in enumerate(Db)}
    for y in core:
        psi[pos[iL[y]]] = full[pb[iB[y]]]
    LD = AL[np.ix_(Dl, Dl)] + np.diag(V[Dl] - E)
    r = LD @ psi + B
    off = np.ones(len(Dl), bool)
    off[Zl] = False
    rec('d supp r', r[off], 0 * r[off], 1)
    rec('d identity', r.T @ G0 @ r - r.T @ psi, Xs, 1 + np.max(abs(Xs)))
    bound62 = max(bound62, np.linalg.norm(G0[np.ix_(Zl, Zl)], 2) * w)
    big = max(big, np.linalg.norm(G0, 2))
    # real ring values except some sites = z
    for y in Z:
        if rng.random() < .8:
            V[iL[y]] = v2 + w * np.tan(rng.uniform(-1.5, 1.5))
    G0, B, ZC = schur(V)
    Xi = ZC - Zs
    kap = -(G0 @ B)                                  # row j = kappa_j
    sig = -V[Dl].imag
    rec('a ImXi', (Xi - Xi.conj().T) / 2j, (kap.conj() * sig[:, None]).T @ kap)
    rec('a row e', Xi[e], 0 * Xi[e], 1)
    rec('a kappa e', kap[:, e], 0 * kap[:, e], 1)
    phi = np.concatenate([[1.], rng.choice([-1, 1], nC - 1) * rng.uniform(.3, 1.2, nC - 1)])
    sg = 10 ** rng.uniform(-3, -1)

    def cluster(phi, Xi):
        d = Zs @ phi / phi
        M = np.diag(d) - Zs
        X = M - Xi
        X[0, 0] -= 1j * sg
        Nn = np.zeros((nC, nC), complex)
        Nn[1:, 1:] = np.linalg.inv(X[1:, 1:])
        F = Xi @ phi
        pt = phi + Nn @ F
        return d, X, Nn, pt, -1j * sg - phi @ F - F @ Nn @ F

    d, X, Nn, pt, q = cluster(phi, Xi)
    Xinv = np.linalg.inv(X)
    rec('b (6.1) Xinv', np.outer(pt, pt) / q + Nn, Xinv)
    rec('b (6.1) q', q, 1 / Xinv[0, 0])
    VV = V.copy()
    VV[Cl] = d
    VV[Cl[0]] -= 1j * sg
    G = np.linalg.inv(AL + np.diag(VV - E))
    rec('b G_CC', G[np.ix_(Cl, Cl)], Xinv)
    rec('b G_jb', G[np.ix_(Dl, Cl)], kap @ Xinv)
    rec('b G_jy', G[np.ix_(Dl, Dl)], G0 + kap @ Xinv @ kap.T)
    # (e)
    ports = [k for k in range(len(Dl)) if sig[k] > 0]
    wj = 4 * sig[ports] * rng.random(len(ports))
    T = np.sum(wj * sg * abs(G[np.array(Dl)[ports], Cl[0]]) ** 2)
    KK = lambda u: np.sum(wj * abs(kap[ports] @ u) ** 2)
    rec('e T', sg * KK(pt) / abs(q) ** 2, T)
    assert T <= 1 + 1e-9
    ph2 = phi.copy()
    ph2[e] += .1
    rec('e c(phi)', (Zs @ ph2)[0] - (Zs @ phi)[0], -.1)
    rec('e q1', ph2 @ Xi @ ph2, phi @ Xi @ phi)
    rec('e K(phi)', KK(ph2), KK(phi))
    # (c),(f): one ring site y
    y = Z[rng.integers(len(Z))]
    ky = pos[iL[y]]
    Vz = V.copy()
    Vz[iL[y]] = z
    G0z, B, ZCz = schur(Vz)
    Xiz = ZCz - Zs
    zeta = z - 1 / G0z[ky, ky]
    kk = (z - zeta) * -(G0z[ky] @ B)
    v = v2 + w * rng.normal()
    Vv = V.copy()
    Vv[iL[y]] = v
    Xiv = schur(Vv)[2] - Zs
    RR = (z - v) / ((v - zeta) * (z - zeta))
    rec('c (6.2)', Xiz + RR * np.outer(kk, kk), Xiv, np.max(abs(Xiv)) + np.max(abs(RR * np.outer(kk, kk))))
    _, _, Nz, ptz, qz = cluster(phi, Xiz)
    p, bb = (kk @ ptz) ** 2, kk @ Nz @ kk
    qv = cluster(phi, Xiv)[4]
    rec('c (6.3) q', qz - p * RR / (1 - bb * RR), qv, abs(qz) + abs(qv))
    Vv[Cl] = d
    Vv[Cl[0]] -= 1j * sg
    Gv = np.linalg.inv(AL + np.diag(Vv - E))
    u2 = sg * abs(Gv[iL[y], Cl[0]]) ** 2
    rec('c (6.3) u', sg * abs(p) / abs((v - zeta) * (1 - bb * RR) * qv) ** 2, u2)
    Vz[Cl] = Vv[Cl]
    Gz = np.linalg.inv(AL + np.diag(Vz - E))
    rec('f step 4', Gv[:, Cl[0]] - Gz[:, Cl[0]], -(v - z) * Gz[:, iL[y]] * Gv[iL[y], Cl[0]], np.max(abs(Gv[:, Cl[0]])))
    Vst = VV.copy()
    zl = [iL[y] for y in Z]
    Vst[zl] = z
    Gst = np.linalg.inv(AL + np.diag(Vst - E))
    rhs = Gst[:, Cl[0]] - Gst[:, zl] @ ((VV[zl] - z) * G[zl, Cl[0]])
    rec('f step 3', G[:, Cl[0]], rhs, np.max(abs(G[:, Cl[0]])) + np.max(abs(Gst[:, Cl[0]])))
for k in err:
    print("%-16s max rel. error %.1e" % (k, err[k]))
print("Lemma 6.2: max w*||1_Z G0 1_Z|| = %.3f (must be <=1), while max ||G0|| = %.1e (resonant exteriors)" % (bound62, big))
