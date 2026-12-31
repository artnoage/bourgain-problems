"""Exact rational linear algebra in V=R^{d+2} and g=Lambda^2 V (auditor's own code).
An element of g is an antisymmetric matrix A (a^b = a b^T - b a^T); it acts on V by A G,
G = Gram matrix of the form B.  [A,A'] = A G A' - A' G A,  kappa(A,A') = -1/2 tr(A G A' G)."""
import random
from fractions import Fraction as Fr
from flint import fmpq_mat, fmpq


def q(x):
    if isinstance(x, fmpq):
        return x
    if isinstance(x, Fr):
        return fmpq(x.numerator, x.denominator)
    return fmpq(x)


class Space:
    def __init__(self, d):
        self.d = d
        self.n = d + 2
        self.pairs = [(i, j) for i in range(self.n) for j in range(i + 1, self.n)]
        self.D = len(self.pairs)

    # ---- vectors are python lists of fmpq
    def B(self, w, z):
        d = self.d
        s = w[d] * z[d + 1] + w[d + 1] * z[d]
        for i in range(d):
            s -= 2 * w[i] * z[i]
        return s

    def Gv(self, w):
        d = self.d
        return [-2 * w[i] for i in range(d)] + [w[d + 1], w[d]]

    def v(self, x):
        x = [q(t) for t in x]
        return x + [sum((t * t for t in x), fmpq(0)), fmpq(1)]

    def Dx(self, x, k):
        x = [q(t) for t in x]
        k = [q(t) for t in k]
        return k + [2 * sum((a * b for a, b in zip(x, k)), fmpq(0)), fmpq(0)]

    # ---- g: coordinates in the basis e_i ^ e_j
    def wedge(self, a, b):
        return [a[i] * b[j] - a[j] * b[i] for (i, j) in self.pairs]

    def mat(self, X):
        n = self.n
        M = [[fmpq(0)] * n for _ in range(n)]
        for c, (i, j) in zip(X, self.pairs):
            M[i][j] = c
            M[j][i] = -c
        return fmpq_mat(n, n, [M[i][j] for i in range(n) for j in range(n)])

    @property
    def G(self):
        if not hasattr(self, "_G"):
            n, d = self.n, self.d
            M = [[0] * n for _ in range(n)]
            for i in range(d):
                M[i][i] = -2
            M[d][d + 1] = M[d + 1][d] = 1
            self._G = fmpq_mat(n, n, [fmpq(M[i][j]) for i in range(n) for j in range(n)])
        return self._G

    def coords(self, M):
        return [M[i, j] for (i, j) in self.pairs]

    def bracket(self, X, Y):
        A, C = self.mat(X), self.mat(Y)
        return self.coords(A * self.G * C - C * self.G * A)

    def kappa(self, X, Y):
        P = self.mat(X) * self.G * self.mat(Y) * self.G
        return -sum((P[i, i] for i in range(self.n)), fmpq(0)) / 2

    def act(self, X, w):
        g = self.Gv(w)
        A = self.mat(X)
        return [sum((A[i, j] * g[j] for j in range(self.n)), fmpq(0)) for i in range(self.n)]


# ---- subspaces given by lists of rows; canonical form = rref without zero rows
def rref(rows, n):
    if not rows:
        return []
    M = fmpq_mat(len(rows), n, [c for r in rows for c in r])
    R, rk = M.rref()
    return [[R[i, j] for j in range(n)] for i in range(rk)]


def rank(rows, n):
    if not rows:
        return 0
    return fmpq_mat(len(rows), n, [c for r in rows for c in r]).rank()


def same(U, W, n):
    return rref(U, n) == rref(W, n)


def contained(U, W, n):
    r = rank(W, n)
    return rank(list(W) + list(U), n) == r


def nullspace(rows, n):
    """vectors z with row.z=0 for all rows"""
    R = rref(rows, n)
    piv = []
    for r in R:
        piv.append(next(j for j in range(n) if r[j] != 0))
    free = [j for j in range(n) if j not in piv]
    out = []
    for f in free:
        z = [fmpq(0)] * n
        z[f] = fmpq(1)
        for r, p in zip(R, piv):
            z[p] = -r[f]
        out.append(z)
    return out


