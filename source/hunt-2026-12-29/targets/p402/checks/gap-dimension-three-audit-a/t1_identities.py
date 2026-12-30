"""Audit A, test 1: identities of Section 1 (1.2),(1.5),(1.6)(i)-(iv),(1.8),(1.7)(ii), Lemma 4(a)-(e), high precision.
Written independently of the author's script; random elements include orientation reversing ones (det O=-1)."""
import random
from mpmath import mp, mpf, matrix, sqrt, eye, det, norm, qr, svd_r, log
mp.dps = 50
random.seed(20261230)


def rv(n=3, s=1): return matrix([mpf(random.gauss(0, 1)) * s for _ in range(n)])
def dot(a, b): return sum(a[i] * b[i] for i in range(len(a)))
def nrm(a): return sqrt(dot(a, a))
def J(v): return v / dot(v, v)
def R(v):
    n = len(v); return eye(n) - 2 * (v * v.T) / dot(v, v)
def orth(sign):
    A = matrix(3, 3)
    for i in range(3):
        for j in range(3): A[i, j] = mpf(random.gauss(0, 1))
    Q, _ = qr(A)
    if (det(Q) > 0) != (sign > 0): Q[:, 0] = -Q[:, 0]
    return Q


class G:
    """x -> p + lam*O*J(x-q)"""
    def __init__(s, p, l, O, q): s.p, s.l, s.O, s.q = p, l, O, q
    def __call__(s, x): return s.p + s.l * (s.O * J(x - s.q))
    def inv(s): return G(s.q, s.l, s.O.T, s.p)
    def D(s, x): v = x - s.q; return s.l / dot(v, v) * (s.O * R(v))
    def mul(a, b):
        e = b.p - a.q
        return G(a(b.p), a.l * b.l / dot(e, e), a.O * R(e) * b.O, b.inv()(a.q))
    def til(s):
        def T(b):
            A = eye(5)
            for i in range(3): A[i, 4] = b[i]; A[3, i] = 2 * b[i]
            A[3, 4] = dot(b, b); return A
        S = matrix(5, 5)
        for i in range(3):
            for j in range(3): S[i, j] = s.O[i, j]
        S[3, 3] = s.l; S[4, 4] = 1 / s.l
        I = eye(5); I[3, 3] = 0; I[4, 4] = 0; I[3, 4] = 1; I[4, 3] = 1
        return T(s.p) * S * I * T(-s.q)


def V(x): return matrix([x[0], x[1], x[2], dot(x, x), 1])
def DV(x, h): return matrix([h[0], h[1], h[2], 2 * dot(x, h), 0])
def B(a, b): return a[3] * b[4] + a[4] * b[3] - 2 * (a[0] * b[0] + a[1] * b[1] + a[2] * b[2])
def col(vs):
    A = matrix(len(vs[0]), len(vs))
    for j, v in enumerate(vs):
        for i in range(len(v)): A[i, j] = v[i]
    return A
def proj(vs):
    A = col(vs); Gm = A.T * A; return A * (Gm ** -1) * A.T
def opn(A):
    return max(svd_r(A, compute_uv=False))
def dsub(a, b): return opn(proj(a) - proj(b))
def dis(w, vs): return nrm(w - proj(vs) * w)
def pm(a, b): return min(nrm(a - b), nrm(a + b))
def direction(L, x):
    """dir(L,x) for a spanning set L of a 3-space containing V(x): solve B(V(x),w)=0, last coordinate 0"""
    # w = sum c_i L_i with two linear conditions
    a = [B(V(x), l) for l in L]; b = [l[4] for l in L]
    c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    w = c[0] * L[0] + c[1] * L[1] + c[2] * L[2]
    h = matrix([w[0], w[1], w[2]])
    assert abs(w[3] - 2 * dot(x, h)) < mpf(10) ** -30 * (1 + nrm(h))
    return h / nrm(h)


err = {}
def rec(k, v): err[k] = max(err.get(k, mpf(0)), abs(v))


def rnd(sign=None, l=None):
    if sign is None: sign = random.choice([1, -1])
    if l is None: l = mpf(10) ** random.uniform(-6, 0)
    return G(rv(), l, orth(sign), rv())


