"""Random coins on the walls (fold, pairs of the classes A,B,C0,C0', Dirac) and tests of Lemma 2.3, (2.5), Lemma 2.4."""
import numpy as np
from scipy.linalg import expm
from qw import haar, critical_points, Z, summary

I4 = np.eye(4)


def herm(rng, n=4):
    A = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    return (A + A.conj().T) / 2


def Dk(k):
    return np.exp(1j * (np.asarray(k) @ Z))


def refine(C, omega, k, u, iters=40, tol=1e-14):
    """Gauss-Newton for critical points: unknown omega,k,u (11 real), equations TCu=u, balance, gauge. returns omega,k,u,resid,smin"""
    u = u / np.linalg.norm(u)
    u0 = u.copy()
    k = np.array(k, float)
    for it in range(iters):
        T = np.exp(1j * omega) * Dk(k)
        W = T * (C @ u)
        r = W - u
        J = np.zeros((12, 11))
        F = np.zeros(12)
        F[:4], F[4:8] = r.real, r.imag
        col = [1j * W, 1j * Z[0] * W, 1j * Z[1] * W]
        A = T[:, None] * C - I4
        for i in range(4):
            col.append(A[:, i])
        for i in range(4):
            col.append(1j * A[:, i])
        for j, c in enumerate(col):
            J[:4, j], J[4:8, j] = c.real, c.imag
        for a in (0, 1):
            F[8 + a] = np.vdot(u, Z[a] * u).real
            g = 2 * Z[a] * u
            J[8 + a, 3:7], J[8 + a, 7:11] = g.real, g.imag
        F[10] = np.vdot(u, u).real - 1
        J[10, 3:7], J[10, 7:11] = 2 * u.real, 2 * u.imag
        F[11] = np.vdot(u0, u).imag
        g = u0
        # Im(conj(u0) u) = Re u0 * Im u - Im u0 * Re u
        J[11, 3:7], J[11, 7:11] = -u0.imag, u0.real
        d, *_ = np.linalg.lstsq(J, -F, rcond=None)
        omega += d[0]
        k = k + d[1:3]
        u = u + d[3:7] + 1j * d[7:11]
        if np.linalg.norm(d) < tol:
            break
    s = np.linalg.svd(J, compute_uv=False)
    return omega, k, u, np.linalg.norm(F), s[-1]


def fold_coin(rng):
    a, b = abs(rng.standard_normal(2)) + 0.2
    r = np.hypot(a, b)
    ah, bh = a / r, b / r
    f = np.array([[1, -1, 0, 0], [0, 0, 1, -1], [bh, bh, -ah, -ah]]) / np.sqrt(2)
    u = np.array([a, a, b, b]) / np.linalg.norm([a, a, b, b])
    s = rng.choice([1, -1])
    p, q = rng.standard_normal(2)
    K = herm(rng, 3)
    im = rng.standard_normal()
    K[0, 0], K[1, 1] = s * p * p, s * q * q
    K[0, 1] = s * p * q + 1j * im
    K[1, 0] = np.conj(K[0, 1])
    Cpp = (K - 1j * np.eye(3)) @ np.linalg.inv(K + 1j * np.eye(3))
    C = np.outer(u, u) + np.einsum('ij,ia,jb->ab', Cpp, f, f)
    e = np.array([bh * q, -ah * p])
    e /= np.linalg.norm(e)
    q3 = -0.5 * e[0] * e[1] * im * np.imag(ah * e[0] * K[2, 0] + bh * e[1] * K[2, 1])
    Bu = (e @ Z) * u
    # w = (K+i)Bu/2 on u^perp
    c = f @ Bu
    w = f.T @ ((K + 1j * np.eye(3)) @ c) / 2
    return C, u, w, e, q3


