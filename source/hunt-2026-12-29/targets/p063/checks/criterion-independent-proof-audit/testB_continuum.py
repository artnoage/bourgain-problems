"""
Test B.  Continuum model in exact rational arithmetic.
E = finite union of rational intervals; beta piecewise affine with rational coefficients, slope k != -1 (so alpha' = 1+k != 0),
slope k = 0 allowed (atoms of beta_*(1_E dy)).  (alpha is only piecewise C^1 here; the identities (5)-(7) and the passage in
Lemma 3 (ii) use nothing about alpha' except (1), which holds.)

B1: identities (5), (6), (7) at random rational points; the x-integrals are computed by solving in x, the function m_S by
    solving the four conditions of its definition in y.
B2: continuity of w' -> F^A_{w'} in L^2 at exceptional base points w' = a - v:  from the right the distance tends to 0,
    from the left it need not.  (Second derivation of Lemma 3 (ii).)
"""
import random
from fractions import Fraction as Fr

random.seed(63)


def norm(I):
    I = sorted((a, b) for a, b in I if a < b)
    out = []
    for a, b in I:
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def inter(I, J):
    return norm([(max(a, c), min(b, d)) for a, b in I for c, d in J if max(a, c) < min(b, d)])


def meas(I):
    return sum((b - a for a, b in I), Fr(0))


def shift(I, t):
    return [(a + t, b + t) for a, b in I]


def refl(I):
    return norm([(-b, -a) for a, b in I])


def contains(S, u):
    return any(a <= u < b for a, b in S)


class Model:
    def __init__(self, pieces):
        self.p = pieces                     # list of (e, f, k, b): beta(y) = k y + b on [e, f)
        self.E = norm([(e, f) for e, f, _, _ in pieces])

    def pre(self, S, t=Fr(0)):
        """{y in E : beta(y) + t in S}, up to finitely many points; atoms are treated exactly."""
        out = []
        for e, f, k, b in self.p:
            if k == 0:
                if contains(S, b + t):
                    out.append((e, f))
            else:
                for c, d in S:
                    y1, y2 = (c - t - b) / k, (d - t - b) / k
                    lo, hi = min(y1, y2), max(y1, y2)
                    if max(lo, e) < min(hi, f):
                        out.append((max(lo, e), min(hi, f)))
        return norm(out)

    def m(self, S, z, s):
        """from the definition: y in E, y-z+s in E, beta(y)+z in S, beta(y-z+s) in S"""
        c1 = self.pre(S, z)                         # y in E, beta(y)+z in S
        c2 = shift(self.pre(S), z - s)              # y' = y - z + s in E, beta(y') in S  =>  y = y' + z - s
        return meas(inter(c1, c2))

    def Fsupp(self, A, w):
        """{x : w-x in E, w + beta(w-x) in A} solved in x, piece by piece"""
        out = []
        for e, f, k, b in self.p:
            xlo, xhi = w - f, w - e                 # x in (w-f, w-e]
            if k == 0:
                if contains(A, w + b):
                    out.append((xlo, xhi))
            else:                                    # w + k (w - x) + b in [c,d)
                for c, d in A:
                    x1, x2 = w - (c - w - b) / k, w - (d - w - b) / k
                    lo, hi = min(x1, x2), max(x1, x2)
                    if max(lo, xlo) < min(hi, xhi):
                        out.append((max(lo, xlo), min(hi, xhi)))
        return norm(out)


def rnd(lo, hi, den=12):
    return Fr(random.randint(lo * den, hi * den), den)


def random_model():
    cuts = sorted({rnd(-2, 2) for _ in range(random.randint(2, 7))})
    while len(cuts) < 2:
        cuts = sorted({rnd(-2, 2) for _ in range(5)})
    pieces = []
    for a, b in zip(cuts, cuts[1:]):
        if random.random() < 0.25:
            continue
        k = random.choice([Fr(0), Fr(0), Fr(1), Fr(-1, 2), Fr(-2), Fr(2, 3), Fr(-1, 3), Fr(-3, 2)])
        pieces.append((a, b, k, rnd(-1, 1)))
    if not pieces:
        a, b = cuts[0], cuts[1]
        pieces.append((a, b, Fr(0), rnd(-1, 1)))
    return Model(pieces)


