"""Floating-point test of the exact identities used in NOTE-GAP-DIMENSION-THREE (no part of the proofs)."""
import numpy as np
rng = np.random.default_rng(12345)
I3 = np.eye(3)


def J(v): return v / (v @ v)
def R(v): return I3 - 2 * np.outer(v, v) / (v @ v)
def orth():
    q, r = np.linalg.qr(rng.normal(size=(3, 3)))
    return q * np.sign(np.diag(r))


class Mob:
    """x -> p + lam O J(x-q)"""
    def __init__(s, p, lam, O, q): s.p, s.lam, s.O, s.q = p, lam, O, q
    def __call__(s, x): return s.p + s.lam * s.O @ J(x - s.q)
    def d(s, x): v = x - s.q; return s.lam / (v @ v) * s.O @ R(v)
    def inv(s): return Mob(s.q, s.lam, s.O.T, s.p)
    def __mul__(g1, g2):  # (1.5)
        e = g2.p - g1.q
        return Mob(g1(g2.p), g1.lam * g2.lam / (e @ e), g1.O @ R(e) @ g2.O, g2.inv()(g1.q))
    def tilde(s):
        """the linear map of (1.6) on R^5"""
        def tr(b):
            A = np.eye(5); A[:3, 4] = b; A[3, :3] = 2 * b; A[3, 4] = b @ b; return A
        def sim(l, O):
            A = np.zeros((5, 5)); A[:3, :3] = O; A[3, 3] = l; A[4, 4] = 1 / l; return A
        inv = np.eye(5)[[0, 1, 2, 4, 3]]
        return tr(s.p) @ sim(s.lam, s.O) @ inv @ tr(-s.q)


def V(x): return np.array([*x, x @ x, 1.0])
def D(x, h): return np.array([*h, 2 * x @ h, 0.0])
def B(a, b): return a[3] * b[4] + a[4] * b[3] - 2 * a[:3] @ b[:3]
def orthspan(vs): return np.linalg.svd(np.array(vs).T, full_matrices=False)[0]
def dist(A, C):
    a, c = orthspan(A), orthspan(C); return np.linalg.norm(a @ a.T - c @ c.T, 2)
def pm(e, f): return min(np.linalg.norm(e - f), np.linalg.norm(e + f))
def direction(L, x):
    """dir(L,x) for L=list of spanning vectors containing V(x)"""
    b = orthspan(L); k = np.array([B(V(x), b[:, i]) for i in range(3)])
    n = np.linalg.svd(k[None, :])[2][1:]          # kernel of the functional
    K = (b @ n.T).T
    M = np.array([K[0], K[1]])
    # combination with last coordinate zero after subtracting V(x)
    c = np.array([-M[1, 4], M[0, 4]]); w = c @ M
    if np.linalg.norm(w[:3]) < 1e-9: raise ValueError
    return w[:3] / np.linalg.norm(w[:3])


def rnd(lam): return Mob(rng.normal(size=3), lam, orth(), rng.normal(size=3))


err = {}
def rec(k, v): err[k] = max(err.get(k, 0.0), float(v))


for trial in range(300):
    g1, g2 = rnd(0.3 * rng.random() + .05), rnd(0.3 * rng.random() + .05)
    x, y, w = rng.normal(size=(3, 3))
    g = g1 * g2
    rec('(1.5) product', np.linalg.norm(g(x) - g1(g2(x))))
    e = g2.p - g1.q
    rec('(1.5) p', abs(np.linalg.norm(g.p - g1.p) - g1.lam / np.linalg.norm(e)))
    rec('(1.5) q', abs(np.linalg.norm(g.q - g2.q) - g2.lam / np.linalg.norm(e)))
    t = g1.tilde(); s = np.linalg.det(g1.d(x)); s = abs(s) ** (1 / 3)
    rec('(1.6) tilde', np.linalg.norm(t @ V(x) - V(g1(x)) / s) / np.linalg.norm(V(g1(x)) / s))
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    rec('(1.6)(i)', dist([t @ V(x), t @ D(x, u)], [V(g1(x)), D(g1(x), g1.O @ R(x - g1.q) @ u)]))
    big = orthspan([V(x), D(x, u), V(y)]); z = D(y, R(y - x) @ u)
    rec('(1.6)(ii)', np.linalg.norm(z - big @ (big.T @ z)))
    z = rng.normal(size=3)
    rec('(1.6)(iii)', np.linalg.norm((z @ z) * V(x + J(z)) - (z @ z) * V(x) - D(x, z) - np.array([0, 0, 0, 1, 0])))
    rec('(1.6)(iv)', np.linalg.norm(R(w - y) @ R(w - x) - R(y - x) @ R(J(w - x) - J(y - x))))
    # Gram determinant
    P = [x, y, w]; G = np.array([[B(V(a), V(b)) for b in P] for a in P])
    dd = 2 * np.prod([(a - b) @ (a - b) for a, b in ((x, y), (y, w), (x, w))])
    rec('(1.8) Gram', abs(np.linalg.det(G) - dd) / dd)
    # Lemma 4(a)
    L = [V(y), D(y, u), V(x)]
    rec('Lemma 4(a) dir(L,y)', pm(direction(L, y), u))
    rec('Lemma 4(a) dir(L,x)', pm(direction(L, x), R(x - y) @ u))
    rec('Lemma 4(a) tilde', pm(direction([t @ a for a in L], g1(x)), g1.O @ R(x - g1.q) @ direction(L, x)))
    # (2.2) consistency: |p_{g2}-q_{g1}|^2 = lam1 lam2 / lam12
    rec('(2.2)', abs(e @ e - g1.lam * g2.lam / g.lam))

