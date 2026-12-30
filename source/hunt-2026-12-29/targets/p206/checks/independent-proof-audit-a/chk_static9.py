"""Four anchors, scale-free form, cot1 and tan1 (and all types): does the smallest non-zero eigenvalue level off when the
grid is refined, and does it grow with the anchor mass p?"""
from chk_static_s import *
import sys
src = open('chk_static8.py').read(); exec(src[src.index('def fam'):src.index("ALL =")])
ALL = ('cot1', 'tan1', 'q+', 'q-')
for p, use, D, Ns in ((.2, ('cot1', 'tan1'), 30, 2e6), (.2, ('cot1', 'tan1'), 60, 4e6), (.2, ('cot1', 'tan1'), 120, 8e6),
                      (.05, ('cot1', 'tan1'), 240, 1.2e7), (.2, ('cot1', 'tan1'), 240, 1.2e7),
                      (.2, ALL, 30, 1e6), (.2, ALL, 60, 2e6), (.2, ALL, 120, 4e6), (.05, ALL, 60, 2e6), (.05, ALL, 120, 4e6), (.05, ALL, 240, 8e6)):
    mu, corr = run(5, fam(p), 40., D, int(Ns), '', use=use, scaled=True, prop=props(), verbose=False)
    print('p=%g %-20s D=%3d Ns=%.0e  eig %s  corr %.10f' % (p, '+'.join(use), D, Ns, ' '.join('%.3g' % x for x in mu[:7]), corr)); sys.stdout.flush()
