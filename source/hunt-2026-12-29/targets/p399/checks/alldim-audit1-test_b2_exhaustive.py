"""Exhaustive version: all configurations with |J|=m levels, at most kx x-intervals and ky y-intervals.
Stronger statement checked: for each window I, each pair of I and each admissible bad omega(I), every i in I^*
is lost, or in a short window, or in a window that is good for EVERY choice of its pair and of its admissible omega.
"""
import itertools, sys
from multiprocessing import Pool

def check(args):
    m, q, c1, kx, ky, ix0 = args
    J = list(range(2, 2+m)); last = J[-1]
    allint = [(a, b) for a in J for b in J if a <= b]
    cnt = 0; nbad = 0
    xsets = [c for k in range(1, kx+1) for c in itertools.combinations(allint, k)]
    ysets = [c for k in range(1, ky+1) for c in itertools.combinations(allint, k)]
    for xs in xsets[ix0::16]:
        okx = [any(a[0] <= j-q and j <= a[1] for a in xs) for j in J]
        for ys in ysets:
            cnt += 1
            ints = {}
            for a in xs:
                for b in ys:
                    lo, hi = max(a[0], b[0]), min(a[1], b[1])
                    if lo <= hi: ints.setdefault((lo, hi), []).append((a, b))
            keys = list(ints)
            W = [I for I in keys if not any((K[0] <= I[0] and I[1] <= K[1] and K != I) for K in keys)]
            lost = {j for k, j in enumerate(J) if not (okx[k] and any(b[0] <= j and j+q <= b[1] for b in ys))}
            short = set(); sure = set(); badlist = []
            for I in W:
                w = I[1]-I[0]+1
                if w < q:
                    short.update(range(I[0], I[1]+1)); continue
                allgood = True
                for (a, b) in ints[I]:
                    dm, dp = I[0]-a[0], b[1]-I[1]
                    for o1 in (0, 1):
                        if o1 == 0 and a[0] != 2: continue
                        for o2 in (0, 1):
                            if o2 == 0 and b[1] != last: continue
                            g = (o1 == 1 and dm < w/c1) or (o2 == 1 and dp < w/c1) or (o1 == 0 and o2 == 0 and dp < w/c1)
                            if not g:
                                allgood = False
                                mI = int(w//c1)
                                badlist.append((I, range(I[0]-mI, I[0]) if o1 == 1 else range(I[1]+1, I[1]+1+mI)))
                if allgood: sure.update(range(I[0], I[1]+1))
            if len(lost | short) > (2*q+1)*len(lost): return ('6.4 fails', xs, ys)
            tot = lost | short | sure
            for I, Is in badlist:
                nbad += 1
                for i in Is:
                    if i not in tot or i < 2 or i > last: return ('claim fails', xs, ys, I, list(Is))
    return (cnt, nbad)

if __name__ == '__main__':
    for (m, q, c1, kx, ky) in [(6, 2, 2, 3, 3), (7, 2, 2, 3, 2), (7, 2, 2, 2, 3), (8, 2, 2, 2, 2), (9, 3, 3, 2, 2), (10, 3, 2, 2, 2)]:
        with Pool(8) as p:
            res = p.map(check, [(m, q, c1, kx, ky, i) for i in range(16)])
        bad = [r for r in res if isinstance(r[0], str)]
        print((m, q, c1, kx, ky), 'FAIL' if bad else 'ok', bad[:1] if bad else (sum(r[0] for r in res), sum(r[1] for r in res)), flush=True)
