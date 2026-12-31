"""Symbolic checks: Jacobian of Lemma 1 (n=2..5); Lemma 27 (d=1,2,3) by exact propagation on a small patch;
Lemma 28 (monic polynomials); the 2-periodic example after Lemma 4; the 4-cycle in Remark 3 of Section 11.4."""
import random, itertools
import sympy as sp

random.seed(3)

# ---- Jacobian -----------------------------------------------------------------------------------
for n in range(2, 6):
    lam = sp.symbols('lam')
    z = sp.symbols('z1:%d' % n)
    V = []
    for k in range(1, n + 1):
        v = lam
        if k < n:
            v -= z[k - 1]
        if k > 1:
            v -= 1 / z[k - 2]
        V.append(v)
    J = sp.Matrix(V).jacobian([lam] + list(z))
    det = sp.simplify(J.det())
    w = [sp.Integer(1)]
    for k in range(1, n):
        w.append(w[-1] * z[k - 1] ** 2)
    target = sum(w) / w[-1]           # = phi(n)^(-2) for normalized phi
    assert sp.simplify(det ** 2 - target ** 2) == 0
    print('Jacobian n=%d ok' % n)

# ---- Lemma 27 -----------------------------------------------------------------------------------
def rq(a, b, q=31):
    return sp.Rational(random.randint(a * q, b * q), q)

def lemma27(d):
    E, p1, p2 = sp.symbols('E p1 p2')
    R = 4
    cross = list(itertools.product(range(-R, R + 1), repeat=d - 1))
    n1 = lambda w: sum(abs(c) for c in w)
    V = {}
    psi = {}
    for w in cross:
        if n1(w) <= 3:
            psi[(-1,) + w] = rq(-1, 1)
            psi[(0,) + w] = rq(-1, 1)
    zero = (0,) * (d - 1)
    def pot(k, w):
        if w == zero and k == 0:
            return -p1
        if w == zero and k == 1:
            return -p2
        return V.setdefault((k,) + w, rq(0, 3))
    for k in range(0, 3):
        for w in cross:
            if n1(w) <= 2 - k:
                s = (E - pot(k, w)) * psi[(k,) + w] - psi[(k - 1,) + w]
                for i in range(d - 1):
                    for sg in (1, -1):
                        ww = list(w); ww[i] += sg
                        s -= psi[(k,) + tuple(ww)]
                psi[(k + 1,) + w] = sp.expand(s)
    v = V[(2,) + zero]
    A = {1: 1, 2: E, 3: E ** 2 - v * E + 2 * d - 3}
    B = {1: 0, 2: 1, 3: E - v}
    c = psi[(0,) + zero]
    al1 = sp.expand(psi[(1,) + zero] - c * p1)
    assert not al1.has(p1) and not al1.has(p2)
    for l in (1, 2, 3):
        al = sp.expand(psi[(l,) + zero] - c * A[l] * p1 - (al1 + c * p1) * B[l] * p2)
        assert not al.has(p1) and not al.has(p2), (d, l, al)
    print('Lemma 27 d=%d ok' % d)

for d in (1, 2, 3, 4):
    lemma27(d)

# ---- Lemma 28 -----------------------------------------------------------------------------------
E, v, d = sp.symbols('E v d')
A = {1: sp.Integer(1), 2: E, 3: E ** 2 - v * E + 2 * d - 3}
B = {1: sp.Integer(0), 2: sp.Integer(1), 3: E - v}
for pol, deg in ((A[1] ** 2, 0), (A[2] * B[2], 1), (A[2] ** 2, 2), (sp.expand(A[3] * B[3]), 3)):
    p = sp.Poly(pol, E)
    assert p.degree() == deg and p.LC() == 1
print('Lemma 28 monic ok')

# ---- 2-periodic example (remark after Lemma 4) ----------------------------------------------------
v1, v2 = sp.Rational(1, 3), sp.Rational(7, 5)
M = sp.Matrix([[v1, 2], [2, v2]])
ev = M.eigenvects()
vals = [e[0] for e in ev]
assert all(sp.simplify((e - v1) * (e - v2) - 4) == 0 for e in vals)
vecs = [sp.simplify(e[2][0] / e[2][0].norm()) for e in ev]
for site in (0, 1):
    s = sum(vec[site] ** 2 for vec in vecs)
    assert sp.simplify(s - 1) == 0
assert sp.simplify(sum(vals) - v1 - v2) == 0
print('2-periodic example ok')

# ---- 4-cycle (Remark 3 in 11.4) -------------------------------------------------------------------
p, q = sp.symbols('p q')
C = sp.Matrix([[p, 1, 0, 1], [1, q, 1, 0], [0, 1, p, 1], [1, 0, 1, q]])
assert sp.simplify(C * sp.Matrix([1, 0, -1, 0]) - p * sp.Matrix([1, 0, -1, 0])) == sp.zeros(4, 1)
assert sp.simplify(C * sp.Matrix([0, 1, 0, -1]) - q * sp.Matrix([0, 1, 0, -1])) == sp.zeros(4, 1)
x = sp.symbols('x')
cp = sp.factor(C.charpoly(x).as_expr())
print('4-cycle charpoly:', cp)
