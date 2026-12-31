# Path test at the special base points.  Auditor B.
import sys
MODE=sys.argv[1]; NSH=int(sys.argv[2]); sys.argv=[sys.argv[0],'0','0',sys.argv[3]]
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0])
from collections import Counter
_pr = path_r
path_r = lambda r, t, n=24, end=mpf(10)**-7: _pr(r, t, n, end)
U = lambda: mpf(random.random())
cnt = Counter(); bad = []; minimum_margin = {}
def shape(mode):
    while True:
        if mode == 'flat': t2 = mpf(1); t1 = 1-U()**6*mpf('0.5')
        elif mode == 'thin': t2 = mpf(1); t1 = U()**5
        else: t2 = mpf(1); t1 = U()
        l = exp(mpf(random.uniform(-6, 2)))
        if 0 < t1 < t2: return [l, t1, t2]
def alltypes(r, tag):
    n3 = 1/r[1]+1/r[2]-1/r[0]
    e1, e2, g = e1e2g(r)
    ty = ['I'] if n3 < 0 else ['A','B','C-' if e1 < 1 else 'C+','D','E']
    for t in ty:
        lo, hi = lohi(r, t)
        if not lo < hi-mpf(10)**-20: continue   # empty type (at v_M=1 rounding produces a sham interval of length 1e-26 for type A)
        for nu in (mpf(1)/1000, U(), mpf(999)/1000):
            b = lo+(hi-lo)*nu
            ok, info, rr, bb = check_path(r, b, t)
            cnt[(tag, t)] += 1
            if not ok: bad.append((tag, t, info, [mp.nstr(x, 15) for x in r], mp.nstr(b, 15), [mp.nstr(x, 15) for x in rr], bb and mp.nstr(bb,15)))
for mode in (MODE,):
    for k in range(NSH):
        print('shape', k, sum(cnt.values()), len(bad)); sys.stdout.flush()
        x = shape(mode); R = r_of(x); e1, e2, g = e1e2g(R)
        # (i) e1 = 1 exactly (up to 50 digits)
        s = 1/sqrt(e1); alltypes([s*z for z in R], 'e1=1 '+mode)
        # (ii) v_M >= 1 and in B: v_M*s in [1, ...], s < 1/(r1+r2-r0)
        vM = e2/(2*g); sB = 1/(R[1]+R[2]-R[0])
        if 1/vM < sB: alltypes([(1/vM+(sB-1/vM)*mpf('0.5'))*z for z in R], 'vM>1 '+mode); alltypes([z/vM for z in R], 'vM=1 '+mode)
        # (iii) beta_max = pi : r0+r1+r2 <= 1
        s = 1/(R[0]+R[1]+R[2]); alltypes([s*z for z in R], 'sum r=1 '+mode); alltypes([s*mpf('0.4')*z for z in R], 'sum r=.4 '+mode)
        # (iv) V^2+l^2 = 1, V^2+9l^2 = 1, near the boundary of B
        V = V_of(x[1], x[2])
        alltypes([z/sqrt(V*V+x[0]**2) for z in R], 'V2+l2=1 '+mode); alltypes([z/sqrt(V*V+9*x[0]**2) for z in R], 'V2+9l2=1 '+mode)
        alltypes([sB*mpf('0.999')*z for z in R], 'near bdry B '+mode)
        if 1/V < sB: alltypes([(1/V+(sB-1/V)/2)*z for z in R], 'V>1 '+mode)
    # region I
    for k in range(6):
        a = U()*mpf('.98')+mpf('.01'); r1, r2 = a, mpf(1); r0 = r1*r2/(r1+r2)*(1-U()**3)
        if 0 < r0 < r1 < r2:
            for s in (mpf('0.999'), mpf('0.5'), mpf('0.05')): alltypes([s*z/(r1+r2-r0) for z in (r0, r1, r2)], 'I '+mode)
    print(mode, 'done', len(bad)); sys.stdout.flush()
print(sorted((k[0]+' '+k[1], v) for k, v in cnt.items()))
print("paths:", sum(cnt.values()), " failures:", len(bad))
for b in bad[:20]: print(b)
