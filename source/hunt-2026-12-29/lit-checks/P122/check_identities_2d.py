"""Exact test (Gaussian rationals, trigonometric polynomials on T^d, d = 2, 3) of the identities of NOTES-2b:

(I)   i u_t + Delta u = V(rho) u, rho = |u|^2, G' = 2 V V' rho:
      d/dt [ ||u_t||^2 - 1/2 int V'(rho)|grad rho|^2 - int G(rho) ]
          = 2 int V'(rho) rho_t |grad u|^2 + 1/2 int V''(rho) rho_t |grad rho|^2 .

(II)  E_k = ||grad^k u||^2 + Re int V'(rho) u^2 conj(v.v),  v = grad^{k-1} u (full tensor), w = grad^k u,
      R_k = grad^k(V u) - V w - V' u (u conj(w) + conj(u) w):
      dE_k/dt = 2 Im int R_k . conj(w) - 2 Im int grad(V' u^2) . (conj v . grad conj v)
                + Re int (V' u^2)_t conj(v.v) - 2 Im int V' u^2 conj(v) . conj(grad^{k-1}(V u)) .

The time derivative is computed from the equation, the integral is the zero Fourier coefficient. No rounding.
"""
import itertools
import random
from fractions import Fraction as Fr


class C:
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fr(a)
        self.b = Fr(b)

    def __add__(s, o):
        return C(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return C(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        if isinstance(o, (int, Fr)):
            return C(s.a * o, s.b * o)
        return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    def conj(s):
        return C(s.a, -s.b)

    def zero(s):
        return s.a == 0 and s.b == 0

    def __repr__(s):
        return "(%s+%si)" % (s.a, s.b)


I = C(0, 1)


class T:
    """trigonometric polynomial: dict k -> coefficient"""

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if not v.zero()}

    def __add__(s, o):
        r = dict(s.d)
        for k, v in o.d.items():
            r[k] = r[k] + v if k in r else v
        return T(r)

    def __sub__(s, o):
        return s + o.scale(C(-1))

    def __mul__(s, o):
        r = {}
        for k, v in s.d.items():
            for l, w in o.d.items():
                m = tuple(x + y for x, y in zip(k, l))
                p = v * w
                r[m] = r[m] + p if m in r else p
        return T(r)

    def scale(s, c):
        return T({k: v * c for k, v in s.d.items()})

    def conj(s):
        return T({tuple(-x for x in k): v.conj() for k, v in s.d.items()})

    def dx(s, j):
        return T({k: v * C(0, k[j]) for k, v in s.d.items()})

    def lap(s):
        return T({k: v * C(-sum(x * x for x in k)) for k, v in s.d.items()})

    def mean(s, dim):
        return s.d.get((0,) * dim, C(0))


def const(c, dim):
    return T({(0,) * dim: C(c)})


def polyval(coef, x, dim):
    r = const(0, dim)
    for c in reversed(coef):
        r = r * x + const(c, dim)
    return r


def deriv(coef):
    return [i * c for i, c in enumerate(coef)][1:] or [Fr(0)]


def integrate(coef):
    return [Fr(0)] + [Fr(c) / (i + 1) for i, c in enumerate(coef)]


def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += Fr(x) * y
    return r


def rand_u(dim, nmodes, K):
    d = {}
    while len(d) < nmodes:
        k = tuple(random.randint(-K, K) for _ in range(dim))
        d[k] = C(random.randint(-3, 3), random.randint(-3, 3))
    return T(d)


def grads(f, order, dim):
    """full tensor of derivatives: list over index tuples"""
    out = {(): f}
    for _ in range(order):
        new = {}
        for idx, g in out.items():
            for j in range(dim):
                new[idx + (j,)] = g.dx(j)
        out = new
    return out


def dot(A, B, dim):
    r = const(0, dim)
    for k in A:
        r = r + A[k] * B[k]
    return r


class Jet:
    """first order jet in time: value and time derivative, for exact d/dt"""

    def __init__(s, v, t):
        s.v, s.t = v, t

    def __add__(s, o):
        return Jet(s.v + o.v, s.t + o.t)

    def __sub__(s, o):
        return Jet(s.v - o.v, s.t - o.t)

    def __mul__(s, o):
        return Jet(s.v * o.v, s.t * o.v + s.v * o.t)

    def conj(s):
        return Jet(s.v.conj(), s.t.conj())

    def dx(s, j):
        return Jet(s.v.dx(j), s.t.dx(j))

    def scale(s, c):
        return Jet(s.v.scale(c), s.t.scale(c))


def jconst(c, dim):
    return Jet(const(c, dim), const(0, dim))


def jpoly(coef, x, dim):
    r = jconst(0, dim)
    for c in reversed(coef):
        r = r * x + jconst(c, dim)
    return r


def test(dim, V, nmodes, K, kmax):
    u = rand_u(dim, nmodes, K)
    V1, V2 = deriv(V), deriv(deriv(V))
    G = integrate([2 * c for c in pmul(pmul(V, V1), [0, 1])])
    rho = u * u.conj()
    Vr = polyval(V, rho, dim)
    ut = (u.lap() - Vr * u).scale(I)
    # second time derivative
    rhot = ut * u.conj() + u * ut.conj()
    V1r, V2r = polyval(V1, rho, dim), polyval(V2, rho, dim)
    utt = (ut.lap() - Vr * ut - V1r * rhot * u).scale(I)
    ju, jut = Jet(u, ut), Jet(ut, utt)
    jrho = ju * ju.conj()
    # ---- identity I
    dens = jut * jut.conj()
    for j in range(dim):
        dr = jrho.dx(j)
        dens = dens - (jpoly(V1, jrho, dim) * dr * dr).scale(C(Fr(1, 2)))
    dens = dens - jpoly(G, jrho, dim)
    lhs = dens.t.mean(dim)
    gu2 = const(0, dim)
    gr2 = const(0, dim)
    for j in range(dim):
        gu2 = gu2 + u.dx(j) * u.dx(j).conj()
        gr2 = gr2 + rho.dx(j) * rho.dx(j)
    rhs = (V1r * rhot * gu2).scale(C(2)) + (V2r * rhot * gr2).scale(C(Fr(1, 2)))
    ok1 = (lhs - rhs.mean(dim)).zero()
    res = [ok1]
    # ---- identity II
    for k in range(2, kmax + 1):
        jw = grads(ju, k, dim)
        jv = grads(ju, k - 1, dim)
        jq = jpoly(V1, jrho, dim) * ju * ju
        E = jconst(0, dim)
        for idx in jw:
            E = E + jw[idx] * jw[idx].conj()
        S = jconst(0, dim)
        for idx in jv:
            S = S + jv[idx].conj() * jv[idx].conj()
        Q = jq * S
        dE = E.t.mean(dim).a + Q.t.mean(dim).a      # Re
        w = grads(u, k, dim)
        v = grads(u, k - 1, dim)
        F = Vr * u
        gF = grads(F, k, dim)
        gF1 = grads(F, k - 1, dim)
        q = V1r * u * u
        t1 = const(0, dim)
        for idx in w:
            wb = w[idx].conj()
            R = gF[idx] - Vr * w[idx] - V1r * u * (u * wb + u.conj() * w[idx])
            t1 = t1 + R * wb
        t2 = const(0, dim)
        for j in range(dim):
            s = const(0, dim)
            for idx in v:
                vb = v[idx].conj()
                s = s + vb * vb.dx(j)
            t2 = t2 + q.dx(j) * s
        vv = const(0, dim)
        t4 = const(0, dim)
        for idx in v:
            vb = v[idx].conj()
            vv = vv + vb * vb
            t4 = t4 + vb * gF1[idx].conj()
        t3 = jq.t * vv
        t4 = q * t4
        r = 2 * t1.mean(dim).b - 2 * t2.mean(dim).b + t3.mean(dim).a - 2 * t4.mean(dim).b
        res.append(dE == r)
    return res


if __name__ == "__main__":
    random.seed(20261230)
    for dim, V, nm, K, kmax, reps in [
        (1, [0, 1], 4, 3, 5, 5),
        (1, [1, -2, 1], 3, 3, 4, 3),
        (2, [0, 1], 4, 2, 3, 5),
        (2, [0, -1], 4, 2, 3, 3),
        (2, [0, 0, 1], 3, 2, 3, 3),
        (2, [0, 3, -1, 2], 3, 1, 2, 2),
        (3, [0, 1], 4, 1, 3, 3),
        (3, [0, 0, 1], 3, 1, 2, 2),
    ]:
        out = [test(dim, [Fr(c) for c in V], nm, K, kmax) for _ in range(reps)]
        print("d=%d V=%s: identity I and II (k=2..%d):" % (dim, V, kmax), all(all(r) for r in out), out[0])