for t in range(120):
    a, b = rnd(), rnd(); x, y, w = rv(), rv(), rv(); ab = a.mul(b)
    rec('(1.2) inverse', nrm(a.inv()(a(x)) - x))
    h = mpf(10) ** -20; u = rv(); u = u / nrm(u)
    rec("(1.2) derivative (finite diff, 1e-18 expected)", nrm((a(x + h * u) - a(x - h * u)) / (2 * h) - a.D(x) * u) / opn(a.D(x)))
    rec('(1.5) composition', nrm(ab(x) - a(b(x))))
    e = b.p - a.q
    rec('(1.5) p shift', nrm(ab.p - a.p) - a.l / nrm(e)); rec('(1.5) q shift', nrm(ab.q - b.q) - b.l / nrm(e))
    rec('(1.5) det O', det(ab.O) - (-1) * det(a.O) * det(b.O))
    ta = a.til(); s = a.l / dot(x - a.q, x - a.q)
    rec('(1.6) tilde v (rel)', nrm(ta * V(x) - V(a(x)) / s) * s)
    o1, o2 = rv(5), rv(5); rec('(1.6) tilde preserves B (rel)', (B(ta * o1, ta * o2) - B(o1, o2)) * a.l)
    rec('(1.6) norm*lambda (bounded)', opn(ta) * a.l)
    rec('(1.6)(i)', dsub([ta * V(x), ta * DV(x, u)], [V(a(x)), DV(a(x), a.O * R(x - a.q) * u)]))
    rec('(1.6)(ii)', dis(DV(y, R(y - x) * u), [V(x), DV(x, u), V(y)]))
    z = rv(); zz = dot(z, z)
    rec('(1.6)(iii)', nrm(zz * V(x + J(z)) - zz * V(x) - DV(x, z) - matrix([0, 0, 0, 1, 0])))
    rec('(1.6)(iv)', opn(R(w - y) * R(w - x) - R(y - x) * R(J(w - x) - J(y - x))))
    P = [x, y, w]; Gm = matrix(3, 3)
    for i in range(3):
        for j in range(3): Gm[i, j] = B(V(P[i]), V(P[j]))
    pr = nrm(x - y) * nrm(y - w) * nrm(x - w)
    rec('(1.8) Gram = 2 prod^2', det(Gm) / (2 * pr ** 2) - 1)
    A = col([V(p) for p in P]); wedge = sqrt(det(A.T * A))
    err['(1.8) min wedge/prod'] = min(err.get('(1.8) min wedge/prod', mpf(100)), wedge / pr)
    # Lemma 4
    L = [V(y), DV(y, u), V(x)]
    rec('L4(a) dir(L,y)=e', pm(direction(L, y), u)); rec('L4(a) dir(L,x)=R_{x-y}e', pm(direction(L, x), R(x - y) * u))
    rec('L4(a) tilde', pm(direction([ta * l / nrm(ta * l) for l in L], a(x)), a.O * R(x - a.q) * direction(L, x)))
    # (1.7)(ii): random S,S' at distance s, a point close to both
    s0 = mpf(10) ** random.uniform(-4, 0); f = [rv(5) for _ in range(3)]
    S1 = f; S2 = [f[0], f[1], f[2] + s0 * rv(5)]; d0 = dsub(S1, S2)
    P1, P2 = proj(S1), proj(S2)
    U, sv, VT = svd_r((eye(5) - P2) * P1); alpha = VT[0, :].T
    om = rv(5); om = P1 * om; om = om - dot(om, alpha) * alpha * (1 - mpf(10) ** random.uniform(-6, 0)); om = om + mpf(10) ** random.uniform(-8, -2) * rv(5)
    e2 = max(nrm(om - P1 * om), nrm(om - P2 * om)); PS = P1 - alpha * alpha.T
    err['(1.7)(ii) max dist*eps1/eps2 (<=3)'] = max(err.get('(1.7)(ii) max dist*eps1/eps2 (<=3)', mpf(0)), nrm(om - PS * om) * d0 / e2)
for k in err: print(f'{k:50s} {mp.nstr(err[k], 5)}')
