"""Exact tests of the algebra of Sections 4 and 5 (N small, rational/complex-rational arithmetic).

Series are dicts {(k tuple, m tuple): coefficient} in the basis U_k J^m, modulo constants or not (we keep constants
separately so that we can test the identities exactly).
"""
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial

random.seed(1)


class C:  # Gaussian rationals
    __slots__ = ("a", "b")

    def __init__(s, a=0, b=0):
        s.a = Fr(a)
        s.b = Fr(b)

    def __add__(s, o):
        o = c(o)
        return C(s.a + o.a, s.b + o.b)

    __radd__ = __add__

    def __neg__(s):
        return C(-s.a, -s.b)

    def __sub__(s, o):
        o = c(o)
        return C(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return c(o) - s

    def __mul__(s, o):
        o = c(o)
        return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    __rmul__ = __mul__

    def inv(s):
        d = s.a * s.a + s.b * s.b
        return C(s.a / d, -s.b / d)

    def __truediv__(s, o):
        return s * c(o).inv()

    def iszero(s):
        return s.a == 0 and s.b == 0

    def conj(s):
        return C(s.a, -s.b)

    def __eq__(s, o):
        o = c(o)
        return s.a == o.a and s.b == o.b

    def __repr__(s):
        return f"({s.a}+{s.b}i)"


def c(x):
    return x if isinstance(x, C) else C(x)


I = C(0, 1)

N = 3
A2 = [Fr(1, 3), Fr(2, 5), Fr(3, 7)]  # A_j^2 (rational)


# polynomials in z, zbar : dict {(e_1..e_N, f_1..f_N)} -> C
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, C()) + v * s
        if r[k].iszero():
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(a + b for a, b in zip(k, l))
            r[m] = r.get(m, C()) + v * w
    return {k: v for k, v in r.items() if not v.iszero()}


def pder(p, idx):
    r = {}
    for k, v in p.items():
        if k[idx] > 0:
            l = list(k)
            l[idx] -= 1
            r[tuple(l)] = r.get(tuple(l), C()) + v * k[idx]
    return r


def pbracket(F, G):  # (3.5): {F,G} = -i sum (F_z G_zbar - F_zbar G_z)
    r = {}
    for j in range(N):
        r = padd(r, pmul(pder(F, j), pder(G, N + j)))
        r = padd(r, pmul(pder(F, N + j), pder(G, j)), -1)
    return {k: v * (-I) for k, v in r.items()}


def pbracket_plus(A, B):  # {A,B}_+ = sum_c d_c A d_cbar B
    r = {}
    for j in range(N):
        r = padd(r, pmul(pder(A, j), pder(B, N + j)))
        r = padd(r, pmul(pder(A, N + j), pder(B, j)))
    return r


one = {tuple([0] * 2 * N): C(1)}


def mono(k, m):
    e = [0] * 2 * N
    for j in range(N):
        if k[j] > 0:
            e[j] = k[j]
        elif k[j] < 0:
            e[N + j] = -k[j]
    p = {tuple(e): C(1)}
    for j in range(N):
        x = [0] * 2 * N
        x[j] = 1
        x[N + j] = 1
        J = {tuple(x): C(1), tuple([0] * 2 * N): C(-A2[j])}
        for _ in range(m[j]):
            p = pmul(p, J)
    return p


def to_basis(p):
    """expand polynomial in the basis U_k J^m"""
    out = {}
    for e, v in p.items():
        k = tuple(e[j] - e[N + j] for j in range(N))
        cc = [min(e[j], e[N + j]) for j in range(N)]
        # prod (A2_j + J_j)^{c_j}
        for m in itertools.product(*[range(x + 1) for x in cc]):
            coef = Fr(1)
            for j in range(N):
                coef *= comb(cc[j], m[j]) * A2[j] ** (cc[j] - m[j])
            key = (k, m)
            out[key] = out.get(key, C()) + v * coef
    return {k: v for k, v in out.items() if not v.iszero()}


def from_basis(s):
    p = {}
    for (k, m), v in s.items():
        p = padd(p, {e: w * v for e, w in mono(k, m).items()})
    return p


def drop_const(s):
    s = dict(s)
    s.pop((tuple([0] * N), tuple([0] * N)), None)
    return s


