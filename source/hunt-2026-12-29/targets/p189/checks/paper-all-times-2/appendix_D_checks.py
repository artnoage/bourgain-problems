"""Exact checks for Section 11 and Appendix D.

1. Lemma 27: formula (D.2) for d = 1, 2, 3, by symbolic elimination from (D.1).
2. Lemma 28: the four polynomials are monic of degrees 0, 1, 2, 3.
3. Lemma 31, Step 2: [Z] <= (2k)^{k/2} |det Z_KK| for random symmetric Gaussian-rational Z (exact arithmetic).
4. Lemma 31, Step 4: the coefficient of the monomial is +-det Z_KK (a path with neighbours in a 2d box, symbolic).
5. Exponents of Section 11 and of the end of Appendix D, in exact arithmetic.
Only 1, 2 and 5 are complete verifications of identities; 3 and 4 are tests on examples.
"""
import itertools, random
from fractions import Fraction as Fr
import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("OK   " if cond else "FAIL ") + name)


def lemma27(d):
    E = sp.Symbol('E')
    zero = (0,) * d
    V, base = {}, {}

    def pot(x):
        return V.setdefault(x, sp.Symbol('V_' + '_'.join(str(c).replace('-', 'm') for c in x)))

    def shift(x, i, s):
        y = list(x)
        y[i] += s
        return tuple(y)

    memo = {}

    def psi(x):
        if x[0] <= 0:
            return base.setdefault(x, sp.Symbol('u_' + '_'.join(str(c).replace('-', 'm') for c in x)))
        if x not in memo:
            y = shift(x, 0, -1)
            r = (E - pot(y)) * psi(y) - psi(shift(y, 0, -1))
            for i in range(1, d):
                r -= psi(shift(y, i, 1)) + psi(shift(y, i, -1))
            memo[x] = sp.expand(r)
        return memo[x]

    p1, p2 = sp.symbols('p1 p2')
    values = [psi((l,) + zero[1:]) for l in (1, 2, 3)]
    Vz, Vz1, v = pot(zero), pot((1,) + zero[1:]), pot((2,) + zero[1:])
    A = [sp.Integer(1), E, E**2 - v * E + 2 * d - 3]
    B = [sp.Integer(0), sp.Integer(1), E - v]
    u0 = base[zero]
    alpha1 = sp.expand(values[0].subs({Vz: 0}))
    good = True
    for l in range(3):
        val = sp.expand(values[l].subs({Vz: -p1, Vz1: -p2}, simultaneous=True))
        rest = sp.expand(val - u0 * A[l] * p1 - (alpha1 + u0 * p1) * B[l] * p2)
        good = good and not (rest.free_symbols & {p1, p2})
        far = [s for s in rest.free_symbols if s.name.startswith('u_')]
        for s in far:
            c = [int(t.replace('m', '-')) for t in s.name[2:].split('_')]
            good = good and c[0] in (-1, 0) and sum(abs(t) for t in c[1:]) <= 3
    return good


for d in (1, 2, 3):
    check(f"Lemma 27, (D.2), d={d}: alpha_l free of V_z, V_(z+b1), only layers z1-1, z1 with |x'-z'|_1<=3", lemma27(d))

E, v, d = sp.symbols('E v d')
quads = [sp.Integer(1), E * 1, E**2, sp.expand((E**2 - v * E + 2 * d - 3) * (E - v))]
check("Lemma 28: 1, A2B2, A2^2, A3B3 monic of degree 0,1,2,3",
      all(sp.Poly(q, E).degree() == k and sp.Poly(q, E).LC() == 1 for k, q in enumerate(quads)))


class G:
    """Gaussian rationals."""
    __slots__ = ('a', 'b')

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o): return G(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return G(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def n2(s): return s.a**2 + s.b**2


def det(M):
    n = len(M)
    if n == 0:
        return G(1)
    if n == 1:
        return M[0][0]
    r = G(0)
    for j in range(n):
        t = M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]])
        r = r + t if j % 2 == 0 else r - t
    return r


random.seed(189)
good, worst = True, 0.0
for trial in range(400):
    k = random.choice([1, 2, 3, 4])
    scale = random.choice([1, 1, 5, 50])
    Z = [[None] * k for _ in range(k)]
    for i in range(k):
        for j in range(i, k):
            z = G(0) if random.random() < .25 else G(Fr(random.randint(-9, 9) * scale, random.randint(1, 9)),
                                                     Fr(random.randint(-9, 9) * scale, random.randint(1, 9)))
            Z[i][j] = Z[j][i] = z
    allm, prin = Fr(1), Fr(1)
    for s in range(1, k + 1):
        for I in itertools.combinations(range(k), s):
            for J in itertools.combinations(range(k), s):
                m = det([[Z[i][j] for j in J] for i in I]).n2()
                allm = max(allm, m)
                if I == J:
                    prin = max(prin, m)
    good = good and allm <= Fr(2 * k)**k * prin
    worst = max(worst, float(allm / prin) / float((2 * k)**k))
