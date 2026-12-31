"""Exact check (audit 3) of the lattice computations of Sections 8, 9.7 and 12.3 from the polytope itself (no octahedron model used as input).
Facets are computed from the 14 vertices e_I of the rhombic dodecahedron Q = sum [0,e_i], e_1+e_2 = e_3+e_4."""
import itertools
import sympy as sp

# characters in the basis e_1, e_2, e_3: e_4 = e_1 + e_2 - e_3
e = {1: (1, 0, 0), 2: (0, 1, 0), 3: (0, 0, 1), 4: (1, 1, -1)}
add = lambda *v: tuple(map(sum, zip(*v))) if v else (0, 0, 0)
V = {}
for n in range(5):
    for I in itertools.combinations((1, 2, 3, 4), n):
        if I in ((1, 2), (3, 4)):
            continue
        V[I] = add(*[e[i] for i in I]) if I else (0, 0, 0)
cen = add(e[1], e[2])
assert len(V) == 14 and add(e[3], e[4]) == cen

# facets: primitive inner normals n with n(v) >= -1 relative to the centre
facets = {}
for a, b, c in itertools.combinations(V, 3):
    A = sp.Matrix([[x - y for x, y in zip(V[t], cen)] for t in (a, b, c)])
    if A.det() == 0:
        continue
    n = A.solve(sp.Matrix([-1, -1, -1]))          # distance 1 from the centre
    vals = {I: sum(n[i] * (V[I][i] - cen[i]) for i in range(3)) for I in V}
    if all(v >= -1 for v in vals.values()):
        assert all(x.is_integer for x in n)
        facets[tuple(n)] = frozenset(I for I in V if vals[I] == -1)
assert len(facets) == 12 and all(len(f) == 4 for f in facets.values())
F = list(facets); opp = {n: tuple(-x for x in n) for n in F}
share = lambda f, g: len(facets[f] & facets[g]) == 2
G = sp.Matrix(12, 12, lambda i, j: -2 if i == j else int(share(F[i], F[j])))
dot = lambda u, v: (sp.Matrix(u).T * G * sp.Matrix(v))[0]
E = {f: [int(i == F.index(f)) for i in range(12)] for f in F}
A = [1] * 12
print('A^2 =', dot(A, A), ' A.Theta_f =', {dot(A, E[f]) for f in F}, ' rank', G.rank(), ' eigenvalues', G.eigenvals())
deg = {I: sum(I in f for f in facets.values()) for I in V}
four = [I for I in V if deg[I] == 4]
print('4-valent vertices:', four)
assert all(len([I for I in f if I in four]) == 2 for f in facets.values())

# solve for d_Theta with given products
def solve(prod):
    x = sp.symbols('x0:12')
    sol = sp.linsolve([sum(G[i, j] * x[j] for j in range(12)) - prod[i] for i in range(12)], x)
    s = list(sol)
    assert s, 'no solution'
    return [v.subs({t: 0 for t in x}) for v in s[0]]

# case A: the six 4-valent vertices
res = set()
for I in four:
    fs = [f for f in F if I in facets[f]]
    cyc = [fs[0]]
    while len(cyc) < 4:
        cyc.append(next(g for g in fs if g not in cyc and share(cyc[-1], g)))
    assert share(cyc[3], cyc[0]) and not share(cyc[0], cyc[2])
    assert all(a + c == b + d for a, b, c, d in zip(*cyc)), 'normals'
    M = sp.Matrix([cyc[0], cyc[1], cyc[2]]); assert abs(M.det()) == 1
    prod = [0] * 12
    for i, f in enumerate(cyc):
        prod[F.index(f)] += (-1) ** i; prod[F.index(opp[f])] -= (-1) ** i
    z = solve(prod); res.add(dot(z, z))
    zz = [sp.Rational(0)] * 12
    for i, f in enumerate(cyc):
        zz[F.index(f)] -= sp.Rational(1, 4) * (-1) ** i; zz[F.index(opp[f])] += sp.Rational(1, 4) * (-1) ** i
    assert all((G * sp.Matrix(zz))[i] == prod[i] for i in range(12))
print('zeta^2 for the six 4-valent vertices:', res, '(formula (12.8) for zeta confirmed)')

# step 4: the 24 lines
res = set(); cnt = 0
for f in F:
    nb = [g for g in F if share(f, g)]
    pairs = [(g, h) for g, h in itertools.combinations(nb, 2) if not (facets[f] & facets[g] & facets[h])]
    assert len(pairs) == 2
    for g, h in pairs:
        a = [0] * 12
        a[F.index(f)] = -1; a[F.index(g)] = 1; a[F.index(h)] = 1
        prod = [a[i] - a[F.index(opp[F[i]])] for i in range(12)]
        d = solve(prod); res.add(dot(d, d)); cnt += 1
        dd = [sp.Rational(0)] * 12
        for x, s in ((f, 1), (g, -1), (h, -1)):
            dd[F.index(x)] += sp.Rational(s, 4); dd[F.index(opp[x])] -= sp.Rational(s, 4)
        assert all((G * sp.Matrix(dd))[i] == prod[i] for i in range(12))
print('d_Theta^2 for the %d lines:' % cnt, res, '(formula (12.9) confirmed)')

# fibration w = chi^{centre}: orders n(centre) relative to the origin of the character lattice
order = {n: sum(n[i] * cen[i] for i in range(3)) for n in F}
Th0 = [f for f in F if order[f] == 1]; Thi = [f for f in F if order[f] == -1]; rest = [f for f in F if order[f] == 0]
assert len(Th0) == len(Thi) == len(rest) == 4
x2 = [a - b for a, b in zip(e[1], e[2])]                     # x^2 = chi^{e_1-e_2}
ordx = {n: sum(n[i] * x2[i] for i in range(3)) for n in F}
CW = [f for f in rest if ordx[f] == 2][0]; CE = [f for f in rest if ordx[f] == -2][0]; CS, CN = [f for f in rest if ordx[f] == 0]
D = [0] * 12
for f, s in ((CW, 1), (CE, 1), (CS, -1), (CN, -1)):
    D[F.index(f)] = s
print('D_-^2 =', dot(D, D), ' D_-.Theta_i:', {dot(D, E[f]) for f in Th0 + Thi})
print('ord x^2 on the fibres over 0 and infinity:', sorted(ordx[f] for f in Th0), sorted(ordx[f] for f in Thi))
FF = [int(F[i] in Th0) for i in range(12)]
print('F.A =', dot(FF, A), ' F^2 =', dot(FF, FF), ' span of the Theta_i, Theta_i\' has rank', (G.extract([F.index(f) for f in Th0 + Thi], range(12))).rank())
# parity of mu: node at 0 between neighbours f,g, node at infinity between f',g': number of sign changes of ord x^2 and of ord y^2
y2 = [a - b for a, b in zip(e[3], e[4])]
ordy = {n: sum(n[i] * y2[i] for i in range(3)) for n in F}
ok = all((ordx[f] != ordx[g]) + (ordy[f] != ordy[g]) == 1 for S in (Th0, Thi) for f in S for g in S if f != g and share(f, g))
print('at each node exactly one of the orders of x^2, y^2 changes:', ok)
