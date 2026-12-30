"""Symbolic checks for Section 3.2 and Theorem E, part 2.

All identities are identities of rational functions in the parameters; they are
checked with sympy (exact arithmetic), for d = 1 and d = 2.
A group element acts by  (G_p k)(x) = e^{i(theta + w.x + beta|x|^2)} mu^{d/2} k(mu (x-a)).
"""
import sympy as sp

R = sp.Rational


def vec(name, d):
    return sp.Matrix([sp.Symbol(f"{name}{i+1}", real=True) for i in range(d)])


def dot(u, v):
    return sum(u[i] * v[i] for i in range(len(u)))


def compose(p, q):
    """G_p G_q = G_{compose(p,q)}; derived in the audit by hand."""
    th, mu, a, w, be = p
    th1, mu1, a1, w1, be1 = q
    return (
        th + th1 - mu * dot(w1, a) + be1 * mu**2 * dot(a, a),
        mu * mu1,
        a + a1 / mu,
        w + mu * w1 - 2 * be1 * mu**2 * a,
        be + mu**2 * be1,
    )


def phase_arg(p, x):
    """phase of G_p k at x, and the argument of k."""
    th, mu, a, w, be = p
    return th + dot(w, x) + be * dot(x, x), mu * (x - a)


def zero(e):
    """exact test for a rational function: the numerator over a common denominator is 0."""
    if isinstance(e, sp.MatrixBase):
        return all(zero(c) for c in e)
    num, den = sp.fraction(sp.together(e))
    return sp.expand(num) == 0


def check(name, cond):
    print(("ok   " if cond else "FAIL ") + name, flush=True)
    assert cond, name


def params(suffix, d):
    return (
        sp.Symbol("theta" + suffix, real=True),
        sp.Symbol("mu" + suffix, positive=True),
        vec("a" + suffix + "_", d),
        vec("w" + suffix + "_", d),
        sp.Symbol("beta" + suffix, real=True),
    )


def TT(p):
    th, mu, a, w, be = p
    return 1 / (mu**2 - 4 * be) - 1


def nu(p):
    th, mu, a, w, be = p
    return mu / (mu**2 - 4 * be)


def x0(p):
    th, mu, a, w, be = p
    T1 = 1 / (mu**2 - 4 * be)
    return 2 * w * T1 + a * (1 + 4 * be * T1)


def vel(p):
    th, mu, a, w, be = p
    return 2 * w + 4 * be * a


def pt(p, s):
    th, mu, a, w, be = p
    g = 1 + 4 * be * s
    return (th - dot(w, w) * s / g, mu / g, 2 * w * s + a * g, w / g, be / g)


def tprime(p, s):
    th, mu, a, w, be = p
    return -1 + mu**2 * s / (1 + 4 * be * s)


