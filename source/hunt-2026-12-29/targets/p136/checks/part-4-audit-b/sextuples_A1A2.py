# Lemma 20.9 for G=[[1,sqrt2],[sqrt2,3]] : relations sum +-q=0, sum +-(a^2+3b^2)=0, sum +-ab=0.
# All resonant sextuples with |q_3|<=b0 (sup norm box for q_3..q_6), opposite signs of q_1,q_2,
# are found by solving 2<G_j alpha,q1> = T_j + <G_j alpha,alpha>, j=1,2 (integers only).
import itertools, sys
from collections import defaultdict
b0 = int(sys.argv[1]) if len(sys.argv) > 1 else 3
box = [(a, b) for a in range(-b0, b0 + 1) for b in range(-b0, b0 + 1)]
f1 = lambda q: q[0] ** 2 + 3 * q[1] ** 2
f2 = lambda q: q[0] * q[1]
# signs: q1 +, q2 -, two more + (u1,u2), two more - (w1,w2)
pairs = [(p, q) for i, p in enumerate(box) for q in box[i:]]
best = None
cnt = 0
DCfalse = 0
hist = defaultdict(float)
for (u1, u2) in pairs:
    su = (u1[0] + u2[0], u1[1] + u2[1]); F1u = f1(u1) + f1(u2); F2u = f2(u1) + f2(u2)
    for (w1, w2) in pairs:
        if u1 in (w1, w2) or u2 in (w1, w2): continue
        al = (w1[0] + w2[0] - su[0], w1[1] + w2[1] - su[1])      # q1-q2 = w1+w2-u1-u2
        if al == (0, 0): continue
        T1 = f1(w1) + f1(w2) - F1u                                # f1(q1)-f1(q2)
        T2 = f2(w1) + f2(w2) - F2u
        # f1(q1)-f1(q1-al) = 2(al0 q0 + 3 al1 q1) - f1(al);  f2: al1 q0 + al0 q1 - f2(al)
        r1 = T1 + f1(al); r2 = T2 + f2(al)
        a11, a12, a21, a22 = 2 * al[0], 6 * al[1], al[1], al[0]
        det = a11 * a22 - a12 * a21                               # 2(al0^2-3 al1^2) != 0
        assert det != 0
        x0 = r1 * a22 - a12 * r2; x1 = a11 * r2 - a21 * r1
        if x0 % det or x1 % det: continue
        q1 = (x0 // det, x1 // det); q2 = (q1[0] - al[0], q1[1] - al[1])
        if q1 in (w1, w2) or q2 in (u1, u2): continue
        m1, m2 = q1[0] ** 2 + q1[1] ** 2, q2[0] ** 2 + q2[1] ** 2
        rest = max(p[0] ** 2 + p[1] ** 2 for p in (u1, u2, w1, w2))
        if min(m1, m2) < rest: continue
        x2 = max(m1, m2)
        cnt += 1
        S22 = q1[0] ** 2 - q2[0] ** 2 + u1[0] ** 2 + u2[0] ** 2 - w1[0] ** 2 - w2[0] ** 2
        if S22 != 0: DCfalse += 1
        val = x2 ** 0.5 / rest ** 1.5
        hist[rest] = max(hist[rest], x2 ** 0.5)
        if best is None or val > best[0]: best = (val, q1, q2, u1, u2, w1, w2)
print("b0", b0, "sextuples", cnt, "of these with S != 0:", DCfalse)
print("max x/b^3 =", best)
print({k: round(v, 2) for k, v in sorted(hist.items())})
