"""flint.py -- replacement of python-flint.  Only Python integers are used.
arb  = interval [lo, hi]*2^-P (integers lo <= hi, outward rounding, P fixed);   fmpq = fractions.Fraction with .p, .q
Every operation with an operand that is not int, fmpq or arb (in particular with a float) raises TypeError."""
from fractions import Fraction

P = 520
ONE = 1 << P


class _Ctx:
    prec = 53


ctx = _Ctx()
COUNT = {"mul": 0, "div": 0, "exp": 0, "cmp": 0}


def _int(x):
    if type(x) is not int:
        raise TypeError(f"int expected, got {type(x)}")
    return x


class fmpq:
    __slots__ = ("v",)

    def __init__(self, p=0, q=1):
        self.v = (p.v if type(p) is fmpq else Fraction(_int(p)))/(q.v if type(q) is fmpq else Fraction(_int(q)))

    p = property(lambda s: s.v.numerator)
    q = property(lambda s: s.v.denominator)

    @staticmethod
    def _c(x):
        if type(x) is fmpq:
            return x.v
        if type(x) is int:
            return Fraction(x)
        if type(x) is arb:
            return None
        raise TypeError(f"operand {type(x)}")

    def _b(self, x, f):
        y = self._c(x)
        if y is None:
            return NotImplemented
        r = fmpq.__new__(fmpq)
        r.v = f(self.v, y)
        return r

    def __add__(s, x): return s._b(x, lambda a, b: a+b)
    __radd__ = __add__
    def __sub__(s, x): return s._b(x, lambda a, b: a-b)
    def __rsub__(s, x): return s._b(x, lambda a, b: b-a)
    def __mul__(s, x): return s._b(x, lambda a, b: a*b)
    __rmul__ = __mul__
    def __truediv__(s, x): return s._b(x, lambda a, b: a/b)
    def __rtruediv__(s, x): return s._b(x, lambda a, b: b/a)
    def __neg__(s): return s._b(0, lambda a, b: -a)
    def __abs__(s): return s._b(0, lambda a, b: abs(a))
    def _cmp(s, x, f):
        y = s._c(x)
        return NotImplemented if y is None else f(s.v, y)
    def __eq__(s, x): return s._cmp(x, lambda a, b: a == b)
    def __ne__(s, x): return s._cmp(x, lambda a, b: a != b)
    def __lt__(s, x): return s._cmp(x, lambda a, b: a < b)
    def __le__(s, x): return s._cmp(x, lambda a, b: a <= b)
    def __gt__(s, x): return s._cmp(x, lambda a, b: a > b)
    def __ge__(s, x): return s._cmp(x, lambda a, b: a >= b)
    def __hash__(s): return hash(s.v)
    def __str__(s): return str(s.v)
    __repr__ = __str__
    def __bool__(s): return s.v != 0


