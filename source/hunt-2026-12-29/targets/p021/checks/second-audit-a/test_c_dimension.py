"""Test C (exact): dimension formula of Theorem 9, dim H^inf(C^n)/Theta H^inf(C^n) = deg det Theta.

Theta is a product of Blaschke-Potapov factors b_a(z) P + (I - P) (P = v v*/|v|^2, v over Q(i), a in Q(i), |a| < 1).
Up to units of O_a, a in D, Theta is the polynomial matrix T = prod ((z-a_i) P_i + (1 - conj(a_i) z)(I - P_i)).
With Delta = prod (z - a_i) one has Delta O^n in T O^n locally, so
  sum_a dim O_a^n / Theta O_a^n = n deg(Delta) - rank of T acting on R^n,  R = Q(i)[z]/(Delta).
The rank is computed exactly over Q(i).  The local dimensions are computed separately (R_a = Q(i)[z]/(z-a)^m) and compared
with the multiplicity of a as a zero of det Theta.
"""
import random
from sympy import QQ_I, QQ, I, Rational, symbols, Poly
from sympy.polys.matrices import DomainMatrix

K = QQ_I
z = symbols("z")


def gi(re, im=0):
    return K(QQ(Rational(re).p, Rational(re).q), QQ(Rational(im).p, Rational(im).q))


def conj(x):
    return K(x.x, -x.y)


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else K.zero) + (q[i] if i < len(q) else K.zero) for i in range(n)]


def pmul(p, q):
    out = [K.zero] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def pmod(p, d):
    """remainder modulo the monic polynomial d (coefficients in increasing order)"""
    p = list(p)
    m = len(d) - 1
    while len(p) > m:
        c = p.pop()
        if c:
            k = len(p) - m
            for i in range(m):
                p[k + i] -= c * d[i]
    return p + [K.zero] * (m - len(p))


def mat_mul(A, B, n):
    out = [[[K.zero] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = [K.zero]
            for k in range(n):
                s = padd(s, pmul(A[i][k], B[k][j]))
            out[i][j] = s
    return out


def factor(a, v, n):
    s = sum((x * conj(x) for x in v), K.zero)
    M = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            p = v[i] * conj(v[j]) / s
            d = (K.one if i == j else K.zero) - p
            M[i][j] = [-a * p + d, p - conj(a) * d]
    return M


def codim(T, delta, n):
    m = len(delta) - 1
    rows = [[None] * (n * m) for _ in range(n * m)]
    for j in range(n):
        for k in range(m):
            for i in range(n):
                col = pmod(pmul([K.zero] * k + [K.one], T[i][j]), delta)
                for l in range(m):
                    rows[i * m + l][j * m + k] = col[l]
    return n * m - DomainMatrix(rows, (n * m, n * m), K).rank()


def power(a, m):
    d = [K.one]
    for _ in range(m):
        d = pmul(d, [-a, K.one])
    return d


def main():
    rng = random.Random(31122026)
    pool = [gi(0), gi("1/2"), gi("-1/3", "1/4"), gi(0, "2/5"), gi("3/5", "-1/5")]
    shapes = []
    for n in (1, 2, 3):
        for deg in range(1, 7):
            for _ in range(4):
                zeros = [rng.choice(pool[: rng.randint(1, len(pool))]) for _ in range(deg)]
                T = [[[K.one if i == j else K.zero] for j in range(n)] for i in range(n)]
                for a in zeros:
                    while True:
                        v = [gi(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(n)]
                        if any(v):
                            break
                    T = mat_mul(T, factor(a, v, n), n)
                delta = [K.one]
                for a in zeros:
                    delta = pmul(delta, [-a, K.one])
                assert codim(T, delta, n) == deg
                for a in set(zeros):
                    m = zeros.count(a)
                    assert codim(T, power(a, m), n) == m
                shapes.append((n, deg, len(set(zeros))))
    # the extreme cases: Theta = b_a I (local type (1,..,1)) and Theta = diag(b_a^m, 1, ..) (local type (m,0,..))
    for n in (2, 3):
        a = pool[1]
        T = [[[K.one if i == j else K.zero] for j in range(n)] for i in range(n)]
        for i in range(n):
            v = [K.one if k == i else K.zero for k in range(n)]
            T = mat_mul(T, factor(a, v, n), n)
        assert codim(T, power(a, n), n) == n
        T = [[[K.one if i == j else K.zero] for j in range(n)] for i in range(n)]
        for _ in range(4):
            T = mat_mul(T, factor(a, [K.one] + [K.zero] * (n - 1), n), n)
        assert codim(T, power(a, 4), n) == 4
    print("Test C passed:", len(shapes), "random products and 4 extreme cases, n = 1, 2, 3, degree 1..6; dimension = deg det Theta, local dimension = multiplicity, exactly")


if __name__ == "__main__":
    main()