def pair_coin(rng, cls):
    """T1=1, T2=D(kappa); returns C, u1, u2, kappa"""
    for _ in range(1000):
        k1, k2 = rng.uniform(0, 2 * np.pi, 2)
        a1, b1, a2, b2 = abs(rng.standard_normal(4)) + 0.2
        ph1, ph2, c1, c2 = rng.uniform(0, 2 * np.pi, 4)
        if cls == 'A':
            ph2 = ph1 + np.pi * rng.integers(0, 2)
            sg = np.cos(ph2 - ph1).round()
            # a1a2 s1 sin c1 + sg b1b2 s2 sin c2 = 0 -> a2/b2 determined
            rr = -sg * b1 * np.sin(k2 / 2) * np.sin(c2) / (a1 * np.sin(k1 / 2) * np.sin(c1))
            if rr <= 0.1 or rr > 10:
                continue
            a2 = rr * b2
        elif cls == 'B':
            c1, c2 = np.pi * rng.integers(0, 2, 2)
        elif cls == 'C0':
            k1 = 0.0
            c2 = np.pi * rng.integers(0, 2)
        elif cls == 'C0p':
            k2 = 0.0
            c1 = np.pi * rng.integers(0, 2)
        break
    aE, aW = ph1 + c1 + k1 / 2, ph1 - c1 - k1 / 2
    aN, aS = ph2 + c2 + k2 / 2, ph2 - c2 - k2 / 2
    u1 = np.array([a1, a1, b1, b1], complex)
    u2 = np.array([a2 * np.exp(1j * aE), a2 * np.exp(1j * aW), b2 * np.exp(1j * aN), b2 * np.exp(1j * aS)])
    u1 /= np.linalg.norm(u1)
    u2 /= np.linalg.norm(u2)
    kap = np.array([k1, k2])
    v2 = np.conj(Dk(kap)) * u2
    lhs = np.vdot(u1, u2)
    rhs = np.vdot(u1, v2)
    # unitary with C u1=u1, C u2=v2
    A = np.stack([u1, u2], 1)
    B = np.stack([u1, v2], 1)
    G = np.linalg.cholesky(A.conj().T @ A).conj().T
    Qa = A @ np.linalg.inv(G)
    Qb = B @ np.linalg.inv(G)
    Na = np.linalg.svd(Qa.conj().T)[2][2:].conj().T
    Nb = np.linalg.svd(Qb.conj().T)[2][2:].conj().T
    C = Qb @ Qa.conj().T + Nb @ haar(rng, 2) @ Na.conj().T
    return C, u1, u2, kap, abs(lhs - rhs)


def g1(E):
    """E 4x2 orthonormal; is det negative definite on span(Z1,Z2)?"""
    p = lambda m, n: abs(E[m, 0] * E[n, 1] - E[n, 0] * E[m, 1]) ** 2
    cross = p(0, 2) - p(0, 3) - p(1, 2) + p(1, 3)
    return 4 * p(0, 1) * p(2, 3) - cross ** 2


def balanced_in(E):
    """the two balanced rays of the 2-plane spanned by the orthonormal columns of E"""
    M1 = E.conj().T @ (Z[0][:, None] * E)
    M2 = E.conj().T @ (Z[1][:, None] * E)
    # Bloch vectors: M = t + n.sigma ; need n1.r=-t1, n2.r=-t2, |r|=1
    def bl(M):
        return np.trace(M).real / 2, np.array([M[0, 1].real, -M[0, 1].imag, (M[0, 0] - M[1, 1]).real / 2])
    t1, n1 = bl(M1)
    t2, n2 = bl(M2)
    N = np.stack([n1, n2])
    r0 = np.linalg.lstsq(N, -np.array([t1, t2]), rcond=None)[0]
    d = np.cross(n1, n2)
    d /= np.linalg.norm(d)
    h2 = 1 - r0 @ r0
    if h2 < 0:
        return None
    out = []
    for s in (1, -1):
        r = r0 + s * np.sqrt(h2) * d
        P = (np.eye(2) + r[0] * np.array([[0, 1], [1, 0]]) + r[1] * np.array([[0, -1j], [1j, 0]]) + r[2] * np.diag([1, -1])) / 2
        w, V = np.linalg.eigh(P)
        out.append(E @ V[:, 1])
    return out


