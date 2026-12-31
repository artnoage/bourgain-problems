"""Tests for Proposition 12.1 (they are tests, not proofs).

(1) (12.3): fixed points, multiplier of g = h h'^{-1} for random Moebius maps h, h' with lambda = r^s, high precision.
(2) (12.5): distance of Pi(rho) om from X, compared with 2 rho R0^2 eps1, R0 computed on the circle.
(3) (12.2): the final inequality for a model set H: X = Ad(hbar) X' up to eps for all hbar in H.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 160
rng = np.random.default_rng(7)


def G_(d):
    G = mp.zeros(d + 2)
    for i in range(d):
        G[i, i] = -2
    G[d, d + 1] = G[d + 1, d] = 1
    return G


def vv(x):
    return mp.matrix(list(x) + [sum(t * t for t in x), 1])


def D(x, k):
    return mp.matrix(list(k) + [2 * sum(a * b for a, b in zip(x, k)), 0])


def form(G, a, b):
    return (a.T * G * b)[0]


def rand_orth(d):
    Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
    M = mp.matrix(Q.tolist())
    # re-orthogonalise in high precision
    q, r = mp.qr(M)
    return q


def lift(p, q, lam, O, G):
    """formula (liftformula), column by column"""
    d = len(p)
    M = mp.zeros(d + 2)
    vo = mp.zeros(d + 2, 1)
    vo[d] = 1
    vp, vq = vv(p), vv(q)
    for j in range(d + 2):
        w = mp.zeros(d + 2, 1)
        w[j] = 1
        wp = mp.matrix([w[i] - w[d + 1] * q[i] for i in range(d)])
        col = form(G, w, vq) / lam * vp + D(p, list(O * wp)) + lam * w[d + 1] * vo
        for i in range(d + 2):
            M[i, j] = col[i]
    return M


def inv_lift(p, q, lam, O, G):
    return lift(q, p, lam, O.T, G)


def pt(d, scale=1.0):
    return [mp.mpf(float(t)) for t in rng.normal(size=d) * scale]


def dist(a, b):
    return mp.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def wedge_index(n):
    return [(i, j) for i in range(n) for j in range(i + 1, n)]


def wedge(a, b, idx):
    return mp.matrix([a[i] * b[j] - a[j] * b[i] for i, j in idx])


def wedge2(M, idx):
    """matrix of L^2 M"""
    N = len(idx)
    A = mp.zeros(N)
    for c, (k, l) in enumerate(idx):
        for r, (i, j) in enumerate(idx):
            A[r, c] = M[i, k] * M[j, l] - M[i, l] * M[j, k]
    return A


def ad(X, G, idx, n):
    """matrix of ad X on L^2 V; X = vector of coordinates"""
    T = mp.zeros(n)
    for c, (i, j) in enumerate(idx):
        T[i, j] += X[c]
        T[j, i] -= X[c]
    S = T * G                                # action of X on V
    N = len(idx)
    A = mp.zeros(N)
    for c, (k, l) in enumerate(idx):
        for i in range(n):                   # [X, e_k ^ e_l] = X e_k ^ e_l + e_k ^ X e_l
            for (a, b, v) in ((i, l, S[i, k]), (k, i, S[i, l])):
                if a == b or v == 0:
                    continue
                if a < b:
                    A[idx.index((a, b)), c] += v
                else:
                    A[idx.index((b, a)), c] -= v
    return A


def onb(cols):
    """orthonormal basis (list) by twice repeated Gram-Schmidt"""
    out = []
    for c in cols:
        c = c.copy()
        for _ in range(3):
            for o in out:
                c = c - (o.T * c)[0] * o
        nrm = mp.norm(c)
        if nrm > mp.mpf(10) ** (-60):
            out.append(c / nrm)
    return out


def dist_to(v, basis):
    v = v.copy()
    for _ in range(2):
        for o in basis:
            v = v - (o.T * v)[0] * o
    return mp.norm(v)


def maxdist(A, X):
    """upper bound (up to sqrt(dim)) of max dist(A om, X), om in X unit: Hilbert-Schmidt norm"""
    return mp.sqrt(sum(dist_to(A * x, X) ** 2 for x in X))


# ------------------------------------------------------------------------- (1)
def test1(d, trials, lam):
    G = G_(d)
    worst_P = worst_Q = worst_tlow = worst_thigh = mp.mpf(0)
    for _ in range(trials):
        th = mp.mpf(10) ** (-float(rng.uniform(0, 2)))
        p, q = pt(d), pt(d)
        dirp, dirq = pt(d), pt(d)
        pp = [a + th * b / dist(dirp, [0] * d) for a, b in zip(p, dirp)]          # |p - p'| = th
        qq = [a + th * b / dist(dirq, [0] * d) for a, b in zip(q, dirq)]          # |q - q'| = th
        O, OO = rand_orth(d), rand_orth(d)
        l1, l2 = lam * mp.mpf(float(rng.uniform(.5, 2))), lam * mp.mpf(float(rng.uniform(.5, 2)))
        g = lift(p, q, l1, O, G) * inv_lift(pp, qq, l2, OO, G)
        gi = lift(pp, qq, l2, OO, G) * inv_lift(p, q, l1, O, G)
        assert mp.norm(g * gi - mp.eye(d + 2)) < mp.mpf(10) ** (-40)
        # dominant eigenvectors by power iteration
        def dom(M):
            w = mp.matrix([mp.mpf(float(t)) for t in rng.normal(size=d + 2)])
            for _ in range(60):
                w = M * w
                w = w / w[d + 1]
            z = (M * w)[d + 1]
            return [w[i] for i in range(d)], z, w
        P, z, w = dom(g)
        Q, z2, w2 = dom(gi)
        assert abs(form(G, w, w)) < mp.mpf(10) ** (-30) and abs(z / z2 - 1) < mp.mpf(10) ** (-30)
        assert mp.norm(g * vv(Q) - vv(Q) / z) < mp.mpf(10) ** (-25)
        t = 1 / z
        worst_P = max(worst_P, dist(P, p) / (lam * th ** -6))
        worst_Q = max(worst_Q, dist(Q, pp) / (lam * th ** -6))
        worst_tlow = max(worst_tlow, lam ** 2 / t)
        worst_thigh = max(worst_thigh, t / (lam ** 2 * th ** -4))
    return [mp.nstr(x, 4) for x in (worst_P, worst_Q, worst_tlow, worst_thigh)]


# ------------------------------------------------------------------------- (2)
def loxodromic(P, Q, t, G, d):
    """matrix with P -> t^-1 P, Q -> t Q and a rotation of N"""
    N = []
    cand = [mp.matrix([mp.mpf(float(s)) for s in rng.normal(size=d + 2)]) for _ in range(d)]
    a, b = vv(P), vv(Q)
    tau = form(G, a, b)
    for c in cand:
        c = c - form(G, c, b) / tau * a - form(G, c, a) / tau * b
        for o in N:
            c = c + form(G, c, o) * o
        c = c / mp.sqrt(-form(G, c, c))
        N.append(c)
    R = rand_orth(d)
    NM = mp.zeros(d + 2, d)
    for j in range(d):
        for i in range(d + 2):
            NM[i, j] = N[j][i]
    NR = NM * R
    S = mp.zeros(d + 2)
    Sg = mp.zeros(d + 2)
    for i in range(d + 2):
        S[i, 0], S[i, 1], Sg[i, 0], Sg[i, 1] = a[i], b[i], a[i] / t, b[i] * t
        for j in range(d):
            S[i, 2 + j], Sg[i, 2 + j] = NM[i, j], NR[i, j]
    return Sg * mp.inverse(S), N


def test2(d, trials):
    G = G_(d)
    n = d + 2
    idx = wedge_index(n)
    worst = mp.mpf(0)
    for _ in range(trials):
        P, Q = pt(d), pt(d)
        t = mp.mpf(10) ** (-float(rng.uniform(1, 3)))
        g, N = loxodromic(P, Q, t, G, d)
        A = wedge2(g, idx)
        a, b = vv(P), vv(Q)
        # an invariant subspace: a random choice of full isotypic pieces
        pieces = []
        ch = [int(x) for x in rng.integers(0, 2, size=4)]
        if sum(ch) == 0:
            ch[int(rng.integers(0, 4))] = 1
        if ch[0]:
            pieces += [wedge(a, w, idx) for w in N]
        if ch[1]:
            pieces += [wedge(b, w, idx) for w in N]
        if ch[2]:
            pieces += [wedge(a, b, idx)]
        if ch[3] and d > 1:
            pieces += [wedge(N[i], N[j], idx) for i in range(d) for j in range(i)]
        if len(pieces) == len(idx):
            continue
        eta = mp.mpf(10) ** (-float(rng.uniform(6, 20)))
        X = onb([v + eta * mp.matrix([mp.mpf(float(s)) for s in rng.normal(size=len(idx))]) for v in onb(pieces)])
        eps1 = maxdist(A, X)
        # projections
        ainv = ad(wedge(a, b, idx), G, idx, n) / form(G, a, b)              # +1 on P^N, -1 on Q^N, 0 else
        PP, PQ = (ainv * ainv + ainv) / 2, (ainv * ainv - ainv) / 2
        for rho, Pi in ((mp.sqrt(t), PQ), (1 / mp.sqrt(t), mp.eye(len(idx)) - PP)):
            R0 = 0
            for j in range(12):
                z = rho * mp.expjpi(mp.mpf(j) / 6)
                Rz = np.array((mp.inverse(z * mp.eye(len(idx)) - A)).tolist(), dtype=complex)
                R0 = max(R0, np.linalg.norm(Rz, 2))
            if eps1 * R0 > 0.5:
                continue
            worst = max(worst, maxdist(Pi, X) / (2 * rho * R0 ** 2 * eps1))
    return mp.nstr(worst, 4)


# ------------------------------------------------------------------------- (3)
def expm_so(B0, G, size):
    """a random element exp(Z), Z in L^2 B0, |Z| about size"""
    n = G.rows
    T = mp.zeros(n)
    for i in range(len(B0)):
        for j in range(i):
            x = mp.mpf(float(rng.normal())) * size
            T += x * (B0[i] * B0[j].T - B0[j] * B0[i].T)
    return mp.expm(T * G, method='taylor')


def data(M, G, d):
    """(p, q, lambda) of the Moebius map with the lift M"""
    vo = mp.zeros(d + 2, 1)
    vo[d] = 1
    w = M * vo                                   # = lambda^-1 v(p)
    wi = mp.inverse(M) * vo
    lam = 1 / w[d + 1]
    return [w[i] / w[d + 1] for i in range(d)], [wi[i] / wi[d + 1] for i in range(d)], lam


def test3(d, p, lam, eps, trials):
    """H = maps with lambda ~ lam which preserve a fixed round p-sphere (image of R^p under a fixed Moebius map c0), with separated poles;
    X a B0-invariant space, X' = X; both perturbed so that X = Ad(hbar) X' up to about eps for the hbar that are used."""
    G = G_(d)
    n = d + 2
    idx = wedge_index(n)
    out = []
    for _ in range(trials):
        c0 = lift(pt(d), [mp.mpf(3)] * d, mp.mpf(4), rand_orth(d), G)          # fixed, moderate
        c0i = mp.inverse(c0)
        zero = [mp.mpf(0)] * (d - p)
        B0 = [c0 * vv(pt(p) + zero) for _ in range(p + 2)]
        comp = [c0 * D([mp.mpf(0)] * d, [mp.mpf(1 if i == j else 0) for i in range(d)]) for j in range(p, d)]
        assert max(abs(form(G, x, y)) for x in B0 for y in comp) < mp.mpf(10) ** -50
        e = int(rng.integers(0, len(comp) + 1))
        a = int(rng.integers(0, 2)) if e else 1
        gens = [wedge(b, c, idx) for b in B0 for c in comp[:e]]
        if a:
            gens += [wedge(B0[i], B0[j], idx) for i in range(p + 2) for j in range(i)]
        X = onb(gens)
        if len(X) == len(idx):
            continue
        noise = lambda s: mp.matrix([mp.mpf(float(t)) for t in rng.normal(size=len(idx))]) * s

        def member():
            O1 = rand_orth(p) if p > 1 else mp.matrix([[1 if rng.integers(0, 2) else -1]])
            O = mp.eye(d)
            for i in range(p):
                for j in range(p):
                    O[i, j] = O1[i, j]
            return c0 * lift(pt(p) + zero, pt(p) + zero, lam * mp.mpf(float(rng.uniform(.5, 2))), O, G) * c0i
        hs = [member() for _ in range(2 * (p + 2))]
        Xp = onb([x + noise(eps * lam ** 2) for x in X])
        Xn = onb([x + noise(eps) for x in X])
        true_eps = max(max(dist_to(v, Xn) for v in onb([wedge2(hb, idx) * x for x in Xp])) for hb in hs)
        Ps, th = [], mp.mpf(10)
        for k in range(p + 2):
            g = hs[k] * mp.inverse(hs[p + 2 + k])
            w = mp.matrix([mp.mpf(float(t)) for t in rng.normal(size=n)])
            for _ in range(80):
                w = g * w
                w = w / w[d + 1]
            Ps.append([w[i] for i in range(d)])
        allp = [data(hb, G, d) for hb in hs]
        for i in range(len(allp)):
            for j in range(i):
                th = min(th, dist(allp[i][0], allp[j][0]))
        for k in range(p + 2):
            th = min(th, dist(allp[k][1], allp[p + 2 + k][1]))
        Bv = onb([vv(P) for P in Ps])
        dB = max(dist_to(b, onb(B0)) for b in Bv)
        iota = max(maxdist(ad(wedge(Bv[i], Bv[j], idx), G, idx, n), Xn) for i in range(p + 2) for j in range(i))
        out.append((mp.nstr(th, 2), (len(X), a, e), mp.nstr(dB, 2), mp.nstr(true_eps, 2), mp.nstr(iota, 2), mp.nstr(iota / true_eps, 3), mp.nstr(lam ** -7, 2)))
    return out


if __name__ == "__main__":
    for d in (2, 3, 5):
        for lam in (mp.mpf(10) ** -14, mp.mpf(10) ** -18):
            print(f"(1) d={d}, lambda={mp.nstr(lam, 2)}: max of |P-p_h|/(lam th^-6), |Q-p_h'|/(lam th^-6), lam^2/t, t/(lam^2 th^-4):", test1(d, 25, lam))
    for d, tr in ((2, 40), (3, 20)):
        print(f"(2) d={d}: max of dist(Pi om, X)/(2 rho R0^2 eps1) =", test2(d, tr))
    for d, p in ((2, 1), (3, 1), (3, 2), (4, 2)):
        for lam in (mp.mpf(10) ** -4, mp.mpf(10) ** -8):
            for row in test3(d, p, lam, mp.mpf(10) ** -70, 3):
                print(f"(3) d={d}, p={p}: theta, (dim X,a,e), dist(B,B0), eps, iota(B,X), iota/eps, r^-7s :", row)
