# Floating-point tests of the identities and of the elementary inequalities in
# NOTE-GAP-ODD-DIMENSIONS.md.  A protection against misprints; no part of a proof.
import numpy as np
rng = np.random.default_rng(402)
nrm = np.linalg.norm

def J(v): return v / (v @ v)
def R(v): return np.eye(len(v)) - 2 * np.outer(v, v) / (v @ v)
def orth(d): 
    q, r = np.linalg.qr(rng.normal(size=(d, d)))
    return q * np.sign(np.diag(r))
def proj(B):
    q, _ = np.linalg.qr(B)
    return q @ q.T
def dist(A, B): return nrm(proj(A) - proj(B), 2)
def vv(x): return np.concatenate([x, [x @ x, 1.0]])
def Dx(x, U): return np.vstack([U, 2 * (x @ U)[None, :], np.zeros((1, U.shape[1]))])
def F(x, U): return np.hstack([vv(x)[:, None], Dx(x, U)])
def BB(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + b[d] * a[d + 1] - 2 * a[:d] @ b[:d]

class Mob:                      # x -> p + lam*O*J(x-q)
    def __init__(s, lam, O, p, q): s.lam, s.O, s.p, s.q = lam, O, p, q
    def __call__(s, x): return s.p + s.lam * s.O @ J(x - s.q)
    def inv(s): return Mob(s.lam, s.O.T, s.q, s.p)
    def __mul__(s, t):          # composition s(t(x))
        D = t.p - s.q
        n2 = D @ D
        O = s.O @ R(D) @ t.O
        lam = s.lam * t.lam / n2
        p = s(t.p)
        q = t.inv()(s.q)
        return Mob(lam, O, p, q)
    def lin(s):                 # the linear map g~ with g~ v(x) = |g'(x)|^{-1} v(gx)
        d = len(s.p)
        def T(a):
            M = np.eye(d + 2); M[:d, d + 1] = a; M[d, :d] = 2 * a; M[d, d + 1] = a @ a; return M
        I = np.eye(d + 2); I[d, d] = I[d + 1, d + 1] = 0; I[d, d + 1] = I[d + 1, d] = 1
        S = np.eye(d + 2); S[:d, :d] = s.O; S[d, d] = s.lam; S[d + 1, d + 1] = 1 / s.lam
        return T(s.p) @ S @ I @ T(-s.q)
    def dorth(s, x): return s.O @ R(x - s.q)      # orthogonal part of the derivative

def rmob(d, lam): return Mob(lam, orth(d), rng.normal(size=d), rng.normal(size=d))
def direc(L, x):                # dir(L,x) as a basis in R^d
    d = len(x)
    f = np.array([BB(vv(x), L[:, i]) for i in range(L.shape[1])])
    _, _, Vt = np.linalg.svd(f[None, :])
    K = L @ Vt[1:].T            # kernel of B(v(x),.) in L, contains v(x)
    K = K - np.outer(vv(x), K[d + 1])            # remove the last coordinate
    U, S, _ = np.linalg.svd(K[:d])
    return U[:, :L.shape[1] - 2]

worst = {}
def rec(name, val): worst[name] = max(worst.get(name, 0.0), float(val))

for p in (2, 3):
    d = 2 * p + 1
    for _ in range(300):
        x, y, y1 = rng.normal(size=(3, d))
        U = np.linalg.qr(rng.normal(size=(d, p)))[0]
        g, h = rmob(d, 0.3), rmob(d, 0.4)
        gh = g * h
        rec('composition', nrm(gh(x) - g(h(x))))
        rec('linear map', nrm(g.lin() @ vv(x) - vv(g(x)) * (nrm(x - g.q) ** 2 / g.lam)))
        # Lemma 3(a)
        L = np.hstack([F(y, U), vv(x)[:, None]])
        rec('Lemma 3(a) dir(L,y)', dist(direc(L, y), U))
        rec('Lemma 3(a) dir(L,x)', dist(direc(L, x), R(x - y) @ U))
        rec('Lemma 3(a) g~L', dist(direc(g.lin() @ L, g(x)), g.O @ R(x - g.q) @ direc(L, x)))
        # Lemma 1
        E0 = rng.normal(size=d); q = y1; z = E0 + U @ rng.normal(size=p); xx = q + J(z)
        S = np.hstack([F(q, U), (Dx(q, E0[:, None])[:, 0] + np.eye(d + 2)[d])[:, None]])
        rec('Lemma 1', nrm(vv(xx) - proj(S) @ vv(xx)) / nrm(vv(xx)))
        # (4.8), (4.9)
        z, z2 = J(x - y), J(y1 - y)
        e = (z - z2) / nrm(z - z2)
        rec('(4.8)', nrm(R(x - y1) @ R(x - y) - R(y1 - y) @ R(e)))
        rec('(4.9)', nrm((z @ z) * vv(x) - (z2 @ z2) * vv(y1) - (z @ z - z2 @ z2) * vv(y) - Dx(y, (z - z2)[:, None])[:, 0]))
        # (4.4)
        word = [rmob(d, 0.3) for _ in range(4)]
        Nh = np.linalg.qr(rng.normal(size=(d, p)))[0]
        def pre(i):
            m = word[0]
            for t in word[1:i]: m = m * t
            return m
        i = 2
        li, lj = pre(i), pre(i + 1)
        xi1 = word[3](x); ei = word[i]; xi = ei(xi1)
        Li = np.hstack([F(li.q, li.O.T @ Nh), vv(xi)[:, None]])
        Lj = np.hstack([F(lj.q, lj.O.T @ Nh), vv(xi1)[:, None]])
        rec('(4.4) e~L_{i+1}=L_i', dist(ei.lin() @ Lj, Li))
        L2 = np.hstack([vv(lj.q)[:, None], rng.normal(size=(d + 2, p + 1))])
        rec('(4.4) angles', abs(dist(direc(ei.lin() @ L2, li.q), li.O.T @ Nh) - dist(direc(L2, lj.q), lj.O.T @ Nh)))
        # X_h = |X_h| O_{ab} R_{q_b-p_a'}
        a, b, a2 = rmob(d, 0.3), rmob(d, 0.3), rmob(d, 0.3)
        X = a.O @ R(b.p - a.q) @ b.O @ R(b.q - a2.p)
        rec('X_h', nrm(X - (a * b).O @ R(b.q - a2.p)))
        # chain rule for the orthogonal parts
        w3 = word[0] * word[1] * word[2]
        rec('chain rule', nrm(w3.dorth(x) - word[0].dorth(word[1](word[2](x))) @ word[1].dorth(word[2](x)) @ word[2].dorth(x)))

    # Lemma 4
    for _ in range(20000):
        l = rng.integers(1, d)
        N = np.linalg.qr(rng.normal(size=(d, l)))[0]
        a = rng.choice([rng.uniform(0, 1), 10 ** rng.uniform(-5, 0), 1 - 10 ** rng.uniform(-9, 0)])
        PN = proj(N)
        u, v = rng.normal(size=(2, d)); e1 = PN @ u; e1 /= nrm(e1); e2 = v - PN @ v; e2 /= nrm(e2)
        e = a * e1 + np.sqrt(1 - a * a) * e2
        t = 10 ** rng.uniform(-9, -0.5)
        G = np.linalg.qr(R(e) @ N + t * rng.normal(size=(d, l)))[0]
        P2 = proj(G)
        eps = nrm(proj(R(e) @ N) - P2, 2); gg = nrm(PN - P2, 2)
        rec('Lemma 4(ii) (excess, <=0)', max(-1, min(nrm(PN @ e), nrm(e - PN @ e)) - gg - eps))
        A = (np.eye(d) - PN) @ P2; Bm = (np.eye(d) - P2) @ PN
        ua, sa, va = np.linalg.svd(A); ub, sb, vb = np.linalg.svd(Bm)
        u2, v2, u1, v1 = ua[:, 0], va[0], ub[:, 0], vb[0]
        best = 9
        for w in (v1 + v2, v1 - v2, u1 + u2, u1 - u2):
            if nrm(w) > 1e-13: best = min(best, nrm(e - (e @ w) * w / (w @ w)))
        if gg > 1e-7: rec('Lemma 4(i) dist/(2 eps/g) (<=1)', best / (2 * eps / gg))

    # Lemma 17
    for eps in (1e-1, 1e-2, 1e-3):
        for _ in range(200):
            k = 5
            V = [np.linalg.qr(rng.normal(size=(d, p)))[0] for _ in range(k + 1)]
            Xs, Xh = [], []
            for h in range(1, k + 1):
                Q = np.hstack([V[h - 1], np.linalg.svd(V[h - 1])[0][:, p:]])
                P = np.hstack([V[h], np.linalg.svd(V[h])[0][:, p:]])
                blk = np.zeros((d, d)); blk[:p, :p] = orth(p); blk[p:, p:] = orth(d - p)
                S = rng.normal(size=(d, d)); S = S - S.T; S *= 0.5 * eps / nrm(S, 2)
                O = np.linalg.solve(np.eye(d) - S, np.eye(d) + S) @ Q @ blk @ P.T
                c = rng.uniform(0.5, 2)
                Xs.append(c * O)
                assert dist(O @ V[h], V[h - 1]) <= 1.01 * eps
                T = V[h - 1].T @ O @ V[h]
                uu, ss, vt = np.linalg.svd(T)
                Xh.append(c * uu @ vt)
            full, red = np.eye(d), np.eye(p)
            for A, B in zip(Xs, Xh): full, red = full @ A, red @ B
            n = nrm(full, 2)
            P0, Pk = proj(V[0]), proj(V[k])
            rec('Lemma 17 main/eps^2', nrm(V[0].T @ full @ V[k] - red, 2) / n / eps ** 2)
            rec('Lemma 17 off-diagonal/eps', max(nrm((np.eye(d) - P0) @ full @ Pk, 2), nrm(P0 @ full @ (np.eye(d) - Pk), 2)) / n / eps)

    # (4.10)
    for _ in range(5000):
        A = np.linalg.qr(rng.normal(size=(d + 2, p + 2)))[0]
        t = 10 ** rng.uniform(-4, 0)
        B = np.linalg.qr(np.hstack([A + t * rng.normal(size=A.shape), rng.normal(size=(d + 2, 1))]))[0]
        PA, PB = proj(A), proj(B)
        u, s, vt = np.linalg.svd((np.eye(d + 2) - PB) @ PA)
        f, s0 = vt[0], s[0]
        om = A @ rng.normal(size=p + 2) + t * rng.normal(size=d + 2)
        PS = PA - np.outer(f, f)
        lhs = nrm(om - PS @ om); rhs = 2 / s0 * (nrm(om - PA @ om) + nrm(om - PB @ om))
        rec('(4.10) lhs/rhs (<=1)', lhs / rhs)

for k, v in worst.items(): print(f'{k:36s} {v:.3e}')
