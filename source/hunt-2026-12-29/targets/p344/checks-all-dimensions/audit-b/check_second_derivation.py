#!/usr/bin/env python3
"""Second derivation of the exponent count of Section 9.7, exact arithmetic (Fractions).

Let y < hbar (otherwise (D0) alone is enough, see below).  With theta = (q-1)/(q_m-1) take the geometric mean
|A| <= |A|_{D0}^{1-theta} |A|_{D1}^{theta}.  The terms with hbar-y cancel identically:
    (1-theta)(q-1) = theta (q_m-q),
and the exponent (added to -p) is at most
    -(1-theta) kbar/(n-1) + (n omega_0+eps')(kbar+eta) + 3 eta + eps_B + 8 c_0,   (1-theta)/(n-1) = 2(n-2) c_q.
For y >= hbar (D0) alone gives -kbar/(n-1) + (n omega_0+eps')(kbar+eta) + 2 eta + eps_B + 8 c_0.
Checked: identities, both bounds < -c_1 for all kbar in [c_3-eta, k_infty], and that the displayed bounds dominate the
true exponents e_0, e_1 of the text at random rational points of the admissible region.
"""
from fractions import Fraction as F
import random
import math

rnd = random.Random(3)


def nums(n, q):
    qm = F(n - 1, n - 2)
    cq = (qm - q) / (2 * (n - 1))
    w0 = cq / (8 * n)
    ep = min(cq / 8, (q - 1) / 2)
    c3 = F(1, 40 * n)
    eta = eB = cq * c3 / 32
    c0 = c1 = (q - 1) * eB / 8
    Y = math.ceil(4 / ((q - 1) * eta))
    return qm, cq, w0, ep, c3, eta, eB, c0, c1, Y


bad = 0
cnt = 0
for n in (3, 4, 5, 6, 7, 10, 25, 100):
    qm = F(n - 1, n - 2)
    base = [F(1), F(n, n - 1), qm]
    qs = set()
    for b in base:
        for d in (F(1, 100), F(1, 10 ** 4), F(1, 10 ** 8)):
            for sg in (1, -1):
                qs.add(b + sg * d)
        qs.add(b)
    for j in range(1, 20):
        qs.add(1 + (qm - 1) * F(j, 20))
    for q in sorted(qs):
        if not (1 < q < qm):
            continue
        cnt += 1
        qm, cq, w0, ep, c3, eta, eB, c0, c1, Y = nums(n, q)
        th = (q - 1) / (qm - 1)
        assert (1 - th) * (q - 1) == th * (qm - q)
        assert (1 - th) / (n - 1) == 2 * (n - 2) * cq
        err = lambda kb, m: (n * w0 + ep) * (kb + eta) + m * eta + eB + 8 * c0
        for kb in (c3 - eta, F(2, 5)):            # affine in kb: end points suffice
            g1 = -2 * (n - 2) * cq * kb + err(kb, 3)
            g0 = -kb / (n - 1) + err(kb, 2)
            if not (g1 <= -c1 and g0 <= -c1):
                bad += 1
        a1 = F(1, n - 1) - w0
        a2 = F(1, n - 2) - w0
        for _ in range(200):
            kb = c3 - eta + (F(2, 5) - c3 + eta) * F(rnd.randrange(0, 1001), 1000)
            hb = (kb + eta) * F(rnd.randrange(0, 1000), 1000)
            y = rnd.choice((hb * F(rnd.randrange(0, 1000), 1000), hb + F(rnd.randrange(0, 3000), 1000)))
            N = q * hb + 2 * eta + eB - (q - 1 - ep) * y
            e0 = 8 * c0 - a1 * (kb + (n - 1) * hb) + N
            e1 = 4 * c0 + a2 * (y + eta) - a2 * (n - 1) * hb + N
            if y < hb:
                assert (1 - th) * e0 + th * e1 <= -2 * (n - 2) * cq * kb + err(kb, 3)
                assert min(e0, e1) <= -c1
            else:
                assert e0 <= -kb / (n - 1) + err(kb, 2)
                assert e0 <= -c1
print("pairs (n,q):", cnt, " failures:", bad)
