# Recheck of the first (double precision) run num_psh.py: same points, same constants A, C1, C2 as computed there.
# At every point where the double precision Levi matrix of u has a negative eigenvalue, the matrix is evaluated again with 80 digits.
import re, contextlib, io
src = open('num_psh.py').read()
new = src.replace("ev=np.linalg.eigvalsh((U+U.conj().T)/2); mn=min(mn,ev[0])",
                  "ev=np.linalg.eigvalsh((U+U.conj().T)/2); mn=min(mn,ev[0]); LOG.append((name,delta,C1,C2,z,w,ev[0]))")
assert new != src
LOG = []; buf = io.StringIO(); ns = {'LOG': LOG}
with contextlib.redirect_stdout(buf): exec(new, ns)
same = buf.getvalue() == open('num_psh.txt').read()
print('double precision run reproduced exactly:', same, flush=True)
import mpmath as mp
mpsrc = open('num_psh_mp.py').read().split("for name,(d,p,k) in tests.items():")[0]
m = {}; exec(mpsrc, m); mp.mp.dps = 80
for name, (d, p, k) in m['tests'].items():
    parts, kf = m['build'](d, p, k)
    for delta in (0.5, 0.1):
        rows = [r for r in LOG if r[0] == name and r[1] == delta]; neg = [r for r in rows if r[6] < 0]
        neg.sort(key=lambda r: r[6]); lo = mp.inf; bad = 0
        for (_, dl, C1, C2, z, w, e) in neg:
            zz = [mp.mpc(complex(t)) for t in z]; ww = mp.mpc(complex(w)); kap, M = m['mats'](parts, kf, zz, ww)
            U = M['N'] + mp.mpf(float(C1))*M['v'] + mp.mpf(float(C2))*M['y'] + mp.mpf(dl)*M['z'] + mp.mpf(dl)*M['ze']
            e80 = min(mp.eigh((U + U.H)/2, eigvals_only=True)); lo = min(lo, e80); bad += e80 < 0
        print(name, '| delta', delta, '| points', len(rows), '| negative in double precision', len(neg), '(min %.3g)' % (neg[0][6] if neg else 0),
              '| evaluated again', len(neg), '| negative with 80 digits', bad, '| min with 80 digits', mp.nstr(lo, 5), flush=True)
