"""Exact Gaussian rationals and small exact linear algebra (own code, audit e)."""
from fractions import Fraction as Fr


class G:
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = Fr(re)
        self.im = Fr(im)

    @staticmethod
    def c(x):
        return x if isinstance(x, G) else G(x)

    def __add__(self, o):
        o = G.c(o)
        return G(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.re, -self.im)

    def __sub__(self, o):
        o = G.c(o)
        return G(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return G.c(o) - self

    def __mul__(self, o):
        o = G.c(o)
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def conj(self):
        return G(self.re, -self.im)

    def n2(self):
        return self.re * self.re + self.im * self.im

    def inv(self):
        n = self.n2()
        return G(self.re / n, -self.im / n)

    def __truediv__(self, o):
        return self * G.c(o).inv()

    def __rtruediv__(self, o):
        return G.c(o) * self.inv()

    def __eq__(self, o):
        o = G.c(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))

    def __bool__(self):
        return self.re != 0 or self.im != 0

    def __repr__(self):
        return f"({self.re}{'+' if self.im >= 0 else ''}{self.im}i)"

    def cx(self):
        return complex(float(self.re), float(self.im))

    def __pow__(self, n):
        r = G(1)
        for _ in range(n):
            r = r * self
        return r


I = G(0, 1)


def mat(rows):
    return [[G.c(x) for x in r] for r in rows]


def eye(n):
    return [[G(1 if i == j else 0) for j in range(n)] for i in range(n)]


def zeros(m, n):
    return [[G(0) for _ in range(n)] for _ in range(m)]


def mul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), G(0)) for j in range(len(B[0]))] for i in range(len(A))]


def add(A, B, s=1):
    return [[A[i][j] + s * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scal(s, A):
    return [[s * x for x in r] for r in A]


def H(A):
    return [[A[i][j].conj() for i in range(len(A))] for j in range(len(A[0]))]


def T(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def col(v):
    return [[G.c(x)] for x in v]


def vec(A):
    return [r[0] for r in A]


def diag(d):
    n = len(d)
    return [[G.c(d[i]) if i == j else G(0) for j in range(n)] for i in range(n)]


def rref(A):
    A = [r[:] for r in A]
    m, n = len(A), len(A[0])
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c]), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        iv = A[r][c].inv()
        A[r] = [iv * x for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [A[i][j] - f * A[r][j] for j in range(n)]
        piv.append(c)
        r += 1
        if r == m:
            break
    return A, piv


def rank(A):
    return len(rref(A)[1])


def inv(A):
    n = len(A)
    B = [A[i][:] + eye(n)[i] for i in range(n)]
    R, piv = rref(B)
    assert piv[:n] == list(range(n)), "singular"
    return [r[n:] for r in R]


def solve(A, b):
    """one exact solution of A x = b (b list) for a possibly singular A; None if there is none"""
    m, n = len(A), len(A[0])
    B = [A[i][:] + [G.c(b[i])] for i in range(m)]
    R, piv = rref(B)
    if n in piv:
        return None
    x = [G(0)] * n
    for i, c in enumerate(piv):
        x[c] = R[i][n]
    return x


def kernel(A):
    n = len(A[0])
    R, piv = rref(A)
    out = []
    for f in range(n):
        if f in piv:
            continue
        x = [G(0)] * n
        x[f] = G(1)
        for i, c in enumerate(piv):
            x[c] = -R[i][f]
        out.append(x)
    return out


def det(A):
    A = [r[:] for r in A]
    n = len(A)
    d = G(1)
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c]), None)
        if p is None:
            return G(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            d = -d
        d = d * A[c][c]
        iv = A[c][c].inv()
        for i in range(c + 1, n):
            if A[i][c]:
                f = A[i][c] * iv
                A[i] = [A[i][j] - f * A[c][j] for j in range(n)]
    return d


def dot(a, b):
    """<a,b> = a^* b"""
    return sum((x.conj() * y for x, y in zip(a, b)), G(0))


def is_zero(A):
    return all(not x for r in A for x in r)
