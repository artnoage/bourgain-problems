# The author's double precision program paths.py reports failures for the types B and C<.  Are they rounding errors?  Auditor B.
# Take the same base points (same seed, same order), find the point of the path where double precision fails, and look at the same
# point with 50 digits; and follow the whole path of the same base point with my own 50-digit program (c2_paths.py).
import sys, types
src = open('paths.py').read()
src = src.replace("done[T]+=1; bad[T]+= (not okp);", "FAIL.append((T, r.copy(), b, rt.copy() if not okp else None, okp)); done[T]+=1; bad[T]+= (not okp);")
sys.path.insert(0, '../../code/independent-proof-triangular')     # chambers.py
sys.argv = ['paths.py']
FAIL = []
import numpy as np
exec(src)
mpns = {}
sys.argv = ['c2_paths.py', '0', '0', '1']
exec(open('c2_paths.py').read().split("if __name__ == '__main__':")[0], mpns)
mpf = mpns['mpf']; mp = mpns['mp']
res = {}
dist = {}
width = {}
for T, r, b, rt, ok in FAIL:
    if ok: continue
    t = {'C<': 'C-', 'C>': 'C+'}.get(T, T)
    R = [mpf(float(x)) for x in r]; B = mpf(float(b))
    good, info, rr, bb = mpns['check_path'](R, B, t)
    res.setdefault(T, [0, 0]); res[T][0 if good else 1] += 1
    dist.setdefault(T, []).append(float(np.linalg.norm(rt-star)))
    lo, hi = mpns['lohi']([mpf(float(x)) for x in rt], t)
    width.setdefault(T, []).append(float(hi-lo))
print('double precision fails; with 50 digits the same base point: [ok, not ok]', res)
for T in dist:
    print(T, 'distance to r* of the point where double precision fails: min %.2e median %.2e max %.2e' % (min(dist[T]), np.median(dist[T]), max(dist[T])),
          '; width of the beta-interval there: min %.2e median %.2e' % (min(width[T]), np.median(width[T])))
