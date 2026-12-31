"""High-precision Moebius geometry in R^4 (own implementation, independent of check_d4.py)."""
import mpmath as mp
import random

mp.mp.dps = 80
D4 = 4
rnd = random.Random(7)


def vec(xs):
    return mp.matrix([mp.mpf(x) for x in xs])


def rvec(s=1.0, n=D4):
    return vec([rnd.gauss(0, 1) * s for _ in range(n)])


def dot(a, b):
    return mp.fsum(a[i] * b[i] for i in range(len(a)))


def nrm(a):
    return mp.sqrt(dot(a, a))


def J(z):
    return z / dot(z, z)


def Rf(z):
    n = len(z)
    q = dot(z, z)
    return mp.matrix(n, n) + mp.eye(n) - (2 / q) * (z * z.T)


def orth(cols):
    """Gram-Schmidt of a list of column vectors (twice)."""
    out = []
    for c in cols:
        w = c.copy()
        for _ in range(2):
            for o in out:
                w = w - dot(o, w) * o
        nn = nrm(w)
        if nn > mp.mpf(10) ** (-60):
            out.append(w / nn)
    return out


def proj(cols, n):
    P = mp.matrix(n, n)
    for o in orth(cols):
        P += o * o.T
    return P


def opnorm(A):
    """largest singular value"""
    E = mp.eigsy(A.T * A, eigvals_only=True)
    return mp.sqrt(max(E[len(E) - 1], 0))


def dsub(A, B, n):
    return opnorm(proj(A, n) - proj(B, n))


def V(x):
    return mp.matrix(list(x) + [dot(x, x), mp.mpf(1)])


def Dx(x, h):
    return mp.matrix(list(h) + [2 * dot(x, h), mp.mpf(0)])


O6 = mp.matrix([0, 0, 0, 0, 1, 0])


def B(a, b):
    return a[4] * b[5] + b[4] * a[5] - 2 * mp.fsum(a[i] * b[i] for i in range(4))


def distsub(w, cols):
    """distance of the vector w from span(cols)"""
    P = proj(cols, len(w))
    return nrm(w - P * w)


def S(y, x, U):
    return [V(y)] + [Dx(y, u) for u in U] + [V(x)]


def comp(U, n=D4):
    """orthogonal complement of span(U)"""
    U = orth(U)
    k = len(U)
    basis = U + [mp.matrix([1 if i == j else 0 for i in range(n)]) for j in range(n)]
    return orth(basis)[k:]


def rand_orth(n=D4):
    M = orth([rvec(1, n) for _ in range(n)])
    A = mp.matrix(n, n)
    for j in range(n):
        for i in range(n):
            A[i, j] = M[j][i]
    return A


def apply(A, U):
    return [A * u for u in U]


class G:
    """g(x)=p+lam*O*J(x-q)"""

    def __init__(s, p, q, lam, O):
        s.p, s.q, s.lam, s.O = p, q, mp.mpf(lam), O

    def __call__(s, x):
        return s.p + s.lam * (s.O * J(x - s.q))

    def inv(s):
        return G(s.q, s.p, s.lam, s.O.T)

    def oo(s, y):
        return s.O * Rf(y - s.q)

    def dnorm(s, x):
        z = x - s.q
        return s.lam / dot(z, z)


def mul(g, h):
    """product gh by (1.5)"""
    e = h.p - g.q
    lam = g.lam * h.lam / dot(e, e)
    O = g.O * Rf(e) * h.O
    return G(g(h.p), h.inv()(g.q), lam, O)


def prod(letters):
    g = letters[0]
    for h in letters[1:]:
        g = mul(g, h)
    return g
