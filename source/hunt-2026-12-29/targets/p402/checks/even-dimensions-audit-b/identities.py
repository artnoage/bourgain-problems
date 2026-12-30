"""Independent high-precision test of the exact identities (1.2)-(1.8), (L2)-(L4), (4.4)-(4.8)
of NOTE-EVEN-DIMENSIONS.md.  Written from the statements, not from the author's script.
Uses mpmath with 60 digits.  Mobius maps are compositions of explicit inversions/similarities.
"""
import random
from mpmath import mp, matrix, mpf, norm, mnorm, eye, sqrt, qr

mp.dps = 60
random.seed(20261230)


def rnd(a=-1, b=1):
    return mpf(random.uniform(a, b)) + mpf(random.random()) * mpf(10) ** (-17)


def vec(d, s=1):
    return matrix([rnd(-s, s) for _ in range(d)])


def orth(d):
    A = matrix(d, d)
    for i in range(d):
        for j in range(d):
            A[i, j] = mpf(random.gauss(0, 1))
    Q, R = qr(A)
    return Q


def dot(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))


def J(v):
    return v / dot(v, v)


def Rm(v):
    d = len(v)
    n = dot(v, v)
    M = eye(d)
    for i in range(d):
        for j in range(d):
            M[i, j] -= 2 * v[i] * v[j] / n
    return M


class G:
    """gamma(x)=p+lam*O*J(x-q)"""

    def __init__(s, p, q, lam, O):
        s.p, s.q, s.lam, s.O = p, q, lam, O

    def __call__(s, x):
        return s.p + s.lam * (s.O * J(x - s.q))

    def inv(s):
        return G(s.q, s.p, s.lam, s.O.T)

    def der(s, x):
        v = x - s.q
        return (s.lam / dot(v, v)) * (s.O * Rm(v))

    def lift(s):
        """matrix of gamma~ on R^{d+2} built as T_p o (lam O) o J o T_{-q}"""
        d = len(s.p)

        def T(b):
            M = eye(d + 2)
            for i in range(d):
                M[i, d + 1] = b[i]
                M[d, i] = 2 * b[i]
            M[d, d + 1] = dot(b, b)
            return M

        S = matrix(d + 2, d + 2)
        for i in range(d):
            for j in range(d):
                S[i, j] = s.O[i, j]
        S[d, d] = s.lam
        S[d + 1, d + 1] = 1 / s.lam
        JJ = eye(d + 2)
        JJ[d, d] = 0
        JJ[d + 1, d + 1] = 0
        JJ[d, d + 1] = 1
        JJ[d + 1, d] = 1
        return T(s.p) * S * JJ * T(-s.q)


def comp(g1, g2):
    """parameters of g1 g2 according to (1.2)"""
    e = g2.p - g1.q
    return G(g1(g2.p), g2.inv()(g1.q), g1.lam * g2.lam / dot(e, e), g1.O * Rm(e) * g2.O), e


def vv(x):
    d = len(x)
    r = matrix(d + 2, 1)
    for i in range(d):
        r[i] = x[i]
    r[d] = dot(x, x)
    r[d + 1] = 1
    return r


def Dx(x, h):
    d = len(x)
    r = matrix(d + 2, 1)
    for i in range(d):
        r[i] = h[i]
    r[d] = 2 * dot(x, h)
    return r