def _exp_point(n, up):
    """bound for exp(n/2^P): upper if up, else lower"""
    k = 0
    a = abs(n)
    while a >> k > ONE >> 8:
        k += 1
    G = 64                                                        # guard bits
    S = P+G
    # exp(a/2^k): Taylor with truncation; terms all >= 0
    x_lo, x_hi = (a << G) >> k, -((-(a << G)) >> k)
    lo = hi = t_lo = t_hi = 1 << S
    n_ = 0
    while t_hi > 1:
        n_ += 1
        t_lo = ((t_lo*x_lo) >> S)//n_
        t_hi = -((-(-((-t_hi*x_hi) >> S)))//n_)
        lo += t_lo
        hi += t_hi
    hi += 2                                                       # rest <= t_hi (ratio < 1/2)
    for _ in range(k):
        lo = (lo*lo) >> S
        hi = -((-hi*hi) >> S)
    if n >= 0:
        return -((-hi) >> G) if up else lo >> G
    return -((-(1 << (2*S)))//lo >> G) if up else ((1 << (2*S))//hi) >> G


class arb:
    __slots__ = ("lo", "hi")

    def __init__(self, x=0, rad=None):
        a = self._c(x)
        self.lo, self.hi = a.lo, a.hi
        if rad is not None:
            r = self._c(rad)
            m = max(abs(r.lo), abs(r.hi))
            self.lo -= m
            self.hi += m

    @staticmethod
    def _n(lo, hi):
        r = arb.__new__(arb)
        r.lo, r.hi = lo, hi
        return r

    @staticmethod
    def _c(x):
        t = type(x)
        if t is arb:
            return x
        if t is int:
            return arb._n(x << P, x << P)
        if t is fmpq:
            p, q = x.v.numerator, x.v.denominator
            return arb._n((p << P)//q, -((-p << P)//q))
        raise TypeError(f"operand {t}")

    def __add__(s, x):
        x = s._c(x)
        return s._n(s.lo+x.lo, s.hi+x.hi)
    __radd__ = __add__

    def __sub__(s, x):
        x = s._c(x)
        return s._n(s.lo-x.hi, s.hi-x.lo)

    def __rsub__(s, x):
        return s._c(x)-s

    def __neg__(s):
        return s._n(-s.hi, -s.lo)

    def __mul__(s, x):
        COUNT["mul"] += 1
        if type(x) is int:
            return s._n(s.lo*x, s.hi*x) if x >= 0 else s._n(s.hi*x, s.lo*x)
        x = s._c(x)
        a, b, c, d = s.lo, s.hi, x.lo, x.hi
        p = (a*c, a*d, b*c, b*d)
        return s._n(min(p) >> P, -((-max(p)) >> P))
    __rmul__ = __mul__

    def __truediv__(s, x):
        COUNT["div"] += 1
        if type(x) is int and x > 0:
            return s._n(s.lo//x, -((-s.hi)//x))
        x = s._c(x)
        if x.lo <= 0 <= x.hi:
            raise ArithmeticError("division by an interval that contains 0")
        i = s._n(ONE*ONE//x.hi, -((-ONE*ONE)//x.lo))
        return s*i

    def __rtruediv__(s, x):
        return s._c(x)/s

    def __pow__(s, n):
        _int(n)
        if n < 0:
            raise TypeError("negative exponent")
        r = s._c(1)
        for _ in range(n):
            r = r*s
        return r

    def exp(s):
        COUNT["exp"] += 1
        return s._n(_exp_point(s.lo, False), _exp_point(s.hi, True))

    def union(s, x):
        if type(x) is not arb:
            raise TypeError
        return s._n(min(s.lo, x.lo), max(s.hi, x.hi))

    def upper(s): return s._n(s.hi, s.hi)
    def lower(s): return s._n(s.lo, s.lo)
    def abs_upper(s):
        m = max(abs(s.lo), abs(s.hi))
        return s._n(m, m)
    def abs_lower(s):
        m = 0 if s.lo <= 0 <= s.hi else min(abs(s.lo), abs(s.hi))
        return s._n(m, m)
    def contains(s, x):
        x = s._c(x)
        return s.lo <= x.lo and x.hi <= s.hi if type(x) is arb and x.lo == x.hi else not (x.hi < s.lo or x.lo > s.hi)

    def __lt__(s, x):
        COUNT["cmp"] += 1
        return s.hi < s._c(x).lo
    def __le__(s, x):
        COUNT["cmp"] += 1
        return s.hi <= s._c(x).lo
    def __gt__(s, x):
        COUNT["cmp"] += 1
        return s.lo > s._c(x).hi
    def __ge__(s, x):
        COUNT["cmp"] += 1
        return s.lo >= s._c(x).hi
    def __eq__(s, x):
        raise TypeError("== is not a certified comparison")
    __hash__ = None

    def str(s, n=15, **k):
        """decimal enclosure [mid +/- rad] with about n digits, rounded outwards"""
        m, r = s.lo+s.hi, s.hi-s.lo                                # units 2^-(P+1)
        if m == 0 and r == 0:
            return "0"
        e = 0
        big = max(abs(m), r)
        D = Fraction(big, 2*ONE)
        while D >= 10:
            D /= 10; e += 1
        while D < 1:
            D *= 10; e -= 1
        unit = Fraction(10)**(e-n+1)
        M = Fraction(m, 2*ONE)
        q = round(M/unit)
        err = Fraction(r, 2*ONE)+abs(M-q*unit)
        # error with 3 digits, rounded up
        if err == 0:
            return f"[{q}e{e-n+1}]"
        f = 0
        E = err
        while E >= 10:
            E /= 10; f += 1
        while E < 1:
            E *= 10; f -= 1
        E3 = -((-E*100).__floor__())
        return f"[{q}e{e-n+1} +/- {E3}e{f-2}]"
