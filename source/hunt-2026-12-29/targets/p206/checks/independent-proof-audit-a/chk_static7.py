"""Lemma 4.1 with exactly four anchors and co-anchors (K = 5), scale-free form, importance sampling of the anchor
regions: dependence of the smallest eigenvalues on the sample number Ns and on the grid D."""
from chk_static_s import *
import sys
def fam(p, tot=.6):
    anch = mix((p, bump(0, .1)), (p, bump(np.pi/2, .1)), (tot-2*p, bump(1.0, .3)))
    anch2 = mix((p, bump(np.pi, .1)), (p, bump(1.5*np.pi, .1)), (tot-2*p, bump(4.0, .3)))
    return [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(bump(.8, .15))]
def wide(c, w): return lambda x: 1.*(np.abs((x-c+np.pi) % TP-np.pi) < w)
def props():
    q1 = mix((1, wide(0, .1)), (1, wide(np.pi/2, .1)), (.33, wide(1.0, .3)))
    q2 = mix((1, wide(np.pi, .1)), (1, wide(1.5*np.pi, .1)), (.33, wide(4.0, .3)))
    return [Dens(q1), Dens(q2), Dens(q1), Dens(q2), Dens(wide(.8, .15))]
ALL = ('cot1', 'tan1', 'q+', 'q-')
for p in (.05, .2):
    for use in (ALL, ('cot1', 'tan1'), ('cot1',)):
        for D, Ns in ((8, 1000000), (16, 1000000), (16, 5000000), (32, 5000000)):
            run(5, fam(p), 40., D, Ns, 'p=%g %s Ns=%.0e' % (p, '+'.join(use), Ns), use=use, scaled=True, prop=props()); sys.stdout.flush()
