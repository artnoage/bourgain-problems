"""Polynomials in v_l, bar v_l as dictionaries; Poisson brackets by direct differentiation.  Exact rational arithmetic.

A monomial is (N, M): N, M sorted tuples of modes (tuples of integers), N = indices of the factors v, M = of the factors bar v.
Conventions of the text:  {X,Y} = -i sum_l (d_{v_l} X d_{bar v_l} Y - d_{bar v_l} X d_{v_l} Y),   chi = i*x with a real polynomial x.
So {A, chi} = sum_l (d_{v_l}A d_{bar v_l} x - d_{bar v_l}A d_{v_l} x) =: br(A, x), a real operation.
"""
from fractions import Fraction as Fr
from collections import defaultdict, Counter
import itertools


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


class Torus:
    def __init__(self, G):
        self.G = G
        self.d = len(G)

    def ip(self, x, y):
        return sum(self.G[i][j] * x[i] * y[j] for i in range(self.d) for j in range(self.d))

    def om(self, x):
        return self.ip(x, x)


def quartic(T, B, lam, tn=None, tm=None):
    """H4, x2 (chi_2 = i*x2), Z4 on the mode set B, built from ORDERED quadruples as in the text.
    If a target monomial (tn, tm) is given: only monomials with at most TWO factors outside the target multiset are kept
    (each of the three quartic monomials of an iterated bracket has at most two contracted factors, all its other factors
    are factors of the target; so nothing is lost)."""
    H4, X2, Z4 = defaultdict(Fr), defaultdict(Fr), defaultdict(Fr)
    Bs = set(B)
    mu = Fr(lam) / 2
    cn, cm = Counter(tn or ()), Counter(tm or ())

    def foreign(a, b, c):
        return ((a != b) * ((c[a] == 0) + (c[b] == 0)) + (a == b) * (2 - min(2, c[a])))
    for n1 in B:
        for n2 in B:
            s = add(n1, n2)
            f1 = foreign(n1, n2, cn) if tn else 0
            for m1 in B:
                m2 = sub(s, m1)
                if m2 not in Bs:
                    continue
                if tn and f1 + foreign(m1, m2, cm) > 2:
                    continue
                key = (tuple(sorted((n1, n2))), tuple(sorted((m1, m2))))
                H4[key] += mu
                if key[0] == key[1]:
                    Z4[key] += mu
                else:
                    Om = T.om(n1) + T.om(n2) - T.om(m1) - T.om(m2)
                    if Om == 0:
                        raise ZeroDivisionError((n1, n2, m1, m2))
                    X2[key] += mu / Om
    return dict(H4), dict(X2), dict(Z4)


def deriv_table(P):
    """for each mode l: list of (rest N, rest M, coeff) for d/dv_l and d/d bar v_l"""
    dv, db = defaultdict(list), defaultdict(list)
    for (N, M), c in P.items():
        for l, mult in Counter(N).items():
            L = list(N)
            L.remove(l)
            dv[l].append((tuple(L), M, c * mult))
        for l, mult in Counter(M).items():
            L = list(M)
            L.remove(l)
            db[l].append((N, tuple(L), c * mult))
    return dv, db


def contained(sm, big):
    c = Counter(big)
    c.subtract(Counter(sm))
    return all(v >= 0 for v in c.values())


def br(A, X, keep=None):
    """sum_l (d_{v_l}A d_{bar v_l}X - d_{bar v_l}A d_{v_l}X); keep(N,M) = filter for the resulting monomials"""
    R = defaultdict(Fr)
    Av, Ab = deriv_table(A)
    Xv, Xb = deriv_table(X)
    for l in set(Av) & set(Xb):
        for (N1, M1, c1) in Av[l]:
            for (N2, M2, c2) in Xb[l]:
                key = (tuple(sorted(N1 + N2)), tuple(sorted(M1 + M2)))
                if keep is None or keep(*key):
                    R[key] += c1 * c2
    for l in set(Ab) & set(Xv):
        for (N1, M1, c1) in Ab[l]:
            for (N2, M2, c2) in Xv[l]:
                key = (tuple(sorted(N1 + N2)), tuple(sorted(M1 + M2)))
                if keep is None or keep(*key):
                    R[key] -= c1 * c2
    return {k: v for k, v in R.items() if v != 0}


def coefficient_order8(T, lam, n, m):
    """coefficient of v_n bar v_m (n, m 4-tuples of modes) in 1/3 {{H4,chi},chi} + 1/6 {{Z4,chi},chi},
    with all inner modes which can occur; no use of chains or triples in the evaluation of the brackets"""
    outer = set(n) | set(m)
    B = set(outer)
    # inner modes: every l with l = x + x' - y for factors of the monomial (three factors, both kinds)
    for i in range(4):
        for j in range(i + 1, 4):
            for k in range(4):
                B.add(sub(add(n[i], n[j]), m[k]))
                B.add(sub(add(m[i], m[j]), n[k]))
    B = sorted(B)
    H4, X2, Z4 = quartic(T, B, lam, n, m)
    target = (tuple(sorted(n)), tuple(sorted(m)))

    # a sextic monomial can contribute to the target only if at most ONE of its factors is not a factor of the target
    def keep(N, M):
        miss = 0
        c = Counter(N)
        c.subtract(Counter(n))
        miss += sum(v for v in c.values() if v > 0)
        c = Counter(M)
        c.subtract(Counter(m))
        miss += sum(v for v in c.values() if v > 0)
        return miss <= 1

    def is_target(N, M):
        return (N, M) == target
    a = br(br(H4, X2, keep), X2, is_target).get(target, Fr(0))
    b = br(br(Z4, X2, keep), X2, is_target).get(target, Fr(0))
    return Fr(1, 3) * a + Fr(1, 6) * b, len(B)


def formula_311(T, lam, n, m):
    """right side of (31.1), written from the statement of the lemma"""
    fac = [(x, 0) for x in n] + [(x, 1) for x in m]
    D = {}
    for E in itertools.combinations(range(8), 3):
        kinds = [fac[e][1] for e in E]
        if len(set(kinds)) == 1:
            continue
        maj = 0 if kinds.count(0) == 2 else 1
        xs = [fac[e][0] for e in E if fac[e][1] == maj]
        y = [fac[e][0] for e in E if fac[e][1] != maj][0]
        D[E] = T.ip(sub(xs[0], y), sub(xs[1], y))
    tot = Fr(0)
    cnt = 0
    for E, F in itertools.combinations(D, 2):
        if set(E) & set(F):
            continue
        cnt += 1
        tot += 1 / (D[E] * D[F])
    nu = 1
    for v in Counter(fac).values():
        for t in range(2, v + 1):
            nu *= t
    return 2 * Fr(lam) ** 3 / nu * tot, nu, cnt
