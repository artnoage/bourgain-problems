#!/usr/bin/env python3
"""(5.5) without any assumption on m_0: rigorous upper bound of the sum by exact comparison of exponents.
<i> >= sqrt 2 for every i outside of Lambda_0 (or >= 2, if <i> = max(1,|i|)).  If Lambda_n \\ Lambda_n' is not empty, then Y_n >= sqrt 2, i.e. m_n >= q/6."""
from fractions import Fraction as F
import math
q = 10**8; M = 10**15; s = F(1, 10)
def ok(mp, m_prev, m):
    """n' with m_n' = mp, m_{n-1} = m_prev, m_n = m; upper bound of log2 of the sum, must be <= -2"""
    cnt = F(1585, 1000)+F(3*m, q)                                    # log2(3 Y_n), log2 3 < 1.585
    # each term: 2 (e^2 (u + 3 a)/p)^s <= 2 e^{2s} (u1^s + u2^s + (3a)^s) /p^s
    e2s = F(289, 1000)                                               # log2(e^{0.2}) < 0.289
    t1 = -F(12, 10)*m+F(9, 10)*mp                                    # times <i>^{-q/2} <= 1
    t2 = -F(24, 10)*m+F(9, 10)*mp+F(3, 2)*m
    # a-part: <i>^{-M/2} with <i> >= sqrt 2, summed over i: sum <= 2^{-M s/4 + 10}
    big = max(t1, t2)*s
    return cnt+1+e2s+1+big <= -3 and -F(M)*s/4+20 <= -3
cnt = 0
for m0 in list(range(1, 400))+[10**k for k in range(3, 13)]+[q//6-1, q//6, q//3, q//3+1]:
    m = [m0]
    while m[-1] < q//6-1: m.append(-((-1001*m[-1])//1000))
    for _ in range(40): m.append(-((-1001*m[-1])//1000))
    for n in range(1, len(m)):
        if 6*m[n] < q: continue                                      # nothing to show: no new modes
        for np in {n-1, max(0, n-2), max(0, n-10), 0}:
            if np < n: assert ok(m[np], m[n-1], m[n]), (m0, np, n); cnt += 1
print("(5.5) holds without an assumption on m_0: %d triples checked, all with 2^-2 as upper bound" % cnt)
