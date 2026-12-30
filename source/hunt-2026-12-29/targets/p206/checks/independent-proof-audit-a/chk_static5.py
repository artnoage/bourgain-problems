"""Lemma 4.1, scale-free test: A(b) = E[w (sum_j E_j b_j/(K S))^2] against M(b) = E[w sum_j (E_j b_j/(K S))^2]
(the same form without the cross terms).  Expected: eigenvalue 0 with eigenvector sin 2w, then a gap that does not
shrink when the grid is refined."""
from chk_static_s import *
def fam(p):
    anch = mix((p, bump(0, .1)), (p, bump(np.pi/2, .1)), (0.6-2*p, bump(1.0, .3)))
    anch2 = mix((p, bump(np.pi, .1)), (p, bump(1.5*np.pi, .1)), (0.6-2*p, bump(4.0, .3)))
    return [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(bump(.8, .15))]
ALL = ('cot1', 'tan1', 'q+', 'q-')
fl = [Dens(flat) for _ in range(5)]
for D in (8, 16, 32): run(5, fl, 20., D, 200000, 'uniform, all types', use=ALL, scaled=True)
for D in (8, 16, 32): run(5, fl, 20., D, 200000, 'uniform, cot1+tan1', use=('cot1', 'tan1'), scaled=True)
for D in (8, 16, 32): run(5, fl, 20., D, 200000, 'uniform, cot1', use=('cot1',), scaled=True)
for p in (.05, .2):
    d = fam(p)
    for use in (ALL, ('cot1', 'tan1')):
        for D in (8, 16, 32): run(5, d, 40., D, 400000, 'few p=%g %s' % (p, '+'.join(use)), use=use, scaled=True)
