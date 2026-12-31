"""Own exact calculation over Q(i) for Section 13.3 (python-flint, Gaussian rationals as pairs of fmpq_poly)."""
from flint import fmpq, fmpq_poly, fmpz
import itertools


class G:
    """element of Q(i)[w]"""
    __slots__ = ('a', 'b')

    def __init__(s, a=0, b=0):
        s.a = a if isinstance(a, fmpq_poly) else fmpq_poly([fmpq(a)])
        s.b = b if isinstance(b, fmpq_poly) else fmpq_poly([fmpq(b)])

    def __add__(s, o): o = g(o); return G(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return G(-s.a, -s.b)
    def __sub__(s, o): return s + (-g(o))
    def __rsub__(s, o): return g(o) - s
    def __mul__(s, o): o = g(o); return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def conj(s): return G(s.a, -s.b)
    def zero(s): return s.a == 0 and s.b == 0
    def deg(s): return max(s.a.degree(), s.b.degree())
    def co(s, k): return (s.a[k] if k <= s.a.degree() else fmpq(0), s.b[k] if k <= s.b.degree() else fmpq(0))
    def inv(s):
        assert s.deg() == 0
        a, b = s.co(0); n = a * a + b * b
        return G(a / n, -b / n)
    def __repr__(s): return '(%s) + i(%s)' % (s.a, s.b)


def g(x): return x if isinstance(x, G) else G(x)


def mat(A): return [[g(x) for x in r] for r in A]
def mm(A, B): return [[sum((A[i][k] * B[k][j] for k in range(len(B))), G()) for j in range(len(B[0]))] for i in range(len(A))]


def minv(A):
    n = len(A); M = [list(r) + [G(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if not M[r][c].zero()); M[c], M[p] = M[p], M[c]
        f = M[c][c].inv(); M[c] = [v * f for v in M[c]]
        for r in range(n):
            if r != c:
                f = M[r][c]; M[r] = [u - f * v for u, v in zip(M[r], M[c])]
    return [r[n:] for r in M]


def det(A):
    n = len(A)
    if n == 0: return G(1)
    return sum(((-1) ** j * A[0][j] * det([r[:j] + r[j + 1:] for r in A[1:]]) for j in range(n)), G())


def rem(p, q):
    """remainder in Q(i)[w]"""
    lq = G(*q.co(q.deg())).inv()
    while not p.zero() and p.deg() >= q.deg():
        k = p.deg() - q.deg()
        c = G(*p.co(p.deg())) * lq
        mon = G(fmpq_poly([0] * k + [1]))
        p = p - c * mon * q
    return p


def quo(p, q):
    lq = G(*q.co(q.deg())).inv(); Q = G()
    while not p.zero() and p.deg() >= q.deg():
        k = p.deg() - q.deg()
        t = G(*p.co(p.deg())) * lq * G(fmpq_poly([0] * k + [1]))
        Q = Q + t; p = p - t * q
    assert p.zero()
    return Q


def gcd(p, q):
    while not q.zero():
        p, q = q, rem(p, q)
        if not q.zero():
            q = q * G(*q.co(q.deg())).inv()
    return p


w = G(fmpq_poly([0, 1]))
I = G(0, 1)


def coin(a, b, tau, x, y, T00, ReT2=fmpq(0)):
    """columns: f1 = (e1-e2)/sqrt2, f2 = (e3-e4)/sqrt2, f0 = (b,b,-a,-a)/sqrt2, phi = (a,a,b,b)/sqrt2"""
    T = [[G(0), G(ReT2, tau), G(x[0], y[0])], [G(ReT2, -tau), G(0), G(x[1], y[1])], [G(x[0], -y[0]), G(x[1], -y[1]), G(T00)]]
    for i in range(3):
        for j in range(3):
            assert (T[i][j] - T[j][i].conj()).zero()
    Id = [[G(int(i == j)) for j in range(3)] for i in range(3)]
    V = mm([[T[i][j] + I * Id[i][j] for j in range(3)] for i in range(3)], minv([[T[i][j] - I * Id[i][j] for j in range(3)] for i in range(3)]))
    B = mat([[1, 0, b, a], [-1, 0, b, a], [0, 1, -a, b], [0, -1, -a, b]])
    K = [[V[i][j] if i < 3 and j < 3 else G(int(i == j)) for j in range(4)] for i in range(4)]
    Bt = [list(r) for r in zip(*B)]
    C = mm(mm(B, K), Bt)
    C = [[G(fmpq(1, 2)) * v for v in r] for r in C]
    Cs = [[C[j][i].conj() for j in range(4)] for i in range(4)]
    U = mm(C, Cs)
    assert all((U[i][j] - int(i == j)).zero() for i in range(4) for j in range(4)), 'not unitary'
    return C


def FC(C):
    F = [[G() for _ in range(3)] for _ in range(3)]
    for n in range(5):
        for S in itertools.combinations(range(4), n):
            m = det([[C[i][j] for j in S] for i in S])
            i = 1 + (0 in S) - (1 in S); j = 1 + (2 in S) - (3 in S); k = (0 in S) + (2 in S)
            t = G(1)
            for _ in range(k): t = t * w
            F[i][j] = F[i][j] + (-1) ** n * m * t
    return F


def weier(F):
    a = [F[i][2] for i in range(3)]; b = [F[i][1] for i in range(3)]; c = [F[i][0] for i in range(3)]
    f = [G() for _ in range(5)]
    for i in range(3):
        for j in range(3):
            f[i + j] = f[i + j] + b[i] * b[j] - 4 * a[i] * c[j]
    q = fmpq
    a4, a3, a2, a1, a0 = f[0], f[1] * G(q(1, 4)), f[2] * G(q(1, 6)), f[3] * G(q(1, 4)), f[4]
    g2 = a0 * a4 - 4 * a1 * a3 + 3 * a2 * a2
    g3 = a0 * a2 * a4 + 2 * a1 * a2 * a3 - a2 * a2 * a2 - a0 * a3 * a3 - a1 * a1 * a4
    D = g2 * g2 * g2 - 27 * g3 * g3
    return g2, g3, D


def order_at(p, w0):
    """order of vanishing at w = w0 (Gaussian rational)"""
    k = 0; lin = w - w0
    while not p.zero() and rem(p, lin).zero():
        p = quo(p, lin); k += 1
    return k, p


if __name__ == '__main__':
    q = fmpq
    C = coin(q(3, 5), q(4, 5), q(1, 2), (q(1, 3), q(-2, 5)), (q(3, 4), q(5, 7)), q(-1, 6))
    detC = det(C)
    print('det C =', detC, ' |det|^2 - 1 =', (detC * detC.conj() - 1))
    F = FC(C)
    # denominators
    dens = set()
    for r in F:
        for e in r:
            for p in (e.a, e.b):
                dens |= set(int(x) for x, _ in fmpz(p.denom()).factor()) if p != 0 else set()
    print('primes in the denominators of F_C:', sorted(dens))
    g2, g3, D = weier(F)
    print('deg g2, g3, D:', g2.deg(), g3.deg(), D.deg())
    k0, D1 = order_at(D, G(0)); k1, D2 = order_at(D1, G(1))
    print('ord_0 D = %d, ord_1 D = %d, remaining degree %d' % (k0, k1, D2.deg()))
    print('ord_1 g2 = %d, ord_1 g3 = %d' % (order_at(g2, G(1))[0], order_at(g3, G(1))[0]))
    dD2 = G(D2.a.derivative(), D2.b.derivative())
    gg = gcd(D2, dD2)
    print('deg gcd(D_pi, D_pi\') =', gg.deg())
    # diagonal and conditions (M1)-(M4): print minors
    for i in range(4):
        print('c_%d%d' % (i + 1, i + 1), C[i][i].co(0))
