"""Four anchors, scale-free form: dependence of the smallest eigenvalues on the number of samples Ns."""
from chk_static_s import *
import sys
def fam(p):
    anch = mix((p, bump(0, .1)), (p, bump(np.pi/2, .1)), (0.6-2*p, bump(1.0, .3)))
    anch2 = mix((p, bump(np.pi, .1)), (p, bump(1.5*np.pi, .1)), (0.6-2*p, bump(4.0, .3)))
    return [Dens(anch), Dens(anch2), Dens(anch), Dens(anch2), Dens(bump(.8, .15))]
ALL = ('cot1', 'tan1', 'q+', 'q-')
for p, D, use in ((.05, 16, ALL), (.05, 32, ALL), (.05, 32, ('cot1', 'tan1')), (.2, 32, ('cot1', 'tan1'))):
    for Ns in (400000, 2000000, 8000000):
        run(5, fam(p), 40., D, Ns, 'p=%g %s Ns=%.0e' % (p, '+'.join(use), Ns), use=use, scaled=True); sys.stdout.flush()
