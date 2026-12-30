"""Why the method of [DKOS] does not carry over verbatim to nodes with three children (remark in Section 5 of AUDIT-TREES-WITH-LINEAR-CONDITIONS.md).

One step, three atoms with probabilities (d, (1-d)/2, (1-d)/2), Y = span(g), g = (1, sqrt d, -sqrt d - 2d/(1-d)), E g = 0.
The orthogonal projection pi onto Y in L_2 is not of weak type (1,1) uniformly in d:  f = 1_{Q_1}/d, ||f||_1 = 1.
Exact arithmetic with d = r^2, r rational.
"""
from fractions import Fraction as F
for k in (2, 4, 10, 100, 1000, 10 ** 6):
    r = F(1, k); d = r * r
    P = [d, (1 - d) / 2, (1 - d) / 2]
    g = [F(1), r, -r - 2 * d / (1 - d)]
    assert sum(p * x for p, x in zip(P, g)) == 0
    n2 = sum(p * x * x for p, x in zip(P, g))
    f = [1 / d, F(0), F(0)]
    assert sum(p * abs(x) for p, x in zip(P, f)) == 1
    c = sum(p * x * y for p, x, y in zip(P, f, g)) / n2
    pf = [c * x for x in g]
    t = abs(pf[1])
    weak = t * sum(p for p, x in zip(P, pf) if abs(x) >= t)
    bound = F(3, 40) / r
    assert n2 <= 5 * d and weak >= bound
    print('sqrt(d) = 1/%-8d  t*P(|pi f| >= t) = %.4g   lower bound 3/(40 sqrt d) = %.4g' % (k, float(weak), float(bound)))
