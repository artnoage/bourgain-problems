"""4.2: |On(u)| <= d^n1 + (2/M1)/(1-d) for ALL u.  Exact interval arithmetic (Fractions) for small q1 (the inequality does not use q1 >= 1000),
random u and adversarial u (chosen greedily so as to make On(u) large)."""
from fractions import Fraction as Fr
import random
random.seed(3)

def arcs(u, step, h):
    """{t in [0,1): ||u - step t|| >= h} as list of intervals [a,b], step integer.  u - step t = z, ||z||>=h  <=> step t in [u+h, u+1-h] mod 1"""
    out = []
    for k in range(-1, step + 1):
        a = (u + h + k) / step; b = (u + 1 - h + k) / step
        a = max(a, Fr(0)); b = min(b, Fr(1))
        if a < b: out.append((a, b))
    return sorted(out)

def inter(A, B):
    out = []; i = j = 0
    while i < len(A) and j < len(B):
        a = max(A[i][0], B[j][0]); b = min(A[i][1], B[j][1])
        if a < b: out.append((a, b))
        if A[i][1] < B[j][1]: i += 1
        else: j += 1
    return out

meas = lambda A: sum(b - a for a, b in A)
for q1, M1, n1 in ((5, 7, 5), (5, 12, 4), (13, 9, 4), (3, 2, 9), (3, 3, 8), (29, 40, 3)):
    h = Fr(1, 4 * q1); d = 1 - Fr(1, 2 * q1)
    bound = d ** n1 + Fr(2, M1) / (1 - d)
    best = Fr(0)
    for trial in range(12):
        A = [(Fr(0), Fr(1))]; ncomp_ok = True
        for nu in range(1, n1 + 1):
            step = M1 ** nu
            if trial % 2 == 0:
                u = Fr(random.randrange(10**6), 10**6)
                A = inter(A, arcs(u, step, h))
            else:                                   # greedy adversary: best of 9 values of u_nu
                cand = [inter(A, arcs(Fr(random.randrange(10**4), 10**4), step, h)) for _ in range(9)]
                A = max(cand, key=meas)
            # number of arcs of the intersection (on [0,1] at most one more than on the circle)
            ncomp_ok &= len(A) <= 2 * M1 ** nu + 1
        assert ncomp_ok
        best = max(best, meas(A))
        assert meas(A) <= bound
    print("q1=%d M1=%d n1=%d: max |On(u)| seen %.4f, d^n1 = %.4f, bound %.4f" % (q1, M1, n1, float(best), float(d ** n1), float(bound)))

# absolute constants: the values asked for in the text
import math
q1 = 1009; d = 1 - 1 / (2 * q1)
n1 = math.ceil(math.log(2.5e-4) / math.log(d)); M1 = math.ceil(2 / (1 - d) / 2.5e-4)
print("q1=1009: n1 = %d, M1 = %d give the bound %.3e (absolute constants)" % (n1, M1, d ** n1 + 2 / M1 / (1 - d)))
