# Exact check of the lemma on sextic resonances in dimension 2 (integers only).
# n1+n2+n3 = m1+m2+m3 and sum n(x)n = sum m(x)m, no common index.
# Claims: |q_2| >= x/5, |q_3| >= sqrt(x)/16, where x=|q_1|>=|q_2|>=...
# (compared through squares, so no floating point number is used).
import sys, itertools
from collections import defaultdict
R = int(sys.argv[1]) if len(sys.argv) > 1 else 5
pts = [(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1)]
cls = defaultdict(list)
for i, p in enumerate(pts):
    for j in range(i, len(pts)):
        q = pts[j]
        s0, s1 = p[0] + q[0], p[1] + q[1]
        a0, b0, c0 = p[0]*p[0] + q[0]*q[0], p[0]*p[1] + q[0]*q[1], p[1]*p[1] + q[1]*q[1]
        for k in range(j, len(pts)):
            r = pts[k]
            cls[(s0 + r[0], s1 + r[1], a0 + r[0]*r[0], b0 + r[0]*r[1], c0 + r[1]*r[1])].append((i, j, k))
count = 0
best3 = None; best4 = None; best2 = None
for key, L in cls.items():
    if len(L) < 2: continue
    for A, B in itertools.combinations(L, 2):
        if set(A) & set(B): continue
        count += 1
        nr = sorted((pts[i][0]**2 + pts[i][1]**2 for i in A + B), reverse=True)
        x2, y2, z2, w2 = nr[0], nr[1], nr[2], nr[3]
        assert 25 * y2 >= x2
        assert (16**4) * z2 * z2 >= x2          # |q_3|^4 * 16^4 >= x^2
        # record the extremal ratios
        r3 = (z2 * z2, x2)
        if best3 is None or r3[0] * best3[0][1] < best3[0][0] * r3[1]: best3 = (r3, A, B)
        r4 = (w2, z2)
        if best4 is None or r4[0] * best4[0][1] < best4[0][0] * r4[1]: best4 = (r4, A, B)
        r2 = (y2, x2)
        if best2 is None or r2[0] * best2[0][1] < best2[0][0] * r2[1]: best2 = (r2, A, B)
print("box", R, "number of nontrivial resonant pairs of triples:", count)
for name, b in (("|q_3|^4/|q_1|^2", best3), ("|q_4|^2/|q_3|^2", best4), ("|q_2|^2/|q_1|^2", best2)):
    print("min of", name, "=", b[0], "=", b[0][0] / b[0][1], [pts[i] for i in b[1]], [pts[i] for i in b[2]])