print('--- exact identities, maximal errors ---')
for k, v in err.items(): print(f'{k:28s} {v:.2e}')

# words: (5.4), (5.7)-(5.9), (6.3), phase of 8.4
err = {}
for trial in range(200):
    r = 1e-2
    m = 5
    ls = [rnd(r) for _ in range(m)]
    nh = rng.normal(size=3); nh /= np.linalg.norm(nh)
    x = rng.normal(size=3)
    pref = [ls[0]]
    for e in ls[1:]: pref.append(pref[-1] * e)
    suf = [None] * m
    acc = None
    xs = [None] * (m + 1); xs[m] = x
    for i in range(m - 1, -1, -1): xs[i] = ls[i](xs[i + 1])
    def Li(i):
        l = pref[i - 1]; n = l.O.T @ nh; return [V(l.q), D(l.q, n), V(xs[i])], l.q, n
    for i in range(1, m):
        A, yi, ni = Li(i); A1, y1, n1 = Li(i + 1); t = ls[i].tilde()
        rec('(5.4) tilde L_{i+1}=L_i', dist([t @ a for a in A1], A))
        c = rng.normal(size=3); c /= np.linalg.norm(c)
        Lc = [V(y1), D(y1, c), V(rng.normal(size=3))]
        rec('(5.4) angle', abs(pm(direction([t @ a for a in Lc], yi), ni) - pm(direction(Lc, y1), n1)))
    # (5.7)-(5.9): two pairs (y,n),(y',n') with the same direction at x_i
    xi, y, y2 = rng.normal(size=(3, 3)); n = nh
    n2 = R(xi - y2) @ R(xi - y) @ n
    z = J(xi - y); z2 = J(y2 - y); eh = (z - z2) / np.linalg.norm(z - z2); nn2 = R(y2 - y) @ n2
    rec('(5.8)', np.linalg.norm((n - nn2) - 2 * (n @ eh) * eh))
    rec('(5.9)', np.linalg.norm((z @ z) * V(xi) - (z2 @ z2) * V(y2) - (z @ z - z2 @ z2) * V(y) - D(y, z - z2)))
    # (6.3)
    tau = r
    a0, b1, a1, b2, a2 = ls
    mm = pref[-1]
    def Z(b, yy, xx):
        u1, u2 = b.p - yy, xx - b.q
        return b.lam / tau * (R(u1) / (u1 @ u1)) @ b.O @ (R(u2) / (u2 @ u2))
    X1 = a0.O @ Z(b1, a0.q, a1.p); X2 = a1.O @ Z(b2, a1.q, a2.p)
    sA = tau ** 2 * a0.lam * a1.lam * a2.lam
    gaps = [np.linalg.norm(ls[i + 1].p - ls[i].q) for i in range(4)]
    if min(gaps) > .7:
        rec('(6.3) relative error / tau', np.linalg.norm(mm.lam * mm.O / sA - X1 @ X2 @ a2.O) / np.linalg.norm(X1 @ X2) / tau)
        rec('||X_1|| = zeta_tau', abs(np.linalg.norm(X1, 2) - b1.lam / tau / ((b1.p - a0.q) @ (b1.p - a0.q)) / ((a1.p - b1.q) @ (a1.p - b1.q))))
    # 8.4: |(g^{-1})'(y)| and the phase
    l, mid, RR = rnd(.1), rnd(.05), rnd(.1)
    yy = rng.normal(size=3); g = l * mid * RR; yp = l.inv()(yy)
    dn = lambda h, a: abs(np.linalg.det(h.d(a))) ** (1 / 3)
    lhs = dn(g.inv(), yy); v = yp - mid(RR.p)
    rhs = dn(l.inv(), yy) * RR.lam * dn(mid, RR.p) / (v @ v)
    rec('8.4 |(g^-1)\'(y)|', abs(lhs - rhs) / lhs)
    xx = RR.p; E = J(yp - mid.p) @ mid.O @ J(xx - mid.q); v = yp - mid(xx); v0 = yp - mid.p
    lam = mid.lam; jj = J(xx - mid.q)
    rec('8.4 |y-m(x)|^2', abs(v @ v - (v0 @ v0) * (1 - 2 * lam * E) - lam ** 2 * jj @ jj) / (v @ v))
print('--- words, maximal errors ---')
for k, v in err.items(): print(f'{k:28s} {v:.2e}')