for d in (1, 2):
    print(f"--- d = {d}")
    x = vec("x", d)
    p, q, r = params("", d), params("p", d), params("q", d)
    # composition law
    ph1, y1 = phase_arg(p, x)
    ph2, y2 = phase_arg(q, y1)
    ph, y = phase_arg(compose(p, q), x)
    check("composition: phase", zero(ph1 + ph2 - ph))
    check("composition: argument", zero(y2 - y))
    # associativity
    c1, c2 = compose(compose(p, q), r), compose(p, compose(q, r))
    check("associativity", all(zero(u - v) for u, v in zip(c1, c2)))
    # inverse
    th, mu, a, w, be = p
    bi = -be / mu**2
    mi = 1 / mu
    ai = -mu * a
    # w + mu w' - 2 beta' mu^2 a = 0
    wi = (-w + 2 * bi * mu**2 * a) / mu
    thi = -(th - mu * dot(wi, a) + bi * mu**2 * dot(a, a))
    e = compose(p, (thi, mi, ai, wi, bi))
    check("inverse", zero(e[0]) and zero(e[1] - 1) and zero(e[2]) and zero(e[3]) and zero(e[4]))

    # the three transformations of Lemma 4: compose phases and arguments
    s = sp.Symbol("s", real=True)
    g = 1 + 4 * be * s
    # third line: e^{i theta + i w.x - i|w|^2 s} U2(s, x-2ws)
    X = x - 2 * w * s
    phase = th + dot(w, x) - dot(w, w) * s + 4 * be * dot(X, X) / (4 * g)
    s2 = s / g
    X2 = X / g
    # first line: mu^{d/2} u(mu^2 s2 - 1, mu (X2 - a)); amplitude g^{-d/2} mu^{d/2}
    targ, xarg = -1 + mu**2 * s2, mu * (X2 - a)
    pp = pt(p, s)
    ph3, y3 = phase_arg(pp, x)
    check("(19): phase", zero(phase - ph3))
    check("(19): argument", zero(xarg - y3))
    check("(19): amplitude mu(t)=mu/g", zero(pp[1] - mu / g))
    check("(19): t'", zero(targ - tprime(p, s)))
    T = TT(p)
    check("t'(T)=0", zero(tprime(p, 1 + T)))
    check("-t' = (mu^2-4b)(T-t)/g", zero(-tprime(p, s) - (mu**2 - 4 * be) * (T - (s - 1)) / g))
    check("dt'/dt = (mu/g)^2", zero(sp.diff(tprime(p, s), s) - (mu / g) ** 2))
    check("x(T)=x0", zero(pt(p, 1 + T)[2] - x0(p)))
    check("lambda=(T-t)/nu", zero(-tprime(p, s) * g / mu - (T - (s - 1)) / nu(p)))
    check("velocity", zero(sp.diff(pp[2], s) - vel(p)))
    # (24)
    N, V, X0 = nu(p), vel(p), x0(p)
    check("(24) mu", zero(N / (1 + T) - mu))
    check("(24) 4beta", zero(mu**2 - 1 / (1 + T) - 4 * be))
    check("(24) a", zero(X0 - (1 + T) * V - a))
    check("(24) w", zero((V - 4 * be * a) / 2 - w))
    # phase gradient of S~_p in the variable y, uniform bound: w(t)+2beta(t)x - mu(t) y/2
    # q(t1) of Theorem E part 2:  S(t1) = G_q S(-1)
    L = sp.Symbol("L", positive=True)
    qq = (1 / L - 1, 1 / L, sp.zeros(d, 1), sp.zeros(d, 1), (1 / L**2 - 1 / L) / 4)
    phq, yq = phase_arg(qq, x)
    # S(-1)(y): Q(y), phase 1-|y|^2/4;  S(-L)(x): Q(x/L), phase 1/L-|x|^2/(4L)
    check("S(t1)=G_q S(-1): phase", zero(phq + 1 - dot(yq, yq) / 4 - (1 / L - dot(x, x) / (4 * L))))
    check("S(t1)=G_q S(-1): argument", zero(yq - x / L))
    # time translation
    h = sp.Symbol("h", real=True)
    Lh = -tprime(p, h)
    qh = (1 / Lh - 1, 1 / Lh, sp.zeros(d, 1), sp.zeros(d, 1), (1 / Lh**2 - 1 / Lh) / 4)
    phat = compose(pt(p, h), qh)
    check("T(p^)=T-h", zero(TT(phat) - (T - h)))
    check("x0(p^)=x0", zero(x0(phat) - X0))
    check("nu(p^)=nu", zero(nu(phat) - N))
    check("v(p^)=v", zero(vel(phat) - V))
    check("p^ at h=0 is p", all(zero((u - v).subs(h, 0)) for u, v in zip(phat, p)))
    # local flow property of S~: phat for h1 then h2 equals phat for h1+h2 (consistency)
    h2 = sp.Symbol("h2", real=True)

    def hat(p, h):
        Lh = -tprime(p, h)
        qh = (1 / Lh - 1, 1 / Lh, sp.zeros(d, 1), sp.zeros(d, 1), (1 / Lh**2 - 1 / Lh) / 4)
        return compose(pt(p, h), qh)

    # semigroup property of p -> p^ (exact rational arithmetic at random rational points)
    import random
    random.seed(d)
    ok = True
    for _ in range(20):
        rq = lambda n: sp.Rational(random.randint(-n, n), 100)
        P0 = (rq(100), 1 + rq(10), sp.Matrix([rq(20) for _ in range(d)]),
              sp.Matrix([rq(20) for _ in range(d)]), rq(5))
        h1v, h2v = rq(10), rq(10)
        lhs, rhs = hat(hat(P0, h1v), h2v), hat(P0, h1v + h2v)
        ok = ok and all(zero(u - v) for u, v in zip(lhs, rhs))
    check("(p^)^ = p^ for h1+h2 (20 random rational points)", ok)
    # Section 5.1, formula (26) for a general initial time t1=-L
    T1 = L / (mu**2 - 4 * be * L)
    sT = T1
    gT = 1 + 4 * be * sT
    check("(26): t'(T)=0", zero(-L + mu**2 * sT / gT))
print("all symbolic checks passed")
