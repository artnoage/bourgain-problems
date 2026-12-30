"""High-precision (60 digits) tests of the exact identities used in Sections 4 and 5 of NOTE-SPHERES-OF-HALF-DIMENSION.md and in [E, S1, S4, S5].
Independent of the author's scripts.  Evidence only, no part of a proof."""
import random
from mpmath import mp, mpf, matrix, eye, sqrt, norm, qr, svd_r, log
mp.dps = 60
random.seed(20261230)
worst = {}

def rec(name, err):
    worst[name] = max(worst.get(name, mpf(0)), err)

def rvec(d, s=1):
    return matrix([mpf(random.gauss(0, 1)) * s for _ in range(d)])

def dot(a, b):
    return sum(a[i] * b[i] for i in range(len(a)))

def nrm(a):
    return sqrt(dot(a, a))

def J(v):
    return v / dot(v, v)

def R(v):
    d = len(v)
    return eye(d) - 2 * (v * v.T) / dot(v, v)

def rorth(d):
    M = matrix(d, d)
    for i in range(d):
        for j in range(d):
            M[i, j] = mpf(random.gauss(0, 1))
    Q, _ = qr(M)
    return Q

def opn(M):
    return max(svd_r(M, compute_uv=False))

def v(x):
    d = len(x)
    return matrix(list(x) + [dot(x, x), mpf(1)])

def B(a, b):
    d = len(a) - 2
    return a[d] * b[d + 1] + b[d] * a[d + 1] - 2 * sum(a[i] * b[i] for i in range(d))

class Mob:
    """x -> p + lam O J(x-q)"""
    def __init__(s, p, lam, O, q):
        s.p, s.lam, s.O, s.q = p, lam, O, q
    def __call__(s, x):
        return s.p + s.lam * (s.O * J(x - s.q))
    def der(s, x):
        w = x - s.q
        return s.lam / dot(w, w) * s.O * R(w)
    def lin(s):
        d = len(s.p)
        def trans(b):
            T = eye(d + 2)
            for i in range(d):
                T[i, d + 1] = b[i]
                T[d, i] = 2 * b[i]
            T[d, d + 1] = dot(b, b)
            return T
        L = matrix(d + 2, d + 2)
        for i in range(d):
            for j in range(d):
                L[i, j] = s.O[i, j]
        L[d, d] = s.lam
        L[d + 1, d + 1] = 1 / s.lam
        S = matrix(d + 2, d + 2)
        for i in range(d):
            S[i, i] = 1
        S[d, d + 1] = 1
        S[d + 1, d] = 1
        return trans(s.p) * L * S * trans(-s.q)
    def inv(s):
        return Mob(s.q, s.lam, s.O.T, s.p)

def compose(g1, g2):
    e = g2.p - g1.q
    lam = g1.lam * g2.lam / dot(e, e)
    O = g1.O * R(e) * g2.O
    return Mob(g1(g2.p), lam, O, g2.inv()(g1.q))

def rmob(d, lam=None):
    return Mob(rvec(d), mpf(random.uniform(0.01, 0.5)) if lam is None else lam, rorth(d), rvec(d))

def orthbasis(cols):
    M = matrix(len(cols[0]), len(cols))
    for j, c in enumerate(cols):
        for i in range(len(c)):
            M[i, j] = c[i]
    Q, Rr = qr(M, mode='skinny')
    return Q

def proj(cols):
    Q = orthbasis(cols)
    return Q * Q.T

def distto(x, P):
    return nrm(x - P * x)

def D(x, h):
    return matrix(list(h) + [2 * dot(x, h), mpf(0)])

def Fsp(x, U):
    """U: list of vectors in R^d; list of vectors spanning F(x,U)"""
    return [v(x)] + [D(x, u) for u in U]

def unif(d, n):
    Q = rorth(d)
    return [matrix([Q[i, j] for i in range(d)]) for j in range(n)]

def spacedist(c1, c2):
    return opn(proj(c1) - proj(c2))

