"""Test 4 (double precision, no proof): [M, Lemma 1] in dimension two with real eigenvectors.

Setting: H = Delta + V on Z^2, V_x uniform on [0, W], p = 1, order K = 1, r = 1, R = 4 (R >= (2K+2) r), box of n = 81
points around b = 0, x = b + e_1.  For the drawn potential we take for theta, gamma_0, kappa the ACTUAL extremal
values, so that (L), (G), (N) hold by definition, and check for random states u (this is enough, because all
derivatives are derivatives along the vector field of (1.1) at one state):

 (a) the antisymmetry: the resonant coefficients of J_1 vanish;
 (b) the identity [M, (2.10)]:  j + dU/dt = (j - J_0) + J_{K+1} + sum_j (F_j + G_j);
 (c) every bound of Step 5 with its explicit constant, separately for each term, and |U| <= C_U m_b (if Gamma <= 1/2);
 (d) for states inside the box and small mu, the size of J_2 is of the order mu^2.
"""
import itertools
import numpy as np

rng = np.random.default_rng(20261231)
p, K, r, R, D = 1, 1, 1, 4, 2


def box(R):
    return [(i, j) for i in range(-R, R + 1) for j in range(-R, R + 1)]


def run(W, lam, mu, inside):
    big = box(R + 2)                      # states live on a larger box, zero outside
    small = box(R)
    pos = {y: i for i, y in enumerate(big)}
    V = {y: rng.uniform(0, W) for y in big}
    n = len(small)
    H = np.zeros((n, n))
    idx = {y: i for i, y in enumerate(small)}
    for y in small:
        H[idx[y], idx[y]] = V[y]
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            z = (y[0] + d[0], y[1] + d[1])
            if z in idx:
                H[idx[y], idx[z]] = 1.0
    E, P = np.linalg.eigh(H)              # P[y, i] = phi_i(y)
    cen = [small[int(np.argmax(np.abs(P[:, i])))] for i in range(n)]
    dist = lambda a, b: max(abs(a[0] - b[0]), abs(a[1] - b[1]))
    theta = max(abs(P[idx[y], i]) for i in range(n) for y in small if dist(y, cen[i]) >= r)
    gaps = np.min(np.diff(E))
    N0 = [i for i in range(n) if dist(cen[i], (0, 0)) <= r]
    N1 = [i for i in range(n) if dist(cen[i], (0, 0)) <= 3 * r]
    # kappa: smallest |sum k_i E_i| over the k = alpha - beta, |alpha| = |beta| = 2, alpha != beta, centres in N1
    e1 = E[N1]
    m1 = len(N1)
    pairs = [(a, b) for a in range(m1) for b in range(a, m1)]
    s = np.array([e1[a] + e1[b] for a, b in pairs])
    o = np.argsort(s)
    ss = s[o]
    kap = np.inf
    for t in range(len(ss) - 1):
        q = set(pairs[o[t]]) & set(pairs[o[t + 1]])
        # different pairs always give k != 0; if they share an index the difference is a difference of two eigenvalues
        kap = min(kap, ss[t + 1] - ss[t])
    kap = min(kap, gaps, 1.0)
    g0 = min(gaps, 1.0)

    # random state
    u = np.zeros(len(big), complex)
    for y in big:
        if (dist(y, (0, 0)) <= R) or not inside:
            u[pos[y]] = np.sqrt(mu * rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
    ub = np.array([u[pos[y]] for y in small])
    m_b = sum(abs(u[pos[y]]) ** 2 for y in big if dist(y, (0, 0)) <= R + 1)
    n1 = (2 * R + 3) ** D
    a = P.T @ ub
    h = P.T @ (np.abs(ub) ** 2 * ub)
    e = np.zeros(n, complex)
    for y in small:
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            z = (y[0] + d[0], y[1] + d[1])
            if z not in idx and z in pos:
                e += P[idx[y], :] * u[pos[z]]
    adot = -1j * (E * a + lam * h + e)

    b, x = idx[(0, 0)], idx[(1, 0)]
    j_true = 2 * np.imag(np.conj(ub[b]) * ub[x])
    # J_0 = sum_{i,l in N0} C[i,l] conj(a_i) a_l
    Cfull = -1j * (np.outer(P[b], P[x]) - np.outer(P[x], P[b]))
    j_all = np.conj(a) @ Cfull @ a
    C = Cfull[np.ix_(N0, N0)]
    a0 = a[N0]
    J0 = np.conj(a0) @ C @ a0
    # U_0: coefficient of conj(a_i) a_l is -i C[i,l] / f, f = E_l - E_i  (k = e_l - e_i)
    F = E[N0][None, :] - E[N0][:, None]
    U0c = np.zeros_like(C)
    off = ~np.eye(len(N0), dtype=bool)
    U0c[off] = -1j * C[off] / F[off]
    U0 = np.conj(a0) @ U0c @ a0
    ad0 = adot[N0]
    dU0 = np.conj(ad0) @ U0c @ a0 + np.conj(a0) @ U0c @ ad0

    # h_i^{(0)}, i in N0, modes in N1: sum_y phi_i phi_a phi_b phi_c  a_a a_b conj(a_c)
    P1 = P[:, N1]
    a1 = a[N1]
    ad1 = adot[N1]
    T4 = np.einsum('yi,ya,yb,yc->iabc', P[:, N0], P1, P1, P1, optimize=True)      # real
    # J_1 = -i lam sum_i [ d_{a_i}U0 h_i^{(0)} - d_{conj a_i}U0 conj(h_i^{(0)}) ]
    # d_{a_l}U0 = sum_i conj(a_i) U0c[i,l];  d_{conj a_i}U0 = sum_l U0c[i,l] a_l
    # first part:  -i lam sum_{i,l,a,b,c} U0c[i,l] T4[l,a,b,c] conj(a_i) a_a a_b conj(a_c)
    A = -1j * lam * np.einsum('il,labc->iabc', U0c, T4, optimize=True)            # coefficient of conj(a_i) a_a a_b conj(a_c)
    # second part: +i lam sum_{i,l,a,b,c} U0c[i,l] T4[i,a,b,c] a_l conj(a_a) conj(a_b) a_c
    B = 1j * lam * np.einsum('il,iabc->labc', U0c, T4, optimize=True)             # coefficient of a_l conj(a_a) conj(a_b) a_c
    posN1 = {i: t for t, i in enumerate(N1)}
    i0 = np.array([posN1[i] for i in N0])
    e0 = E[N0]
    fA = e1[None, :, None, None] + e1[None, None, :, None] - e0[:, None, None, None] - e1[None, None, None, :]
    fB = e0[:, None, None, None] + e1[None, None, None, :] - e1[None, :, None, None] - e1[None, None, :, None]
    # resonant monomials: {a,b} = {i,c}
    ga, gb, gc = np.meshgrid(np.arange(m1), np.arange(m1), np.arange(m1), indexing='ij')
    resA = np.zeros(A.shape, bool)
    for t in range(len(N0)):
        q = i0[t]
        resA[t] = ((ga == q) & (gb == gc)) | ((gb == q) & (ga == gc))
    resB = resA
    # (a) collect the resonant coefficients per unordered pair {q,c}
    coll = {}
    for M, res in ((A, resA), (B, resB)):
        for t, aa, bb, cc in zip(*np.nonzero(res)):
            key = tuple(sorted((i0[t], cc)))
            coll[key] = coll.get(key, 0) + M[t, aa, bb, cc]
    anti = max(abs(v) for v in coll.values())
    normJ1 = np.sum(np.abs(A)) + np.sum(np.abs(B))                                # upper bound for the norm
    UA = np.where(resA, 0, -1j * A / np.where(resA, 1, fA))
    UB = np.where(resB, 0, -1j * B / np.where(resB, 1, fB))
    ac, adc = np.conj(a1), np.conj(ad1)
    a0c, ad0c = np.conj(a0), np.conj(ad0)

    def ev(M1, M2, w0, w0c, w1, w1c, w2, w2c, w3, w3c):
        s1 = np.einsum('iabc,i,a,b,c->', M1, w0c, w1, w2, w3c, optimize=True)
        s2 = np.einsum('labc,l,a,b,c->', M2, w0, w1c, w2c, w3, optimize=True)
        return s1 + s2

    J1 = ev(A, B, a0, a0c, a1, ac, a1, ac, a1, ac)
    J1nr = ev(np.where(resA, 0, A), np.where(resB, 0, B), a0, a0c, a1, ac, a1, ac, a1, ac)
    U1 = ev(UA, UB, a0, a0c, a1, ac, a1, ac, a1, ac)

    def dU1(w0, w1):                                                              # derivative in direction (w0 on N0, w1 on N1)
        w0c, w1c = np.conj(w0), np.conj(w1)
        return (ev(UA, UB, w0, w0c, a1, ac, a1, ac, a1, ac) + ev(UA, UB, a0, a0c, w1, w1c, a1, ac, a1, ac)
                + ev(UA, UB, a0, a0c, a1, ac, w1, w1c, a1, ac) + ev(UA, UB, a0, a0c, a1, ac, a1, ac, w1, w1c))

    d1 = dU1(ad0, ad1)
    # pieces of dU_1: linear part (= -J_1), nonlinear near part (= J_2; N_2 is the whole box here because 5r > R),
    # far part F_1 (= 0 here), boundary part G_1
    lin = dU1(-1j * e0 * a0, -1j * e1 * a1)
    h1near = h                                                                    # N_2 = all modes of the box
    J2 = dU1(-1j * lam * h1near[N0], -1j * lam * h1near[N1])
    G1 = dU1(-1j * e[N0], -1j * e[N1])
    G0 = (np.conj(-1j * e[N0]) @ U0c @ a0 + a0c @ U0c @ (-1j * e[N0]))
    h0near = np.einsum('iabc,a,b,c->i', T4, a1, a1, ac, optimize=True)
    F0v = -1j * lam * (h[N0] - h0near)
    F0 = np.conj(F0v) @ U0c @ a0 + a0c @ U0c @ F0v
    U = U0 + U1
    resid = j_true + dU0 + d1
    rhs = (j_true - J0) + J2 + F0 + G0 + G1
    Gam = 2 * (p * K + 1) * n ** (p + 1) * abs(lam) * (n1 * mu) ** p / kap
    out = dict(theta=theta, g0=g0, kap=kap, Gam=Gam, m_b=m_b, anti=anti, normJ1=normJ1,
               id_lin=abs(lin + J1) / max(abs(J1), 1e-300), nr=abs(J1 - J1nr),
               identity=abs(resid - rhs) / max(abs(resid), 1e-300), j=abs(j_true), im=abs(np.imag(U)),
               resid0=abs(j_true + dU0), resid1=abs(resid), J2=abs(J2), U=abs(U))
    G2n = 2 * n / g0
    ok = {
        'far part of j': abs(j_true - J0) <= 4 * n ** 1.5 * theta * m_b * (1 + 1e-9),
        'U0': abs(U0) <= G2n * m_b,
        'U1': abs(U1) <= G2n * Gam * m_b,
        'J2': abs(J2) <= G2n * kap * Gam ** 2 * m_b,
        'F0': abs(F0) <= (2 * p + 2) * n ** .5 * theta * kap * G2n * Gam * m_b,
        'G0': abs(G0) <= 2 * (p * K + 1) * (2 * D * n) ** .5 * theta * G2n * m_b,
        'G1': abs(G1) <= 2 * (p * K + 1) * (2 * D * n) ** .5 * theta * G2n * Gam * m_b,
        'norm J1': normJ1 <= 2 * abs(lam) * n ** (p + 1) * G2n * (1 + 1e-9),
        'j real part of polynomial': abs(j_all - j_true) <= 1e-9 * m_b,
    }
    if Gam <= .5:
        ok['U total'] = abs(U) <= 4 * n / g0 * m_b
    return out, ok


bad = 0
print('W   lam  mu       inside theta   gamma0   kappa    Gamma    |j|/m   |j+dU0|/m |j+dU0+dU1|/m |J2|/m   identity  resonant')
for W in (200., 5000.):
    for inside in (True, False):
        for mu in (1e-8, 1e-12, 1e-14, 1e-16, 1e-20):
            for lam in (1.0, -1.0):
                o, ok = run(W, lam, mu, inside)
                m = o['m_b']
                fail = [k for k, v in ok.items() if not v]
                bad += len(fail) + (o['identity'] > 1e-6) + (o['anti'] > 1e-9 * o['normJ1']) + (o['id_lin'] > 1e-6)
                print(f"{W:4.0f} {lam:4.0f} {mu:7.0e} {str(inside):6s} {o['theta']:.1e} {o['g0']:.1e} {o['kap']:.1e} {o['Gam']:.1e} "
                      f"{o['j']/m:.1e} {o['resid0']/m:.1e} {o['resid1']/m:.1e}  {o['J2']/m:.1e} {o['identity']:.1e} {o['anti']/o['normJ1']:.1e}",
                      'FAIL ' + str(fail) if fail else '')
print('violations:', bad)
