"""
Tests of (4.2), (4.3), Lemma 4.1, Lemma 4.2, Lemma 4.3 with exact coefficients (norms in double precision).
General s, not only s = 1/1000, because the proofs only use 0 < s < 1 and (4.4).
"""
from alg import *
import random, math, sys
import mpmath as mp
mp.mp.prec = 80


def lg(fr):
    return mp.mpf(fr.numerator) / mp.mpf(fr.denominator)


def absf(q):
    return mp.sqrt(lg(q.a * q.a + q.b * q.b))

rng = random.Random(12345)


def check_mul_and_bracket(trials=60):
    for _ in range(trials):
        N = rng.choice([1, 2, 3])
        vs = Fr(1, rng.randint(2, 50))
        Is = [Fr(rng.randint(1, 20), rng.randint(1, 20)) for _ in range(N)]
        F = randseries(N, rng, 3, 2, 2)
        G = randseries(N, rng, 3, 2, 2)
        if not F or not G:
            continue
        # products
        A = topoly(mul(F, G, vs), vs)
        FP, GP = topoly(F, vs), topoly(G, vs)
        B = {}
        for (a, b), f in FP.items():
            for (c, d), g in GP.items():
                key = (tuple(x + y for x, y in zip(a, c)), tuple(x + y for x, y in zip(b, d)))
                B[key] = B.get(key, Q(0)) + f * g
        B = {k: v for k, v in B.items() if not v.iszero()}
        assert A == B, "product"
        # brackets
        A = topoly(pb(F, G, Is, vs), vs)
        B = pbpoly(FP, GP, Is, vs)
        assert A == B, "bracket"
    print("product (4.2) and bracket (4.3): ok")


# ---- norms -----------------------------------------------------------------------------------

class Setup:
    def __init__(self, N, s, rng):
        self.N = N
        self.s = s
        self.vs_max = (1 - mp.exp(-mp.mpf(s))) ** (1 / mp.mpf(s))
        # varsigma with varsigma^s <= 1-e^{-s}: a dyadic number just below the bound, or smaller
        e = int(mp.floor(mp.log(self.vs_max, 2)))
        man = int(mp.floor(self.vs_max * mp.mpf(2) ** (-e + 10)))
        self.vs = Fr(man, 2 ** (-e + 10)) * rng.choice([Fr(1), Fr(1), Fr(9, 10), Fr(1, 100)])
        assert lg(self.vs) ** mp.mpf(s) <= 1 - mp.exp(-mp.mpf(s))
        self.I = [Fr(1, rng.choice([1, 2, 5, 10, 100, 10 ** 4, 10 ** 6])) for _ in range(N)]
        self.beta = [rng.choice([1.0, 1.0, 1.5, 3.0, 20.0, 1e3]) for _ in range(N)]
        self.kap = [rng.choice([1.0, 1.0, 2.0, 7.0]) for _ in range(N)]
        self.low = rng.randint(0, N)
        self.J = self.low

    def cls(self, l):
        lo = tuple(l[: self.low])
        return (lo, sum(l[self.low:]), sum((j + 1) * l[j] for j in range(self.low, self.N)))

    def lx(self, x):
        t, k = x
        l = [0] * self.N
        if t == "z":
            l[k] = 1
        if t == "zb":
            l[k] = -1
        return tuple(l)

    def w(self, mu, sig):
        l, m = mu
        r = 1.0
        for j in range(self.N):
            r *= mp.mpf(math.exp(sig) * self.beta[j]) ** (self.s * (abs(l[j]) + 2 * m[j]))
        return r

    def W(self, k, mu):
        l, m = mu
        r = 1.0
        for j in range(self.N):
            if l[j] != 0 or m[j] != 0:
                r = max(r, float(self.I[k] / self.I[j]) ** (self.s / 2))
        return r

    def subcls(self, c, l):
        return tuple(a - b for a, b in zip(c[0], self.cls(l)[0])), c[1] - self.cls(l)[1], c[2] - self.cls(l)[2]

    def famnorm(self, w, sig):
        """[w]_sigma as class function"""
        out = {}
        for x, ser in w.items():
            t, k = x
            d = 2 if t == "y" else 1
            loc = {}
            for mu, c in ser.items():
                cc = self.subcls(self.cls(mu[0]), self.lx(x))
                loc[cc] = loc.get(cc, 0.0) + self.W(k, mu) * absf(c) ** self.s * self.w(mu, sig)
            pre = self.kap[k] ** self.s * self.beta[k] ** (-self.s * d)
            for cc, v in loc.items():
                out[cc] = max(out.get(cc, 0.0), pre * v)
        return out

    def hamnorm(self, G, sig):
        out = {}
        for k in range(self.N):
            loc = {}
            for mu, c in G.items():
                l, m = mu
                if l[k] == 0 and m[k] == 0:
                    continue
                cc = self.cls(l)
                loc[cc] = loc.get(cc, 0.0) + self.W(k, mu) * absf(c) ** self.s * self.w(mu, sig)
            pre = self.kap[k] ** self.s * float(self.I[k]) ** (-self.s) * self.beta[k] ** (-2 * self.s)
            for cc, v in loc.items():
                out[cc] = max(out.get(cc, 0.0), pre * v)
        return out


