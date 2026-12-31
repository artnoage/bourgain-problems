"""Section 6, Step 3, on generic data (no claim about the set T is used, so (C) is not tested).
Moebius maps gamma(x) = p + lam O J(x-q) are represented by (p, q, lam, O); products by Lemma 2.1.
We test: Lemma 2.1 against direct evaluation, the identity (A), rank <= d+2, and the sizes in (B), (D), (E).
High precision arithmetic (mpmath)."""
import random
import sys
from mpmath import mp, mpf, matrix, sqrt, log10, nstr

random.seed(12345)
sys.set_int_max_str_digits(0)
mp.dps = 6000


def vec(xs):
    return [mpf(x) for x in xs]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(t, a):
    return [t * x for x in a]


def matvec(O, a):
    return [dot(row, a) for row in O]


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]


def transp(A):
    return [list(r) for r in zip(*A)]


def J(v):
    return scal(1 / dot(v, v), v)


def refl(v):
    n = len(v)
    s = dot(v, v)
    return [[(1 if i == j else 0) - 2 * v[i] * v[j] / s for j in range(n)] for i in range(n)]


def rand_orth(d):
    O = [[mpf(1) if i == j else mpf(0) for j in range(d)] for i in range(d)]
    for _ in range(d + 1):
        v = vec([random.gauss(0, 1) for _ in range(d)])
        O = matmul(O, refl(v))
    return O


def act(g, x):
    p, q, lam, O = g
    return add(p, scal(lam, matvec(O, J(sub(x, q)))))


def inv(g):
    p, q, lam, O = g
    return (q, p, lam, transp(O))


def mul(g1, g2):
    p1, q1, l1, O1 = g1
    p2, q2, l2, O2 = g2
    e = sub(p2, q1)
    n2 = dot(e, e)
    return (act(g1, p2), act(inv(g2), q1), l1 * l2 / n2, matmul(matmul(O1, refl(e)), O2))


def prod(gs):
    g = gs[0]
    for h in gs[1:]:
        g = mul(g, h)
    return g


def dist(a, b):
    v = sub(a, b)
    return sqrt(dot(v, v))


def lift(x):
    return list(x) + [dot(x, x), mpf(1)]


def B(u, v):
    d = len(u) - 2
    return u[d] * v[d + 1] + u[d + 1] * v[d] - 2 * dot(u[:d], v[:d])


def rank_defect(M, r):
    """largest pivots of row reduction with full pivoting after scaling of rows and columns"""
    A = [row[:] for row in M]
    n, m = len(A), len(A[0])
    piv = []
    for s in range(min(n, m)):
        best = max(((abs(A[i][j]), i, j) for i in range(s, n) for j in range(s, m)), key=lambda t: t[0])
        piv.append(best[0])
        if best[0] == 0:
            break
        _, i, j = best
        A[s], A[i] = A[i], A[s]
        for row in A:
            row[s], row[j] = row[j], row[s]
        for i in range(s + 1, n):
            f = A[i][s] / A[s][s]
            for j in range(s, m):
                A[i][j] -= f * A[s][j]
    return piv


