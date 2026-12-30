"""Lemma 4.1 with exactly four anchors and co-anchors (K = 5), scale-free form, importance sampling, grid nodes placed
at the quantiles of the proposal laws (so that the anchor regions |cot| in [10,40], |tan| in [10,40] are resolved)."""
from chk_static_s import *
import sys
def fam(p, tot=.6):
    anch = mix((p, bump(0, .1)), (p, bump(np.pi/2, .1)), (tot-2*p, bump(1.0, .3)))
    anch2 = mix((p, bump(np.pi, .1)), (p, bump(1.5*np.pi, .1)), (tot-2*p, bump(4.0, .3)))
    return [Dens(anch, 72000), Dens(anch2, 72000), Dens(anch, 72000), Dens(anch2, 72000), Dens(bump(.8, .15), 72000)]
def cd(c, w, lo=1/40.):
    """density ~ 1/x^2 in the distance x from c for lo < x < w, i.e. cot (or tan) uniform: resolves the far region"""
    def f(x):
        z = np.abs((x-c+np.pi) % TP-np.pi)
        return np.where((z > lo*.95) & (z < w), 1/np.maximum(z, lo)**2, 0.)
    return f
def wide(c, w): return lambda x: 1.*(np.abs((x-c+np.pi) % TP-np.pi) < w)
m = 2*(40-10.)          # mass of cd(c,.1)
def props():
    q1 = mix((1/m, cd(0, .1)), (1/m, cd(np.pi/2, .1)), (.5/.6, wide(1.0, .3)))
    q2 = mix((1/m, cd(np.pi, .1)), (1/m, cd(1.5*np.pi, .1)), (.5/.6, wide(4.0, .3)))
    return [Dens(q1, 72000), Dens(q2, 72000), Dens(q1, 72000), Dens(q2, 72000), Dens(wide(.8, .15), 72000)]
ALL = ('cot1', 'tan1', 'q+', 'q-')
for p in (.05,):
    for use in (('cot1', 'tan1'), ALL, ('cot1',)):
        for D, Ns in ((15, 1000000), (30, 1000000), (30, 4000000), (60, 4000000), (120, 8000000)):
            mu, corr = run(5, fam(p), 40., D, Ns, 'p=%g %s Ns=%.0e' % (p, '+'.join(use), Ns), use=use, scaled=True, prop=props(), verbose=False)
            print('p=%g %-20s D=%3d Ns=%.0e  eig %s  corr %.10f' % (p, '+'.join(use), D, Ns, ' '.join('%.3g' % x for x in mu[:7]), corr)); sys.stdout.flush()