def BB(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + a[d + 1] * b[d] - 2 * sum(a[i] * b[i] for i in range(d))


def colspace(vs):
    n = len(vs[0])
    A = matrix(n, len(vs))
    for j, v in enumerate(vs):
        for i in range(n):
            A[i, j] = v[i]
    Q, R = qr(A, mode="skinny")
    return Q


def dist_sub(Q, v):
    w = v - Q * (Q.T * v)
    return norm(w)


def dincl(Q1, Q2):
    """sup of dist to span Q2 on unit ball of span Q1 (Frobenius upper bound)"""
    D = Q1 - Q2 * (Q2.T * Q1)
    return mnorm(D, "f")


def Fsp(x, Ub):
    return [vv(x)] + [Dx(x, Ub[:, j]) for j in range(Ub.cols)]


worst = {}


def rec(name, val):
    worst[name] = max(worst.get(name, mpf(0)), abs(val))


for d in (4, 6):
    p = d // 2
    for it in range(12):
        g1 = G(vec(d), vec(d) + 3 * matrix([1] + [0] * (d - 1)), mpf("0.01") * (1 + rnd(0, 1)), orth(d))
        g2 = G(vec(d), vec(d) + 3 * matrix([1] + [0] * (d - 1)), mpf("0.02") * (1 + rnd(0, 1)), orth(d))
        g, e = comp(g1, g2)
        x = vec(d)
        rec("1.2 composition", norm(g(x) - g1(g2(x))))
        rec("1.2 derivative", mnorm(g.der(x) - g1.der(g2(x)) * g2.der(x), "f"))
        rec("1.2 |p_g-p_g1|", norm(g.p - g1.p) - g1.lam / norm(e))
        rec("1.2 |q_g-q_g2|", norm(g.q - g2.q) - g2.lam / norm(e))
        rec("inverse", norm(g.inv()(g(x)) - x))
        # 1.3
        Lg = g.lift()
        c = g.lam / dot(x - g.q, x - g.q)
        rec("1.3", norm(Lg * vv(x) - vv(g(x)) / c))
        a, b = vv(vec(d)), vv(vec(d))
        rec("1.3 B-invariance", BB(Lg * a, Lg * b) - BB(a, b))
        # 1.4
        U = orth(d)[:, 0:p]
        FU = Fsp(x, U)
        lhs = colspace([Lg * f for f in FU])
        rhs = colspace(Fsp(g(x), g.O * Rm(x - g.q) * U))
        rec("1.4", dincl(lhs, rhs))
        # 1.5
        y = vec(d)
        A = colspace(Fsp(y, Rm(y - x) * U))
        Bq = colspace(Fsp(x, U) + [vv(y)])
        rec("1.5", dincl(A, Bq))
        # 1.6
        z = vec(d)
        o = matrix(d + 2, 1)
        o[d] = 1
        n2 = dot(z, z)
        rec("1.6", norm(n2 * vv(x + J(z)) - n2 * vv(x) - Dx(x, z) - o))
        # 1.7
        w = vec(d)
        rec("1.7", mnorm(Rm(w - y) * Rm(w - x) - Rm(y - x) * Rm(J(w - x) - J(y - x)), "f"))
        # B(v(x),v(y))
        rec("B", BB(vv(x), vv(y)) - dot(x - y, x - y))
        # 4.8 : x=q1, y=q2, w=p_R
        yR, z2 = J(w - x), J(y - x)
        eh = (yR - z2) / norm(yR - z2)
        m = dot(yR, yR)
        rec("4.8", norm(m * vv(w) - m * vv(x) - (Dx(x, z2) + o) - norm(yR - z2) * Dx(x, eh)))
        # identity used in Case 2
        m2 = dot(z2, z2)
        rec("Dz2+o", norm(Dx(x, z2) + o - m2 * (vv(y) - vv(x))))
        rec("|yR-z2|", norm(yR - z2) - norm(w - y) / (norm(w - x) * norm(y - x)))
        # Lemma 7(ii): O_R R_{q_g-q_R} = R_e O_R, g=l R, e=p_R-q_l ; q_l=R(q_g)
        l, R = g1, g2
        gg, e = comp(l, R)
        rec("7(ii) q_l=R(q_g)", norm(R(gg.q) - l.q))
        rec("7(ii) O_R R = R_e O_R", mnorm(R.O * Rm(gg.q - R.q) - Rm(e) * R.O, "f"))
        # Lemma 7(i): l~ F(p_R, R_e O_l^{-1} V) = F(p_g,V)
        V = orth(d)[:, 0:p]
        lhs = colspace([l.lift() * f for f in Fsp(R.p, Rm(e) * l.O.T * V)])
        rhs = colspace(Fsp(gg.p, V))
        rec("7(i)", dincl(lhs, rhs))

for k, v in worst.items():
    print(f"{k:28s} {mp.nstr(v, 5)}")
