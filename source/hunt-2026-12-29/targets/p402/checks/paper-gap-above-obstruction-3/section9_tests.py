"""Tests for Section 9 (Lemmas 9.1-9.4, (9.1), (9.3)-(9.6)).  They are tests, not proofs.

Elements of g = L^2 V are antisymmetric matrices T (a^b = a b^T - b a^T); T acts on V as T G, G = Gram matrix of the form.
bracket [T1,T2] = T1 G T2 - T2 G T1,   kappa(T1,T2) = -tr(T1 G T2 G)/2.
"""
from fractions import Fraction as Fr
import itertools
import random
import numpy as np

random.seed(1)
rng = np.random.default_rng(1)


def gram(d, one=1.0):
    exact = isinstance(one, Fr)
    G = np.zeros((d + 2, d + 2), dtype=object if exact else float)
    if exact:
        G[:] = Fr(0)
    for i in range(d):
        G[i, i] = -2 * one
    G[d, d + 1] = G[d + 1, d] = one
    return G


def vv(x, one=1.0):
    return np.array(list(x) + [sum(t * t for t in x), one], dtype=object if isinstance(one, Fr) else float)


def Dx(x, k):
    return np.array(list(k) + [2 * sum(a * b for a, b in zip(x, k)), 0 * k[0]], dtype=object if isinstance(k[0], Fr) else float)


def wedge(a, b):
    return np.outer(a, b) - np.outer(b, a)


def br(S, T, G):
    return S.dot(G).dot(T) - T.dot(G).dot(S)


def kappa(S, T, G):
    return -np.trace(S.dot(G).dot(T).dot(G)) / 2


# ---------------------------------------------------------------- exact: (9.3)-(9.5), action, invariance
def exact_identities(d, trials):
    G = gram(d, Fr(1))
    B = lambda a, b: a.dot(G).dot(b)
    names = ["c',e' in N", "9.3a", "9.3b", "9.4", "9.5", "positive", "a^c = c2 X + a^c'", "action", "bracket", "kappa"]
    good = dict.fromkeys(names, True)

    def rec(name, val):
        good[name] = good[name] and bool(val)
    for _ in range(trials):
        pts = []
        while len(pts) < 4:
            x = tuple(Fr(random.randint(-9, 9), random.randint(1, 5)) for _ in range(d))
            if x not in pts:
                pts.append(x)
        a, b, c, e = [vv(x, Fr(1)) for x in pts]
        assert all(isinstance(t, Fr) for t in list(a) + list(G.dot(a)))
        tau = B(a, b)
        X, Y = wedge(a, b), wedge(c, e)
        c1, c2 = B(c, b) / tau, B(c, a) / tau
        e1, e2 = B(e, b) / tau, B(e, a) / tau
        cp, ep = c - c1 * a - c2 * b, e - e1 * a - e2 * b
        w1 = c1 * ep - e1 * cp
        ip = lambda s, t: -B(s, t)
        rec(names[0], B(cp, a) == 0 and B(cp, b) == 0 and B(ep, a) == 0 and B(ep, b) == 0)
        adXY = br(X, Y, G)
        adX2Y = br(X, adXY, G)
        rec("9.3a", np.all(2 * tau ** 2 * wedge(a, w1) == adX2Y + tau * adXY))
        rec("9.3b", np.all(wedge(cp, ep) == Y - adX2Y / tau ** 2 - (c1 * e2 - c2 * e1) * X))
        lhs = ip(w1, w1) * wedge(a, cp)
        rhs = ip(cp, w1) * wedge(a, w1) - c1 * br(wedge(cp, ep), wedge(a, w1), G)
        rec("9.4", np.all(lhs == rhs))
        rec("9.5", ip(w1, w1) == 2 * c1 * e1 * B(c, e) == 2 * B(c, b) * B(e, b) * B(c, e) / tau ** 2)
        rec("positive", ip(w1, w1) > 0)
        rec("a^c = c2 X + a^c'", np.all(wedge(a, c) == c2 * X + wedge(a, cp)))
        w = vv(tuple(Fr(random.randint(-5, 5)) for _ in range(d)), Fr(1))
        rec("action", np.all(X.dot(G).dot(w) == B(b, w) * a - B(a, w) * b))
        rec("bracket", np.all(br(X, Y, G) == wedge(X.dot(G).dot(c), e) + wedge(c, X.dot(G).dot(e))))
        rec("kappa", kappa(X, Y, G) == B(a, c) * B(b, e) - B(a, e) * B(b, c))
    return all(good.values()), [k for k in names if not good[k]]


# ---------------------------------------------------------------- floating point helpers
def orth(A, tol=1e-9):
    U, s, _ = np.linalg.svd(A, full_matrices=False)
    return U[:, s > tol * max(1, s[0])]