def absmaj_leq(s, t):
    """|coeffs of s| <= coeffs of t   (t real nonneg)"""
    for k, v in s.items():
        w = t.get(k, C())
        assert w.b == 0 and w.a >= 0
        if v.a * v.a + v.b * v.b > w.a * w.a:
            return False, k, v, w
    return True, None, None, None


def rnd_series(nterms, maxk=2, maxm=2, complex_=True, nonneg=False):
    s = {}
    for _ in range(nterms):
        k = tuple(random.randint(-maxk, maxk) for _ in range(N))
        m = [0] * N
        for _ in range(random.randint(0, maxm)):
            m[random.randrange(N)] += 1
        if all(x == 0 for x in k) and sum(m) == 0:
            continue
        if nonneg:
            s[(k, tuple(m))] = C(Fr(random.randint(1, 9), random.randint(1, 9)))
        else:
            s[(k, tuple(m))] = C(Fr(random.randint(-9, 9), random.randint(1, 9)),
                                 Fr(random.randint(-9, 9), random.randint(1, 9)) if complex_ else 0)
    return {k: v for k, v in s.items() if not v.iszero()}


def absS(s):
    # rational upper bound for |c|: use |a|+|b| would be too large; we need exact abs, so use real or pure imaginary coefs
    return {k: C(abs(v.a) if v.b == 0 else abs(v.b)) for k, v in s.items()}


def test_basis():
    for _ in range(200):
        s = rnd_series(5)
        assert to_basis(from_basis(s)) == s
    print("basis roundtrip ok")


def test_rules():
    # (4.3): derivative rules, (4.9) bracket formula
    for _ in range(300):
        k = tuple(random.randint(-3, 3) for _ in range(N))
        kk = tuple(random.randint(-3, 3) for _ in range(N))
        m = tuple(random.randint(0, 2) for _ in range(N))
        mm = tuple(random.randint(0, 2) for _ in range(N))
        F = mono(k, m)
        G = mono(kk, mm)
        lhs = pbracket(F, G)
        Jm = lambda a: mono(tuple([0] * N), a)
        UU = pmul(mono(k, (0,) * N), mono(kk, (0,) * N))
        rhs = pmul(Jm(tuple(a + b for a, b in zip(m, mm))), pbracket(mono(k, (0,) * N), mono(kk, (0,) * N)))
        for j in range(N):
            co = m[j] * kk[j] - mm[j] * k[j]
            if co:
                a = [x + y for x, y in zip(m, mm)]
                a[j] -= 1
                rhs = padd(rhs, {e: v * (I * co) for e, v in pmul(Jm(tuple(a)), UU).items()})
        assert padd(lhs, rhs, -1) == {}
        # majorant property
        ok = absmaj_leq(to_basis(lhs), to_basis(pbracket_plus(F, G)))
        assert ok[0], ok
        # (4.2)
        prod = to_basis(UU)
        for (k2, m2), v in prod.items():
            assert k2 == tuple(a + b for a, b in zip(k, kk)) and v.b == 0 and v.a > 0
    print("(4.2),(4.3),(4.9), Lemma 4.2(a) on monomials ok")


def test_dU():
    for _ in range(200):
        k = tuple(random.randint(-3, 3) for _ in range(N))
        m = tuple(random.randint(0, 2) for _ in range(N))
        for j in range(N):
            for sg in (1, -1):
                idx = j if sg == 1 else N + j
                d = to_basis(pder(mono(k, m), idx))
                kn = list(k)
                kn[j] -= sg
                for (k2, m2), v in d.items():
                    assert k2 == tuple(kn) and v.b == 0 and v.a > 0
                    assert sum(m2) >= sum(m) - 1
    print("derivative rule ok")


def P(s, lo, hi):
    return {k: v for k, v in s.items() if lo <= sum(k[1]) <= hi}


def B(f, g):  # bracket in basis
    return to_basis(pbracket(from_basis(f), from_basis(g)))


def add(s, t, a=1):
    r = dict(s)
    for k, v in t.items():
        r[k] = r.get(k, C()) + v * a
        if r[k].iszero():
            del r[k]
    return r


def scal(s, a):
    return {k: v * a for k, v in s.items()}