def experiment(d, e_exp, size_factor):
    """e_exp: rho^{a2} = 10^{-e_exp}"""
    L = d + 3
    eps = mpf(10) ** (-e_exp)            # rho^{a_2}
    vs = eps ** 4                        # varsigma
    rho = eps ** (64 * L)

    def rmap(lam_size, p=None, q=None):
        # points p in the cube [2,3]x[0,1]^{d-1}, q in the cube [-3,-2]x[0,1]^{d-1}: so all adjacent letters are separated
        if p is None:
            p = vec([random.uniform(2, 3)] + [random.uniform(0, 1) for _ in range(d - 1)])
        if q is None:
            q = vec([random.uniform(-3, -2)] + [random.uniform(0, 1) for _ in range(d - 1)])
        return (p, q, lam_size * mpf(random.uniform(1 / size_factor, size_factor)), rand_orth(d))

    def near(p, delta):
        u = vec([random.gauss(0, 1) for _ in range(d)])
        return add(p, scal(delta / sqrt(dot(u, u)), u))

    b1, b3 = rmap(rho ** 2), rmap(rho ** 3)
    c0 = [None] + [rmap(vs) for _ in range(L)]
    # worst case allowed by (6.3): distances exactly rho^{a_2}
    c1 = [None] + [rmap(vs, near(c0[i][0], eps), near(c0[i][1], eps)) for i in range(1, L + 1)]
    tau = rho ** 5 * vs ** L

    g = [prod([b1] + [c0[i] for i in range(1, L + 1)])]
    for j in range(1, L + 1):
        g.append(prod([b1] + [c1[i] if i == j else c0[i] for i in range(1, L + 1)]))
    k = [prod(c0[i + 1:]) for i in range(L)]
    hp = [prod([c1[i + 1]] + c0[i + 2:] + [b3]) for i in range(L)]
    h = [mul(inv(k[i]), hp[i]) for i in range(L)]

    # Lemma 2.1 against direct evaluation of the composition
    x = vec([random.uniform(-1, 1) for _ in range(d)])
    direct = act(b1, act(c1[1], act(prod(c0[2:]), x)))
    err = dist(act(g[1], x), direct) / dist(g[1][0], direct)   # relative to |g(x)-p_g|
    # (A)
    relA = mpf(0)
    M = [[None] * (L + 1) for _ in range(L)]
    for i in range(L):
        for j in range(L + 1):
            M[i][j] = B(lift(h[i][0]), lift(g[j][1])) / (h[i][2] * g[j][2])
            lam = mul(g[j], h[i])[2]
            relA = max(relA, abs(M[i][j] * lam - 1))
    # (B)
    exB = [log10(h[i][2] * rho ** (2 + mpf(2) / (64 * L)) / (tau * vs ** (L - 2 * i))) for i in range(L)]
    # (D), (E)
    lo, hi = mpf(10) ** 9, mpf(0)
    A = [[rho ** 2 * vs ** L * h[i][2] * (M[i][j] - M[i][0]) for j in range(1, L + 1)] for i in range(L)]
    for i in range(L):
        for j in range(i + 1, L + 1):
            hi = max(hi, abs(A[i][j - 1]) / vs ** (2 * (L - j)))
        val = A[i][i] / (vs ** (2 * (L - i - 1)) * eps ** 2)
        lo = min(lo, val)
    # rank of M, after scaling the rows by lambda_{h^(i)} rho^2 varsigma^L
    Ms = [[rho ** 2 * vs ** L * h[i][2] * M[i][j] for j in range(L + 1)] for i in range(L)]
    piv = rank_defect(Ms, d + 2)
    # determinant of B_ij = varsigma^{-2(L-j)} A_ij must be 0 up to rounding, because the hypothesis (C) is not satisfied
    print(f"d={d} L0={L} rho^a2=1e-{e_exp}: composition err {nstr(err,3)}, (A) rel.err {nstr(relA,3)}, "
          f"(B) max log10 {nstr(max(exB),4)}, (D) max |A_ij|/vs^(2(L-j)) = {nstr(hi,4)}, (E) min = {nstr(lo,4)}")
    print("    log10 of the pivots of (M_ij):", [nstr(log10(p), 5) if p > 0 else "-inf" for p in piv],
          f" (rank <= {d+2}: the {d+3}rd pivot must be rounding error)")
    # smallest |B_ij| below the diagonal compared with the bound in (C): some entry must violate it
    viol = max(abs(A[i][j - 1]) / (rho ** (1 - 2 * mpf(1) / (64 * L)) * vs ** (2 * (L - i))) for i in range(1, L) for j in range(1, i + 1))
    print("    largest quotient |A_ij| / bound (C), j<=i, for these generic data: 10^", nstr(log10(viol), 6), "(must be > 1: such data are not in T)")


for d, e in ((1, 2), (2, 2), (3, 1)):
    for _ in range(2):
        experiment(d, e, 2)
        sys.stdout.flush()
