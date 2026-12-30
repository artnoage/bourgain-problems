"""Four anchors/co-anchors only (K = 5): does the gap survive when the grid is refined?  Also with all anchors of weight
0.2 instead of 0.05 (the gap must grow quickly with the anchor mass)."""
from chk_static import *
def fam(p):
    anch = mix((p, bump(0, .1)), (p, bump(np.pi/2, .1)), (0.6-2*p, bump(1.0, .3)))
    anch2 = mix((p, bump(np.pi, .1)), (p, bump(1.5*np.pi, .1)), (0.6-2*p, bump(4.0, .3)))
    return [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(bump(.8, .15))]
for p in (.05, .2):
    d = fam(p)
    for use in (('cot1', 'tan1', 'q+', 'q-'), ('cot1', 'tan1')):
        for D in (8, 16, 32, 64):
            mu, corr = run(5, d, 40., D, 400000, 'p=%g %s' % (p, '+'.join(use)), use=use)
