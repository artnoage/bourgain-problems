"""Own derivation of the table of 8.4 (exact, sympy) and its numerical test (audit e)."""
import itertools
import sympy as sp

L, x, y, e = sp.symbols("L x y e")
pi, I = sp.pi, sp.I
h = 2 * pi * I

# word P = S(ABab - 1 + b - Aab + A - ABb): list of (sign, nA, nB, na, nb), shifts of l1,l2,m1,m2 by 2 pi i
WORD = [(1, 1, 1, 1, 1), (-1, 0, 0, 0, 0), (1, 0, 0, 0, 1), (-1, 1, 0, 1, 1), (1, 1, 0, 0, 0), (-1, 1, 1, 0, 1)]
MOM = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (2, 0): 2, (0, 2): 2, (1, 1): 2 - pi ** 2 / 6}


def binom_series(p, c, n):
    """(L+c)^(-p) = L^-p sum_k binom(-p,k) c^k L^-k, k<=n : list of coefficients"""
    return [sp.binomial(-p, k) * c ** k for k in range(n + 1)]


def delta_series(p1, p2, q1, q2, order=6):
    """coefficients of L^-4, L^-5, L^-6 in (1/2pi) int_0^1 P(m1^-p1 m2^-p2 l1^-q1 l2^-q2) dxi"""
    deg = p1 + p2 + q1 + q2
    n = order - deg
    tot = [0] * (n + 1)
    for sg, nA, nB, na, nb in WORD:
        l1 = x + nA * h
        l2 = y + nB * h + pi * I
        m1 = x + na * h
        m2 = y + nb * h - pi * I
        ser = [sp.Integer(1)] + [0] * n
        for p, c in ((p1, m1), (p2, m2), (q1, l1), (q2, l2)):
            s2 = binom_series(p, c, n)
            ser = [sp.expand(sum(ser[i] * s2[k - i] for i in range(k + 1))) for k in range(n + 1)]
        tot = [t + sg * s for t, s in zip(tot, ser)]
    out = {}
    for k, t in enumerate(tot):
        po = sp.Poly(sp.expand(t), x, y)
        val = sum(c * MOM[mn] for mn, c in po.terms())
        out[deg + k] = sp.simplify(sp.expand(val) / (2 * pi))
    return out


def phis(p1, p2, q1, q2):
    d = delta_series(p1, p2, q1, q2)
    for k in range(1, 4):
        assert d.get(k, 0) == 0
    d4, d5, d6 = d.get(4, 0), d.get(5, 0), d.get(6, 0)
    P3 = sp.simplify(d4 / (-3 * h))
    P4 = sp.simplify((d5 - 6 * h ** 2 * P3) / (-4 * h))
    P5 = sp.simplify((d6 + 10 * h ** 3 * P3 - 10 * h ** 2 * P4) / (-5 * h))
    return tuple(sp.nsimplify(sp.expand(z)) for z in (P3, P4, P5))


TEXT = {
    3: {(0, 1, 1, 0): I / 3},
    4: {(0, 1, 1, 0): -pi / 2 + I, (0, 1, 1, 1): I / 4, (0, 1, 2, 0): I / 2, (0, 2, 1, 0): I / 2, (1, 1, 1, 0): I / 4},
    5: {(0, 1, 1, 0): -2 * pi - 7 * I * pi ** 2 / 15 + 4 * I, (0, 1, 1, 1): -2 * pi / 5 + I, (0, 1, 2, 0): -4 * pi / 5 + 2 * I,
        (0, 2, 1, 0): -6 * pi / 5 + 2 * I, (1, 1, 1, 0): -3 * pi / 5 + I, (0, 1, 1, 2): I / 5, (0, 1, 2, 1): 2 * I / 5,
        (0, 1, 3, 0): 3 * I / 5, (0, 2, 1, 1): 2 * I / 5, (0, 2, 2, 0): 4 * I / 5, (0, 3, 1, 0): 3 * I / 5, (1, 1, 2, 0): 2 * I / 5,
        (1, 2, 1, 0): 2 * I / 5, (2, 1, 1, 0): I / 5},
}


def full_table():
    T = {}
    for mono in itertools.product(range(5), repeat=4):
        if 2 <= sum(mono) <= 4:
            T[mono] = phis(*mono)
    return T


if __name__ == "__main__":
    T = full_table()
    bad = 0
    n = 0
    for mono, ph in sorted(T.items()):
        p1, p2, q1, q2 = mono
        for k, val in zip((3, 4, 5), ph):
            t = TEXT[k].get(mono)
            if t is None:
                sw = (q1, q2, p1, p2)
                t2 = TEXT[k].get(sw)
                t = sp.conjugate(t2) if t2 is not None else 0
            n += 1
            if sp.simplify(val - t) != 0:
                bad += 1
                print("MISMATCH", mono, k, "own", val, "text", t)
        if any(v != 0 for v in ph):
            print(mono, ph)
    print("monomials", len(T), "numbers compared", n, "mismatches", bad)