check(f"Lemma 31, Step 2: 400 random symmetric matrices, max of ([Z]/|det Z_KK|)^2/(2k)^k = {worst:.3f}", good)


def step4():
    box = [(a, b) for a in range(5) for b in range(3)]
    nb = lambda x: [y for y in box if abs(x[0] - y[0]) + abs(x[1] - y[1]) == 1]
    path = [(0, 1), (1, 1)]
    n = len(path) - 1
    F = set(path)
    for x in path[:n]:
        F |= set(nb(x))
    N = {u for u in box if u not in F and any(w in F for w in nb(u))}
    U = sorted(F | N)
    z = sp.Symbol('z')
    Vv = {u: sp.Symbol(f'V{u[0]}{u[1]}') for u in U}
    Zs = {}
    for a in sorted(N):
        for b in sorted(N):
            if a <= b:
                Zs[a, b] = Zs[b, a] = sp.Symbol(f'Z{a[0]}{a[1]}{b[0]}{b[1]}')
    x, y = path[0], path[-1]

    def entry(a, b):
        if a in N and b in N:
            return Zs[a, b] + (Vv[a] if a == b else 0)
        if a == b:
            return (sp.Symbol('w') if a == y else Vv[a]) - z
        return sp.Integer(1) if b in nb(a) else sp.Integer(0)

    rows, cols = [u for u in U if u != y], [u for u in U if u != x]
    D = sp.expand(sp.Matrix([[entry(a, b) for b in cols] for a in rows]).det(method='berkowitz'))
    good = Vv[x] not in D.free_symbols and all(sp.degree(D, Vv[u]) <= 1 for u in U if u not in (x, y))
    for s in range(len(N) + 1):
        for K in itertools.combinations(sorted(N), s):
            mono = [u for u in U if (u in F and u not in path) or (u in N and u not in K)]
            c = D
            for u in U:
                if u in (x, y):
                    continue
                c = sp.expand(c.coeff(Vv[u], 1 if u in mono else 0))
            t = sp.expand(sp.Matrix(s, s, lambda i, j: Zs[K[i], K[j]]).det()) if s else sp.Integer(1)
            good = good and (sp.expand(c - t) == 0 or sp.expand(c + t) == 0)
    return good, len(F), len(N)


g, f, nn = step4()
check(f"Lemma 31, Step 4: coefficient = +-det Z_KK for every K (|F|={f}, |N|={nn})", g)

good = True
for dd in range(1, 9):
    vs = 14 * dd + 10
    muK1, muK = 6 * dd + 14, 8 * (2 * dd + 5 + 4 * vs)
    good = good and 2 * dd + 5 - Fr(muK1, 2) == -dd - 2 and 2 * (dd + 2) + Fr(muK1, 2) == 5 * dd + 11
    good = good and muK == 464 * dd + 360 and muK >= 4 * muK1 and 2 * dd + 4 - Fr(muK, 8) == -1 - 4 * vs
    good = good and 4 * vs + 1 == 56 * dd + 41 >= 5 * dd + 11 and Fr(vs, 5) > dd and Fr(14 * dd - vs, 5) == -2
check("Section 11: all exponents, d=1..8", good)

nu = Fr(1, 36)
good = (1 + 2 * nu) * (1 - nu) >= 1 and (1 + nu) * (1 + 2 * nu) <= 1 + 4 * nu == Fr(10, 9) and 3 * (1 + nu)**2 <= 4
for m in (2, 3, 4):
    good = good and 5 + 2 * nu + m * (1 + 2 * nu) <= (m + 5) * (1 + 2 * nu) and Fr(10, 9) * (m + 5) + m <= 14
for dd in range(1, 7):
    S = 36 * 576 * dd * 7**(dd - 1)
    L0 = 7 * S
    for m in (2, 3, 4):
        q = m * (2 + 2 * dd * L0**(dd - 1))
        good = good and nu * S**dd / 16 - 2 * q >= 1
check("Appendix D: exponents of (11.2) and nu S^d/16 - 2q >= 1, d=1..6", good)

print("ALL OK" if ok else "SOME CHECK FAILED")