def null(A, tol=1e-9):
    U, s, Vt = np.linalg.svd(A)
    r = int(np.sum(s > tol * max(1, s[0] if len(s) else 1)))
    return Vt[r:].T


def nB(Q, G):
    return np.linalg.eigvalsh(Q.T @ G @ Q)[-1]


def test_negdef(d, trials):
    """min of -B(w,w)/(n(B)^2 |w|^2) over random and nearly degenerate Lorentzian subspaces"""
    G = gram(d)
    best = np.inf
    for _ in range(trials):
        k = rng.integers(1, d + 2)
        A = rng.normal(size=(d + 2, k))
        t = 10.0 ** rng.uniform(-4, 0)
        x = rng.normal(size=d) * rng.uniform(0, 2)
        # force B to contain a vector close to the cone
        A[:, 0] = vv(x) + t * rng.normal(size=d + 2)
        Q = orth(A)
        n = nB(Q, G)
        if n <= 1e-12:
            continue
        P = null(Q.T @ G)
        if P.shape[1] == 0:
            continue
        lam = np.linalg.eigvalsh(-(P.T @ G @ P))[0]
        best = min(best, lam / n ** 2)
    return best


def min_ratio_linear(d, trials):
    """is n(B) alone enough?  min of -B(w,w)/(n(B)|w|^2)"""
    G = gram(d)
    best = np.inf
    for _ in range(trials):
        k = rng.integers(1, d + 2)
        A = rng.normal(size=(d + 2, k))
        t = 10.0 ** rng.uniform(-4, 0)
        A[:, 0] = vv(rng.normal(size=d)) + t * rng.normal(size=d + 2)
        Q = orth(A)
        n = nB(Q, G)
        if n <= 1e-12:
            continue
        P = null(Q.T @ G)
        if P.shape[1] == 0:
            continue
        best = min(best, np.linalg.eigvalsh(-(P.T @ G @ P))[0] / n)
    return best


def vec(T):
    iu = np.triu_indices(T.shape[0], 1)
    return T[iu]


def span_wedge(A, B):
    return np.array([vec(wedge(A[:, i], B[:, j])) for i in range(A.shape[1]) for j in range(B.shape[1])]).T


def unvec(v, n):
    T = np.zeros((n, n))
    T[np.triu_indices(n, 1)] = v
    return T - T.T


def Lx(x, T, G):
    d = len(x)
    return np.array([kappa(T, wedge(vv(x), Dx(x, np.eye(d)[i])), G) for i in range(d)])


def rank(A, tol=1e-8):
    if A.size == 0:
        return 0
    s = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(s > tol * max(1.0, s[0])))


def test_types(d, trials):
    """9.1(d): dim L_x(V) = a p + dim E;  9.1(b): dim of {w: v(y)^w in V}/v(y) <= dim E for a = 0;  9.1(c)."""
    G = gram(d)
    n = d + 2
    ok = True
    for _ in range(trials):
        p = int(rng.integers(2, d + 1))
        pts = rng.normal(size=(p + 2, d))
        QB = orth(np.array([vv(q) for q in pts]).T)
        x = pts[0]
        Bp = null(QB.T @ G)
        m = Bp.shape[1]
        e = int(rng.integers(0, m + 1))
        E = Bp @ rng.normal(size=(m, e)) if e else np.zeros((n, 0))
        a = int(rng.integers(0, 2))
        gens = []
        if a:
            gens.append(span_wedge(QB, QB))
        if e:
            gens.append(span_wedge(QB, E))
        if m >= 2:
            L2 = orth(span_wedge(Bp, Bp))
            j = int(rng.integers(0, L2.shape[1] + 1))
            if j:
                gens.append(L2 @ rng.normal(size=(L2.shape[1], j)))
        if not gens:
            continue
        V = orth(np.hstack(gens))
        LV = np.array([Lx(x, unvec(V[:, i], n), G) for i in range(V.shape[1])])
        ok &= (rank(LV) == a * p + e)
        # invariance: [L^2 B, V] in V
        for X in span_wedge(QB, QB).T[:6]:
            for i in range(V.shape[1]):
                z = vec(br(unvec(X, n), unvec(V[:, i], n), G))
                ok &= np.linalg.norm(z - V @ (V.T @ z)) < 1e-8
        # (b), (c): the largest W for a point y in general position and for y on the sphere
        for y, on in ((rng.normal(size=d), False), (x, True)):
            vy = vv(y)
            M = np.array([vec(wedge(vy, np.eye(n)[i])) for i in range(n)]).T
            R = M - V @ (V.T @ M)
            dimv = n - rank(R) - 1            # dim of v(y)^W, W maximal
            if a == 0:
                ok &= dimv <= e
                if on:
                    ok &= dimv == e
            if a == 1 and e == 0 and on:
                ok &= dimv == p + 1
            if a == 1 and e == 0 and not on and p < d:
                ok &= dimv == 0
    return ok