for d in (3, 4, 5, 6):
    p = (d + 1) // 2
    for _ in range(12):
        g1, g2 = rmob(d), rmob(d)
        g = compose(g1, g2)
        x = rvec(d)
        rec("(1.2) g1(g2 x)=g(x)", nrm(g1(g2(x)) - g(x)))
        e = g2.p - g1.q
        rec("(1.2) |p_g-p_g1|=lam1/|e|", abs(nrm(g.p - g1.p) - g1.lam / nrm(e)))
        rec("(1.2) |q_g-q_g2|=lam2/|e|", abs(nrm(g.q - g2.q) - g2.lam / nrm(e)))
        # derivative by formula vs. composition
        rec("(1.2) derivative", opn(g.der(x) - g1.der(g2(x)) * g2.der(x)))
        T = g1.lin()
        n = opn(g1.der(x))
        rec("(1.3) lin v(x)=|g'|^-1 v(gx)", nrm(T * v(x) - v(g1(x)) / n))
        a, b = matrix([mpf(random.gauss(0, 1)) for _ in range(d + 2)]), matrix([mpf(random.gauss(0, 1)) for _ in range(d + 2)])
        rec("(1.3) preserves B", abs(B(T * a, T * b) - B(a, b)))
        y = rvec(d)
        rec("B(v(x),v(y))=|x-y|^2", abs(B(v(x), v(y)) - dot(x - y, x - y)))
        U = unif(d, p)
        W = [g1.O * R(x - g1.q) * u for u in U]
        rec("(1.4)", spacedist([T * f for f in Fsp(x, U)], Fsp(g1(x), W)))
        P = proj(Fsp(x, U) + [v(y)])
        rec("(1.5)", max(distto(f, P) for f in Fsp(y, [R(y - x) * u for u in U])))
        z = rvec(d)
        o = matrix([mpf(0)] * d + [mpf(1), mpf(0)])
        rec("(1.6)", nrm(dot(z, z) * v(x + J(z)) - dot(z, z) * v(x) - D(x, z) - o))
        w = rvec(d)
        rec("(1.7)", opn(R(w - y) * R(w - x) - R(y - x) * R(J(w - x) - J(y - x))))
        # (4.8): q1,q2,pR
        q1, q2, pR = rvec(d), rvec(d), rvec(d)
        yR, z2 = J(pR - q1), J(q2 - q1)
        eh = (yR - z2) / nrm(yR - z2)
        rec("(4.8)", nrm(dot(yR, yR) * v(pR) - dot(yR, yR) * v(q1) - (D(q1, z2) + o) - nrm(yR - z2) * D(q1, eh)))
        rec("|y_R-z_2| formula", abs(nrm(yR - z2) - nrm(pR - q2) / nrm(pR - q1) / nrm(q2 - q1)))
        rec("D_q1 z2 + o = |z2|^2 (v(q2)-v(q1))", nrm(D(q1, z2) + o - dot(z2, z2) * (v(q2) - v(q1))))
        # Lemma 7 (ii): O_R R_{q_g-q_R} = R_e O_R for g = l R, e = p_R - q_l
        l, Rm = rmob(d), rmob(d)
        gg = compose(l, Rm)
        e = Rm.p - l.q
        rec("Lemma 7(ii): O_R R_{q_g-q_R}=R_e O_R", opn(Rm.O * R(gg.q - Rm.q) - R(e) * Rm.O))
        rec("Lemma 7(ii): q_l=R(q_g)", nrm(Rm(gg.q) - l.q))
        # Lemma 7 (i): F(p_g,V)= l~ F(p_R, R_e O_l^{-1} V)
        V = unif(d, p)
        Us = [R(e) * l.O.T * u for u in V]
        rec("Lemma 7(i)", spacedist([l.lin() * f for f in Fsp(Rm.p, Us)], Fsp(gg.p, V)))
        # |J(a)-J(b)| = |a-b|/(|a||b|)  (used in (4.3))
        a, b = rvec(d), rvec(d)
        rec("|J(a)-J(b)|=|a-b|/|a||b|", abs(nrm(J(a) - J(b)) - nrm(a - b) / nrm(a) / nrm(b)))
        # second derivation of (4.3): v0+J(E1), dim E1=p-1, lies in a round sphere/plane of dimension <= p-1:
        # v(v0+J(e)) in span(v(v0), D_{v0}y0+o, D_{v0}V1) of dimension p+1
        v0, y0 = rvec(d), rvec(d)
        V1 = unif(d, p - 1)
        S = [v(v0), D(v0, y0) + o] + [D(v0, u) for u in V1]
        PS = proj(S)
        pt = y0
        for u in V1:
            pt = pt + mpf(random.gauss(0, 1)) * u
        rec("(4.3): v(v0+J(e)) in a (p+1)-dim subspace", distto(v(v0 + J(pt)), PS))
        # (5.7): orthogonal part of a word g0 g1 ... g_{2k}
        gs = [rmob(d, mpf(10) ** (-random.randint(3, 6))) for _ in range(5)]
        h = gs[-1]
        hs = [h]
        for gi in reversed(gs[:-1]):
            h = compose(gi, h)
            hs.append(h)
        hs.reverse()                   # hs[i]=g_i...g_4
        Oprod = gs[0].O
        lam = gs[0].lam
        for i in range(4):
            ei = hs[i + 1].p - gs[i].q
            Oprod = Oprod * R(ei) * gs[i + 1].O
            lam = lam * gs[i + 1].lam / dot(ei, ei)
        rec("(5.7) O_g, lambda_g for words", opn(Oprod - hs[0].O) + abs(lam / hs[0].lam - 1))

# (L2): d(S,S')=e1; x with dist(x,S),dist(x,S')<=e2  => dist(x,S1)<=3 e2/e1, S1 = S cap alpha^perp
ratio = mpf(0)
for d in (3, 4, 5):
    n = d + 2
    m = (d + 1) // 2 + 2
    m = min(m, n - 1)
    for _ in range(40):
        t = mpf(10) ** (-mpf(random.uniform(0.2, 3)))
        S = unif(n, m)
        Sp = orthbasis([s + t * rvec(n) for s in S])
        Sp = [matrix([Sp[i, j] for i in range(n)]) for j in range(m)]
        P1, P2 = proj(S), proj(Sp)
        e1 = opn(P1 - P2)
        Tm = (eye(n) - P2) * P1
        Um, sv, Vm = svd_r(Tm)
        al = matrix([Vm[0, i] for i in range(n)])
        al = P1 * al
        al = al / nrm(al)
        # S1 = S cap al^perp
        PS1 = P1 - al * al.T
        # adversarial x = s*beta-direction + tangential: l = c*al + ..., r
        for _k in range(5):
            x = P1 * rvec(n) * mpf(random.uniform(0, 3))
            x = x - al * dot(al, x) + al * mpf(random.uniform(-1, 1)) * t + rvec(n) * t * mpf(random.uniform(0, 1)) ** 3
            e2 = max(distto(x, P1), distto(x, P2))
            ratio = max(ratio, distto(x, PS1) * e1 / e2)
rec("(L2): dist(x,S1)*e1/e2 (must be <=3)", ratio)

for k_, e_ in worst.items():
    print(f"{k_:55s} max error/value {mp.nstr(e_, 5)}")
