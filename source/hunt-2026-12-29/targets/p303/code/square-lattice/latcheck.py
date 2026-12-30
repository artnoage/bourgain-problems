"""Test only: exact check (rational arithmetic) of the lattice formulas in Lemma 10.1 and of (8.3) of the note.
eta_f = Theta_f - Theta_{-f}.
(V) four-valent vertex with faces f1..f4 in cyclic order: delta = -(eta_f1-eta_f2+eta_f3-eta_f4)/4 has delta.Theta_{fi} = +1,-1,+1,-1,
    opposite values on -fi, 0 on the other four faces, delta^2 = -2.
(L) line E in a reducible conic of the face f, meeting the opposite neighbours g, g': delta = (eta_f-eta_g-eta_g')/4 has
    delta.Theta_f = -1, delta.Theta_g = delta.Theta_g' = 1, opposite values on -f, -g, -g', 0 elsewhere, delta^2 = -3/2.
(P) projection of h_j orthogonal to b_j: square mu^2/2 (m = 0), (2/3)(mu+m/2)^2 (m = +-1)."""
import itertools
from fractions import Fraction as Fr
from latt import N, G, faces, opp, h
Gq = [[Fr(int(G[i, j])) for j in range(12)] for i in range(12)]
dot = lambda u, v: sum(u[i]*Gq[i][j]*v[j] for i in range(12) for j in range(12) if u[i] and v[j])
unit = lambda i: [Fr(int(i == j)) for j in range(12)]
eta = lambda f: [Fr((j == f)-(j == opp[f])) for j in range(12)]
adj = lambda i, j: Gq[i][j] == 1
verts = set().union(*faces)
nV = nL = 0
for v in verts:
    fs = [i for i in range(12) if v in faces[i]]
    if len(fs) != 4: continue
    f1 = fs[0]; f3 = next(i for i in fs[1:] if not adj(f1, i)); f2, f4 = [i for i in fs[1:] if i != f3]
    d = [-(a-b+c-e)/4 for a, b, c, e in zip(eta(f1), eta(f2), eta(f3), eta(f4))]
    want = {f1: 1, f2: -1, f3: 1, f4: -1}; want.update({opp[k]: -x for k, x in list(want.items())})
    assert all(dot(d, unit(i)) == want.get(i, 0) for i in range(12)) and dot(d, d) == -2
    nV += 1
for f in range(12):
    nb = [i for i in range(12) if adj(f, i)]
    for g, g2 in itertools.combinations(nb, 2):
        if faces[f] & faces[g] & faces[g2]: continue             # opposite edges of the rhombus: no common vertex
        d = [(a-b-c)/4 for a, b, c in zip(eta(f), eta(g), eta(g2))]
        want = {f: -1, g: 1, g2: 1}; want.update({opp[k]: -x for k, x in list(want.items())})
        assert all(dot(d, unit(i)) == want.get(i, 0) for i in range(12)) and dot(d, d) == Fr(-3, 2)
        nL += 1
for m in (-1, 0, 1):
    for mu in range(-6, 7):
        sq = Fr(mu*mu-1, 2)+(1+Fr(mu*m, 2))**2/(2-Fr(m*m, 2))
        assert sq == (Fr(mu*mu, 2) if m == 0 else Fr(2, 3)*(mu+Fr(m, 2))**2)
print('four-valent vertices', nV, ' lines', nL, ' all formulas exact')