def algebra_dim(gens, G, n):
    B = orth(np.array([vec(T) for T in gens]).T)
    while True:
        r = B.shape[1]
        new = [B[:, i] for i in range(r)]
        for i in range(r):
            for j in range(i):
                new.append(vec(br(unvec(B[:, i], n), unvec(B[:, j], n), G)))
        B2 = orth(np.array(new).T, 1e-8)
        if B2.shape[1] == r:
            return r
        B = B2


def test_generated(d, trials):
    """9.3: L^2 B and L^2 B1 generate L^2(B+B1); 9.2: v(a)^v(b), v(c)^v(e) generate L^2 span."""
    G = gram(d)
    n = d + 2
    ok = True
    dims = set()
    for _ in range(trials):
        q = int(rng.integers(4, n + 1))
        q1 = int(rng.integers(4, n + 1))
        k = int(rng.integers(0, min(q, q1)))             # common points
        common = rng.normal(size=(k, d))
        P = np.vstack([common, rng.normal(size=(q - k, d))])
        P1 = np.vstack([common, rng.normal(size=(q1 - k, d))])
        A = np.array([vv(x) for x in P]).T
        A1 = np.array([vv(x) for x in P1]).T
        if rank(A) < 4 or rank(A1) < 4:
            continue
        QA, QA1 = orth(A), orth(A1)
        gens = [unvec(t, n) for t in span_wedge(QA, QA).T] + [unvec(t, n) for t in span_wedge(QA1, QA1).T]
        l = rank(np.hstack([QA, QA1]))
        dims.add((QA.shape[1], QA1.shape[1], l))
        ok &= (algebra_dim(gens, G, n) == l * (l - 1) // 2)
        a, b, c, e = [vv(x) for x in rng.normal(size=(4, d))]
        l4 = rank(np.array([a, b, c, e]).T)
        ok &= (algebra_dim([wedge(a, b), wedge(c, e)], G, n) == l4 * (l4 - 1) // 2)
        # four points on one circle: l = 3
        th = np.sort(rng.uniform(0, 2 * np.pi, 4))
        if d >= 2:
            c4 = [vv(np.concatenate([[np.cos(t), np.sin(t)], np.zeros(d - 2)])) for t in th]
            ok &= rank(np.array(c4).T) == 3 and algebra_dim([wedge(c4[0], c4[2]), wedge(c4[1], c4[3])], G, n) == 3
            ok &= algebra_dim([wedge(c4[0], c4[1]), wedge(c4[2], c4[3])], G, n) == 3
    return ok, sorted(dims)


def test_rank(d, trials):
    """(9.6), with intersections that make the rank as small as possible"""
    G = gram(d)
    n = d + 2
    ok, equal = True, 0
    for _ in range(trials):
        s = int(rng.integers(1, n + 1))
        S = orth(rng.normal(size=(n, s)))
        if min(abs(np.linalg.eigvalsh(S.T @ G @ S))) < 1e-3:
            continue
        f1 = int(rng.integers(1, s + 1))
        f = int(rng.integers(1, s + 1))
        F1 = S @ rng.normal(size=(s, f1))
        comp = S @ null(F1.T @ G @ S)                     # orthogonal complement of F1 in S
        ok &= comp.shape[1] == s - f1
        k = min(f, comp.shape[1])
        F = np.hstack([comp @ rng.normal(size=(comp.shape[1], k)) if k else np.zeros((n, 0)), S @ rng.normal(size=(s, f - k))])
        r = rank(F.T @ G @ F1)
        ok &= r >= rank(F) + f1 - s
        equal += (r == rank(F) + f1 - s)
    return ok, equal


if __name__ == "__main__":
    for d in (1, 2, 3, 5):
        print(f"d={d}: identities (9.3)-(9.5), exact rational arithmetic, 200 configurations:", exact_identities(d, 200))
    for d in (2, 3, 5):
        print(f"d={d}: (9.1) min of -B(w,w)/(n(B)^2|w|^2) = {test_negdef(d, 20000):.4f};   with n(B)^1 instead: {min_ratio_linear(d, 20000):.2e}")
    for d in (2, 3, 5):
        print(f"d={d}: 9.1 (b),(c),(d) and invariance of (9.2):", test_types(d, 60))
    for d in (2, 3, 5):
        print(f"d={d}: 9.2/9.3 generated algebras (dim B, dim B1, dim(B+B1)):", test_generated(d, 25))
    for d in (2, 3, 5):
        print(f"d={d}: (9.6), and number of cases with equality:", test_rank(d, 2000))
