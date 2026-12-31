"""Exact checks (Gaussian rationals) of the algebraic identities that Sections 5 and 6 use:
(3.1)-(3.3), (4.3), (4.13), the derivative of the phase in 5.2, the chain rule (5.9),
and the ratio identity in the proof of Lemma 5.1."""
from fractions import Fraction as F
import random

class G:
    __slots__ = ("x", "y")
    def __init__(s, x, y=0): s.x, s.y = F(x), F(y)
    def __add__(s, o): o = c(o); return G(s.x+o.x, s.y+o.y)
    __radd__ = __add__
    def __neg__(s): return G(-s.x, -s.y)
    def __sub__(s, o): o = c(o); return G(s.x-o.x, s.y-o.y)
    def __rsub__(s, o): return c(o)-s
    def __mul__(s, o): o = c(o); return G(s.x*o.x-s.y*o.y, s.x*o.y+s.y*o.x)
    __rmul__ = __mul__
    def __truediv__(s, o):
        o = c(o); n = o.x*o.x+o.y*o.y
        return s*G(o.x/n, -o.y/n)
    def __rtruediv__(s, o): return c(o)/s
    def __eq__(s, o): o = c(o); return s.x == o.x and s.y == o.y
def c(o): return o if isinstance(o, G) else G(o)

random.seed(1)
def r(): return G(F(random.randint(-50, 50), random.randint(1, 20)), F(random.randint(-50, 50), random.randint(1, 20)))

class M:  # g(z) = q - c/(z-p)
    def __init__(s, q, p, k): s.q, s.p, s.k = q, p, k
    def __call__(s, z): return s.q - s.k/(z-s.p)
    def d(s, z): return s.k/((z-s.p)*(z-s.p))
    def inv(s): return M(s.p, s.q, s.k)
    def __mul__(s, t):  # (3.3)
        return M(s.q - s.k/(t.q-s.p), t.p - t.k/(s.p-t.q), s.k*t.k/((t.q-s.p)*(t.q-s.p)))

ok = 0
for _ in range(3000):
    try:
        g, h, k = M(r(), r(), r()), M(r(), r(), r()), M(r(), r(), r())
        z, w, p = r(), r(), r()
        gh = g*h
        assert gh(z) == g(h(z)) and gh.d(z) == g.d(h(z))*h.d(z)
        assert g.inv()(g(z)) == z
        assert g(z)-g(w) == g.k*(z-w)/((z-g.p)*(w-g.p))
        # (4.3)
        A = g
        assert (A(z)-A(w))*(A(z)-A(w)) == A.d(z)*A.d(w)*(z-w)*(z-w)
        assert (A(z)-A(w))/((A(z)-A(p))*(A(w)-A(p))) == (z-w)/((z-p)*(w-p))/A.d(p)
        # (4.13)
        X, X1, X2, y = r(), r(), r(), r()
        M1 = lambda t: (X-X1)*(t-X2)/((t-X1)*(X-X2))
        dM1 = (X-X1)*(X2-X1)/((X-X2)*(y-X1)*(y-X1))
        assert M1(y)-1 == (y-X)*(X2-X1)/((y-X1)*(X-X2))
        assert dM1/(M1(y)-1) == (X-X1)/((y-X)*(y-X1))
        # phase derivative 5.2
        assert 2/(y-X)-2/(y-X1) == 2*(X-X1)/((y-X)*(y-X1))
        # Lemma 5.1: zeta(b)/zeta(b~) = kappa^2 (1+(p-p~)/(X-p))^2, kappa^2 = c/c~
        a, b, bt = g, h, k
        ab, abt = a*b, a*bt
        lhs = ab.d(z)/abt.d(z)
        s1 = 1+(ab.p-abt.p)/(z-ab.p)
        assert lhs == ab.k/abt.k*s1*s1
        # chain rule (5.9): (a c b d)'(z)
        abc = (g*h)*k
        assert abc.d(z) == g.d(h(k(z)))*h.d(k(z))*k.d(z)
        ok += 1
    except ZeroDivisionError:
        pass
print("random exact tests passed:", ok)