def dirac_plane(rng):
    while True:
        A = rng.standard_normal((4, 2)) + 1j * rng.standard_normal((4, 2))
        E, _ = np.linalg.qr(A)
        if g1(E) > 0:
            return E


def complement(E):
    return np.linalg.svd(E.conj().T)[2][2:].conj().T


def dirac_coin(E, Kpp, F=None):
    """T=1; Kpp Hermitian operator on F given as 2x2 matrix in the basis F (columns)"""
    if F is None:
        F = complement(E)
    Cpp = (Kpp - 1j * np.eye(2)) @ np.linalg.inv(Kpp + 1j * np.eye(2))
    return E @ E.conj().T + F @ Cpp @ F.conj().T


def conormal_pair(u1, u2):
    return np.outer(u1, u1.conj()) / np.vdot(u1, u1).real - np.outer(u2, u2.conj()) / np.vdot(u2, u2).real


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    print('--- pairs: conormal by finite differences, (2.5), regularity')
    for cls in ('A', 'B', 'C0', 'C0p'):
        for t in range(3):
            C, u1, u2, kap, mism = pair_coin(rng, cls)
            A = herm(rng)
            h = 1e-5
            om = []
            for s in (h, -h):
                Cs = C @ expm(1j * s * A)
                o1 = refine(Cs, 0.0, [0, 0], u1)
                o2 = refine(Cs, 0.0, kap, u2)
                om.append(o1[0] - o2[0])
            num = (om[0] - om[1]) / (2 * h)
            ex = -np.trace(conormal_pair(u1, u2) @ A).real
            print(cls, 'unitary %.1e' % np.linalg.norm(C.conj().T @ C - I4), 'isom mismatch %.1e' % mism, 'd(om1-om2) num %.8f  -tr(nu A) %.8f' % (num, ex), 'smin %.2e %.2e' % (o1[4], o2[4]))
    print('--- Dirac: both balanced rays continue, conormal; same T on the hypersurface')
    for t in range(4):
        E = dirac_plane(rng)
        K = herm(rng, 2)
        C = dirac_coin(E, K)
        b1, b2 = balanced_in(E)
        A = herm(rng)
        h = 1e-5
        om = []
        for s in (h, -h):
            Cs = C @ expm(1j * s * A)
            o1 = refine(Cs, 0.0, [0, 0], b1)
            o2 = refine(Cs, 0.0, [0, 0], b2)
            om.append(o1[0] - o2[0])
        num = (om[0] - om[1]) / (2 * h)
        print('bal %.1e %.1e' % (max(abs(np.vdot(b1, Z[a] * b1)) for a in (0, 1)), max(abs(np.vdot(b2, Z[a] * b2)) for a in (0, 1))),
              'num %.8f ex %.8f' % (num, -np.trace(conormal_pair(b1, b2) @ A).real), 'dk at h: %.1e' % np.linalg.norm(o1[1] - o2[1]), 'smin %.2e' % o1[4])
    print('--- folds: two or no critical points near x')
    for t in range(5):
        C, u, w, e, q3 = fold_coin(rng)
        A = herm(rng)
        dg = -2 * np.vdot(w, A @ u).real  # |u|=1
        out = []
        for s in (1e-4, -1e-4):
            Cs = C @ expm(1j * s * A)
            cps = critical_points(Cs)
            near = [r for r in cps if np.linalg.norm(r['T'] - 1) < 0.3 and abs(np.vdot(r['u'], u)) > 0.95]
            pred = 2 if dg * s * q3 < 0 else 0
            out.append((len(near), pred, [r['type'] for r in near], ['%.2e' % r['det'] for r in near], (['%.2e' % (near[0]['omega'] - near[1]['omega'])] if len(near) == 2 else []), summary(cps)))
        print('q3 %.3f dg %.3f' % (q3, dg), out)