def random_set():
    out = []
    for _ in range(random.randint(1, 5)):
        a = rnd(-4, 4)
        out.append((a, a + Fr(random.randint(1, 18), 12)))
    return norm(out)


def B1(trials):
    n = 0
    for _ in range(trials):
        M = random_model()
        A, B = random_set(), random_set()
        w, wp, s = rnd(-4, 4, 24), rnd(-4, 4, 24), rnd(-1, 1, 24)
        S, z = shift(A, -wp), w - wp
        Fw, Fwp = M.Fsupp(A, w), M.Fsupp(A, wp)
        for t in (s, -s, Fr(0)):
            assert meas(inter(Fw, shift(Fwp, t))) == M.m(S, z, t)
        # (7): INT D_sF_w D_sF_w'
        a = meas(inter(shift(Fw, s), shift(Fwp, s))) - meas(inter(shift(Fw, s), Fwp)) - meas(inter(Fw, shift(Fwp, s))) + meas(inter(Fw, Fwp))
        assert a == 2 * M.m(S, z, 0) - M.m(S, z, s) - M.m(S, z, -s)
        # base point 0
        assert M.m(A, w, s) == meas(inter(M.Fsupp(A, w), shift(M.Fsupp(A, Fr(0)), s)))
        assert 0 <= M.m(S, z, s) <= meas(M.E)
        # (5) with g = 1_B:  T(1_A,1_B)(x) = |{y in E: x+alpha(y) in A, x+y in B}|   (alpha(y) = (1+k) y + b)
        x = rnd(-4, 4, 24)
        ys = []
        for e, f, k, b in M.p:
            for c, d in A:
                y1, y2 = (c - x - b) / (1 + k), (d - x - b) / (1 + k)
                lo, hi = min(y1, y2), max(y1, y2)
                if max(lo, e) < min(hi, f):
                    ys.append((max(lo, e), min(hi, f)))
        lhs = meas(inter(norm(ys), shift(B, -x)))
        ws = []
        for e, f, k, b in M.p:                       # w in B, w-x in [e,f), w + k(w-x) + b in A
            for c, d in A:
                w1, w2 = (c + k * x - b) / (1 + k), (d + k * x - b) / (1 + k)
                lo, hi = min(w1, w2), max(w1, w2)
                lo, hi = max(lo, e + x), min(hi, f + x)
                if lo < hi:
                    ws.append((lo, hi))
        assert lhs == meas(inter(norm(ws), B))
        n += 1
    return n


def dist2(I, J):
    return meas(I) + meas(J) - 2 * meas(inter(I, J))


def B2(trials):
    right_ok, left_bad, tested = 0, 0, 0
    for _ in range(trials):
        M = random_model()
        atoms = sorted({b for e, f, k, b in M.p if k == 0})
        if not atoms:
            continue
        A = random_set()
        for v in atoms:
            for a in {t for iv in A for t in iv}:
                w0 = a - v
                F0 = M.Fsupp(A, w0)
                r = [dist2(M.Fsupp(A, w0 + Fr(1, 10 ** j)), F0) for j in (2, 4, 6, 8)]
                l = [dist2(M.Fsupp(A, w0 - Fr(1, 10 ** j)), F0) for j in (2, 4, 6, 8)]
                tested += 1
                assert r[-1] < Fr(1, 10 ** 6), (r, w0)
                right_ok += 1
                if l[-1] > Fr(1, 100):
                    left_bad += 1
    return tested, right_ok, left_bad


if __name__ == "__main__":
    print("B1 (5),(6),(7) exact, instances:", B1(20000))
    print("B2 exceptional base points tested, right limits ok, left limits different:", B2(4000))
