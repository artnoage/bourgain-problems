"""Lemma 1 in dimension D=2 with the geometry of the note: K=1, p=1, r=1, R=(2K+2)r=4, n=81 modes.
Dense tensors for J_1, U_1 (bidegree (2,2)).  Checks: antisymmetry, absence of resonant coefficients,
identity (2.10), (2.4), (2.8) (as values), (2.9), and (2.2) when Gamma<=1/2."""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
D, K, p, r = 2, 1, 1, 1
R = (2 * K + 2) * r


def run(W, lam, amp):
    S = list(itertools.product(range(-R - 2, R + 3), repeat=D))
    idx = {s: i for i, s in enumerate(S)}
    V = rng.uniform(-W, W, len(S))
    nb = lambda s: [(s[0] + 1, s[1]), (s[0] - 1, s[1]), (s[0], s[1] + 1), (s[0], s[1] - 1)]
    nrm = lambda s: max(abs(c) for c in s)
    Lam = [s for s in S if nrm(s) <= R]
    n = len(Lam)
    li = {s: i for i, s in enumerate(Lam)}
    H = np.diag([V[idx[s]] for s in Lam])
    for s in Lam:
        for t in nb(s):
            if t in li:
                H[li[s], li[t]] = 1
    E, phi = np.linalg.eigh(H)
    cen = [min(Lam[y] for y in range(n) if abs(phi[y, i]) >= np.max(abs(phi[:, i])) * (1 - 1e-12)) for i in range(n)]
    dist = lambda s, t: max(abs(s[0] - t[0]), abs(s[1] - t[1]))
    theta = max(abs(phi[li[y], i]) for i in range(n) for y in Lam if dist(y, cen[i]) >= r)
    Nset = [np.array([i for i in range(n) if nrm(cen[i]) <= (2 * j + 1) * r]) for j in range(K + 2)]
    b, x = (0, 0), nb((0, 0))[int(rng.integers(0, 4))]
    u = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
    u *= amp / np.max(np.abs(u))
    box = [s for s in S if nrm(s) <= R + 1]
    m_b = sum(abs(u[idx[s]]) ** 2 for s in box)
    mu = max(abs(u[idx[s]]) ** 2 for s in box)
    n1 = (2 * R + 3) ** D
    uL = np.array([u[idx[s]] for s in Lam])
    a = phi.T @ uL
    out = np.array([sum(u[idx[t]] for t in nb(s) if t not in li) for s in Lam])
    e = phi.T @ out
    h = phi.T @ (abs(uL) ** (2 * p) * uL)
    adot = -1j * (E * a + lam * h + e)
    # check adot against the lattice equation
    ud = np.array([-1j * (V[idx[s]] * u[idx[s]] + sum(u[idx[t]] for t in nb(s)) + lam * abs(u[idx[s]]) ** (2 * p) * u[idx[s]]) for s in Lam])
    assert np.max(abs(phi.T @ ud - adot)) < 1e-12 * max(1, W)
    assert all(abs(e[i]) <= theta * math.sqrt(2 * D * n * m_b) for i in range(n) if nrm(cen[i]) <= (2 * K + 1) * r)

    def hval(i_set, modes):
        v = phi[:, modes] @ a[modes]
        return phi[:, i_set].T @ (abs(v) ** (2 * p) * v)

    # step 0: J_0, U_0 : coefficient [i,l] of conj(a_i) a_l
    N0, N1, N2 = Nset
    fb, fx = phi[li[b]], phi[li[x]]
    J0 = -1j * (np.outer(fb[N0], fx[N0]) - np.outer(fx[N0], fb[N0]))
    assert np.max(abs(J0 + J0.T)) == 0
    dE = E[N0][None, :] - E[N0][:, None]           # E_l - E_i
    U0 = np.where(np.eye(len(N0), dtype=bool), 0, -1j * J0 / np.where(dE == 0, 1, dE))
    a0, ad0 = a[N0], adot[N0]
    J0v = np.conj(a0) @ J0 @ a0
    U0v = np.conj(a0) @ U0 @ a0
    dU0 = np.conj(ad0) @ U0 @ a0 + np.conj(a0) @ U0 @ ad0
    jv = 2 * (np.conj(u[idx[b]]) * u[idx[x]]).imag
    assert abs(jv - J0v) <= 4 * n ** 1.5 * theta * m_b
    da0 = np.conj(a0) @ U0                            # d/da_l
    dab0 = U0 @ a0                                    # d/dconj a_i
    h00 = hval(N0, N1)
    F0 = -1j * lam * np.sum(da0 * (h[N0] - h00) - dab0 * np.conj(h[N0] - h00))
    G0 = -1j * np.sum(da0 * e[N0] - dab0 * np.conj(e[N0]))
    J1v_direct = -1j * lam * np.sum(da0 * h00 - dab0 * np.conj(h00))
    # step 1: tensor of J_1, indices (l1,l2;m1,m2) for a_l1 a_l2 conj(a_m1) conj(a_m2), modes in N1
    P0, P1 = phi[:, N0], phi[:, N1]
    M = np.einsum('yi,ya,yb,yc->iabc', P0, P1, P1, P1, optimize=True)   # symmetric in a,b,c
    k1 = len(N1)
    pos = np.array([int(np.where(N1 == i)[0][0]) for i in N0])
    T = np.zeros((k1,) * 4, complex)
    t1 = np.einsum('mi,inab->abmn', U0, M, optimize=True)      # l1,l2 = a,b ; m1 in N0 ; m2 = n
    T[:, :, pos, :] += t1
    t2 = np.einsum('il,ikmn->lkmn', U0, M, optimize=True)      # l1 in N0 ; l2 = k ; m1,m2
    T[pos, :, :, :] -= t2
    T *= -1j * lam
    normJ1 = np.sum(abs(T))      # upper bound of the norm before collecting equal monomials
    T = (T + T.transpose(1, 0, 2, 3)) / 2
    T = (T + T.transpose(0, 1, 3, 2)) / 2
    anti = np.max(abs(T + T.transpose(2, 3, 0, 1)))
    ii = np.arange(k1)
    res = np.max(abs(T[ii[:, None], ii[None, :], ii[:, None], ii[None, :]]))
    a1, ad1 = a[N1], adot[N1]
    ev4 = lambda Q: np.einsum('abcd,a,b,c,d->', Q, a1, a1, np.conj(a1), np.conj(a1), optimize=True)
    J1v = ev4(T)
    assert abs(J1v - J1v_direct) <= 1e-9 * (abs(J1v) + 1e-300)
    E1 = E[N1]
    f = E1[:, None, None, None] + E1[None, :, None, None] - E1[None, None, :, None] - E1[None, None, None, :]
    resonant = np.zeros((k1,) * 4, bool)
    A, B = np.meshgrid(ii, ii, indexing='ij')
    resonant[A, B, A, B] = True
    resonant[A, B, B, A] = True
    kap = min(1.0, np.min(abs(f[~resonant])))
    f[resonant] = 1
    U1 = -1j * T / f
    U1[resonant] = 0
    U1v = ev4(U1)
    da1 = 2 * np.einsum('abcd,b,c,d->a', U1, a1, np.conj(a1), np.conj(a1), optimize=True)
    dab1 = 2 * np.einsum('abcd,a,b,d->c', U1, a1, a1, np.conj(a1), optimize=True)
    dU1 = np.sum(da1 * ad1 + dab1 * np.conj(ad1))
    h1 = hval(N1, N2)
    F1 = -1j * lam * np.sum(da1 * (h[N1] - h1) - dab1 * np.conj(h[N1] - h1))
    G1 = -1j * np.sum(da1 * e[N1] - dab1 * np.conj(e[N1]))
    J2v = -1j * lam * np.sum(da1 * h1 - dab1 * np.conj(h1))
    lhs = jv + dU0 + dU1
    rhs = (jv - J0v) + J2v + F0 + G0 + F1 + G1
    gam0 = min(1.0, np.min(np.diff(np.sort(E))))
    nU0 = np.sum(abs(U0))
    assert nU0 <= 2 * n / gam0 and normJ1 <= 2 * abs(lam) * n ** (p + 1) * nU0
    Gam = 2 * (p * K + 1) * n ** (p + 1) * abs(lam) * (n1 * mu) ** p / kap
    CU = 4 * n / gam0
    C2 = 4 + 4 * (p + 1) + 8 * (p + 1) * math.sqrt(2 * D)
    delta = 2 * n / gam0 * Gam ** (K + 1) + C2 * K * n ** 1.5 / gam0 * theta
    print(f"D=2 n={n} #N_0,1,2={len(N0)},{len(N1)},{len(N2)} theta={theta:.3f} gap={gam0:.1e} kappa={kap:.1e} Gamma={Gam:.1e}")
    print(f"   antisymmetry error {anti:.1e}, resonant coefficients {res:.1e} (size of T {np.max(abs(T)):.1e})")
    print(f"   identity (2.10): residual {abs(lhs-rhs):.1e}; |j|={abs(jv):.1e}, |dU|={abs(dU0+dU1):.1e}, |J_2|={abs(J2v):.1e}, |F|={abs(F0+F1):.1e}, |G|={abs(G0+G1):.1e}")
    assert abs(lhs - rhs) <= 1e-9 * (abs(jv) + abs(dU0) + abs(dU1))
    print(f"   |U|/m_b={abs(U0v+U1v)/m_b:.2e} (C_U={CU:.1e}); |j+dU|/m_b={abs(lhs)/m_b:.2e} (delta={delta:.1e}); Gamma<=1/2: {Gam<=.5}")
    if Gam <= .5:
        assert abs(U0v + U1v) <= CU * m_b and abs(lhs) <= delta * m_b


for rep in range(3):
    run(15, 0.7, 0.5)
    run(15, 1e-9, 0.01)
    run(40, -2.0, 1.0)
