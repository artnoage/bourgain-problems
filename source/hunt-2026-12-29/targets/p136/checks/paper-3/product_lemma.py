# Test program of the author of the paper p136-cubic-nls-flat-tori-all-small-data. Subject: Lemma 3.2. Evidence, not a part of a proof.
# Lemma "high harmonics": resonant monomials of degree 6 and 8 without common index.
# (DC): S = 0:  |q_2| >= x/7, |q_4| >= 1, |q_3||q_4| >= x/64  (d = 2 exhaustive in a box, by meeting in the middle)
# (A1),(A2), G = (1 sqrt2; sqrt2 3): Omega = 0:  x <= C ( b^{d-1} y^2 + b ), smallest C found is printed
import itertools, math, sys
from collections import defaultdict
def run(box, j, mode, pts):
    D = defaultdict(list)
    for c in itertools.combinations_with_replacement(pts, j):
        s1 = sum(a for a, b in c); s2 = sum(b for a, b in c)
        q11 = sum(a*a for a, b in c); q12 = sum(a*b for a, b in c); q22 = sum(b*b for a, b in c)
        key = (s1, s2, q11, q12, q22) if mode == 'DC' else (s1, s2, q11+3*q22, q12)
        D[key].append(c)
    worst = 1e9; worst2 = 1e9; cnt = 0; minq4 = 9e9; C = 0; ex = None; worstp = 9e9
    for v in D.values():
        if len(v) < 2: continue
        for c, e in itertools.combinations(v, 2):
            if set(c) & set(e): continue
            r = sorted((math.hypot(*t) for t in c+e), reverse=True)
            x, b, y = r[0], r[2], r[3]; cnt += 1
            worst = min(worst, r[1]/x); minq4 = min(minq4, y)
            if b*y/x < worst2: worst2 = b*y/x; ex = (c, e)
            C = max(C, x/(b*y*y+b)); worstp = min(worstp, (b*y)**1.5/x)
    print(mode, 'box', box, 'degree', 2*j, 'number', cnt, 'min |q2|/x %.3f' % worst, 'min |q4| %.2f' % minq4,
          'min |q3||q4|/x %.4f' % worst2, 'max x/(b y^2+b) %.3f' % C, 'min (by)^1.5/x %.3f' % worstp, ex, flush=True)
def ball(R): return [(a, b) for a in range(-R, R+1) for b in range(-R, R+1) if a*a+b*b <= R*R]
run(4, 3, 'DC', ball(4)); run(6, 3, 'DC', ball(6)); run(2, 4, 'DC', ball(2))
run(4, 3, 'A', ball(4)); run(6, 3, 'A', ball(6)); run(2, 4, 'A', ball(2))
