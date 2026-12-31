# Recheck of the reports "crossed 7" of c16 (type E, base points with r0+r1+r2=1, i.e. beta_max=pi).  Auditor B.
# Condition 7 is "beta = -beta_1 mod 2pi".  The first test looked at the sign of (beta+beta_1) reduced to (-pi,pi], which also jumps
# when beta+beta_1 passes the value pi (no wall).  Here the un-reduced numbers are used: wall iff beta+-beta_j in 2 pi Z.
import sys
sys.argv = [sys.argv[0], '0', '0', '5']
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0])
from mpmath import mpf
def walls(r, b):
    e1, e2, g = e1e2g(r); l, t1, t2, V, q, gam = regionII_data(r)
    w = [b-acos(min(e2/(2*g), mpf(1)))]
    if V <= 1:
        b1 = gam-asin(V); b3 = pi-gam-asin(V)
        w += [b-b1, b+b1, 2*pi-(b+b1), b-b3, b+b3, 2*pi-(b+b3)]
    else: w += [None]*6
    return w
def recheck(r, b, t, n):
    lo, hi = lohi(r, t); nu = (b-lo)/(hi-lo); first = None; mn = [mpf(10)]*7
    for rr in path_r(r, t, n, mpf(10)**-8):
        lo, hi = lohi(rr, t)
        if not lo < hi: return False, 'base'
        bb = (1-nu)*lo+nu*hi
        if not (0 < rr[0] < rr[1] < rr[2] and rr[1]+rr[2] < 1+rr[0] and S(rr, bb) > 0): return False, 'B or S'
        if not 1/rr[1]+1/rr[2] > 1/rr[0]: return False, 'N3'
        w = walls(rr, bb)
        if first is None: first = w
        for k in range(7):
            if w[k] is None or first[k] is None: continue
            if w[k] == 0 or (w[k] > 0) != (first[k] > 0): return False, 'crossed %d' % k
            mn[k] = min(mn[k], abs(w[k]))
    return True, [mp.nstr(x, 4) for x in mn]
import ast, glob
tot = 0; bad = 0
for f in sorted(glob.glob('out_c16_*_*.txt')):
    for line in open(f):
        if line.startswith("('"):
            rec = ast.literal_eval(line)
            r = [mpf(x) for x in rec[3]]; s = r[0]+r[1]+r[2]
            if 'sum r=1' in rec[0]: r = [x/s for x in r]
            b = mpf(rec[4]); t = rec[1]
            for n in (24, 400):
                ok, info = recheck(r, b, t, n); tot += 1; bad += not ok
                print(f, rec[0], t, rec[2], ' n=%d:' % n, ok, info)
print('rechecked', tot, 'bad', bad)
