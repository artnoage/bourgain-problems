# Lemma 14b: the recursion V_{r+1} = W B L V_r - 2r V_r B L W - (r+1) V_r W L B is compared with numerical derivatives
# of phi(s) = A(s,xi(s)) / B(s,xi(s)) on branches of a cubic and of a quartic curve, r <= 4, and the degrees are recorded.
import random
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
random.seed(4)
s, w = sp.symbols("s w")


def rnd(deg):
    return sum(sp.Rational(random.randint(-9, 9), random.randint(1, 5)) * s ** i * w ** j
               for i in range(deg + 1) for j in range(deg + 1 - i))


for name, P0, w0 in (("cubic", w ** 3 + s * w + s ** 2 - 2, 1.2), ("quartic", w ** 4 - s * w - 1 + s ** 3, 1.0)):
    assert sp.Poly(P0, s, w).is_irreducible
    W = sp.expand(sp.diff(P0, w))
    A, B = sp.expand(rnd(2)), sp.expand(rnd(2))

    def L(Fn):
        return sp.expand(W * sp.diff(Fn, s) - sp.diff(P0, s) * sp.diff(Fn, w))

    fP = sp.lambdify((s, w), P0, "mpmath")
    s0 = mp.mpf("0.31")

    def xi(t):
        # follow the branch from s0 by Newton's method (complex t near s0)
        x = mp.findroot(lambda z: fP(s0, z), w0)
        dfw = sp.lambdify((s, w), W, "mpmath")
        steps = 8
        for k in range(1, steps + 1):
            tt = s0 + (t - s0) * k / steps
            for _ in range(12):
                x = x - fP(tt, x) / dfw(tt, x)
        return x

    fA, fB = sp.lambdify((s, w), A, "mpmath"), sp.lambdify((s, w), B, "mpmath")
    phi = lambda t: fA(t, xi(t)) / fB(t, xi(t))
    rad, M = mp.mpf("0.01"), 64
    vals = [phi(s0 + rad * mp.expjpi(mp.mpf(2 * k) / M)) for k in range(M)]
    V = A
    for r in range(0, 5):
        num = mp.factorial(r) * sum(vals[k] * mp.expjpi(-mp.mpf(2 * k * r) / M) for k in range(M)) / M / rad ** r
        x0 = xi(s0)
        fV = sp.lambdify((s, w), V, "mpmath")
        fW = sp.lambdify((s, w), W, "mpmath")
        exact = fV(s0, x0) / (fW(s0, x0) ** (2 * r) * fB(s0, x0) ** (r + 1))
        err = abs(num - exact) / (1 + abs(exact))
        print("%-8s r=%d  deg V_r=%2d  relative difference %.1e" % (name, r, sp.Poly(V, s, w).total_degree(), float(err)))
        assert err < 1e-15
        V = sp.expand(W * B * L(V) - 2 * r * V * B * L(W) - (r + 1) * V * W * L(B))