def cadd(a, b):
    return (tuple(x + y for x, y in zip(a[0], b[0])), a[1] + b[1], a[2] + b[2])


def conv(u, v):
    out = {}
    for a, x in u.items():
        for b, y in v.items():
            c = cadd(a, b)
            out[c] = out.get(c, 0.0) + x * y
    return out


def leq(u, v, tol=1e-9):
    worst = 0.0
    for c, x in u.items():
        y = v.get(c, 0.0)
        if x > y * (1 + tol) + 1e-300:
            return False, (c, x, y)
        if y > 0:
            worst = max(worst, x / y)
    return True, worst


def test_41(trials=4000):
    worst = 0
    for _ in range(trials):
        N = rng.choice([1, 2, 3])
        s = rng.choice([0.001, 0.05, 0.3, 0.7, 0.99])
        S = Setup(N, s, rng)
        sig = rng.uniform(0.5, 1.0)
        mu, nu = randmono(N, rng, 5, 2), randmono(N, rng, 5, 2)
        P = mul({mu: Q(1)}, {nu: Q(1)}, S.vs)
        lhs = sum(absf(v) ** s * S.w(k, sig) for k, v in P.items())
        rhs = S.w(mu, sig) * S.w(nu, sig)
        assert lhs <= rhs * (1 + 1e-9), (lhs, rhs, mu, nu, s)
        worst = max(worst, lhs / rhs)
        for (l, m), v in P.items():
            assert v.b == 0 and v.a > 0
            for j in range(N):
                if l[j] or m[j]:
                    assert mu[0][j] or mu[1][j] or nu[0][j] or nu[1][j]
    print("Lemma 4.1 ok, worst ratio", worst)


def test_42(trials=400):
    w1 = w2 = 0
    for _ in range(trials):
        N = rng.choice([1, 2, 3])
        s = rng.choice([0.001, 0.05, 0.3, 0.7, 0.99])
        S = Setup(N, s, rng)
        delta = rng.choice([0.01, 0.1, 0.3, 0.5])
        sig = rng.uniform(0.5, 1.0 - delta)
        F = randseries(N, rng, rng.randint(1, 6), 4, 3)
        if not F:
            continue
        X = XF(F, S.I, S.vs)
        a = S.famnorm(X, sig)
        b = S.hamnorm(F, sig + delta)
        ok, r = leq(a, {c: 2 / delta * v for c, v in b.items()})
        assert ok, r
        w1 = max(w1, r)
        ok, r = leq(S.hamnorm(F, sig), {c: 4 * v for c, v in a.items()})
        assert ok, r
        w2 = max(w2, r)
    print("Lemma 4.2 ok, worst ratios", w1, w2)


def test_43(trials=150):
    w1 = w2 = w3 = 0
    for tr in range(trials):
        N = rng.choice([1, 2])
        s = rng.choice([0.001, 0.05, 0.3, 0.7, 0.99])
        S = Setup(N, s, rng)
        delta = rng.choice([0.05, 0.1, 0.3, 0.5])
        sig = rng.uniform(0.5, 1.0 - delta)
        keys = [(t, k) for t in ("z", "zb", "y") for k in range(N)]
        size = Fr(1, rng.choice([1, 3, 10, 1000]))
        u = {x: randseries(N, rng, rng.randint(1, 2), 1, 1, size) for x in keys}
        w = {x: randseries(N, rng, rng.randint(1, 2), 2, 1) for x in keys}
        comp = {x: subst(w[x], u, S.vs) for x in keys}
        diff = {x: add(comp[x], w[x], -1) for x in keys}
        ub = S.famnorm(u, sig)
        wb = S.famnorm(w, sig + delta)
        qmax = max([sum(abs(a) for a in mu[0]) + sum(mu[1]) for x in keys for mu in w[x]] + [0])
        zero = S.cls((0,) * N)
        term = {zero: 1.0}
        tot = {}
        tot1 = {}
        for q in range(qmax + 1):
            t = conv(term, wb)
            for c, v in t.items():
                tot[c] = tot.get(c, 0) + v
                if q >= 1:
                    tot1[c] = tot1.get(c, 0) + v
            term = {c: v / (s * delta) for c, v in conv(term, ub).items()}
        ok, r = leq(S.famnorm(comp, sig), tot)
        assert ok, r
        w1 = max(w1, r)
        ok, r = leq(S.famnorm(diff, sig), tot1)
        assert ok, (r, s, delta)
        w2 = max(w2, r)
        # u |> w
        tri = {x: trir(u[x], w, S.vs) for x in keys}
        rhs = {c: v / (s * delta) for c, v in conv(S.famnorm(w, sig), S.famnorm(u, sig + delta)).items()}
        ok, r = leq(S.famnorm(tri, sig), rhs)
        assert ok, r
        w3 = max(w3, r)
    print("Lemma 4.3 ok, worst ratios", w1, w2, w3)


if __name__ == "__main__":
    check_mul_and_bracket()
    test_41()
    test_42()
    test_43()