def comb(rows, coeffs, n):
    out = [fmpq(0)] * n
    for r, c in zip(rows, coeffs):
        for j in range(n):
            out[j] += c * r[j]
    return out


def intersect(U, W, n):
    """intersection of row spans"""
    U, W = rref(U, n), rref(W, n)
    if not U or not W:
        return []
    A = [[*(U[i][j] for i in range(len(U))), *(-W[i][j] for i in range(len(W)))] for j in range(n)]
    ns = nullspace(A, len(U) + len(W))
    return rref([comb(U, z[:len(U)], n) for z in ns], n)


def rnd(rng, a=5):
    return fmpq(rng.randint(-a, a), rng.randint(1, 3))


def rvec(rng, n, a=5):
    return [rnd(rng, a) for _ in range(n)]


def rcomb(rng, rows, n, a=3):
    while True:
        c = [fmpq(rng.randint(-a, a)) for _ in rows]
        if any(x != 0 for x in c):
            return comb(rows, c, n)


def rsub(rng, rows, k, n):
    """random k-dim subspace of the span of rows"""
    if k == 0:
        return []
    while True:
        S = [rcomb(rng, rows, n) for _ in range(k)]
        if rank(S, n) == k:
            return S


def lorentz(rng, S, l, base=None):
    """random Lorentzian subspace of dim l, spanned by vectors v(x)"""
    while True:
        rows = list(base) if base else []
        while len(rows) < l:
            rows.append(S.v(rvec(rng, S.d, 3)))
        if rank(rows, S.n) == l and l >= 2:
            return rows


def perp(S, rows):
    """B-orthogonal complement in V"""
    return nullspace([S.Gv(r) for r in rows], S.n)


def wedge_space(S, U, W):
    return rref([S.wedge(a, b) for a in U for b in W], S.D)


def ext2(S, U):
    return rref([S.wedge(U[i], U[j]) for i in range(len(U)) for j in range(i + 1, len(U))], S.D)


def closure_module(S, gens, start):
    """smallest subspace containing start and stable under [g,.], g in gens"""
    cur = rref(start, S.D)
    new = cur
    while True:
        cand = cur + [S.bracket(g, w) for g in gens for w in new]
        nxt = rref(cand, S.D)
        if len(nxt) == len(cur):
            return cur
        cur, new = nxt, nxt


def closure_algebra(S, start):
    cur = rref(start, S.D)
    while True:
        cand = cur + [S.bracket(cur[i], cur[j]) for i in range(len(cur)) for j in range(i + 1, len(cur))]
        nxt = rref(cand, S.D)
        if len(nxt) == len(cur):
            return cur
        cur = nxt


def rot(rng, d):
    """random rational orthogonal matrix: product of reflections"""
    M = [[fmpq(1) if i == j else fmpq(0) for j in range(d)] for i in range(d)]
    for _ in range(rng.randint(1, 4)):
        while True:
            w = [fmpq(rng.randint(-3, 3)) for _ in range(d)]
            nn = sum((c * c for c in w), fmpq(0))
            if nn != 0:
                break
        # M <- M (1-2ww^T/|w|^2)
        Mw = [sum((M[i][j] * w[j] for j in range(d)), fmpq(0)) for i in range(d)]
        M = [[M[i][j] - 2 * Mw[i] * w[j] / nn for j in range(d)] for i in range(d)]
    return M


def matvec(M, x):
    return [sum((M[i][j] * x[j] for j in range(len(x))), fmpq(0)) for i in range(len(M))]


def tilde(S, p, lam, O, qq, w):
    """gamma(x)=p+lam O J(x-q): the map of V applied to w"""
    d = S.d

    def T(c, w):
        x, s, t = w[:d], w[d], w[d + 1]
        return [x[i] + t * c[i] for i in range(d)] + [
            s + 2 * sum((x[i] * c[i] for i in range(d)), fmpq(0)) + t * sum((a * a for a in c), fmpq(0)), t]
    w = T([-a for a in qq], w)
    w = w[:d] + [w[d + 1], w[d]]
    w = matvec(O, w[:d]) + w[d:]
    w = w[:d] + [w[d] * lam, w[d + 1] / lam]
    return T(p, w)
