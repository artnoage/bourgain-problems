"""Exact checks for question (g).
 1. d = 3p+2: explicit counterexamples to Lemma 1.4 (a), (b), (c) and to the two steps (I), (II) of Section 7.
 2. d = 5, p = 2, 'close to' two linked spheres: the second group is conjugated by a rational rotation of size eps that mixes
    P_0 and P_1.  The chord form of the pattern 0,1 and the defect of the linking relation as functions of eps.
 3. d = 5: window that ends inside block 0 at the distance of one step before the change 0 -> 1: pairs of points behind the window
    with the same / with different first letters after the window (question (d))."""
from fractions import Fraction as Fr
from itertools import combinations
import random
from model_spheres import Model, mul, app, mat_id, form

random.seed(17)


def e(n, i, t=1):
    v = [Fr(0)] * n
    v[i] = Fr(t)
    return v


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def maxk(M, A, C):
    return max(abs(M.kap(a, c)) for a in A for c in C)


for p in (2, 3):
    d = 3 * p + 2
    M = Model(d, p, 3)
    n = d + 2
    B0, B1, B2 = (M.Bspace(k) for k in range(3))
    P = [[e(n, i) for i in M.P[k]] for k in range(3)]
    BE = [M.wedge(b, f) for b in B1 for f in P[0]]
    BE1 = [M.wedge(b, f) for b in B1 for f in P[2]]
    print(f'p={p}, d={d}=3p+2:')
    print('  1.4(a) fails: B=B1=Re0+P1, E=P0, E1=P2: max|kappa(B^E,B1^E1)| =', maxk(M, BE, BE1))
    bstar = add(e(n, 0), e(n, M.P[2][0], Fr(1, 2)))
    B = P[0] + [bstar]
    print('  1.4(b) fails: B=P0+R(e0+f/2), f in P2, B1=Re0+P1, E1=P2: max|kappa(L2 B,B1^E1)| =', maxk(M, M.lam2(B), BE1),
          ' B(b*,b*) =', form(bstar, bstar), ' max|B(B,E1)| =', max(abs(form(b, f)) for b in B for f in P[2]))
    print('  1.4(c) and (I) fail: B=Re0+P0, B1=Re0+P1, E2=P2: max|kappa(L2 B,L2 B1)| =', maxk(M, M.lam2(B0), M.lam2(B1)),
          ' max|B(E2,B+B1)| =', max(abs(form(b, f)) for b in B0 + B1 for f in P[2]))

print('d=5, p=2, second sphere rotated by eps (pattern 0,1):')
M = Model(5, 2, 2)
n = 7
for q in (4, 64, 1024, 16384):
    t = Fr(1, q)
    c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    R = mat_id(n)
    i, j = M.P[0][0], M.P[1][0]
    R[i][i], R[i][j], R[j][i], R[j][j] = c, -s, s, c
    Ri = [[R[b][a] for b in range(n)] for a in range(n)]
    worst = Fr(0)
    for _ in range(12):
        g0 = M.elem(0)
        g1 = mul(mul(R, M.elem(1)), Ri)
        m = mul(g0, g1)
        y, yb = M.point(0), M.point(0)
        x, xb = app(R, M.point(1)), app(R, M.point(1))
        worst = max(worst, abs(M.kap(M.wedge(y, yb), M.wedge(app(m, x), app(m, xb)))) / m[0][0])
    B1r = [app(R, b) for b in M.Bspace(1)]
    link = max(abs(M.kap(a, b)) for a in M.lam2(M.Bspace(0)) for b in M.lam2(B1r))
    print(f'  eps={float(s):.2e}: max|chord form|/lambda^-1 = {float(worst):.3e},  max|kappa(L2 B0,L2 B1)| = {float(link):.3e}')

print('d=5, p=2, window inside block 0, change 0->1 one element g0" after the window:')
same, diff = Fr(0), Fr(10 ** 9)
for _ in range(10):
    m = mul(M.elem(0), M.elem(0))
    a, b = M.elem(0, Fr(5), 1), M.elem(0, Fr(5), 1)
    y, yb = M.point(0), M.point(0)
    z, zb = M.point(1), M.point(1)

    def nrm(v):
        return [t / v[0] for t in v]
    x, xb, xc = nrm(app(a, z)), nrm(app(a, zb)), nrm(app(b, zb))
    lam = m[0][0]
    same = max(same, abs(M.kap(M.wedge(y, yb), M.wedge(app(m, x), app(m, xb)))) / lam)
    diff = min(diff, abs(M.kap(M.wedge(y, yb), M.wedge(app(m, x), app(m, xc)))) / lam)
print('  same first letters g0": max =', float(same), '   different g0": min =', float(diff))
