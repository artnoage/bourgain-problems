"""Test only (the text proves these facts by hand): exact lattice facts about Pi = <12 boundary curves, l>, Section 5.2 of the note.
Checks: Gram matrix, relations, A^2, A.Theta, l^2, l.Theta, l' = l - A/2, l'^2, sigma."""
import itertools
from fractions import Fraction as Fr
import sympy as sp

E = [(1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)]
half = Fr(1, 2)
N = [(s*half, t*half, half) for s in (1, -1) for t in (1, -1)]
N += [(-a, -b, -c) for (a, b, c) in N]            # opposite faces follow
N += [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)]
opp = {i: N.index(tuple(-x for x in N[i])) for i in range(12)}
verts = []
for S in itertools.product((0, 1), repeat=4):
    v = tuple(sum(S[i]*E[i][j] for i in range(4)) for j in range(3))
    verts.append((S, v))
dot = lambda a, b: sum(Fr(x)*Fr(y) for x, y in zip(a, b))
h = []
faces = []
for n in N:
    vals = [dot(v, n) for S, v in verts]
    m = min(vals)
    h.append(-m)
    faces.append({v for (S, v), val in zip(verts, vals) if val == m})
print('faces have 4 vertices:', all(len(f) == 4 for f in faces))
G = sp.zeros(12, 12)
for i in range(12):
    for j in range(12):
        if i == j:
            G[i, j] = -2
        elif len(faces[i] & faces[j]) == 2:
            G[i, j] = 1
print('valences', {sum(1 for j in range(12) if G[i, j] == 1) for i in range(12)}, 'rank', G.rank())
print('eig', G.eigenvals())
hv = sp.Matrix([sp.Rational(x.numerator, x.denominator) for x in h])
print('h', list(hv))
print('A^2', (hv.T*G*hv)[0], ' A.Theta', set(G*hv))
# relations sum_f <m,n_f> Theta_f = 0
for m in E[:3]:
    r = sp.Matrix([sp.Rational(dot(m, n).numerator, dot(m, n).denominator) for n in N])
    assert G*r == sp.zeros(12, 1)
# l: l.Theta_f = 1, l^2 = 4 ; projection to the span of the curves
one = sp.ones(12, 1)
c = hv/2
print('G*(A/2) = l.Theta ?', G*c == one, ' l^2-(A/2)^2 =', 4-(c.T*G*c)[0])