def test_step(order=4):
    """Prop 5.2(b) as an identity of formal power series in a bookkeeping parameter t:  E -> t E, so F = O(t).
    We verify  sum_l ad_F^l H / l!  =  <omega+sigma,J> + E_+ + Q_+  up to order t^order, exactly.
    Series graded by powers of t: list of dicts."""
    om = [Fr(1), Fr(17, 8), Fr(47, 16)]
    omJ = {((0,) * N, tuple(1 if a == j else 0 for a in range(N))): C(om[j]) for j in range(N)}

    def gmul_br(f, g):
        r = [dict() for _ in range(order + 1)]
        for a in range(order + 1):
            for b in range(order + 1 - a):
                if f[a] and g[b]:
                    r[a + b] = add(r[a + b], B(f[a], g[b]))
        return r

    def gadd(f, g, a=1):
        return [add(x, y, a) for x, y in zip(f, g)]

    def gscal(f, a):
        return [scal(x, a) for x in f]

    zero = lambda: [dict() for _ in range(order + 1)]
    E1 = drop_const(P(rnd_series(6, 1, 1), 0, 1))
    Q1 = P(rnd_series(12, 1, 3), 2, 9)
    while not Q1:
        Q1 = P(rnd_series(12, 1, 3), 2, 9)
    E = zero(); E[1] = E1
    Q = zero(); Q[0] = Q1
    # choose R: random symmetric subset of all k != 0
    allk = [k for k in itertools.product(range(-4, 5), repeat=N) if any(k)]
    R = set()
    for k in allk:
        if random.random() < 0.6:
            R.add(k); R.add(tuple(-x for x in k))
    dot = lambda k: sum(Fr(x) * w for x, w in zip(k, om))
    R = {k for k in R if dot(k) != 0}
    div = lambda s: {(k, m): v * I / C(dot(k)) for (k, m), v in s.items() if k in R}
    F0 = [div(P(x, 0, 0)) for x in E]
    QF0 = gmul_br(Q, F0)
    # Lemma 5.1: P_0{Q,F0} = 0
    for x in QF0:
        assert P(x, 0, 0) == {}
    Y = gadd(E, [P(x, 1, 1) for x in QF0])
    F = [div(x) for x in Y]
    YR = [{k: v for k, v in x.items() if k[0] in R} for x in Y]
    # Lemma 5.1
    QF = gmul_br(Q, F)
    assert [P(x, 0, 1) for x in QF] == [P(x, 1, 1) for x in QF0], "Lemma 5.1 fails"
    # homological equation
    OM = zero(); OM[0] = omJ
    assert gmul_br(OM, F) == [scal(x, -1) for x in YR]
    # W
    W = gmul_br(E, F)
    cur = gadd(E, Q)
    f = 1
    for l in range(1, order + 1):
        cur = gmul_br(cur, F)
        f *= l
        if l >= 2:
            W = gadd(W, gscal(cur, Fr(1, f)))
    cur = YR
    f = 1
    for l in range(2, order + 1):
        cur = gmul_br(cur, F)
        f *= l
        W = gadd(W, gscal(cur, Fr(1, f)), -1)
    zero_k = (0,) * N
    Y0 = [{k: v for k, v in x.items() if k[0] == zero_k} for x in Y]
    Yr = [{k: v for k, v in x.items() if k[0] != zero_k and k[0] not in R} for x in Y]
    Ep = gadd(Yr, [P(x, 0, 1) for x in W])
    Qp = gadd(gadd(Q, [P(x, 2, 99) for x in QF]), [P(x, 2, 99) for x in W])
    rhs = gadd(gadd(gadd(OM, Y0), Ep), Qp)
    # lhs
    lhs = gadd(gadd(OM, E), Q)
    cur = lhs
    f = 1
    for l in range(1, order + 1):
        cur = gmul_br(cur, F)
        f *= l
        lhs = gadd(lhs, gscal(cur, Fr(1, f)))
    diff = [drop_const(x) for x in gadd(lhs, rhs, -1)]
    assert all(x == {} for x in diff), diff
    return True


if __name__ == "__main__":
    test_basis()
    test_rules()
    test_dU()
    for t in range(6):
        test_step(3)
        print("Prop 5.2(b) identity (order 3) ok", t)
