"""(a) Proposition 26.1(ii): coefficient of v_{n1}v_{n2}v_{n3} bar v_{m1} bar v_{m2} bar v_{m3} in the resonant part of 1/2 {H4,chi_2},
    exact arithmetic in Q(sqrt 2), G=((1,sqrt2),(sqrt2,3)); no use of (27.4).
(b) (A1) in a box, and failure of (DC).
(c) functional equation (31.2) for the octets of Lemma 31.2: dimension of the solution space on boxes (rank mod p) = 1+d+d(d+1)/2.
(d) degree six on the circle, G=1: all resonant sextic monomials: coefficient of Z_6 by brackets, against (30.10).
"""
import itertools, random
from fractions import Fraction as Fr
from collections import defaultdict, Counter


class Q2:
    """a + b sqrt2"""
    __slots__ = ('a', 'b')

    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __neg__(s):
        return Q2(-s.a, -s.b)

    def __sub__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a - o.a, s.b - o.b)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return Q2(s.a * o.a + 2 * s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def inv(s):
        n = s.a**2 - 2 * s.b**2
        return Q2(s.a / n, -s.b / n)

    def __truediv__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return s * o.inv()

    def __rtruediv__(s, o):
        return Q2(o) * s.inv()

    def __eq__(s, o):
        o = o if isinstance(o, Q2) else Q2(o)
        return s.a == o.a and s.b == o.b

    def __hash__(s):
        return hash((s.a, s.b))

    def __repr__(s):
        return f'{s.a}+{s.b}*sqrt2'


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def sextic_coefficient(om, lam, n, m, zero):
    """coefficient of v^n bar v^m in 1/2 {H4, chi_2} (monomial sums over ordered quadruples), direct differentiation"""
    outer = set(n) | set(m)
    B = set(outer)
    for i, j in itertools.combinations(range(3), 2):
        for k in range(3):
            B.add(sub(add(n[i], n[j]), m[k]))
            B.add(sub(add(m[i], m[j]), n[k]))
    H, X = {}, {}
    mu = lam / 2
    for n1 in B:
        for n2 in B:
            for m1 in B:
                m2 = sub(add(n1, n2), m1)
                if m2 not in B:
                    continue
                key = (tuple(sorted((n1, n2))), tuple(sorted((m1, m2))))
                H[key] = H.get(key, zero) + mu
                if key[0] != key[1]:
                    Om = om(n1) + om(n2) - om(m1) - om(m2)
                    if Om == 0:
                        raise ZeroDivisionError(key)
                    X[key] = X.get(key, zero) + mu / Om
    tgt = (tuple(sorted(n)), tuple(sorted(m)))
    res = zero
    for (N1, M1), c1 in H.items():
        for (N2, M2), c2 in X.items():
            for l in set(N1) & set(M2):
                L1, L2 = list(N1), list(M2)
                L1.remove(l)
                L2.remove(l)
                if (tuple(sorted(L1 + list(N2))), tuple(sorted(list(M1) + L2))) == tgt:
                    res = res + c1 * c2 * (N1.count(l) * M2.count(l))
            for l in set(M1) & set(N2):
                L1, L2 = list(M1), list(N2)
                L1.remove(l)
                L2.remove(l)
                if (tuple(sorted(list(N1) + L2)), tuple(sorted(L1 + list(M2)))) == tgt:
                    res = res - c1 * c2 * (M1.count(l) * N2.count(l))
    return res / 2


s2 = Q2(0, 1)


def om2(x):
    return Q2(x[0]**2 + 3 * x[1]**2, 2 * x[0] * x[1])


n = ((0, -1), (0, 0), (0, 1))
m = ((-2, 0), (1, 0), (1, 0))
print('(a) sums', [sum(x[i] for x in n) for i in (0, 1)], [sum(x[i] for x in m) for i in (0, 1)],
      ' sum omega:', sum((om2(x) for x in n), Q2(0)), '|', sum((om2(x) for x in m), Q2(0)))
c = sextic_coefficient(om2, Q2(1), n, m, Q2(0))
print('    coefficient of the resonant sextic monomial (lambda=1):', c)
# other sextuples of the same family: n_i,m_k multiplied/shifted
bad = 0
R = 6
for p in itertools.product(range(-R, R + 1), repeat=2):
    for q in itertools.product(range(-R, R + 1), repeat=2):
        if p != (0, 0) and q != (0, 0):
            v = Q2(p[0] * q[0] + 3 * p[1] * q[1], p[0] * q[1] + p[1] * q[0])
            bad += (v == 0)
print('(b) zeros of <Gp,q> with |p|,|q|_oo <=', R, ':', bad)

P = 2**61 - 1


def rank_mod(rows, ncol):
    piv = {}
    r = 0
    for row in rows:
        row = {k: v % P for k, v in row.items() if v % P}
        while row:
            k = min(row)
            if k in piv:
                f = row[k]
                for kk, vv in piv[k].items():
                    nv = (row.get(kk, 0) - f * vv) % P
                    if nv:
                        row[kk] = nv
                    else:
                        row.pop(kk, None)
            else:
                inv = pow(row[k], P - 2, P)
                piv[k] = {kk: vv * inv % P for kk, vv in row.items()}
                r += 1
                break
    return r


for d, box in ((2, 3), (2, 4), (3, 2)):
    pts = list(itertools.product(range(-box, box + 1), repeat=d))
    idx = {p: i for i, p in enumerate(pts)}
    rows = []
    small = list(itertools.product(range(-2, 3), repeat=d))
    for o in pts:
        for p in small:
            for q in small:
                if all(p[i] * q[j] == p[j] * q[i] for i in range(d) for j in range(d)):
                    continue
                nn = [o, add(o, add(q, q)), add(o, add(p, q)), add(o, add(p, q))]
                mm = [add(o, q), add(o, q), add(o, p), add(o, add(p, add(q, q)))]
                if all(x in idx for x in nn + mm):
                    row = Counter()
                    for x in nn:
                        row[idx[x]] += 1
                    for x in mm:
                        row[idx[x]] -= 1
                    rows.append(row)
    r = rank_mod(rows, len(pts))
    print(f'(c) d={d}, box {box}: octets {len(rows)}, dimension of the solution space {len(pts) - r}, expected {1 + d + d * (d + 1) // 2}')

print('(d) circle, omega_n = n^2, lambda=1')
om1 = lambda x: Fr(x[0]**2)
bad = 0
tested = Counter()
Rg = range(-4, 5)
for N in itertools.combinations_with_replacement(Rg, 3):
    for M in itertools.combinations_with_replacement(Rg, 3):
        if sum(N) == sum(M) and sum(x * x for x in N) == sum(x * x for x in M):
            c = sextic_coefficient(om1, Fr(1), tuple((x,) for x in N), tuple((x,) for x in M), Fr(0))
            if set(N) & set(M):
                # expected: from Z_6 = sum over ... only |v_a|^4 |v_b|^2
                assert Counter(N) == Counter(M)
                cc = Counter(N)
                if len(cc) == 2:
                    a = [x for x in cc if cc[x] == 2][0]
                    b = [x for x in cc if cc[x] == 1][0]
                    exp = ('|v_a|^4|v_b|^2', c * (a - b)**2)
                else:
                    exp = ('%d different/equal indices' % len(cc), c)
                tested[exp] += 1
            else:
                tested['no common index, coefficient', c] += 1
for k, v in tested.items():
    print('   ', k, 'number of monomials:', v)
