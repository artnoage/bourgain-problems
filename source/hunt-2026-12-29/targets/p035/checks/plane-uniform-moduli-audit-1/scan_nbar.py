"""
Largest ratio in Proposition 4 and Theorem 7(b) as a function of the END time nbar (numerical evidence only).
In the family 'out' of test_lacunary.py the innermost mass (and with it the background) becomes smaller when K grows, while the total mass is constant;
so the outermost front lives longer, and for a fixed nbar the values grow slowly with K.  Here nbar runs over a whole range, so that the maxima for
different K can be compared.

usage: scan_nbar.py K q masses one|alt eps nbar_max nbar_min step
"""
import sys, time
import numpy as np
import test_lacunary as T
R = T.R
t0 = time.time()
hi, lo, st = float(sys.argv[6]), float(sys.argv[7]), float(sys.argv[8])
nmin = R.n[0]; dn = R.dn
tab = {}
nbs = np.arange(hi, lo - 1e-9, -st)
for nb in nbs:
    jb = int(round((nb - nmin) / dn))
    row = []
    for key, delta, mode in (('P4', 0.0, 'P4'), ('7b .3', 0.3, '7b')):
        b = (0, '')
        for nm, pl in T.weights(jb, 3.0):
            res = T.backward_all(jb, pl, delta, mode)
            m = res[:, 1].max()
            if m > b[0]:
                b = (m, nm)
        row.append(b)
    tab[nb] = row
    print(f'  nbar={nb:6.2f}:  Prop.4 {row[0][0]:.3f} ({row[0][1]})   Thm 7(b) delta=.3 {row[1][0]:.3f} ({row[1][1]})   [{time.time() - t0:.0f}s]')
    sys.stdout.flush()
print(f'  MAX over nbar: Prop.4 {max(r[0][0] for r in tab.values()):.3f}   Thm 7(b) delta=.3 {max(r[1][0] for r in tab.values()):.3f}')
