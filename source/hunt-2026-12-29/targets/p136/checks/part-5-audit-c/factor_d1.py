"""Finding 2, supplement. For d = 1, b(x,y) = x*y, T z = Re(conj(w) z) the nine numbers of Lemma 27.1 factorize:
    D_{c,k} = (1 + 2 cos(2 pi (k-c)/3 - phi)) * |w|^2/4 * (1 + 2 cos(2 pi (k+c)/3 + phi - 2 arg w)).
So the full sum of the nine inverses is (4/|w|^2) S(phi) S(2 arg w - phi), S(phi) = sum_j 1/(1 + 2 cos(2 pi j/3 - phi)),
and phi, arg w are independent. Hence "the full sum is 0 for all data in dimension one" is equivalent to S = 0 identically,
and S = 0 is what Step 3 of the proof of Lemma 27.1 uses in every dimension.
Exact test: t = tan(phi/2), u = tan(arg w) rational, arithmetic in Q(sqrt 3)."""
from fractions import Fraction as Q
import random


class R3:
    """a + b*sqrt(3)"""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(self, o):
        o = o if isinstance(o, R3) else R3(o)
        return R3(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return R3(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-(o if isinstance(o, R3) else R3(o)))

    def __mul__(self, o):
        o = o if isinstance(o, R3) else R3(o)
        return R3(self.a * o.a + 3 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - 3 * self.b * self.b
        return R3(self.a / n, -self.b / n)

    def __eq__(self, o):
        o = o if isinstance(o, R3) else R3(o)
        return self.a == o.a and self.b == o.b

    def zero(self):
        return self.a == 0 and self.b == 0


def cs(t):
    """cos and sin of the angle x with tan(x/2) = t"""
    return Q(1 - t * t, 1 + t * t), Q(2 * t, 1 + t * t)


C3 = [R3(1), R3(Q(-1, 2)), R3(Q(-1, 2))]
S3 = [R3(0), R3(0, Q(1, 2)), R3(0, Q(-1, 2))]
random.seed(5)
ok = tot = 0
for _ in range(400):
    cphi, sphi = cs(Q(random.randint(-30, 30), random.randint(1, 30)))
    ca, sa = cs(Q(random.randint(-30, 30), random.randint(1, 30)))
    rho = Q(random.randint(1, 20), random.randint(1, 20))
    # m_k = Re(conj(w) zeta^k), n_c = Re(conj(w) e^{i phi} zeta^c), w = rho e^{i alpha}
    m = [rho * (ca * C3[k] + sa * S3[k]) for k in range(3)]
    cz = [cphi * C3[c] - sphi * S3[c] for c in range(3)]
    sz = [sphi * C3[c] + cphi * S3[c] for c in range(3)]
    n = [rho * (ca * cz[c] + sa * sz[c]) for c in range(3)]
    # angle phi - 2 alpha
    c2a, s2a = ca * ca - sa * sa, 2 * sa * ca
    cpsi, spsi = cphi * c2a + sphi * s2a, sphi * c2a - cphi * s2a
    good, D = True, {}
    for c in range(3):
        for k in range(3):
            i, j = [x for x in range(3) if x != c]
            D[c, k] = (n[i] - m[k]) * (n[j] - m[k])
            e, f = (k - c) % 3, (k + c) % 3
            first = 1 + 2 * (cphi * C3[e] + sphi * S3[e])
            second = (rho * rho / 4) * (1 + 2 * (cpsi * C3[f] - spsi * S3[f]))
            good &= (D[c, k] == first * second)
    if any(x.zero() for x in D.values()):
        continue
    tot += 1
    total = R3(0)
    for x in D.values():
        total = total + x.inv()
    ok += good and total.zero()
print("configurations:", tot, " factorization right and sum of the nine inverses 0:", ok)
